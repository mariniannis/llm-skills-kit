---
name: authoring-skills
description: Writes or improves a portable skill (a folder with a SKILL.md following the open Agent Skills format) - a precise trigger description, concise instructions, examples, a privacy and security section, a self-check, and evaluation cases written before the instructions. Use when the user wants to create, edit, test or package a skill, turn a repeated workflow into a reusable procedure, or adapt a skill for another LLM. In Romanian, for example "creează un skill", "transformă asta în skill".
license: MIT
metadata:
  author: "Rozi"
  category: meta
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Authoring skills

A skill is a reusable procedure an assistant loads only when relevant. Only its `name` and `description` are always visible (~100 tokens), so the description decides whether the skill is ever used. The body is read on activation; extra files only when needed (progressive disclosure).

## Procedure

1. **Start from a real, repeated task.** Do it once without a skill and note what you had to explain. That explanation is the skill's content.
2. **Write 2 or 3 evaluation cases first** (see this kit's `evals/` folders): one prompt that should trigger the skill with checkable expectations, one edge case, optionally one prompt that should *not* trigger it.
3. **Frontmatter** - stay within the portable fields: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. Tool-specific fields break uploads elsewhere.
   - `name`: lowercase letters, digits, hyphens, max 64 chars, equals the folder name. Gerund or action form reads well (`reviewing-changes`).
   - `description`: max 1024 chars, third person, says *what it does* and *when to use it*, with the words users actually type, including other languages they use.
4. **Body:** only what the model doesn't already know. Steps for fragile procedures, heuristics where judgment is needed. Keep it under 500 lines; move details to `references/` (one level deep) and deterministic work to `scripts/`.
5. **Add the safety section** ("Privacy & security") with the risks specific to this skill, and a short self-check list.
6. **Validate:** `python scripts/validate_skills.py skills/<name>` from the kit root.
7. **Test:** run the eval prompts with and without the skill, on more than one model if you can; compare. Fix the description if it doesn't trigger, the body if it triggers but the result is wrong.
8. **Iterate** on real usage; remove instructions the model ignores or doesn't need.

## Writing tips

- Explain *why* a rule exists; models generalize from reasons better than from capital letters.
- One concrete example beats three paragraphs of description.
- Avoid dates and versions that will age; if needed, put them in an "older approach" note.
- Keep terminology consistent across files.

## Privacy & security

- Skills are code-adjacent and get shared. No secrets, internal hostnames, customer names or personal data in any file, examples included.
- A skill with scripts runs with the user's permissions: keep scripts readable, dependency-light, without network calls unless essential and declared in `compatibility`.
- Installing a third-party skill = running third-party instructions. Read the whole folder before installing; look for hidden instructions, network calls, and broad tool permissions.

## Self-check

- [ ] Eval cases exist and were written before the body
- [ ] Description: what + when + real trigger words, third person
- [ ] Only portable frontmatter fields; validator passes
- [ ] Privacy & security section and self-check present
- [ ] Body under 500 lines; details in references/
