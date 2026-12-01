# Contributing

Thanks for helping. Fixes, new skills, translations and better examples are all welcome.

## Ground rules

- **Model-agnostic.** A skill must work with any capable LLM. No product names in instructions unless
  the skill is about that product; no model ids, prices or UI menu paths that will move.
- **Privacy first.** Never commit real keys, tokens, emails, phone numbers, internal hostnames or personal
  data, even in examples. Use obvious fakes (`sk-proj-FAKE-KEY-FOR-TESTING-ONLY`, `user@example.com`).
  Run `python scripts/redact.py file` on anything copied from a real session.
- **Practical.** Every skill needs a procedure, examples, a `## Privacy & security` section,
  a `## Self-check` and at least two eval cases.
- **Fresh.** Set `metadata.last-reviewed` to the day you checked it against current sources. See [UPDATING.md](UPDATING.md).

## Adding or changing a skill

```bash
pip install -r requirements-dev.txt
cp -r skills/writing-clearly skills/my-new-skill      # start from a small, complete skill
# edit skills/my-new-skill/SKILL.md (name must equal the folder name) and its evals/
python scripts/validate_skills.py                     # format, sections, evals, secret patterns
python scripts/check_freshness.py                     # review dates and volatile references
python -m pytest -q
```

The `authoring-skills` skill in this kit walks an LLM through writing a good skill. Use it.

## Pull requests

- One skill or one topic per pull request.
- Say what you checked and how (a test run, an official doc link, an eval).
- CI must pass: validation, tests and the gitleaks secret scan.

## Security issues

Do not open a public issue for a vulnerability. See [SECURITY.md](SECURITY.md).
