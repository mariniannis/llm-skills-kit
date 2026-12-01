#!/usr/bin/env python3
"""Freshness check: find skills that are due for review or mention things that go out of date.

Skills are instructions, and instructions rot: models get renamed, APIs change, tools release
new majors, standards move. This script does not decide what is outdated (only a person or an
LLM with web access can do that); it points at what to re-check.

It reports:
  1. skills whose metadata.last-reviewed is older than --max-age days (default 90);
  2. lines that pin something volatile: version numbers, model names, runtime versions, years.
     Add `fresh-ok` in an HTML comment on the same line to accept a pin on purpose.

Usage:
    python scripts/check_freshness.py                  # markdown report on stdout
    python scripts/check_freshness.py --max-age 60
    python scripts/check_freshness.py --strict         # exit 1 if any skill is overdue (CI)
    python scripts/check_freshness.py --today 2027-03-01
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_skills import split_frontmatter  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

VOLATILE = [
    ("version pin", re.compile(r"(?<![\w.])v?\d+\.\d+(?:\.\d+)+(?![\w.])")),
    ("action/package tag", re.compile(r"@v?\d+(?:\.\d+)*\b")),
    ("model name", re.compile(
        r"\b(?:gpt-?\d[\w.-]*|o\d-[\w-]+|claude-[a-z]+-\d[\w.-]*|gemini-\d[\w.-]*|llama-?\d[\w.]*|"
        r"mistral-[\w.-]+|qwen\d[\w.-]*|deepseek-[\w.-]+|phi-\d[\w.-]*)\b", re.I)),
    ("runtime version", re.compile(r"\b(?:Python|Node(?:\.js)?|Java|Go|PHP|Ruby|\.NET|PostgreSQL|MySQL)\s+\d+(?:\.\d+)?\b")),
    ("standard version", re.compile(r"\b(?:WCAG|TLS|HTTP|OAuth|ECMAScript|ES|Unicode)\s?\d+(?:\.\d+)?\b")),
    ("year", re.compile(r"\b20[2-9]\d\b(?!-\d\d-\d\d)")),  # example ISO dates are not volatile
]
ACCEPT = "fresh-ok"


def scan_file(path: Path) -> list[tuple[int, str, str]]:
    hits = []
    in_front = False
    for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if no == 1 and line.strip() == "---":
            in_front = True
            continue
        if in_front:
            if line.strip() == "---":
                in_front = False
            continue  # frontmatter holds the kit's own version and review date
        if ACCEPT in line:
            continue
        for label, rx in VOLATILE:
            m = rx.search(line)
            if m:
                hits.append((no, label, m.group(0)))
                break
    return hits


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--max-age", type=int, default=90, help="days before a skill is due for review")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today)")
    ap.add_argument("--strict", action="store_true", help="exit 1 when a skill is overdue")
    ap.add_argument("--skills-dir", default=str(SKILLS))
    args = ap.parse_args(argv)

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    overdue, pins, broken = [], [], []
    for skill_md in sorted(Path(args.skills_dir).glob("*/SKILL.md")):
        name = skill_md.parent.name
        data, _body, err = split_frontmatter(skill_md.read_text(encoding="utf-8"))
        reviewed = ((data or {}).get("metadata") or {}).get("last-reviewed") if not err else None
        try:
            age = (today - dt.date.fromisoformat(str(reviewed))).days
        except ValueError:
            broken.append(name)
            age = None
        if age is not None and age > args.max_age:
            overdue.append((name, str(reviewed), age))
        for f in sorted(skill_md.parent.rglob("*.md")):
            if "evals" in f.relative_to(skill_md.parent).parts:
                continue
            for no, label, text in scan_file(f):
                pins.append((f.relative_to(Path(args.skills_dir).parent), no, label, text))

    print(f"# Freshness report ({today.isoformat()})\n")
    print(f"Review window: {args.max_age} days. See UPDATING.md for how to review a skill.\n")
    print(f"## Skills due for review ({len(overdue) + len(broken)})\n")
    if not overdue and not broken:
        print("None. Every skill was reviewed inside the window.\n")
    for name, reviewed, age in overdue:
        print(f"- [ ] `{name}`: last reviewed {reviewed} ({age} days ago)")
    for name in broken:
        print(f"- [ ] `{name}`: missing or invalid metadata.last-reviewed")
    print(f"\n## Volatile references to re-check ({len(pins)})\n")
    if not pins:
        print("None found.")
    else:
        print("Each line pins something that can change. Confirm it against the official source, update it, ")
        print("or mark the line with an HTML comment containing `fresh-ok` if the pin is intentional.\n")
        for path, no, label, text in pins:
            print(f"- `{path}:{no}` ({label}): `{text}`")
    return 1 if args.strict and (overdue or broken) else 0


if __name__ == "__main__":
    sys.exit(main())
