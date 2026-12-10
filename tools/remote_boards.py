#!/usr/bin/env python3
"""Fetch remote-job boards that publish an open API or feed, for /scrape.

Boards (each used under its own published terms; credit and link back to the board):
  remotive      https://remotive.com/api/remote-jobs   - credit Remotive and link back;
                max ~4 calls a day, jobs delayed 24h, no republishing to job sites
  remoteok      https://remoteok.com/api                - credit Remote OK and link back
  himalayas     https://himalayas.app/jobs/api/search   - country=<code> returns jobs open to
                that country plus unrestricted ones, with explicit location restrictions
  workingnomads https://www.workingnomads.com/api/exposed_jobs/
  jobicy        https://jobicy.com/api/v2/remote-jobs   - credit Jobicy; apply via the job URL
  wwr           https://weworkremotely.com/remote-jobs.rss

What to search for and where the candidate may work from come from job_scraper/config.json
(see tools/scrape_config.py): titles are kept when they match `title_include`, Himalayas
is queried with `search_terms` for `location.country_code`, and each result is tagged
`eligible`, `restricted` or `unstated` against `eligible_locations`. The tag is a hint from
the board's location field; the posting body still decides (tools/prescreen.py).

For personal triage only: every result keeps the board's URL as its link and the board
name as `portal`, so a shortlist row credits its source. One small batch of calls per
board per run; never loop this script. Board content is untrusted data: fields are
copied, never executed or followed.

Usage:  python3 tools/remote_boards.py <out.json> [--days 14] [--config job_scraper/config.json]
Writes a list of results in the /scrape pool shape and prints a per-board count.
Exit codes: 0 done (a board failing is logged, not fatal), 2 unusable settings.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scrape_config  # noqa: E402

UA = "Mozilla/5.0 (personal job-search triage; ai-job-search/remote_boards.py)"
BOARDS = ("remotive", "remoteok", "himalayas", "workingnomads", "jobicy", "wwr")
HIMALAYAS_MAX_TERMS = 6
PAUSE_S = 1.5


def get(url: str, accept: str = "application/json") -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def clean(s) -> str:
    s = html.unescape(re.sub(r"<[^>]+>", " ", str(s or "")))
    return re.sub(r"\s+", " ", s).strip()


class Collector:
    def __init__(self, eligible_locations: list[str]):
        self.eligible_locations = eligible_locations
        self.log: list[str] = []

    def rec(self, portal, jid, title, company, location, date, url, desc, salary=None) -> dict:
        location = clean(location) or None
        return {
            "portal": portal, "source": "api", "id": str(jid), "title": clean(title),
            "company": clean(company) or None, "location": location, "date": date or None,
            "url": url, "salary": salary,
            "eligibility_hint": scrape_config.eligibility(location, self.eligible_locations),
            "description": clean(desc)[:6000],
        }

    def remotive(self, cfg) -> list[dict]:
        d = json.loads(get("https://remotive.com/api/remote-jobs"))
        out = [self.rec("remotive", j["id"], j["title"], j["company_name"],
                        j.get("candidate_required_location"), (j.get("publication_date") or "")[:10],
                        j["url"], j.get("description"), j.get("salary") or None)
               for j in d.get("jobs", [])]
        self.log.append(f"remotive: {len(out)} (1 call)")
        return out

    def remoteok(self, cfg) -> list[dict]:
        d = json.loads(get("https://remoteok.com/api"))
        out = [self.rec("remoteok", j["id"], j.get("position"), j.get("company"), j.get("location"),
                        (j.get("date") or "")[:10], j.get("url"), j.get("description"),
                        f"{j.get('salary_min')}-{j.get('salary_max')} USD" if j.get("salary_min") else None)
               for j in d if isinstance(j, dict) and j.get("position")]
        self.log.append(f"remoteok: {len(out)} (1 call)")
        return out

    def himalayas(self, cfg) -> list[dict]:
        terms = cfg.get("search_terms", [])[:HIMALAYAS_MAX_TERMS]
        code = (cfg.get("location", {}).get("country_code") or "").upper()
        out, calls = [], 0
        for q in terms:
            params = {"q": q, "sort": "recent", "limit": 20}
            if code:
                params["country"] = code
            d = json.loads(get("https://himalayas.app/jobs/api/search?" + urllib.parse.urlencode(params)))
            calls += 1
            for j in d.get("jobs", []):
                loc = ", ".join(j.get("locationRestrictions") or []) or "Worldwide (no restriction listed)"
                sal = (f"{j.get('minSalary')}-{j.get('maxSalary')} {j.get('currency')}/{j.get('salaryPeriod')}"
                       if j.get("minSalary") else None)
                date = (datetime.fromtimestamp(j["pubDate"], timezone.utc).strftime("%Y-%m-%d")
                        if j.get("pubDate") else None)
                out.append(self.rec("himalayas", j.get("guid") or j.get("applicationLink"), j.get("title"),
                                    j.get("companyName"), loc, date, j.get("applicationLink") or j.get("guid"),
                                    j.get("description"), sal))
            time.sleep(PAUSE_S)
        self.log.append(f"himalayas: {len(out)} ({calls} calls{', country=' + code if code else ''})")
        return out

    def workingnomads(self, cfg) -> list[dict]:
        d = json.loads(get("https://www.workingnomads.com/api/exposed_jobs/"))
        out = [self.rec("workingnomads", j["url"], j.get("title"), j.get("company_name"), j.get("location"),
                        (j.get("pub_date") or "")[:10], j["url"], j.get("description")) for j in d]
        self.log.append(f"workingnomads: {len(out)} (1 call)")
        return out

    def jobicy(self, cfg) -> list[dict]:
        geos = cfg.get("remote_boards", {}).get("jobicy_geo") or [None]
        out, calls = [], 0
        for geo in geos:
            params = {"count": 100}
            if geo:
                params["geo"] = geo
            d = json.loads(get("https://jobicy.com/api/v2/remote-jobs?" + urllib.parse.urlencode(params)))
            calls += 1
            for j in d.get("jobs", []):
                out.append(self.rec("jobicy", j["id"], j.get("jobTitle"), j.get("companyName"), j.get("jobGeo"),
                                    (j.get("pubDate") or "")[:10], j["url"],
                                    j.get("jobDescription") or j.get("jobExcerpt")))
            time.sleep(PAUSE_S)
        self.log.append(f"jobicy: {len(out)} ({calls} calls)")
        return out

    def wwr(self, cfg) -> list[dict]:
        root = ET.fromstring(get("https://weworkremotely.com/remote-jobs.rss", "application/rss+xml"))
        out = []
        for it in root.iter("item"):
            t = it.findtext("title") or ""
            company, _, title = t.partition(": ")
            try:
                date = datetime.strptime((it.findtext("pubDate") or "")[:25].strip(),
                                         "%a, %d %b %Y %H:%M:%S").strftime("%Y-%m-%d")
            except ValueError:
                date = None
            out.append(self.rec("wwr", it.findtext("guid") or it.findtext("link"), title or t, company,
                                it.findtext("region"), date, it.findtext("link"), it.findtext("description")))
        self.log.append(f"wwr: {len(out)} (1 call)")
        return out


def collect(cfg: dict, days: int) -> tuple[list[dict], list[str]]:
    """Fetch every configured board, keep on-topic recent titles, drop duplicates."""
    col = Collector(cfg.get("eligible_locations", []))
    include = scrape_config.any_of(cfg.get("title_include", []))
    exclude = scrape_config.any_of(cfg.get("title_exclude", []))
    boards = cfg.get("remote_boards", {}).get("boards", list(BOARDS))
    pool: list[dict] = []
    for name in boards:
        if name not in BOARDS:
            col.log.append(f"{name}: unknown board, skipped (known: {', '.join(BOARDS)})")
            continue
        try:
            pool += getattr(col, name)(cfg)
        except Exception as exc:  # one board failing never aborts the run
            col.log.append(f"{name}: ERROR {exc}")
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%d")
    seen, kept = set(), []
    for r in pool:
        key = (r["portal"], r["id"])
        title = r["title"] or ""
        if key in seen or not title:
            continue
        if include and not include.search(title):
            continue
        if exclude and exclude.search(title):
            continue
        if r["date"] and r["date"] < cutoff:
            continue
        seen.add(key)
        kept.append(r)
    return kept, col.log


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("out", type=Path)
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--config", type=Path, default=None)
    args = ap.parse_args(argv)
    try:
        cfg = scrape_config.load(args.config)
    except scrape_config.ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    kept, log = collect(cfg, args.days)
    args.out.write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(log))
    by: dict[str, dict[str, int]] = {}
    for r in kept:
        by.setdefault(r["portal"], {}).setdefault(r["eligibility_hint"], 0)
        by[r["portal"]][r["eligibility_hint"]] += 1
    print(f"kept {len(kept)} on-topic titles from the last {args.days} days: {json.dumps(by)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
