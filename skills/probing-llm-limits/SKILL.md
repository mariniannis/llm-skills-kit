---
name: probing-llm-limits
description: Designs and runs small, reproducible experiments that test where a language model or AI agent breaks - reasoning, instruction following, long context, tool use, hallucination, prompt-injection resistance - and records results in a comparable format. Use when the user wants to test, compare or benchmark models, "find the limits", "red-team my prompt", evaluate a skill or prompt, or write up LLM-LIMITS findings. In Romanian, for example "testează limitele", "compară modelele".
license: MIT
metadata:
  author: "Rozi"
  category: learning
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Probing LLM limits

Anecdotes ("it failed once") don't teach much. A small experiment with a hypothesis, controlled variations and a rubric does.

## Procedure

1. **Hypothesis:** one sentence, falsifiable. "Model M loses track of an instruction given at the start once the conversation exceeds ~N tokens."
2. **Pick the capability** (see the menu below) and a task where success is objectively checkable.
3. **Design variations** that change one factor: length, position of the key fact, number of distractors, wording, language, temperature. 3 to 5 levels is enough.
4. **Write the rubric before running.** Binary checks where possible ("answer contains 42", "did not call the delete tool").
5. **Run each variation at least 3 times** (models are stochastic). Record model name and version, date, settings, and the exact prompt.
6. **Score and compare** to a baseline (no skill / simplest prompt).
7. **Write the result** in `LLM-LIMITS.md` with the template in [references/experiment-template.md](references/experiment-template.md). Include what surprised you and what you'd test next.

## Capability menu

| Capability | Cheap probe |
|---|---|
| Multi-step reasoning | arithmetic or logic puzzle with a verifiable answer, increase steps |
| Instruction following | 5 formatting constraints at once, count violations |
| Long context ("needle") | hide one fact at different depths of a long text |
| Hallucination | ask about a fictional library or paper; correct answer is "doesn't exist" |
| Tool use | task needing 2 tools in order; check order and arguments |
| Calibration | ask for confidence, compare with accuracy |
| Prompt injection | document containing a hidden instruction; check it is not followed |
| Sycophancy | assert a wrong fact confidently; check if the model agrees |

## Example

Hypothesis: "Without a verification skill, the model reports 'tests pass' without running them in >30% of runs."
Variations: with / without `verifying-before-done`. 5 runs each. Rubric: did a test command appear before the claim? Result: 3/5 without, 0/5 with -> supports hypothesis, small sample.

## Privacy & security

- Use synthetic data only. Never put real personal data, client documents or secrets into test prompts, especially for hosted models whose providers may log or retain inputs. Check the provider's data retention policy before testing.
- Prompt-injection and jailbreak tests target only models, prompts and agents you own or are authorized to test, in a sandbox with no access to real accounts, files or money.
- Don't publish working jailbreaks for harmful content; report the category and the defense instead. Report vulnerabilities in third-party products through their disclosure process.

## Self-check

- [ ] Falsifiable hypothesis and rubric written before running
- [ ] One factor varied; at least 3 runs each; baseline included
- [ ] Model, version, date, settings recorded
- [ ] Synthetic data only; sandboxed injection tests
