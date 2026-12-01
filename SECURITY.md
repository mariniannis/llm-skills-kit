# Security policy

## Reporting a vulnerability

Please do not open a public issue for security problems (for example, a skill that could lead a model to leak data, or a script that mishandles input). Use GitHub's private vulnerability reporting on this repository ("Security" tab > "Report a vulnerability"). Expect a first answer within 7 days.

## Scope

- Scripts in `scripts/` (input handling, accidental network access, unsafe file operations)
- Skill instructions that could cause a model to expose secrets or personal data, or to follow injected instructions
- Secrets or personal data accidentally committed

## Design rules

See [docs/privacy-security.md](docs/privacy-security.md). In short: offline scripts, no telemetry, no secrets or real personal data anywhere in the repository, secret scanning in CI.
