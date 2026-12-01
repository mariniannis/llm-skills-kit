# Changelog

## 2.0.0 freshness review (2026-12-01)

- Every skill now has `metadata.last-reviewed`; the validator requires it.
- `scripts/check_freshness.py`: lists skills older than 90 days and volatile references (versions, model names, runtimes, standards). `--strict` for CI.
- Monthly `freshness` workflow (check + lychee link check, one open issue) and Dependabot for Actions and pip.
- New `UPDATING.md` and `CONTRIBUTING.md`.
- Removed stale pins: no default Ollama base model (`--base <model>` is now required), no fixed claude.ai menu path, CI actions moved to `actions/checkout@v7`, `actions/setup-python@v7`, `gitleaks/gitleaks-action@v3` (v2 stops working on hosted runners after the Node 20 removal).
- Content refresh: password hashing now points to Argon2id and the current OWASP cheat sheet; touch targets cite the WCAG 2.2 minimum.
- New install target `agents-skills` for tools that read `.agents/skills/` natively (documented by Gemini CLI).

## 2.0.0 (2026-11-29)

- 9 new skills for creating anything: `building-anything` (the map), `architecting-software`, `building-web-apps`, `designing-interfaces` (incl. TV / 10-foot UI, kiosk, car, watch, voice), `designing-databases`, `building-ai-agents`, `editing-media`, `writing-clearly`, `shipping-to-production`. 22 skills in total, 44 eval cases.
- `scripts/install.py`: one-command install into Claude Code, Codex/Cursor/Copilot/OpenCode (`AGENTS.md`), Gemini CLI (`GEMINI.md`) or any folder; never overwrites without `--force`.
- Personal signature: "Mulțumim pentru încrederea în Rozi", shown locally after install/export and once by the Claude Code plugin. No telemetry, not part of any prompt.
- New README (EN) and README.ro.md, demos in `docs/examples/`.

## 1.0.0 (2026-11-29)

- 13 portable skills, validator, redaction and export scripts, CI with gitleaks, research ranking, LESSONS and LLM-LIMITS.
