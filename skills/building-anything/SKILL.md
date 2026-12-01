---
name: building-anything
description: Entry point and map for creating any digital product with an AI assistant - website, web or mobile app, desktop program, CLI tool, API, database, AI agent or chatbot, TV or kiosk interface, game prototype, automation, document, image, video or audio edit. Breaks the request into stages (shape, architect, design, build, test, review, ship) and names which skill of this kit to apply at each stage. Use when the user wants to build, make, create or launch something and it spans more than one step, or asks "what do I need to build X", "vreau să fac un site", "construiește-mi o aplicație", "creează orice".
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Building anything

Every product, from a landing page to an AI agent, goes through the same stages. Skipping a stage is the usual reason a project stalls or breaks. This skill is the map; each stage points to the skill that does the work.

## The stages

| Stage | Question it answers | Skill |
|---|---|---|
| 1. Shape | What exactly are we building, for whom, what's the smallest useful version? | `shaping-ideas-into-projects` |
| 2. Architect | Which platform, language, framework, hosting? How do the parts fit? | `architecting-software` |
| 3. Design | What does the user see and do, on which screen (phone, desktop, TV, voice)? | `designing-interfaces` |
| 4. Data | What is stored, how, who can see it? | `designing-databases` |
| 5. Build | Write the code or content in small, tested steps | `building-web-apps`, `building-ai-agents`, `editing-media`, `writing-clearly`, `test-first-changes` |
| 6. Fix | Something doesn't work | `debugging-systematically` |
| 7. Review | Is it correct, secure, clear? | `reviewing-changes`, `guarding-privacy-and-secrets` |
| 8. Verify | Does it really work, with evidence? | `verifying-before-done` |
| 9. Ship | Put it in front of real users safely, and be able to roll back | `shipping-to-production` |

Across all stages: `planning-in-files` for anything longer than an hour, `context-budgeting` for large codebases, `keeping-project-memory` for decisions, `reasoning-checkpoint` for hard choices.

## Procedure

1. **Identify the product type** from the request (see the table below) and say it back: "You want a booking website with an admin page - a web app."
2. **Pick the starting stage.** A raw idea starts at 1. "Fix my site" starts at 6. "Add a login" starts at 2 or 5. Don't restart a project from stage 1 when the user is clearly further along.
3. **Write a short stage plan**: which stages apply, in order, with the one deliverable of each. Skip stages that don't apply (a CLI tool needs no visual design; a static page needs no database).
4. **Work one stage at a time**, applying the named skill. End each stage with its deliverable and a one-line confirmation from the user when the choice is theirs (stack, look, data stored).
5. **Keep a running "what exists now" summary** so the user always knows the state.

## Product types and their usual path

| Product | Typical stages | Watch out for |
|---|---|---|
| Static website, portfolio, landing page | 1, 3, 5, 8, 9 | accessibility, image sizes, contact-form spam |
| Web app (accounts, dashboards, shop) | all | authentication, authorization, payments via a provider |
| Mobile app | 1, 2, 3, 4, 5, 8, 9 | store review rules, offline mode, permissions |
| Desktop program or CLI tool | 1, 2, 5, 8, 9 | packaging per OS, safe file operations |
| API or backend service | 1, 2, 4, 5, 7, 8, 9 | input validation, rate limits, versioning |
| Database | 1, 4, 7, 9 | backups, migrations, personal data |
| AI agent or chatbot | 1, 2, 5 (`building-ai-agents`), 7, 8, 9 | prompt injection, tool permissions, cost |
| TV, kiosk, car or voice interface | 1, 2, 3, 5, 8 | input method (remote, touch, voice), distance, readability |
| Automation or script | 1, 5, 8 | idempotency, dry-run mode, credentials |
| Image, video, audio, text edit | 1, `editing-media` or `writing-clearly`, 8 | rights, consent, keeping the original |

## Example

User: "I want an app where my football team can see the training schedule on their phones and on the TV in the club room."
- Type: web app (works on phones) + TV display view.
- Stage plan: 1 shape (who edits the schedule? one coach) -> 2 architect (one web app, responsive, plus a `/tv` page; free hosting) -> 3 design (phone list view; TV view readable from 3 m, auto-refresh, no input needed) -> 4 data (events table; no personal data beyond first names) -> 5 build -> 8 verify on a phone and a TV browser -> 9 ship.

## Privacy & security

- At stage 1, always ask whether the product handles personal, health, financial or children's data; that answer changes stages 2, 4 and 9.
- Never let "build fast" skip stage 7 for anything with accounts, payments or personal data.
- Refuse to build products whose main purpose is covert surveillance, credential theft, malware or deception; offer a legitimate version.

## Self-check

- [ ] Product type named and confirmed
- [ ] Stage plan lists only relevant stages, each with a deliverable
- [ ] The skill for each stage is applied, not just named
- [ ] Data sensitivity asked at the start
