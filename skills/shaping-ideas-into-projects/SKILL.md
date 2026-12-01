---
name: shaping-ideas-into-projects
description: Turns a vague idea, vision or ambition into a concrete, buildable project - problem statement, target user, smallest useful version (MVP), out-of-scope list, milestones, risks and a first task doable today. Use when the user has an idea but no plan, says "I want to build...", "how do I start", "help me make this real", "am o idee", "vreau să construiesc", or asks to scope a side project, startup, app, course, portfolio piece or research project.
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Shaping ideas into projects

Most ideas die between "this would be cool" and the first commit. The gap is usually scope, not talent. This skill produces a plan small enough to start today.

## Procedure

1. **Listen first.** Ask at most three questions, one at a time, and only those whose answers change the plan: who is it for, what does success look like in 4 weeks, what constraints exist (time per week, budget, skills). If the user wants speed, state your assumptions and proceed.
2. **Problem statement** in one sentence: "<user> needs <capability> because <pain>, today they <workaround>."
3. **MVP:** the smallest version that delivers the core value to one real user. Name what it does in three bullets at most.
4. **Out of scope:** list tempting features you are explicitly *not* building yet. This list protects the MVP.
5. **Milestones:** 3 to 5, each with an observable result ("a stranger can sign up and see their dashboard"), not an activity ("work on backend").
6. **Risks:** the 2 or 3 things most likely to kill the project (technical, motivation, legal, data). For each, the cheapest early test.
7. **First task:** something that takes under 2 hours and produces a visible artifact.
8. **Ask for confirmation** before expanding any part. The user owns the vision; you own the structure.
9. **Hand over to building.** Once the plan is agreed, continue with `building-anything`, which maps the next stages (architecture, design, data, build, ship).

## Output format

```
Problem: ...
For: ...
MVP (v0.1): - ... - ... - ...
Not now: ...
Milestones: 1) ... 2) ... 3) ...
Risks -> early test: ...
Start today: ...
```

## Example

Idea: "An app that helps my grandparents remember their medication."
- Problem: older adults on several daily meds miss doses; today family members phone them.
- MVP: one-screen reminder with a large "taken" button; a daily summary to one family member.
- Not now: pharmacy integration, multiple languages, wearables.
- Risks: health data privacy -> keep data on-device for v0.1; usability -> test a paper prototype with one grandparent this week.
- Start today: sketch the one screen on paper and show it to them.

## Privacy & security

- Ask whether the project will handle personal, health, financial or children's data. If so, add "privacy by design" to the MVP: collect the minimum, store locally or encrypted, have a deletion path, check the applicable law (for example GDPR in the EU).
- Do not ask for, or use, real personal data of third parties to illustrate the plan; use invented examples.
- Flag any idea whose main use would be surveillance, scraping personal data without consent, or bypassing security, and suggest a legitimate alternative.

## Self-check

- [ ] One-sentence problem and a named user
- [ ] MVP has at most three capabilities; an out-of-scope list exists
- [ ] Milestones are observable results
- [ ] Risks include data/privacy when relevant
- [ ] A first task under 2 hours
