#!/usr/bin/env python3
"""Validate skills against the open Agent Skills format plus this kit's own rules.

Usage:
    python scripts/validate_skills.py            # validate every folder in skills/
    python scripts/validate_skills.py skills/x   # validate one skill

Checks (spec, https://agentskills.io/specification):
  - SKILL.md starts with YAML frontmatter
  - only portable fields: name, description, license, compatibility, metadata, allowed-tools
  - name: 1-64 chars, [a-z0-9-], no leading/trailing/double hyphen, equals folder name
  - description: 1-1024 chars, no angle brackets
  - compatibility <= 500 chars; metadata is a map of strings
  - metadata.last-reviewed is a "YYYY-MM-DD" date (freshness, see UPDATING.md)
  - body under 500 lines; relative links point to existing files
Kit rules:
  - body has a "Privacy & security" section and a "Self-check" section
  - skill has at least one eval case in evals/<case>/ (prompt.md + case.yaml + graders/)
  - no likely secrets in any file of the skill
No network access, no telemetry. Exit code 1 on any error.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")
REQUIRED_SECTIONS = ("## Privacy & security", "## Self-check")

# Deliberately conservative patterns: they flag likely real secrets, not every long string.
SECRET_PATTERNS = {
    "AWS access key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"),
    "Anthropic/OpenAI style key": re.compile(r"sk-(?:ant-)?[A-Za-z0-9_\-]{32,}"),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_\-]{35}"),
    "Slack token": re.compile(r"xox[abprs]-[A-Za-z0-9-]{10,}"),
    "Private key block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "Password assignment": re.compile(r"(?i)\b(password|passwd|secret|api_key|token)\s*[:=]\s*['\"][^'\"\s<>]{8,}['\"]"),
}


def split_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    if not text.startswith("---\n"):
        return None, text, "SKILL.md must start with '---' frontmatter on line 1"
    end = text.find("\n---", 4)
    if end == -1:
        return None, text, "frontmatter is not closed with '---'"
    raw = text[4:end]
    body = text[end + 4 :].lstrip("\n")
    try:
        data = yaml.safe_load(raw) or {}
    except yaml.YAMLError as exc:
        return None, body, f"frontmatter is not valid YAML: {exc}"
    if not isinstance(data, dict):
        return None, body, "frontmatter must be a YAML map"
    return data, body, None


def scan_secrets(path: Path) -> list[str]:
    errors = []
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return errors
    for label, pattern in SECRET_PATTERNS.items():
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{path}:{line}: possible {label} - remove it and rotate it if real")
    return errors


def check_evals(skill_dir: Path) -> list[str]:
    evals = skill_dir / "evals"
    cases = [p for p in evals.iterdir() if p.is_dir()] if evals.is_dir() else []
    if not cases:
        return [f"{skill_dir}: no eval cases in evals/<case>/"]
    errors = []
    for case in cases:
        for required in ("prompt.md", "case.yaml"):
            if not (case / required).is_file():
                errors.append(f"{case}: missing {required}")
        graders = case / "graders"
        if not graders.is_dir() or not any(graders.glob("*.md")):
            errors.append(f"{case}: needs at least one graders/*.md")
        case_file = case / "case.yaml"
        if case_file.is_file():
            data = yaml.safe_load(case_file.read_text(encoding="utf-8")) or {}
            if data.get("name") != case.name:
                errors.append(f"{case_file}: name must equal folder name '{case.name}'")
    return errors


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir}: missing SKILL.md"]
    data, body, err = split_frontmatter(skill_md.read_text(encoding="utf-8"))
    if err:
        return [f"{skill_md}: {err}"]

    unknown = set(data) - ALLOWED_FIELDS
    if unknown:
        errors.append(f"{skill_md}: non-portable field(s) {sorted(unknown)}; allowed: {sorted(ALLOWED_FIELDS)}")

    name = data.get("name")
    if not isinstance(name, str) or not 1 <= len(name) <= 64 or not NAME_RE.match(name):
        errors.append(f"{skill_md}: name must be 1-64 chars of a-z, 0-9 and single hyphens")
    elif name != skill_dir.name:
        errors.append(f"{skill_md}: name '{name}' must equal folder name '{skill_dir.name}'")

    desc = data.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append(f"{skill_md}: description is required")
    else:
        if len(desc) > 1024:
            errors.append(f"{skill_md}: description is {len(desc)} chars (max 1024)")
        if "<" in desc or ">" in desc:
            errors.append(f"{skill_md}: description must not contain angle brackets")

    compat = data.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
        errors.append(f"{skill_md}: compatibility must be a string of at most 500 chars")

    meta = data.get("metadata")
    if meta is not None and (
        not isinstance(meta, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in meta.items())
    ):
        errors.append(f"{skill_md}: metadata must map strings to strings (quote numbers like \"1.0\")")
    reviewed = (meta or {}).get("last-reviewed") if isinstance(meta, dict) else None
    if not isinstance(reviewed, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", reviewed):
        errors.append(f"{skill_md}: metadata.last-reviewed is required as \"YYYY-MM-DD\" (see UPDATING.md)")

    lines = body.count("\n") + 1
    if lines > 500:
        errors.append(f"{skill_md}: body has {lines} lines (keep under 500; move detail to references/)")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"{skill_md}: missing section '{section}'")

    for target, _anchor in LINK_RE.findall(body):
        if re.match(r"^[a-z]+://", target) or target.startswith("mailto:"):
            continue
        if not (skill_dir / target).exists():
            errors.append(f"{skill_md}: broken relative link '{target}'")

    errors.extend(check_evals(skill_dir))
    for path in skill_dir.rglob("*"):
        if path.is_file():
            errors.extend(scan_secrets(path))
    return errors


def main(argv: list[str]) -> int:
    root = Path(__file__).resolve().parent.parent
    targets = [Path(a) for a in argv] or sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    all_errors: list[str] = []
    for target in targets:
        errs = validate_skill(target)
        status = "ok" if not errs else f"{len(errs)} error(s)"
        print(f"{target.name}: {status}")
        all_errors.extend(errs)
    for e in all_errors:
        print(f"  ERROR {e}")
    print(f"\n{len(targets)} skill(s) checked, {len(all_errors)} error(s).")
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
