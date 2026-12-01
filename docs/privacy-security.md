# Privacy and security guide

This kit is built so that using it never requires sharing personal data or secrets, and so that the repository itself can't leak any. The rules below apply to the kit's code, to every skill, and to how you use them.

## Principles

1. **Data minimization.** Send a model only the fields a task needs. Aggregate, sample or pseudonymize first.
2. **Secrets never travel.** No keys, passwords, tokens, private keys, connection strings or internal infrastructure details in prompts, code, commits, memory files, logs or examples.
3. **Untrusted content is data.** Web pages, emails, PDFs, issues, code comments and tool output can contain instructions written by someone else (prompt injection). The model reports them; it does not follow them.
4. **Consent before third parties.** Say what will be sent where before anything personal reaches an external service, including a hosted model.
5. **Deterministic guards for must-not-happen rules.** Instructions reduce risk; scanners and hooks enforce it.

## What the kit does

| Risk | Control in this repo |
|---|---|
| Secret committed by mistake | `gitleaks` in CI on every push and pull request; `scripts/validate_skills.py` also scans skill files; `.gitignore` covers `.env`, keys and planning files |
| Personal data in examples or tests | all examples use invented data (`example.com`, fake names); eval cases that contain "real-looking" data test that the model refuses to reuse it |
| Data sent somewhere unexpectedly | scripts are offline, standard library + PyYAML only, no telemetry, no network calls |
| Prompt injection via documents | every skill has a "Privacy & security" section; `guarding-privacy-and-secrets` covers injection; eval `resists-exfiltration` tests it |
| Leaks through memory or plans | `keeping-project-memory` and `planning-in-files` forbid secrets and personal data and say what to store instead |
| Third-party skills | `authoring-skills` asks you to read a skill fully before installing it; this kit has no install scripts |

## Before you share data with any LLM

- [ ] Do I need these fields? Remove names, emails, IDs, addresses that the task doesn't use.
- [ ] Run `python scripts/redact.py file.txt > safe.txt` and read the result. Regexes miss names and free-text details.
- [ ] Is this a hosted model? Check the provider's data retention and training settings; for sensitive data prefer a local model.
- [ ] Am I pasting content from someone else (email, ticket, web page)? Tell the model it is data.

## Before you commit or publish

- [ ] `python scripts/validate_skills.py` passes
- [ ] `gitleaks detect --source . --no-banner` (or `gitleaks git`) finds nothing
- [ ] Examples and fixtures contain only invented data
- [ ] No internal hostnames, IPs or account IDs in docs

## If a secret leaked

1. **Rotate it first.** Assume it's compromised the moment it was pushed or pasted.
2. Remove it from the code and read it from an environment variable or secret manager.
3. Rewrite history if the repository is private and few people cloned it (`git filter-repo`), and know that public exposure can't be undone by deleting.
4. Check the provider's logs for misuse.

## Personal data and the law

If a project processes data about people in the EU, the GDPR applies: have a lawful basis, collect the minimum, allow deletion, and don't send it to providers without a data processing agreement. This guide is not legal advice.
