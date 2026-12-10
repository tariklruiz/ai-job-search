"""Load the search settings shared by /scrape's Python tools.

The settings live in `job_scraper/config.json`, which `/setup` creates from
`job_scraper/config.example.json`. The tools that read them:

  tools/remote_boards.py    remote-job board APIs, filtered and tagged for eligibility
  tools/portal_fallback.py  freehire, LinkedIn guest search and employer job boards,
                            for machines that cannot run the Bun portal CLIs
  tools/prescreen.py        title filters, deal-breaker rules and eligibility tags

Nothing here is specific to one country: the candidate's location, the places a
remote posting must name for them to be eligible, and their deal-breakers all come
from the settings file.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CONFIG = REPO_ROOT / "job_scraper" / "config.json"
EXAMPLE = REPO_ROOT / "job_scraper" / "config.example.json"

PLACEHOLDER_RE = re.compile(r"\[(YOUR_[A-Z0-9_]+|XX)\]")


class ConfigError(Exception):
    pass


def strip_comments(value):
    """Drop keys starting with `_` (inline documentation) at every level."""
    if isinstance(value, dict):
        return {k: strip_comments(v) for k, v in value.items() if not k.startswith("_")}
    if isinstance(value, list):
        return [strip_comments(v) for v in value]
    return value


def load(path: Path | None = None) -> dict:
    """Read the settings. Raises ConfigError with a fix-it message when unusable."""
    path = path or CONFIG
    if not path.exists():
        raise ConfigError(
            f"{path.relative_to(REPO_ROOT) if path.is_relative_to(REPO_ROOT) else path} not found. "
            "Run /setup, or copy job_scraper/config.example.json to job_scraper/config.json and fill it in."
        )
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ConfigError(f"{path} is not valid JSON: {exc}") from exc
    data = strip_comments(data)
    left = sorted(set(PLACEHOLDER_RE.findall(json.dumps(data))))
    if left:
        raise ConfigError(
            f"{path} still has placeholders ({', '.join('[' + p + ']' for p in left)}). "
            "Fill them in, or delete the entries you do not need."
        )
    for key in ("title_include", "title_exclude"):
        for pattern in data.get(key, []):
            compile_pattern(pattern, key)
    for rule in data.get("skip_rules", []):
        if not isinstance(rule, dict) or not rule.get("name") or not rule.get("pattern"):
            raise ConfigError(f"skip_rules entries need a name and a pattern: {rule!r}")
        compile_pattern(rule["pattern"], f"skip_rules[{rule['name']}]")
    return data


def compile_pattern(pattern: str, where: str) -> re.Pattern:
    try:
        return re.compile(pattern, re.I)
    except re.error as exc:
        raise ConfigError(f"{where}: invalid pattern {pattern!r}: {exc}") from exc


def any_of(patterns: list[str]) -> re.Pattern | None:
    """One case-insensitive regex matching any of the patterns; None for an empty list."""
    return re.compile("|".join(f"(?:{p})" for p in patterns), re.I) if patterns else None


def eligibility(location_text: str | None, eligible_locations: list[str]) -> str:
    """Tag a remote posting's location or restriction text.

    eligible    names a place in eligible_locations (or a worldwide form listed there)
    restricted  names places, none of them eligible
    unstated    says nothing; the posting body still decides
    """
    text = (location_text or "").strip()
    if not text:
        return "unstated"
    words = [re.escape(w) for w in eligible_locations if w]
    if words and re.search(r"\b(" + "|".join(words) + r")\b", text, re.I):
        return "eligible"
    return "restricted"
