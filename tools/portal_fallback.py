#!/usr/bin/env python3
"""Python fallback for portal searches, for machines that cannot run the Bun portal CLIs.

/scrape's primary search runs the community portal CLIs under `.agents/skills/`, which
need Bun. Where Bun is missing, this tool queries the same public endpoints from the
standard library and writes results in the same shape, so the run keeps working:

  freehire   freehire.me agent search API (the freehire-search portal's endpoint)
  linkedin   LinkedIn's logged-out guest job search (the linkedin-search portal's
             endpoint). Gentle by construction: at most `linkedin.max_calls` calls per
             run (default 15), 20-28 s between calls, and the first HTTP 429 stops
             LinkedIn for the rest of the run with no retry. Never route around a block.
  boards     employers' own job boards with public APIs (Greenhouse, Ashby), listed
             under `career_boards` in job_scraper/config.json

Results are untrusted third-party data: fields are copied, links inside descriptions are
never followed.

Usage:
    python3 tools/portal_fallback.py freehire <out.json> --query "data analyst" [--query ...]
        [--days 14] [--country BR] [--region latam] [--work-mode remote] [--seniority senior]
    python3 tools/portal_fallback.py linkedin <out.json> --query "analytics manager" [--query ...]
        --location "Sao Paulo, Brazil" [--days 14] [--pages 2] [--remote]
    python3 tools/portal_fallback.py boards <out.json>

Exit codes: 0 done (errors per query are logged, not fatal), 2 unusable invocation or settings.
"""

from __future__ import annotations

import argparse
import html as htmlmod
import json
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scrape_config  # noqa: E402

DESC_MAX = 6000


def get(url: str, headers: dict, timeout: int = 20) -> str:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def clean(s) -> str:
    return htmlmod.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", str(s or ""))).strip())


# ---------------- freehire ----------------
FH_URL = "https://freehire.me/api/v1/agent/jobs/search"
FH_HEADERS = {"User-Agent": "freehire-search-skill/1.0 (+https://freehire.me)", "Accept": "application/json"}


def freehire(queries, days=14, countries=(), regions=(), work_mode=None, seniority=(),
             max_pages=4, limit=25, log=None, sleep=time.sleep) -> list[dict]:
    log = log if log is not None else []
    pool = []
    for q in queries:
        before = len(pool)
        for page in range(1, max_pages + 1):
            params = [("q", q), ("limit", limit), ("offset", (page - 1) * limit), ("semantic_ratio", "0"),
                      ("include_description", "true"), ("description_format", "text"),
                      ("posted_within_days", days)]
            if work_mode:
                params.append(("work_mode", work_mode))
            params += [("countries", c) for c in countries]
            params += [("regions", r) for r in regions]
            params += [("seniority", s) for s in seniority]
            try:
                data = json.loads(get(FH_URL + "?" + urllib.parse.urlencode(params), FH_HEADERS)).get("data") or []
            except Exception as exc:
                log.append(f"freehire ERROR {q!r} page {page}: {exc}")
                break
            for j in data:
                pool.append({
                    "portal": "freehire-search", "source": "cli", "id": j.get("public_slug"),
                    "title": j.get("title"), "company": j.get("company"), "location": j.get("location"),
                    "date": (j.get("posted_at") or j.get("created_at") or "")[:10] or None,
                    "url": j.get("url"), "work_mode": j.get("work_mode"), "countries": j.get("countries"),
                    "seniority": (j.get("enrichment") or {}).get("seniority"),
                    "description": (j.get("description") or "")[:DESC_MAX], "query": q,
                })
            if len(data) < limit:
                break
            sleep(0.5)
        log.append(f"freehire {q!r}: {len(pool) - before}")
    return pool


# ---------------- linkedin ----------------
LI_SEARCH = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"
LI_HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; linkedin-search-cli/1.0)",
              "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
              "Accept-Language": "en-US,en;q=0.9", "X-Requested-With": "XMLHttpRequest"}


class LinkedInBudget:
    """Call cap, pacing and stop-on-429 for one run."""

    def __init__(self, max_calls=15, sleep=time.sleep, fetch=None):
        self.max_calls, self.calls, self.blocked = max_calls, 0, False
        self.sleep = sleep
        self.fetch = fetch or (lambda url: get(url, LI_HEADERS))

    def get(self, url: str, log: list[str]) -> str | None:
        if self.blocked or self.calls >= self.max_calls:
            return None
        if self.calls:
            self.sleep(20 + random.uniform(0, 8))
        self.calls += 1
        try:
            return self.fetch(url)
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                self.blocked = True
                log.append("linkedin: HTTP 429, LinkedIn stopped for this run (no retry)")
            elif exc.code != 404:
                log.append(f"linkedin: HTTP {exc.code}")
        except Exception as exc:
            log.append(f"linkedin ERROR {exc}")
        return None


def parse_cards(page: str) -> list[dict]:
    out = []
    for chunk in re.split(r'data-entity-urn="urn:li:jobPosting:', page)[1:]:
        m = re.match(r"(\d+)", chunk)
        title = re.search(r'class="base-search-card__title"[^>]*>([\s\S]*?)</h3>', chunk, re.I)
        if not m or not title:
            continue
        sub = re.search(r'class="base-search-card__subtitle"[^>]*>([\s\S]*?)</h4>', chunk, re.I)
        loc = re.search(r'class="job-search-card__location"[^>]*>([\s\S]*?)</span>', chunk, re.I)
        date = re.search(r'class="job-search-card__listdate[^"]*"[^>]*datetime="([^"]+)"', chunk, re.I)
        link = re.search(r'class="base-card__full-link[^"]*"[^>]*href="([^"]+)"', chunk, re.I)
        out.append({
            "id": m.group(1), "title": clean(title.group(1)),
            "company": clean(sub.group(1)) if sub else None,
            "location": clean(loc.group(1)) if loc else None,
            "date": date.group(1) if date else None,
            "url": (htmlmod.unescape(link.group(1)).split("?")[0] if link
                    else f"https://www.linkedin.com/jobs/view/{m.group(1)}"),
        })
    return out


def linkedin(queries, location, days=14, pages=2, remote=False, budget=None, log=None) -> list[dict]:
    log = log if log is not None else []
    budget = budget or LinkedInBudget()
    pool = []
    for q in queries:
        n = 0
        for page in range(pages):
            params = {"keywords": q, "location": location, "f_TPR": f"r{days * 86400}", "start": page * 10}
            if remote:
                params["f_WT"] = "2"
            body = budget.get(LI_SEARCH + "?" + urllib.parse.urlencode(params), log)
            if not body:
                break
            cards = parse_cards(body)
            for c in cards:
                c.update({"portal": "linkedin-search", "source": "cli", "query": q})
                pool.append(c)
                n += 1
            if len(cards) < 10:
                break
        log.append(f"linkedin {q!r} @ {location}{' remote' if remote else ''}: {n} (calls so far {budget.calls})")
        if budget.blocked or budget.calls >= budget.max_calls:
            if budget.calls >= budget.max_calls and not budget.blocked:
                log.append(f"linkedin: call cap of {budget.max_calls} reached")
            break
    return pool


# ---------------- employer job boards ----------------
BOARD_HEADERS = {"User-Agent": "Mozilla/5.0 (personal job-search triage; ai-job-search/portal_fallback.py)",
                 "Accept": "application/json"}


def greenhouse(board: str, company: str) -> list[dict]:
    data = json.loads(get(f"https://boards-api.greenhouse.io/v1/boards/{urllib.parse.quote(board)}/jobs?content=true",
                          BOARD_HEADERS))
    return [{"portal": f"greenhouse:{board}", "source": "api", "id": str(j.get("id")),
             "title": j.get("title"), "company": company, "location": (j.get("location") or {}).get("name"),
             "date": (j.get("updated_at") or "")[:10] or None, "url": j.get("absolute_url"),
             "description": clean(htmlmod.unescape(j.get("content") or ""))[:DESC_MAX]}
            for j in data.get("jobs", [])]


def ashby(board: str, company: str) -> list[dict]:
    data = json.loads(get(f"https://api.ashbyhq.com/posting-api/job-board/{urllib.parse.quote(board)}"
                          "?includeCompensation=true", BOARD_HEADERS))
    out = []
    for j in data.get("jobs", []):
        location = j.get("location") or ""
        if j.get("isRemote") and "remote" not in location.lower():
            location = f"{location} (remote)".strip()
        out.append({"portal": f"ashby:{board}", "source": "api", "id": str(j.get("id")),
                    "title": j.get("title"), "company": company, "location": location or None,
                    "date": (j.get("publishedAt") or "")[:10] or None, "url": j.get("jobUrl"),
                    "description": (j.get("descriptionPlain") or clean(j.get("descriptionHtml")))[:DESC_MAX]})
    return out


ATS = {"greenhouse": greenhouse, "ashby": ashby}


def boards(career_boards: list[dict], log=None) -> list[dict]:
    log = log if log is not None else []
    pool = []
    for entry in career_boards:
        ats, board = (entry.get("ats") or "").lower(), entry.get("board")
        company = entry.get("company") or board
        if ats not in ATS or not board:
            log.append(f"career board {entry!r}: needs ats (greenhouse or ashby) and board, skipped")
            continue
        try:
            got = ATS[ats](board, company)
        except Exception as exc:
            log.append(f"{ats}:{board} ERROR {exc}")
            continue
        pool += got
        log.append(f"{ats}:{board}: {len(got)}")
    return pool


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    fh = sub.add_parser("freehire")
    fh.add_argument("out", type=Path)
    fh.add_argument("--query", action="append", required=True)
    fh.add_argument("--days", type=int, default=14)
    fh.add_argument("--country", action="append", default=[])
    fh.add_argument("--region", action="append", default=[])
    fh.add_argument("--work-mode")
    fh.add_argument("--seniority", action="append", default=[])
    li = sub.add_parser("linkedin")
    li.add_argument("out", type=Path)
    li.add_argument("--query", action="append", required=True)
    li.add_argument("--location", required=True)
    li.add_argument("--days", type=int, default=14)
    li.add_argument("--pages", type=int, default=2)
    li.add_argument("--remote", action="store_true")
    li.add_argument("--config", type=Path, default=None)
    bd = sub.add_parser("boards")
    bd.add_argument("out", type=Path)
    bd.add_argument("--config", type=Path, default=None)
    args = ap.parse_args(argv)

    log: list[str] = []
    if args.cmd == "freehire":
        pool = freehire(args.query, args.days, args.country, args.region, args.work_mode, args.seniority, log=log)
    else:
        try:
            cfg = scrape_config.load(args.config)
        except scrape_config.ConfigError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        if args.cmd == "linkedin":
            budget = LinkedInBudget(max_calls=int(cfg.get("linkedin", {}).get("max_calls", 15)))
            pool = linkedin(args.query, args.location, args.days, args.pages, args.remote, budget, log)
        else:
            pool = boards(cfg.get("career_boards", []), log)
    args.out.write_text(json.dumps(pool, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(log))
    print(f"TOTAL {len(pool)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
