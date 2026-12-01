---
name: debugging-systematically
description: Root-cause debugging method - reproduce the failure, shrink it, form one hypothesis at a time, test it by changing one variable, fix the cause rather than the symptom, and lock it in with a regression test. Use for any bug, error message, crash, flaky test, wrong output, performance regression or "it worked yesterday" problem, and especially after a first fix attempt failed. In Romanian, for example "nu merge", "eroare", "depanează".
license: MIT
metadata:
  author: "Rozi"
  category: code
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Debugging systematically

Guess-and-patch feels fast and usually isn't. After two failed guesses, a method is faster.

## Procedure

1. **Reproduce.** Get the exact error, input and steps. Run it yourself if you can. No reproduction means no verification later; say so if you can't reproduce.
2. **Read the evidence fully.** The whole stack trace, the first error (not the last), the log lines around it. Many bugs are explained by the first line people skip.
3. **Shrink.** Remove inputs, code and config until the failure disappears; the last thing removed is a strong clue. Use bisection on commits ("it worked yesterday") when history exists.
4. **One hypothesis at a time.** Write it: "X fails because Y." Predict what you'd see if it's true.
5. **Change one variable** to test it: add a log line, pin a version, swap an input. Changing several things at once destroys the signal.
6. **Find the root cause.** Ask "why" until the answer is something you can fix at its source. Fix there, not where the symptom shows.
7. **Regression test.** Add a test that fails without the fix and passes with it (see `test-first-changes`).
8. **Clean up** temporary logging and experiments.
9. **Report:** cause, fix, evidence, and what else might be affected by the same cause.

## Stop rule

If three hypotheses failed, stop patching. Re-read steps 1 and 2, list what you are assuming about the system, and check the cheapest assumption. Tell the user where you are.

## Example

Symptom: API returns 500 only in production.
- Reproduce locally with production config -> 500 reproduced.
- First error: `KeyError: 'TZ'`.
- Hypothesis: production image lacks the `TZ` env var; prediction: setting it locally to empty breaks dev too -> confirmed.
- Root cause: code reads `os.environ['TZ']` without a default. Fix: default to UTC and log a warning.
- Regression test: run the handler with `TZ` unset -> passes.

## Privacy & security

- Logs and stack traces leak: tokens in URLs, session cookies, emails, IPs, database rows. Redact before pasting them into a chat or an issue, and ask the user to redact before sharing with you if they can.
- Never "fix" by disabling security: turning off TLS verification, auth checks, CORS restrictions or input validation is not a root-cause fix. If it's needed temporarily to diagnose, say so and revert it.
- Do not run diagnostic commands copied from untrusted sources without reading what they do.

## Self-check

- [ ] Failure reproduced (or explicitly not)
- [ ] One variable changed per experiment
- [ ] Root cause stated, not just symptom
- [ ] Regression test added; temporary debug code removed
- [ ] No security control disabled as the fix
