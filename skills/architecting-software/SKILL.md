---
name: architecting-software
description: Chooses the platform, language, framework, data storage and hosting for a new program, app, website, API, game or tool, and sets up a clean project skeleton - with the reasons, trade-offs and a simple diagram, favouring boring proven technology the user can maintain. Use when starting a new project, when the user asks "what stack should I use", "how should I structure this", "monolith or microservices", "which framework", "ce tehnologie să folosesc", or when an existing project needs a structural change.
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Architecting software

Good architecture for most projects is the simplest one that meets today's needs and doesn't block tomorrow's. The most common mistake with AI help is an impressive stack nobody on the team can run.

## Procedure

1. **Collect the forces** (ask only what is unknown): who uses it and on what devices; expected users in year one; who will maintain it and what they know; budget for hosting; data sensitivity; must-have integrations; offline needs.
2. **Choose the shape** first, technology second:
   - one deployable app (default for almost everything up to a team of ~10)
   - app + separate worker for slow jobs (emails, video processing)
   - static site + serverless functions (content sites, small tools)
   - native/mobile client + API (when device features are essential)
3. **Pick technology by the rule of familiarity:** prefer what the maintainer knows, then what has the largest community and documentation. Name one main option and one alternative, with one sentence each on why.
4. **Draw it** as a small diagram (Mermaid or ASCII): clients, app, database, external services, and where secrets live.
5. **Write the decision record** (a short ADR): context, decision, alternatives, consequences.
6. **Create the skeleton**: folder layout, README with run commands, `.gitignore`, `.env.example` (names only), formatter/linter config, one passing test, CI that runs the tests.
7. **Confirm** the stack with the user before writing features.

## Defaults when the user has no preference

| Product | Sensible default |
|---|---|
| Content website | static site generator or plain HTML/CSS; host on a static host |
| Web app | one full-stack framework in a language the user knows, a relational database (SQLite to start, PostgreSQL in production) |
| Mobile app | a cross-platform framework unless device-specific features dominate |
| CLI tool | Python or Go, single binary or package, no server |
| API | the web app framework's API mode; OpenAPI description from day one |
| AI agent | see `building-ai-agents` |

These are starting points, not rules; state why you deviate.

## Example ADR

```
ADR-001: One web app with SQLite, then PostgreSQL
Context: team of 1, ~200 users, budget near zero, maintainer knows Python.
Decision: Django monolith; SQLite in dev, PostgreSQL in prod; one host.
Alternatives: Next.js + separate API (more moving parts); Firebase (vendor lock-in, harder data export).
Consequences: simple deploys and backups; if traffic grows 50x, add a cache and a worker.
```

## Privacy & security

- Draw where personal data flows and where it is stored; keep it in as few places as possible, encrypted at rest when the host supports it.
- Secrets live in environment variables or a secret manager, never in the repo; the skeleton includes `.env.example` with variable names only, and `.env` in `.gitignore`.
- Prefer managed authentication and payments over custom implementations.
- Pin dependency versions and enable automated vulnerability alerts; every dependency is code you trust.

## Self-check

- [ ] Forces collected; choice matches maintainer skills and budget
- [ ] Main option + alternative with reasons
- [ ] Diagram and ADR written
- [ ] Skeleton runs, has one passing test, no secrets committed
