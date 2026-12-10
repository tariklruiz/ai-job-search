#!/usr/bin/env python3
"""Pre-screen /scrape candidates against the candidate's own filters, before any scoring.

Runs after `tools/scrape_state.py candidates` has removed postings already seen or already
in the tracker. Everything it applies comes from job_scraper/config.json:

  title_include   a title must match one of these to be on-topic
  title_exclude   a title matching any of these is off-topic (levels below yours, roles
                  you never want)
  skip_rules      named deal-breakers matched against the title and posting body, such
                  as a work-authorization wall, a required language you do not speak or an
                  excluded sector; the rule's name becomes the skip reason
  eligible_locations
                  each kept posting is tagged `eligible`, `restricted` or `unstated`
                  from its location text (a board's own hint wins when present)

Nothing is decided silently: every skipped posting is written out with its reason, so a
rule that is too broad shows up in the skip list instead of hiding jobs. A posting with
no body yet is kept and marked `body: false`, because body rules could not run on it;
re-run after fetching its detail.

Usage:
    python3 tools/prescreen.py <candidates.json> --out <screened.json> [--skip-restricted]
<candidates.json> is a list of results, or the JSON `scrape_state.py candidates` prints
(its `selected` list is used). Exit codes: 0 done, 2 unusable input or settings.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scrape_config  # noqa: E402


def screen(jobs: list[dict], cfg: dict, skip_restricted: bool = False) -> tuple[list[dict], list[dict]]:
    include = scrape_config.any_of(cfg.get("title_include", []))
    exclude = scrape_config.any_of(cfg.get("title_exclude", []))
    rules = [(r["name"], scrape_config.compile_pattern(r["pattern"], r["name"]))
             for r in cfg.get("skip_rules", [])]
    eligible_locations = cfg.get("eligible_locations", [])
    keep, skip = [], []
    for job in jobs:
        job = dict(job)
        title = job.get("title") or ""
        body = job.get("description") or ""
        if include and not include.search(title):
            job["skip_reason"] = "off-topic title"
        elif exclude and exclude.search(title):
            job["skip_reason"] = f"excluded title ({exclude.search(title).group(0)})"
        else:
            hit = next((name for name, rx in rules if rx.search(title + "\n" + body)), None)
            if hit:
                job["skip_reason"] = hit
        job["eligibility"] = job.get("eligibility_hint") or scrape_config.eligibility(
            job.get("location"), eligible_locations)
        if "skip_reason" not in job and skip_restricted and job["eligibility"] == "restricted":
            job["skip_reason"] = "location restricted to places you are not eligible for"
        job["body"] = bool(body)
        (skip if "skip_reason" in job else keep).append(job)
    return keep, skip


def read_jobs(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("selected", data.get("jobs", []))
    if not isinstance(data, list):
        raise ValueError("expected a list of results or an object with a `selected` list")
    return data


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("candidates", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--skip-restricted", action="store_true",
                    help="also skip postings whose location names only places you are not eligible for")
    ap.add_argument("--config", type=Path, default=None)
    args = ap.parse_args(argv)
    try:
        cfg = scrape_config.load(args.config)
        jobs = read_jobs(args.candidates)
    except (scrape_config.ConfigError, ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    keep, skip = screen(jobs, cfg, args.skip_restricted)
    args.out.write_text(json.dumps({"keep": keep, "skip": skip}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(jobs)} candidates | kept {len(keep)} | skipped {len(skip)}")
    for reason, n in Counter(j["skip_reason"] for j in skip).most_common():
        print(f"  skip  {n:4}  {reason}")
    for i, j in enumerate(keep, 1):
        print(f"{i:3} [{(j.get('portal') or '')[:14]}] {(j.get('title') or '')[:60]} | {j.get('company')} | "
              f"{(j.get('location') or '')[:28]} | {j.get('date')} | {j['eligibility']}"
              f"{'' if j['body'] else ' | no body yet'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
