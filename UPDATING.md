# Keeping the skills current

Skills are instructions, and instructions go stale: models get renamed, APIs and CLIs change,
standards publish new versions. This kit is built so staleness is **visible** and **cheap to fix**.

## How the kit stays fresh

| Mechanism | What it does | When |
|---|---|---|
| `metadata.last-reviewed` in every SKILL.md | Date a person last checked the skill against current sources. The validator rejects a skill without it. | On every review |
| `scripts/check_freshness.py` | Lists skills older than 90 days and every line that pins a version, model name, runtime or standard. | Any time, locally |
| `.github/workflows/freshness.yml` | Runs the check plus a link check and keeps one open issue labelled `freshness`. | 1st of every month, or on demand |
| `.github/dependabot.yml` | Opens pull requests when GitHub Actions or Python dev dependencies have new versions. | Monthly |
| Model-agnostic wording | Skills describe capabilities ("a model that can call tools"), not product names, so most model releases need no edit. | Always |

## Reviewing a skill (about 10 minutes)

1. Run `python scripts/check_freshness.py` and pick a skill from the list.
2. Read the skill top to bottom. For each pinned fact (version, command, standard, threshold),
   open the **official** source and confirm it. Prefer "follow the current X guide" over copying numbers that change.
3. Remove anything that names a specific model, price, or product UI path unless the skill truly needs it.
4. Run the skill's evals or try one real task with it (see [CONTRIBUTING.md](CONTRIBUTING.md)).
5. Set `last-reviewed` to today, bump `version` (patch for wording, minor for new steps), add a CHANGELOG line.
6. `python scripts/validate_skills.py && python -m pytest -q`, then open a pull request.

If a pin is intentional (for example a standard the skill is about), add an HTML comment containing
`fresh-ok` on that line so the monthly report stops listing it.

## Using an LLM to help review

Give the model the SKILL.md and ask: *"List every factual claim in this skill that could have changed
in the last year. For each, say which official source would confirm it."* Then check those sources
yourself or with a browsing tool. Do not let a model update facts from its own memory: its training
data is exactly the thing that goes out of date.
