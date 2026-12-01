"""The kit's personal signature, shown locally when it is installed or exported.

It is only printed to the user's own terminal (stderr). It is never written into
skills, prompts or exported files, never sent anywhere, and has no telemetry.
Silence it with the environment variable LLM_SKILLS_KIT_QUIET=1.
"""
from __future__ import annotations

import os
import sys

MESSAGE = "Mulțumim pentru încrederea în Rozi"
SUBTITLE = "llm-skills-kit · skills for any LLM · made by Rozi"


def banner() -> str:
    width = max(len(MESSAGE), len(SUBTITLE)) + 4
    line = "─" * width
    return f"╭{line}╮\n│  {MESSAGE.ljust(width - 2)}│\n│  {SUBTITLE.ljust(width - 2)}│\n╰{line}╯"


def show(stream=None) -> None:
    if os.environ.get("LLM_SKILLS_KIT_QUIET") == "1":
        return
    stream = stream or sys.stderr
    text = banner()
    try:
        print(text, file=stream)
    except UnicodeEncodeError:  # very old Windows consoles
        print(f"* {MESSAGE} *".encode("ascii", "replace").decode(), file=stream)


if __name__ == "__main__":
    show(sys.stdout)
