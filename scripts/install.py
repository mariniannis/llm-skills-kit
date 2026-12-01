#!/usr/bin/env python3
"""Install the kit's skills into the tool you use. Offline, no telemetry.

Usage:
    python scripts/install.py --target claude-user            # ~/.claude/skills (all projects)
    python scripts/install.py --target claude-project --dest ~/code/my-app   # my-app/.claude/skills
    python scripts/install.py --target agents --dest ~/code/my-app           # skills/ + AGENTS.md (Codex, Cursor, Copilot, OpenCode...)
    python scripts/install.py --target gemini --dest ~/code/my-app           # skills/ + GEMINI.md
    python scripts/install.py --target agents-skills                         # ~/.agents/skills (native Agent Skills dir, user level)
    python scripts/install.py --target agents-skills --dest ~/code/my-app    # my-app/.agents/skills (project level)
    python scripts/install.py --target folder --dest ./anywhere              # just copy the skill folders

Options:
    --skills a b c   install only these skills (default: all)
    --dry-run        show what would be copied, change nothing
    --force          replace skills that already exist at the destination

Evaluation folders (evals/) are not copied: users get only the skills themselves.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_prompt  # noqa: E402
import signature  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def destination(target: str, dest: str | None) -> tuple[Path, str | None]:
    if target == "claude-user":
        return Path.home() / ".claude" / "skills", None
    if target == "agents-skills":
        base = Path(dest).expanduser().resolve() if dest else Path.home()
        return base / ".agents" / "skills", None
    if not dest:
        raise SystemExit(f"--dest is required for --target {target}")
    base = Path(dest).expanduser().resolve()
    if target == "claude-project":
        return base / ".claude" / "skills", None
    if target == "agents":
        return base / "skills", "AGENTS.md"
    if target == "gemini":
        return base / "skills", "GEMINI.md"
    return base, None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--target", required=True, choices=["claude-user", "claude-project", "agents-skills", "agents", "gemini", "folder"])
    parser.add_argument("--dest")
    parser.add_argument("--skills", nargs="*", default=[])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    names = args.skills or sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
    unknown = [n for n in names if not (SKILLS / n / "SKILL.md").is_file()]
    if unknown:
        raise SystemExit(f"unknown skill(s): {', '.join(unknown)}")

    out_dir, index_name = destination(args.target, args.dest)
    installed, skipped = [], []
    for name in names:
        target = out_dir / name
        if target.exists() and not args.force:
            skipped.append(name)
            continue
        installed.append(name)
        if args.dry_run:
            continue
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(SKILLS / name, target, ignore=shutil.ignore_patterns("evals", "__pycache__"))

    if index_name:
        index_path = out_dir.parent / index_name
        content = export_prompt.export("agents", export_prompt.load(names), "")
        if index_path.exists() and not args.force:
            print(f"kept existing {index_path} (use --force to replace; or merge the skills list by hand)")
        elif not args.dry_run:
            index_path.write_text(content, encoding="utf-8")
            print(f"wrote {index_path}")

    mode = "would install" if args.dry_run else "installed"
    print(f"{mode} {len(installed)} skill(s) into {out_dir}")
    if skipped:
        print(f"skipped {len(skipped)} existing: {', '.join(skipped)} (use --force to replace)")
    signature.show()
    return 0


if __name__ == "__main__":
    sys.exit(main())
