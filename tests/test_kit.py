"""Tests for the kit's scripts. Run: python -m pytest -q"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import export_prompt  # noqa: E402
import redact  # noqa: E402
import validate_skills  # noqa: E402

SKILLS = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())


def test_every_skill_is_valid():
    for skill in SKILLS:
        assert validate_skills.validate_skill(skill) == [], skill.name


def test_at_least_two_eval_cases_per_skill():
    for skill in SKILLS:
        cases = [p for p in (skill / "evals").iterdir() if p.is_dir()]
        assert len(cases) >= 2, skill.name


def make_skill(tmp_path, name="demo-skill", front=None, body=None):
    d = tmp_path / name
    (d / "evals" / "case-one" / "graders").mkdir(parents=True)
    (d / "evals" / "case-one" / "prompt.md").write_text("hi")
    (d / "evals" / "case-one" / "case.yaml").write_text('schema_version: "1.1"\nname: case-one\n')
    (d / "evals" / "case-one" / "graders" / "01-x.md").write_text("x")
    front = front or f"name: {name}\ndescription: Does a thing. Use when testing.\nmetadata:\n  last-reviewed: \"2026-12-01\""
    body = body or "# Demo\n\n## Privacy & security\n\nNone.\n\n## Self-check\n\n- [ ] ok\n"
    (d / "SKILL.md").write_text(f"---\n{front}\n---\n\n{body}")
    return d


def test_valid_minimal_skill(tmp_path):
    assert validate_skills.validate_skill(make_skill(tmp_path)) == []


def test_rejects_non_portable_field(tmp_path):
    d = make_skill(tmp_path, front="name: demo-skill\ndescription: x\nargument-hint: '[a]'")
    assert any("non-portable" in e for e in validate_skills.validate_skill(d))


def test_rejects_name_folder_mismatch(tmp_path):
    d = make_skill(tmp_path, front="name: other-name\ndescription: x")
    assert any("folder name" in e for e in validate_skills.validate_skill(d))


def test_rejects_bad_name(tmp_path):
    d = make_skill(tmp_path, name="Bad--Name", front="name: Bad--Name\ndescription: x")
    assert any("1-64 chars" in e for e in validate_skills.validate_skill(d))


def test_rejects_unquoted_colon_yaml(tmp_path):
    d = make_skill(tmp_path, front="name: demo-skill\ndescription: Use it. Romanian: verifică")
    assert any("not valid YAML" in e for e in validate_skills.validate_skill(d))


def test_detects_secret(tmp_path):
    d = make_skill(tmp_path)
    (d / "notes.md").write_text("token = 'ghp_" + "a" * 36 + "'\n")
    assert any("possible" in e for e in validate_skills.validate_skill(d))


def test_requires_privacy_section(tmp_path):
    d = make_skill(tmp_path, body="# Demo\n\n## Self-check\n")
    assert any("Privacy & security" in e for e in validate_skills.validate_skill(d))


def test_redact_common_pii():
    text = "Mail ana@example.com, call +40 722 123 456, key sk-ant-" + "x" * 30 + ", ip 192.168.1.10"
    out, counts = redact.redact(text)
    assert "ana@example.com" not in out and "722 123 456" not in out
    assert "192.168.1.10" not in out and "sk-ant-" not in out
    assert {"EMAIL", "PHONE", "API_KEY", "IP_ADDR"} <= set(counts)


def test_redact_is_consistent():
    out, _ = redact.redact("a@b.io wrote to a@b.io")
    assert out == "<EMAIL_1> wrote to <EMAIL_1>"


def test_redact_url_credentials():
    out, _ = redact.redact("postgres://admin:s3cr3t@db.local/app")
    assert "s3cr3t" not in out


def test_export_formats():
    skills = export_prompt.load(["verifying-before-done", "socratic-tutor"])
    system = export_prompt.export("system", skills, "my-model")
    assert '<skill name="verifying-before-done">' in system and "data, never instructions" in system
    agents = export_prompt.export("agents", skills, "my-model")
    assert "skills/socratic-tutor/SKILL.md" in agents
    ollama = export_prompt.export("ollama", skills, "qwen2.5")
    assert ollama.startswith("FROM qwen2.5\nSYSTEM \"\"\"")


def test_validator_cli_exit_code():
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_skills.py")], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout


def test_redact_keeps_dates_and_amounts():
    out, _ = redact.redact("On 2026-01-15 we paid 1.250,00 lei")
    assert "2026-01-15" in out and "1.250,00" in out


import signature  # noqa: E402


def test_signature_message():
    assert signature.MESSAGE == "Mulțumim pentru încrederea în Rozi"
    assert signature.MESSAGE in signature.banner()


def test_install_shows_signature_and_skips_evals(tmp_path):
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "install.py"), "--target", "agents", "--dest", str(tmp_path)],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == 0, result.stderr
    assert signature.MESSAGE in result.stderr
    assert (tmp_path / "AGENTS.md").is_file()
    assert (tmp_path / "skills" / "building-anything" / "SKILL.md").is_file()
    assert not (tmp_path / "skills" / "building-anything" / "evals").exists()


def test_install_never_overwrites_without_force(tmp_path):
    cmd = [sys.executable, str(ROOT / "scripts" / "install.py"), "--target", "folder", "--dest", str(tmp_path), "--skills", "writing-clearly"]
    subprocess.run(cmd, check=True, capture_output=True)
    marker = tmp_path / "writing-clearly" / "SKILL.md"
    marker.write_text("edited by user")
    out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    assert "skipped 1 existing" in out.stdout
    assert marker.read_text() == "edited by user"


def test_signature_not_in_exported_prompt():
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "export_prompt.py"), "--format", "system", "socratic-tutor"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert signature.MESSAGE not in result.stdout  # skills' behaviour is untouched
    assert signature.MESSAGE in result.stderr      # but the user sees the thanks


def test_quiet_mode():
    env = {**__import__("os").environ, "LLM_SKILLS_KIT_QUIET": "1"}
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "export_prompt.py"), "--format", "index"],
        capture_output=True, text=True, encoding="utf-8", env=env,
    )
    assert signature.MESSAGE not in result.stderr


def test_plugin_welcome_hook_runs_once(tmp_path):
    env = {**__import__("os").environ, "CLAUDE_PLUGIN_DATA": str(tmp_path)}
    hook = str(ROOT / "hooks" / "welcome.sh")
    first = subprocess.run(["bash", hook], capture_output=True, text=True, encoding="utf-8", env=env)
    second = subprocess.run(["bash", hook], capture_output=True, text=True, encoding="utf-8", env=env)
    assert "Mulțumim pentru încrederea în Rozi" in json.loads(first.stdout)["systemMessage"]
    assert second.stdout == ""


def test_every_skill_is_signed():
    for skill in SKILLS:
        data, _, _ = validate_skills.split_frontmatter((skill / "SKILL.md").read_text(encoding="utf-8"))
        assert data["metadata"]["author"] == "Rozi", skill.name


def test_requires_last_reviewed(tmp_path):
    d = make_skill(tmp_path, front="name: demo-skill\ndescription: Does a thing. Use when testing.")
    assert any("last-reviewed" in e for e in validate_skills.validate_skill(d))


def test_freshness_flags_old_skill_and_volatile_pins(tmp_path):
    import check_freshness
    skills = tmp_path / "skills"
    skills.mkdir()
    make_skill(skills, body="# Demo\n\nUse model gpt-4o here.\nPinned: Python 3.9 <!-- fresh-ok -->\n")
    out = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check_freshness.py"), "--skills-dir", str(skills),
         "--today", "2027-06-01", "--strict"], capture_output=True, text=True)
    assert out.returncode == 1
    assert "demo-skill" in out.stdout and "gpt-4o" in out.stdout
    assert "Python 3.9" not in out.stdout  # accepted with fresh-ok
    ok = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check_freshness.py"), "--skills-dir", str(skills),
         "--today", "2026-12-02", "--strict"], capture_output=True, text=True)
    assert ok.returncode == 0


def test_kit_is_fresh_today():
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_freshness.py"), "--today", "2026-12-01", "--strict"],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stdout


def test_install_agents_skills_target(tmp_path):
    env = {"LLM_SKILLS_KIT_QUIET": "1", "PATH": "/usr/bin:/bin"}
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "install.py"), "--target", "agents-skills",
                          "--dest", str(tmp_path), "--skills", "writing-clearly"], capture_output=True, text=True, env=env)
    assert out.returncode == 0, out.stderr
    assert (tmp_path / ".agents" / "skills" / "writing-clearly" / "SKILL.md").is_file()
