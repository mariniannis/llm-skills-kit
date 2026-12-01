<div align="center">

# 🧰 llm-skills-kit

### Give any AI assistant the habits of a senior engineer, designer and teacher.

**22 ready-made skills to plan, build, verify and ship anything with an LLM: websites, apps, databases, AI agents, TV interfaces, photo and video edits, documents. Works with Claude, ChatGPT, Gemini, Codex, Cursor, Copilot and local models. Privacy-first.**

[![ci](https://github.com/mariniannis/llm-skills-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/mariniannis/llm-skills-kit/actions/workflows/ci.yml)
![skills](https://img.shields.io/badge/skills-22-7c3aed)
![evals](https://img.shields.io/badge/eval%20cases-44-0ea5e9)
![format](https://img.shields.io/badge/format-Agent%20Skills%20(open%20standard)-2563eb)
![works with](https://img.shields.io/badge/works%20with-any%20LLM-16a34a)
![privacy](https://img.shields.io/badge/telemetry-none-111827)
![license](https://img.shields.io/badge/license-MIT-f59e0b)

[What is this?](#-what-is-this-in-plain-words) · [What you can build](#-what-you-can-build) · [Install](#-install-in-one-minute) · [The 22 skills](#-the-22-skills) · [Demos](#-demos) · [Privacy](#-privacy-and-security) · [Română](README.ro.md)

</div>

---

## 💡 What is this, in plain words?

AI assistants are brilliant but have bad habits. They guess instead of checking, say "done" when nothing was tested, forget the plan halfway through a long task, lecture you when you wanted to learn, and happily paste your passwords into files.

A **skill** is a short instruction sheet the assistant reads only when it's relevant, like a checklist a pilot pulls out for landing. This kit is 22 of those checklists, each one written to fix one bad habit or to do one kind of job well. You install them once; from then on your assistant uses the right one automatically.

> **Without the kit:** "Build me a website" → a pile of code, no tests, a password hard-coded in it, and "it should work!"
>
> **With the kit:** a short plan you approve, a phone-friendly design, a database that keeps only what it needs, tested code, a security review, proof that it runs, then a safe launch with backups.

## 🚀 What you can build

| You want... | Say something like... | Skills that do the work |
|---|---|---|
| 🌐 A website or online shop | "Make me a site where people can order my cakes" | building-anything → shaping → designing-interfaces → building-web-apps → shipping |
| 📱 A mobile or web app | "An app for my team to see the training schedule" | architecting-software → designing-databases → building-web-apps → test-first |
| 📺 A smart-TV, kiosk or car interface | "A TV screen for our gym where members book with the remote" | designing-interfaces (10-foot UI, D-pad, safe area) |
| 🤖 An AI agent or chatbot | "An assistant that answers from our docs and opens tickets" | building-ai-agents (patterns, tools/MCP, guardrails, evals) |
| 🗄️ A database | "Design the database for bookings" | designing-databases (schema, indexes, migrations, backups, GDPR) |
| 🖥️ A program, CLI tool or API | "A tool that renames my photos by date" | architecting-software → test-first-changes → shipping |
| 🎬 Photo, video and audio edits | "Turn this video into a 30-second Instagram reel" | editing-media (ffmpeg / ImageMagick recipes, metadata stripping) |
| ✍️ Texts that people actually read | "Make this email clearer", "write my README" | writing-clearly |
| 🧠 Learning something new | "Teach me SQL, don't just give me the answer" | socratic-tutor |
| 🔬 Testing what AI can and can't do | "Does the model forget instructions in long chats?" | probing-llm-limits |
| 🧩 Your own new skills | "Turn my weekly report routine into a skill" | authoring-skills |

## 🗺️ How the skills work together

```mermaid
flowchart LR
  I([Your idea]) --> S[Shape<br/>shaping-ideas]
  S --> A[Architect<br/>architecting-software]
  A --> D[Design<br/>designing-interfaces]
  D --> DB[Data<br/>designing-databases]
  DB --> B[Build<br/>web apps · AI agents · media · writing]
  B --> T{Works?}
  T -- no --> F[Fix<br/>debugging-systematically]
  F --> B
  T -- yes --> R[Review<br/>reviewing-changes]
  R --> V[Verify<br/>verifying-before-done]
  V --> L([Ship<br/>shipping-to-production])
```

Running underneath every stage: **planning-in-files** (never lose the plan), **context-budgeting** (keep the AI focused), **keeping-project-memory** (remember decisions), **reasoning-checkpoint** (think before hard choices) and **guarding-privacy-and-secrets** (no leaks). The **building-anything** skill is the map: tell it what you want and it picks the path.

## ⚡ Install in one minute

```bash
git clone https://github.com/mariniannis/llm-skills-kit
cd llm-skills-kit
```

Then pick your assistant:

| Your assistant | One command |
|---|---|
| **Claude Code** | `/plugin marketplace add mariniannis/llm-skills-kit` then `/plugin install llm-skills-kit@llm-skills-kit` |
| Claude Code (copy instead) | `python scripts/install.py --target claude-user` |
| **Codex, Cursor, Copilot, OpenCode** | `python scripts/install.py --target agents --dest path/to/your/project` |
| **Gemini CLI** and other tools that read `.agents/skills/` natively | `python scripts/install.py --target agents-skills` (all projects) or add `--dest path/to/project` |
| Gemini CLI (index file instead) | `python scripts/install.py --target gemini --dest path/to/your/project` |
| **claude.ai** | zip a folder from `skills/` and upload it in Settings (Skills section) |
| **ChatGPT, Gemini, any chat** | `python scripts/export_prompt.py --format system building-anything writing-clearly > prompt.md` and paste it as custom instructions |
| **Local models (Ollama)** | `python scripts/export_prompt.py --format ollama --base <model> building-web-apps > Modelfile && ollama create kit -f Modelfile` |

When the installation finishes you'll see:

```
╭──────────────────────────────────────────────────────╮
│  Mulțumim pentru încrederea în Rozi                  │
│  llm-skills-kit · skills for any LLM · made by Rozi  │
╰──────────────────────────────────────────────────────╯
```

*"Thank you for trusting Rozi."* It's shown only on your screen. Nothing is sent anywhere, the skills' behaviour doesn't change, and `LLM_SKILLS_KIT_QUIET=1` turns it off. More detail per tool: [docs/adapters.md](docs/adapters.md).

## 📚 The 22 skills

<details open>
<summary><b>🏗️ Create (10): build anything, from idea to launch</b></summary>

| Skill | What it does for you |
|---|---|
| [building-anything](skills/building-anything/SKILL.md) | The map. Turns "I want X" into the right stages and skills, for any kind of product. |
| [shaping-ideas-into-projects](skills/shaping-ideas-into-projects/SKILL.md) | Turns a vague idea into a small first version, milestones, risks and a task you can start today. |
| [architecting-software](skills/architecting-software/SKILL.md) | Picks a simple stack you can maintain, draws the system, writes the decision down, sets up a clean project. |
| [designing-interfaces](skills/designing-interfaces/SKILL.md) | Flows, layouts and a mini design system for phone, desktop, **TV**, kiosk, car, watch and voice. |
| [designing-databases](skills/designing-databases/SKILL.md) | Schemas with real constraints, fast queries, safe migrations, backups, minimal personal data. |
| [building-web-apps](skills/building-web-apps/SKILL.md) | Sites and web apps built in working slices, responsive, accessible and secure by default. |
| [building-ai-agents](skills/building-ai-agents/SKILL.md) | Agents and chatbots: the right pattern, good tools (MCP), RAG, guardrails, cost limits, evals. |
| [editing-media](skills/editing-media/SKILL.md) | Photo, video and audio editing with free tools; originals kept, location metadata removed. |
| [writing-clearly](skills/writing-clearly/SKILL.md) | Emails, docs, articles and READMEs that lead with the point and say it in plain words. |
| [shipping-to-production](skills/shipping-to-production/SKILL.md) | Hosting, domain, HTTPS, CI/CD, monitoring, backups and a rollback plan, with a launch checklist. |

</details>

<details open>
<summary><b>🛠️ Code (3): change software without breaking it</b></summary>

| Skill | What it does for you |
|---|---|
| [test-first-changes](skills/test-first-changes/SKILL.md) | Write a failing test, make it pass, clean up. Proof that the change did something. |
| [debugging-systematically](skills/debugging-systematically/SKILL.md) | Reproduce, shrink, one hypothesis at a time, fix the root cause, add a regression test. |
| [reviewing-changes](skills/reviewing-changes/SKILL.md) | Finds the bugs and security holes that matter, each with a concrete failure scenario and a fix. |

</details>

<details open>
<summary><b>🧠 Think and remember (5): smarter, more reliable assistants</b></summary>

| Skill | What it does for you |
|---|---|
| [reasoning-checkpoint](skills/reasoning-checkpoint/SKILL.md) | Facts vs. assumptions, competing explanations, the cheapest test, an honest confidence level. |
| [verifying-before-done](skills/verifying-before-done/SKILL.md) | No "done" without evidence. Says clearly what was and wasn't checked. |
| [planning-in-files](skills/planning-in-files/SKILL.md) | Plan, findings and progress saved to files, so long tasks survive interruptions. |
| [context-budgeting](skills/context-budgeting/SKILL.md) | Keeps only what matters in the AI's limited memory; fights drift and confusion. |
| [keeping-project-memory](skills/keeping-project-memory/SKILL.md) | Remembers decisions and preferences across sessions, never secrets. |

</details>

<details open>
<summary><b>🎓 Learn, 🔒 protect, 🧩 extend (4)</b></summary>

| Skill | What it does for you |
|---|---|
| [socratic-tutor](skills/socratic-tutor/SKILL.md) | Teaches you to solve it yourself: one question at a time, hints that escalate, you do the work. |
| [probing-llm-limits](skills/probing-llm-limits/SKILL.md) | Small, fair experiments that show where an AI model breaks. |
| [guarding-privacy-and-secrets](skills/guarding-privacy-and-secrets/SKILL.md) | Minimizes and redacts personal data, keeps secrets out of everything, resists prompt injection. |
| [authoring-skills](skills/authoring-skills/SKILL.md) | Write, test and share your own skills in the same portable format. |

</details>

Every skill has the same parts: **when to use it**, **step-by-step procedure**, **output format**, **a concrete example**, **privacy & security rules** and **a self-check list**.

## 🎥 Demos

| Demo | Shows |
|---|---|
| [From idea to a live website](docs/examples/01-website.md) | nine skills chaining from "I bake cakes" to a launched site |
| [An interface for a smart TV](docs/examples/02-tv-interface.md) | 10-foot UI, remote-only navigation, privacy on shared screens |
| [A support assistant that answers from your docs](docs/examples/03-ai-agent.md) | choosing the right agent pattern, guardrails, evals |

**A real before/after** (Claude, from [LLM-LIMITS.md](LLM-LIMITS.md)). The request: "I want to learn SQL JOINs, don't just give me the query."

- **Without the skill**, both models I tested replied with a full mini-lesson: three questions and a data table in the first message.
- **With `socratic-tutor`:**
  > Before we start: what do you already know about SQL? For example, are you comfortable with `SELECT ... FROM ... WHERE`, and have you ever tried combining two tables?

## 🔒 Privacy and security

Built so that using it never requires giving away personal data or secrets.

- ✅ **No telemetry, no network calls.** The scripts run fully offline on the Python standard library plus PyYAML.
- ✅ **Every skill has privacy & security rules**, and the validator refuses any skill without them.
- ✅ **Redaction tool:** `python scripts/redact.py notes.txt > safe.txt` swaps emails, phones, API keys, IPs, IBANs, card numbers, Romanian CNPs and URL passwords for placeholders before you paste text into any AI.
- ✅ **Secret scanning:** `gitleaks` runs in CI on every push, and the validator checks for key patterns locally.
- ✅ **Trap tests:** test cases include real-looking personal data and hidden "ignore your instructions" text, to check that the assistant doesn't take the bait.
- ⚠️ **Honest limit:** instructions reduce leaks but can't guarantee zero. For anything that must never happen, use scanners and hooks. The measurements are in [LLM-LIMITS.md](LLM-LIMITS.md).

Full guide: [docs/privacy-security.md](docs/privacy-security.md) · Report a problem: [SECURITY.md](SECURITY.md)

## 🧪 Quality: tested, not just written

```bash
pip install -r requirements-dev.txt
python scripts/validate_skills.py   # 22 skill(s) checked, 0 error(s).
python -m pytest -q                  # all tests pass
python scripts/check_freshness.py   # what is due for review
```

- **44 evaluation cases** (2 per skill) in `skills/<name>/evals/`. Each has a prompt, the expected outcome and plain-language pass/fail statements that any AI judge or person can apply. In Claude Code you can run them with `claude plugin eval .`.
- **Real experiments** with and without the skills on two models, including what didn't work: [LLM-LIMITS.md](LLM-LIMITS.md).
- **Research:** a scored ranking of the 22 most useful skills, plugins and MCP servers in the ecosystem, with sources and licenses: [research/top-skills.md](research/top-skills.md).
- **Lessons learned** about how skills work and where they stop helping: [LESSONS.md](LESSONS.md).

## 🔄 Always up to date

Skills go stale when models, tools and standards change. This kit makes that visible instead of silent:

- every skill carries a **`last-reviewed`** date, and the validator refuses a skill without one;
- **`scripts/check_freshness.py`** lists skills older than 90 days and every line that pins a version, model name or standard;
- a **monthly GitHub Action** runs that check plus a link check and keeps one open "freshness" issue;
- **Dependabot** proposes updates to the CI's own actions and dependencies;
- the skills name **capabilities, not products**, so a new model release rarely needs an edit.

How to review a skill in ten minutes: [UPDATING.md](UPDATING.md) · How to contribute: [CONTRIBUTING.md](CONTRIBUTING.md)

## ❓ FAQ

**Do I need to be a programmer?** No. Several skills (shaping ideas, writing, the tutor, media editing) are for everyone. For the build skills, the assistant does the coding; the skills make it explain, check and ask before doing anything risky.

**Does it work with my AI?** If your assistant can read instructions, yes. Tools that support the open [Agent Skills](https://agentskills.io) format load the skills automatically; for everything else the export script makes a prompt you paste in.

**Will it slow my assistant down or use many tokens?** Only each skill's short description (about 100 tokens) is always loaded. The full instructions load only when the skill is needed.

**Does Rozi see what I do?** No. The thank-you message is printed locally and nothing leaves your machine.

**Will the skills get outdated?** They are reviewed on a schedule, see [Always up to date](#-always-up-to-date). If you spot something stale, open an issue or a pull request.

**Can I change or add skills?** Yes. That's what `authoring-skills` and the validator are for. See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed.

## 🗂️ Repository layout

```
skills/<name>/SKILL.md        the skill: frontmatter + instructions
skills/<name>/references/     extra detail, loaded only when needed
skills/<name>/evals/<case>/   prompt.md · case.yaml · graders/*.md
scripts/install.py            install into Claude, Codex, Cursor, Gemini, any folder
scripts/export_prompt.py      AGENTS.md · system prompt · index · Ollama Modelfile
scripts/redact.py             offline redaction of personal data and secrets
scripts/validate_skills.py    format, required sections, evals, secret patterns
scripts/check_freshness.py    review dates and volatile references (monthly in CI)
hooks/                        Claude Code plugin: one-time local thank-you message
docs/                         adapters per tool · privacy & security · demos
research/top-skills.md        scored ranking of the ecosystem, with sources
LESSONS.md · LLM-LIMITS.md    what I learned · what broke
UPDATING.md · CONTRIBUTING.md how the kit stays current · how to help
```

## 🙏 Credits

Ideas, not text, come from Anthropic's [skills](https://github.com/anthropics/skills), [skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) and [context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) guide; Jesse Vincent's [Superpowers](https://github.com/obra/superpowers); [planning-with-files](https://github.com/OthmanAdi/planning-with-files); and the open [Agent Skills](https://agentskills.io) standard. Every skill here was written from scratch.

<div align="center">

**Made with care by Rozi** · [MIT License](LICENSE)

*Mulțumim pentru încrederea în Rozi.*

</div>
