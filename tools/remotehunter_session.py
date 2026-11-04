#!/usr/bin/env python3
"""Read RemoteHunter job matches from Tarik's own logged-in browser session, for triage.

Decision record (2026-10-20): RemoteHunter blocks direct API access and robots.txt
disallows /api/, /jobs and /job. Tarik decided to read his own matches anyway, for
triage only. Applications are still made manually through RemoteHunter's own URLs,
so RemoteHunter keeps attribution as the source. Limits this script keeps:
  * a visible, regular Chrome window (launched without automation flags so Google
    sign-in works) on a dedicated profile that Tarik logs into himself; Playwright
    attaches over a localhost-only debugging port that is open only during a run.
    No credentials are stored or typed by the script
  * human pace: a few pages per run, 4-9 s pauses, light scrolling
  * no stealth: no fingerprint spoofing, no CAPTCHA solving, no cookie forging.
    If a Cloudflare / bot challenge appears, the run stops and reports it.
  * read-only: never clicks Apply, never submits forms

Data capture: the JSON the page itself fetches from RemoteHunter's API inside the
session (saved raw), plus job links visible on the page as a fallback.

Setup (once):   python -m pip install --user playwright     (uses installed Chrome)
First run:      python tools/remotehunter_session.py --login   -> log in, then close
Each /scrape:   python tools/remotehunter_session.py <out.json> [--search "analytics manager" ...]

The profile (session cookies) lives in %LOCALAPPDATA%\\ai-job-search\\remotehunter-profile,
outside the Dropbox-synced repo and outside git.
"""

import argparse, json, os, random, re, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

BASE = "https://www.remotehunter.com"
MAX_PAGES = 6  # dashboard + up to 5 searches per run
PROFILE = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "ai-job-search" / "remotehunter-profile"
CHROME = os.environ.get("CHROME_PATH", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
CDP_PORT = 9222


def launch_chrome(url):
    """Start a regular Chrome (no automation flags) on a dedicated profile with a
    localhost-only debugging port. Google sign-in works here because it is a normal
    Chrome window; Tarik logs in himself. Returns the process."""
    proc = subprocess.Popen([CHROME, f"--remote-debugging-port={CDP_PORT}",
                             "--remote-debugging-address=127.0.0.1",
                             f"--user-data-dir={PROFILE}", "--no-first-run",
                             "--no-default-browser-check", url])
    for _ in range(40):  # wait for the debugging endpoint
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{CDP_PORT}/json/version", timeout=1)
            return proc
        except Exception:
            time.sleep(0.5)
    proc.terminate()
    sys.exit("Chrome did not open its debugging port. Close every window of this profile and retry.")


CHALLENGE = re.compile(r"(just a moment|attention required|verify you are human|checking your browser|cf-challenge)", re.I)
JOB_LIST_API = re.compile(r"^https://(api|www)\.remotehunter\.com/api/(resumes/originals/\d+/recommended-jobs|jobs|jobs/variants)$")
# Title searches (the site's location filter is US-oriented; location gating happens in triage)
DEFAULT_SEARCHES = ["analytics manager", "business intelligence manager", "analytics lead",
                    "head of analytics", "senior data analyst"]
BR_OK = re.compile(r"(brazil|brasil|latam|latin america|south america|americas|worldwide|anywhere|global)", re.I)


def normalize(captured):
    """Turn captured job-list payloads into /scrape pool records. `url` is the
    RemoteHunter apply link (applications go through RemoteHunter, preserving its
    attribution); `employer_url` is the original posting that triage reads."""
    out, seen = [], set()
    for r in captured:
        body = r["body"]
        jobs = body.get("data", body) if isinstance(body, dict) else body
        if isinstance(jobs, dict):
            jobs = jobs.get("data") or jobs.get("jobs") or []
        for j in jobs if isinstance(jobs, list) else []:
            uid = j.get("job_uuid")
            if not uid or uid in seen:
                continue
            seen.add(uid)
            comp = j.get("company") or {}
            loc = ", ".join(str(x) for x in (j.get("location_label"), j.get("company_city"), j.get("company_country"))
                            if x and str(x) != "None") or (j.get("job_tag") or "")
            # Company HQ is not a hiring restriction; only the job's own location fields count.
            cc = j.get("country_code")
            hint = ("BR-listed" if BR_OK.search(loc) or cc == "BR"
                    else "restricted" if cc or (loc and loc.lower() not in ("remote", "")) else "unstated")
            sal = (f"{j.get('salary_min')}-{j.get('salary_max')} {j.get('salary_currency')}/{j.get('salary_frequency')}"
                   if j.get("salary_min") else (j.get("salary") or None))
            out.append({"portal": "remotehunter", "source": "session", "id": uid,
                        "title": j.get("title"), "company": j.get("company_name") or comp.get("name"),
                        "company_hq": comp.get("location"), "location": loc or None,
                        "location_type": j.get("location_type"), "date": (j.get("created_at") or "")[:10] or None,
                        "url": f"{BASE}/apply-with-ai/{uid}", "employer_url": j.get("job_url"),
                        "salary": sal, "eligibility_hint": hint, "status": j.get("status"),
                        "experience": j.get("experience"), "description": j.get("description_snippet") or ""})
    return out


JOB_LINK = re.compile(r"/(apply-with-ai|job|jobs)/[0-9a-f-]{8,}", re.I)


def pause(lo=4.0, hi=9.0):
    time.sleep(random.uniform(lo, hi))


def challenged(page):
    try:
        return bool(CHALLENGE.search(page.title() or "")) or page.locator("iframe[src*='challenges.cloudflare.com']").count() > 0
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?")
    ap.add_argument("--login", action="store_true", help="open the browser to log in, then exit")
    ap.add_argument("--pages", nargs="*", default=["/candidates-dashboard/dashboard"], help="site paths to read")
    ap.add_argument("--search", nargs="*", default=DEFAULT_SEARCHES, help="title searches on /jobs")
    a = ap.parse_args()
    a.pages = a.pages + ["/jobs?" + urllib.parse.urlencode({"search": s}) for s in a.search]
    if not a.login and not a.out:
        ap.error("give an output path, or --login for first-time setup")

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Playwright is not installed: python -m pip install --user playwright")

    PROFILE.mkdir(parents=True, exist_ok=True)
    captured, links, report = [], {}, []

    if a.login:
        proc = launch_chrome(BASE + "/login")
        print("Log in to RemoteHunter (Google sign-in is fine) in the Chrome window, then close it.")
        proc.wait()
        return 0

    proc = launch_chrome("about:blank")
    try:
        read_pages(sync_playwright, a.pages, captured, links, report)
    except Exception as e:
        report.append(f"run stopped early: {str(e).splitlines()[0][:120]}")
    finally:
        proc.terminate()

    jobs = normalize(captured)
    Path(a.out).write_text(json.dumps({"jobs": jobs, "job_links": list(links.values()), "report": report},
                                      ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(report))
    print(f"saved {len(jobs)} jobs ({len(captured)} job-list responses) and {len(links)} page links -> {a.out}")
    return 0


def read_pages(sync_playwright, pages, captured, links, report):
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{CDP_PORT}")
        ctx = browser.contexts[0]
        page = ctx.pages[0] if ctx.pages else ctx.new_page()

        def on_response(resp):
            try:
                # Job lists only. Profile, autofill (work-auth, disability, veteran), resume
                # and keyword-match responses carry personal data and are never kept.
                if JOB_LIST_API.search(resp.url.split("?")[0]) and "json" in (resp.headers.get("content-type") or ""):
                    captured.append({"url": resp.url.split("?")[0], "status": resp.status, "body": resp.json()})
            except Exception:
                pass
        page.on("response", on_response)

        for path in pages[:MAX_PAGES]:
            try:
                page.goto(BASE + path, wait_until="domcontentloaded")
            except Exception as e:  # client-side redirects abort the original navigation
                report.append(f"{path}: navigation note ({str(e).splitlines()[0][:80]}); landed on {page.url}")
                try:
                    page.wait_for_load_state("domcontentloaded", timeout=15000)
                except Exception:
                    pass
            pause(3, 5)
            if challenged(page):
                report.append(f"{path}: bot challenge shown - stopped (no bypass attempted)")
                break
            if "/login" in page.url:
                report.append(f"{path}: redirected to login - run with --login first")
                break
            for _ in range(3):
                page.mouse.wheel(0, random.randint(600, 1100)); pause(1.5, 3)
            for el in page.locator("a[href]").all():
                href = el.get_attribute("href") or ""
                if JOB_LINK.search(href):
                    url = href if href.startswith("http") else BASE + href
                    key = url.split("?")[0]
                    if key not in links:
                        links[key] = {"url": url, "text": " ".join((el.inner_text() or "").split())[:300]}
            report.append(f"{path}: ok at {page.url.split('?')[0]} ({len(links)} job links so far, {len(captured)} API responses)")
            pause()
        browser.close()


if __name__ == "__main__":
    sys.exit(main())
