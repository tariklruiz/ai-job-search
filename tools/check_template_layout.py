#!/usr/bin/env python3
"""Check that a tailored CV left its template's LAYOUT part untouched.

A ported template (see templates/README.md, "Porting your own CV's layout") is split by
a CONTENT banner comment: everything above it is LAYOUT (geometry, fonts, colours,
macros), everything below it is CONTENT. /apply may rewrite CONTENT only. This tool
compares the two files above the banner and fails on any difference, so a tailoring pass
can never quietly change the candidate's design.

The banner is a comment line whose text starts with CONTENT, in LaTeX (`%% CONTENT ...`)
or Typst/C-style (`// CONTENT ...`) syntax. Line endings and trailing spaces are ignored.

Usage:
    python tools/check_template_layout.py templates/cv/<name>/template.tex cv/main_<company>_<role>.tex

Exit codes: 0 layout untouched, 1 layout changed, 2 bad invocation or no banner in the
template (the template does not use the split, so there is nothing to check).
"""

from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

BANNER_RE = re.compile(r"^\s*(%+|//+)\s*CONTENT\b")


def layout_part(text: str) -> list[str] | None:
    """Lines above the CONTENT banner, normalised; None when there is no banner."""
    lines = [l.rstrip() for l in text.replace("\r\n", "\n").split("\n")]
    for i, line in enumerate(lines):
        if BANNER_RE.match(line):
            return lines[:i]
    return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("template", type=Path)
    ap.add_argument("tailored", type=Path)
    args = ap.parse_args(argv)

    for path in (args.template, args.tailored):
        if not path.is_file():
            print(f"error: {path} not found", file=sys.stderr)
            return 2

    template = layout_part(args.template.read_text(encoding="utf-8"))
    if template is None:
        print(f"skipped: {args.template} has no CONTENT banner, so it does not split layout from content")
        return 2
    tailored = layout_part(args.tailored.read_text(encoding="utf-8"))
    if tailored is None:
        print(f"LAYOUT CHANGED: {args.tailored} lost the CONTENT banner")
        return 1
    if template == tailored:
        print("layout: untouched")
        return 0

    print(f"LAYOUT CHANGED: {args.tailored} differs from {args.template} above the CONTENT banner.")
    print("Restore the layout part from the template and apply the tailoring below the banner only.\n")
    sys.stdout.writelines(
        l + "\n"
        for l in difflib.unified_diff(template, tailored, str(args.template), str(args.tailored), lineterm="")
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
