#!/usr/bin/env python3
"""Read the CODERS (app.coders.com.br) member job board in Tarik's own logged-in session.

Tarik pays for the CODERS membership; the job board is part of it (2026-10-20). Same
limits as tools/remotehunter_session.py, whose Chrome launcher this reuses:
  * regular Chrome on a dedicated profile (%LOCALAPPDATA%\\ai-job-search\\coders-profile),
    outside the Dropbox repo and git; Tarik logs in himself, no credentials handled here
  * reads go through the board's own API from inside the logged-in page
    (/api/board/jobs?q=...), a handful of calls per run with 3-6 s pauses
  * read-only: never uses CoApply / auto-apply, never submits anything

The board aggregates ~60k jobs from ~170 sources and tags each with `locationScope`
(brazil / latam / worldwide / unknown), which feeds the eligibility hint.

First run:   python tools/coders_session.py --login        -> log in, close the window
Each /scrape: python tools/coders_session.py <out.json> [--days 7] [--q "analytics manager" ...]
"""

import argparse, importlib.util, json, os, random, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("rh", HERE / "remotehunter_session.py")
rh = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(rh)
rh.PROFILE = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "ai-job-search" / "coders-profile"

BASE = "https://app.coders.com.br"
DEFAULT_Q = ["analytics manager", "business intelligence", "data analyst", "analytics lead",
             "head of data", "analytics"]
PAGES_PER_Q, LIMIT = 2, 50
SCOPE_HINT = {"brazil": "BR-listed", "latam": "BR-listed", "worldwide": "BR-listed", "unknown": "unstated"}
JS = ("async (u) => { const r = await fetch(u, {credentials: 'include'});"
      " return {status: r.status, body: await r.json().catch(() => null)}; }")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?")
    ap.add_argument("--login", action="store_true")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--q", nargs="*", default=DEFAULT_Q)
    a = ap.parse_args()
    rh.PROFILE.mkdir(parents=True, exist_ok=True)

    if a.login:
        proc = rh.launch_chrome(BASE + "/login?redirect=%2Fvagas")
        print("Log in to CODERS in the Chrome window, then close it.")
        proc.wait()
        return 0
    if not a.out:
        ap.error("give an output path, or --login")

    from playwright.sync_api import sync_playwright
    cutoff = (datetime.now(timezone.utc) - timedelta(days=a.days)).isoformat()
    jobs, seen, report = [], set(), []
    proc = rh.launch_chrome("about:blank")
    try:
        with sync_playwright() as p:
            b = p.chromium.connect_over_cdp(f"http://127.0.0.1:{rh.CDP_PORT}")
            page = b.contexts[0].pages[0]
            try:
                page.goto(BASE + "/vagas", wait_until="domcontentloaded")
            except Exception:
                pass
            time.sleep(5)
            if "/login" in page.url:
                report.append("redirected to login - run with --login first")
            else:
                for q in a.q:
                    kept = 0
                    for pg in range(1, PAGES_PER_Q + 1):
                        url = f"/api/board/jobs?page={pg}&limit={LIMIT}&avoidBrazil=0&q={q.replace(' ', '+')}"
                        try:
                            r = page.evaluate(JS, url)
                        except Exception:  # the app can swap the tab while loading; re-attach once
                            pages = [x for x in b.contexts[0].pages if "coders.com.br" in x.url]
                            if not pages:
                                report.append("browser window closed - stopped"); raise
                            page = pages[-1]
                            r = page.evaluate(JS, url)
                        time.sleep(random.uniform(3, 6))
                        if r["status"] != 200 or not r["body"]:
                            report.append(f"q='{q}' p{pg}: HTTP {r['status']} - stopped this query"); break
                        batch = r["body"].get("jobs") or []
                        for j in batch:
                            key = j.get("jobUrl") or j.get("openUrl")
                            if not key or key in seen or (j.get("firstSeenAt") or "") < cutoff:
                                continue
                            seen.add(key); kept += 1
                            scope = j.get("locationScope") or "unknown"
                            jobs.append({"portal": "coders", "source": "session", "id": key,
                                         "title": j.get("title"), "company": j.get("company"),
                                         "location": j.get("location") or scope, "location_scope": scope,
                                         "modality": j.get("modality"), "date": (j.get("firstSeenAt") or "")[:10],
                                         "url": j.get("applyUrl") or j.get("openUrl") or key, "employer_url": key,
                                         "aggregated_from": j.get("source"), "eligibility_hint": SCOPE_HINT.get(scope, "unstated"),
                                         "description": j.get("excerpt") or ""})
                        if len(batch) < LIMIT:
                            break
                    report.append(f"q='{q}': {kept} new within {a.days} days")
            b.close()
    except Exception as e:
        report.append(f"run stopped early: {str(e).splitlines()[0][:120]}")
    finally:
        proc.terminate()
    Path(a.out).write_text(json.dumps({"jobs": jobs, "report": report}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(report)); print(f"saved {len(jobs)} jobs -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
