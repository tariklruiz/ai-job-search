#!/usr/bin/env python3
"""Fetch remote-job boards that publish an open API or feed, for /scrape.

Boards (each used under its own published terms, checked 2026-10-20):
  remotive      https://remotive.com/api/remote-jobs   - link back + credit Remotive;
                max ~4 calls/day; jobs delayed 24h; no republishing to job sites
  remoteok      https://remoteok.com/api                - link back + credit Remote OK
  himalayas     https://himalayas.app/jobs/api/search   - country=BR returns Brazil/LATAM-
                eligible + unrestricted jobs, with explicit locationRestrictions
  workingnomads https://www.workingnomads.com/api/exposed_jobs/
  jobicy        https://jobicy.com/api/v2/remote-jobs   - credit Jobicy; apply via the
                original job URL
  wwr           https://weworkremotely.com/remote-jobs.rss (+ management-and-finance
                category). The data-science category feed is Cloudflare-blocked; not retried.

Personal triage only: results keep each board's URL as the link and the board name as
`portal`, so every shortlist row credits and links back to its source. One small batch
of calls per board per run; never loop this script.

Usage:  python -I tools/remote_boards.py <out.json> [--days 14]
Writes a list of normalized results (same shape as the /scrape pool) and prints a
per-board count. Board content is untrusted data: fields are copied, never executed.
"""

import argparse, html, json, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

UA = "Mozilla/5.0 (personal job-search triage; ai-job-search/remote_boards.py)"
TITLE_OK = re.compile(r"(data|analytics|analytic|business intelligence|\bbi\b|insight|crm|"
                      r"reporting|metrics|dados|intelig)", re.I)
BR_OK = re.compile(r"(brazil|brasil|latam|latin america|south america|americas|worldwide|"
                   r"anywhere|global|world)", re.I)


def get(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def clean(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    return re.sub(r"\s+", " ", s).strip()


def eligibility(restrictions_text):
    """BR-listed = positive evidence; restricted = names places, none Brazil-compatible;
    unstated = the board gave nothing. The posting body still decides (gate 3c/3d)."""
    t = (restrictions_text or "").strip()
    if not t:
        return "unstated"
    return "BR-listed" if BR_OK.search(t) else "restricted"


def rec(portal, jid, title, company, location, date, url, desc, salary=None):
    return {"portal": portal, "source": "api", "id": str(jid), "title": clean(title),
            "company": clean(company) or None, "location": clean(location) or None,
            "date": date, "url": url, "salary": salary,
            "eligibility_hint": eligibility(location),
            "description": clean(desc)[:6000]}


def remotive(log):
    out = []
    d = json.loads(get("https://remotive.com/api/remote-jobs?category=data"))
    for j in d.get("jobs", []):
        out.append(rec("remotive", j["id"], j["title"], j["company_name"],
                       j.get("candidate_required_location"), (j.get("publication_date") or "")[:10],
                       j["url"], j.get("description"), j.get("salary") or None))
    log.append(f"remotive: {len(out)} (1 call)")
    return out


def remoteok(log):
    d = json.loads(get("https://remoteok.com/api"))
    out = [rec("remoteok", j["id"], j.get("position"), j.get("company"), j.get("location"),
               (j.get("date") or "")[:10], j.get("url"), j.get("description"),
               f"{j.get('salary_min')}-{j.get('salary_max')} USD" if j.get("salary_min") else None)
           for j in d if isinstance(j, dict) and j.get("position")]
    log.append(f"remoteok: {len(out)} (1 call)")
    return out


def himalayas(log, queries=("analytics manager", "business intelligence", "data analyst",
                            "analytics lead", "head of data", "analytics")):
    out, calls = [], 0
    for q in queries:
        url = "https://himalayas.app/jobs/api/search?" + urllib.parse.urlencode(
            {"q": q, "country": "BR", "sort": "recent", "limit": 20})
        d = json.loads(get(url)); calls += 1
        for j in d.get("jobs", []):
            loc = ", ".join(j.get("locationRestrictions") or []) or "Worldwide (no restriction listed)"
            sal = (f"{j.get('minSalary')}-{j.get('maxSalary')} {j.get('currency')}/{j.get('salaryPeriod')}"
                   if j.get("minSalary") else None)
            date = datetime.fromtimestamp(j["pubDate"], timezone.utc).strftime("%Y-%m-%d") if j.get("pubDate") else None
            out.append(rec("himalayas", j.get("guid") or j.get("applicationLink"), j["title"], j.get("companyName"),
                           loc, date, j.get("applicationLink") or j.get("guid"), j.get("description"), sal))
        time.sleep(1.5)
    log.append(f"himalayas: {len(out)} ({calls} calls, country=BR)")
    return out


def workingnomads(log):
    d = json.loads(get("https://www.workingnomads.com/api/exposed_jobs/"))
    out = [rec("workingnomads", j["url"], j["title"], j.get("company_name"), j.get("location"),
               (j.get("pub_date") or "")[:10], j["url"], j.get("description")) for j in d]
    log.append(f"workingnomads: {len(out)} (1 call)")
    return out


def jobicy(log):
    out, calls = [], 0
    for geo in ("latam", None):
        p = {"count": 100, "industry": "data-science"}
        if geo: p["geo"] = geo
        d = json.loads(get("https://jobicy.com/api/v2/remote-jobs?" + urllib.parse.urlencode(p))); calls += 1
        for j in d.get("jobs", []):
            out.append(rec("jobicy", j["id"], j["jobTitle"], j.get("companyName"), j.get("jobGeo"),
                           (j.get("pubDate") or "")[:10], j["url"], j.get("jobDescription") or j.get("jobExcerpt")))
        time.sleep(1.5)
    log.append(f"jobicy: {len(out)} ({calls} calls)")
    return out


def wwr(log):
    out, calls = [], 0
    for path in ("remote-jobs.rss", "categories/remote-management-and-finance-jobs.rss"):
        root = ET.fromstring(get("https://weworkremotely.com/" + path, "application/rss+xml")); calls += 1
        for it in root.iter("item"):
            t = it.findtext("title") or ""
            company, _, title = t.partition(": ")
            try:
                date = datetime.strptime((it.findtext("pubDate") or "")[:25].strip(), "%a, %d %b %Y %H:%M:%S").strftime("%Y-%m-%d")
            except ValueError:
                date = None
            out.append(rec("wwr", it.findtext("guid") or it.findtext("link"), title or t, company,
                           it.findtext("region"), date, it.findtext("link"), it.findtext("description")))
        time.sleep(1.5)
    log.append(f"wwr: {len(out)} ({calls} calls)")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--days", type=int, default=14)
    a = ap.parse_args()
    cutoff = (datetime.now(timezone.utc) - timedelta(days=a.days)).strftime("%Y-%m-%d")
    log, pool = [], []
    for fn in (remotive, remoteok, himalayas, workingnomads, jobicy, wwr):
        try:
            pool += fn(log)
        except Exception as e:  # one board failing never aborts the run
            log.append(f"{fn.__name__}: ERROR {e}")
    seen, kept = set(), []
    for r in pool:
        k = (r["portal"], r["id"])
        if k in seen or not r["title"] or not TITLE_OK.search(r["title"]):
            continue
        if r["date"] and r["date"] < cutoff:
            continue
        seen.add(k); kept.append(r)
    json.dump(kept, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(log))
    by = {}
    for r in kept: by.setdefault(r["portal"], {}).setdefault(r["eligibility_hint"], 0); by[r["portal"]][r["eligibility_hint"]] += 1
    print(f"kept {len(kept)} data/analytics titles within {a.days} days:", json.dumps(by))


if __name__ == "__main__":
    sys.exit(main())
