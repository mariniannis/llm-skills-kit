# Using the skills with any LLM

The skills follow the open [Agent Skills](https://agentskills.io/specification) format: a folder with a `SKILL.md` (YAML frontmatter + Markdown). Nothing in the instructions depends on one vendor. What changes between tools is only **how the skill gets into the model's context**.

Three loading strategies, from best to simplest:

| Strategy | How | Context cost | Use when |
|---|---|---|---|
| Native skills | the tool reads `name` + `description` of every skill and loads a body only when relevant | ~100 tokens per skill until used | the tool supports Agent Skills |
| Index file | an `AGENTS.md` / `GEMINI.md` lists skills with paths; the agent opens a file when needed | ~100 tokens per skill | agent can read files but has no skills support |
| System prompt | the full text of a few chosen skills pasted as instructions | full size of the chosen skills | plain chat, API calls, local models |

Generate any of these with `scripts/export_prompt.py` (offline, reads only `skills/`), or let `scripts/install.py` copy the skills and write the index for you:

```bash
python scripts/install.py --target claude-user                       # Claude Code, all projects
python scripts/install.py --target claude-project --dest ~/code/app  # Claude Code, one project
python scripts/install.py --target agents --dest ~/code/app          # skills/ + AGENTS.md
python scripts/install.py --target agents-skills                     # ~/.agents/skills (native skills dir)
python scripts/install.py --target agents-skills --dest ~/code/app   # app/.agents/skills
python scripts/install.py --target gemini --dest ~/code/app          # skills/ + GEMINI.md
python scripts/install.py --target folder --dest ./anywhere          # just the folders
```

The installer never overwrites existing skills without `--force`, doesn't copy the `evals/` folders, and ends with the kit's local thank-you message (`LLM_SKILLS_KIT_QUIET=1` hides it).

## Claude Code

```bash
# whole kit as a plugin (namespaced commands like /llm-skills-kit:reviewing-changes)
/plugin marketplace add <your-github-user>/llm-skills-kit
/plugin install llm-skills-kit@llm-skills-kit

# or copy single skills
cp -R skills/verifying-before-done ~/.claude/skills/        # all projects
cp -R skills/verifying-before-done .claude/skills/          # this project only
```

## Claude.ai (web, desktop) and Claude API

Zip a skill folder and upload it in claude.ai Settings (Skills section; the menu name may move, search Settings for "Skills"), or use the Skills API. The kit uses only the six frontmatter fields those paths accept, so uploads don't fail.

## OpenAI Codex CLI, Cursor, GitHub Copilot, Gemini CLI, OpenCode and other coding agents

Many of these read an instructions file at the repo root. Generate one:

```bash
python scripts/export_prompt.py --format agents > AGENTS.md      # Codex, Cursor, Copilot, OpenCode, ...
python scripts/export_prompt.py --format agents > GEMINI.md      # Gemini CLI
```

Keep the `skills/` folder in the repo so the agent can open the files the index points to.

**Native skills (better).** Several of these tools load Agent Skills directly. Gemini CLI documents `~/.agents/skills/` (user) and `.agents/skills/` (workspace) as skill folders, next to its own `.gemini/skills/`; `python scripts/install.py --target agents-skills` copies the kit there. Gemini CLI also has `gemini skills install <git-url>` and `/skills list`. Google's docs note that Gemini CLI was succeeded by Antigravity CLI in 2026, so check the current docs of the tool you use for its skill folder. For other tools, look up "Agent Skills" or "SKILL.md" in their docs and copy `skills/<name>/` to the folder they name.

## ChatGPT (custom instructions, Projects, GPTs), Gemini (Gems), any chat

Choose the 2 to 4 skills you need most (the full text of all 22 is long) and export them:

```bash
python scripts/export_prompt.py --format system socratic-tutor reasoning-checkpoint guarding-privacy-and-secrets > prompt.md
```

Paste `prompt.md` into the instructions field. If it is too long for the field, use `--format index` for the rest and paste a full skill into the chat when you need it.

## Local models (Ollama, LM Studio, llama.cpp)

```bash
python scripts/export_prompt.py --format ollama --base <model> verifying-before-done planning-in-files > Modelfile
ollama create kit-assistant -f Modelfile
ollama run kit-assistant
```

Local models keep data on your machine, which makes them the safest choice for sensitive material. Smaller models follow long system prompts less reliably: load fewer skills, and keep the most important rule (for example, "no secrets in files") in the first lines.

## Any API (Python example, vendor-neutral)

```python
from pathlib import Path
import subprocess

system = subprocess.run(
    ["python", "scripts/export_prompt.py", "--format", "system", "reviewing-changes"],
    capture_output=True, text=True, check=True,
).stdout
# pass `system` as the system / developer message of your provider's chat API.
# Read the API key from an environment variable, never from code.
```

## Caveats per tool

- Tool names inside skills are generic ("if you can run commands"). The model maps them to its own tools.
- Some features of specific tools (dynamic context injection, subagents, hooks) are not used, on purpose. Where a skill benefits from them, it says "if your environment supports...".
- Test on the models you'll use: results differ (see `LLM-LIMITS.md`).
