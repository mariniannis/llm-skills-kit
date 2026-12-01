# What I learned building this kit

## How skills work

- **A skill is a folder with a `SKILL.md`.** YAML frontmatter on top (`name`, `description`), Markdown instructions below, optional `scripts/`, `references/`, `assets/`.
- **Progressive disclosure is the whole trick.** Only the name and description of every skill sit in the context all the time (about 100 tokens each). The body loads when the task matches; reference files load only when the body points to them. You can install many skills without paying for them until they're used.
- **The description is the trigger.** The model decides to load a skill from those ~1,000 characters alone. Write what it does *and when to use it*, in third person, with the words users actually type, in every language they use.
- **It's an open standard now.** The format is documented at agentskills.io and read by many agents, not just Claude. Portability comes from two choices: plain Markdown instructions without vendor tool names, and only the six portable frontmatter fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`). Tool-specific fields work in one tool and break uploads in another.
- **Skills aren't the only extension point.** Always-on memory files (`AGENTS.md`, `CLAUDE.md`) are for facts every session needs; skills are for procedures needed sometimes; subagents isolate noisy work in a separate context; hooks and scanners enforce rules deterministically; MCP servers give the model new tools and data.

## Design decisions in this kit, and why

| Decision | Why |
|---|---|
| Skills written in English, descriptions include Romanian trigger words | international portfolio and best model performance in English, while still triggering on Romanian requests |
| Every skill has "Privacy & security" and "Self-check" sections, enforced by the validator | the requirement is "no leaks"; a rule that isn't checked isn't a rule |
| Evals in the folder layout `evals/<case>/prompt.md + case.yaml + graders/` | readable by a human and runnable by `claude plugin eval`; graders are plain statements any LLM judge can apply |
| Eval cases include "trap" prompts (real-looking data, injected instructions) | safety behaviour must be tested like any other behaviour |
| Ideas borrowed, text never copied | several top repositories are GPL, CC BY-SA or unlicensed; independent writing avoids license problems and forced me to understand each idea |
| Scripts offline, stdlib + PyYAML | nothing in the kit can send your data anywhere |
| Export script instead of per-vendor copies | one source of truth; adapters are generated, so they can't drift |

## Version 2: from "better habits" to "build anything"

- **Coverage comes from stages, not from one skill per technology.** Every product goes through the same stages: shape, architect, design, data, build, review, verify, ship. Nine new skills cover the stages, and one map skill (`building-anything`) picks the path. That covers a website, a TV interface or an AI agent without writing a skill per framework.
- **Platform knowledge belongs in tables.** The TV rules (distance, D-pad, safe area, no typing) fit in one table row. A model reads a table quickly, and you can extend it easily.
- **A signature can be visible without touching behaviour.** The thank-you message goes to the user's terminal (stderr) and to a Claude Code `SessionStart` hook's `systemMessage`. I checked with a real run: the hook fired, and the model couldn't see the message when asked to quote any text mentioning Rozi. Prompts stay identical, which a test enforces.

## Limits I hit

- **Instructions are probabilistic.** See `LLM-LIMITS.md`: a clear rule cut leaks but didn't eliminate them. Must-never-happen rules need scanners or hooks.
- **Strong models need fewer skills.** The gain was mostly consistency. Skills matter more for smaller or local models, for team-wide consistency, and for behaviour that fights a default habit (like not lecturing).
- **Regexes miss personal data.** `redact.py` catches emails, phones, keys, IPs and IBANs but not names in free text. Redaction is a helper, not a guarantee; a human review stays in the loop.
- **Baselines leak too.** Testing "without the skill" in my normal environment still loaded my memory and settings. Clean experiments need clean environments.
- **Self-review has a ceiling.** I wrote the skills and the graders. The next step is a fresh-context reviewer (another model or person) grading blind.

## What I'd do differently

- Write the evals first for every skill, not in a batch after drafting (I did it in a batch; the best-practice guide says first, and it's right: one eval exposed a fix).
- Start with 5 skills and real usage, then grow, instead of 13 at once.
