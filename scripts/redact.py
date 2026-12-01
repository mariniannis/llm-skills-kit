#!/usr/bin/env python3
"""Redact common personal data and secrets from text before sharing it with any LLM.

Usage:
    python scripts/redact.py < input.txt > redacted.txt
    python scripts/redact.py input.txt

Replaces matches with typed placeholders (<EMAIL_1>, <PHONE_2>, ...). The same value
gets the same placeholder within one run, so the text keeps its meaning.
Runs fully offline. Regexes miss things: always review the output before sharing.
"""
from __future__ import annotations

import re
import sys

# Order matters: secrets and specific formats first, generic numbers last.
PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("PRIVATE_KEY", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S)),
    ("API_KEY", re.compile(r"\b(?:sk-(?:ant-)?[A-Za-z0-9_\-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_\-]{35}|xox[abprs]-[A-Za-z0-9-]{10,})")),
    ("BEARER_TOKEN", re.compile(r"(?i)(?<=bearer )[A-Za-z0-9._\-]{16,}")),
    ("PASSWORD", re.compile(r"(?i)(?<=password[=:] )\S+|(?<=password=)\S+")),
    ("URL_CREDENTIALS", re.compile(r"(?<=://)[^/\s:@]+:[^/\s@]+(?=@)")),
    ("EMAIL", re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}(?:[ ]?[A-Z0-9]{4}){3,7}(?:[ ]?[A-Z0-9]{1,4})?\b")),
    ("CARD", re.compile(r"\b(?:\d[ -]?){13,16}\b")),
    ("RO_CNP", re.compile(r"\b[1-8]\d{12}\b")),
    ("IP_ADDR", re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b")),
    ("PHONE", re.compile(r"(?<![\w])\+?\d[\d ()\-.]{7,}\d(?![\w])")),
]


def redact(text: str) -> tuple[str, dict[str, int]]:
    seen: dict[tuple[str, str], str] = {}
    counts: dict[str, int] = {}

    for label, pattern in PATTERNS:
        def repl(match: re.Match[str], label: str = label) -> str:
            value = match.group(0)
            if label == "PHONE" and sum(c.isdigit() for c in value) < 9:
                return value  # too short for a phone number: likely a date or an amount
            if label == "PHONE" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value.strip()):
                return value  # ISO date
            key = (label, value)
            if key not in seen:
                counts[label] = counts.get(label, 0) + 1
                seen[key] = f"<{label}_{counts[label]}>"
            return seen[key]

        text = pattern.sub(repl, text)
    return text, counts


def main(argv: list[str]) -> int:
    source = open(argv[0], encoding="utf-8") if argv else sys.stdin
    with source:
        redacted, counts = redact(source.read())
    sys.stdout.write(redacted)
    summary = ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "nothing found"
    print(f"\n[redact] replaced: {summary}. Review before sharing.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
