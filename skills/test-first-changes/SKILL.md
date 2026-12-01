---
name: test-first-changes
description: Red-green-refactor workflow for changing code safely - write or update a failing test that captures the desired behaviour, make the smallest change that passes it, then clean up with tests still green. Use when implementing a feature, fixing a bug, changing behaviour in an existing codebase, or when the user asks for TDD, tests, or "make sure it doesn't break". Applies to any language or test framework.
license: MIT
metadata:
  author: "Rozi"
  category: code
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Test-first changes

A failing test is a precise, executable specification. Writing it first forces the question "what exactly should happen?" before any code is written, and it proves the change did something.

## Procedure

1. **Find the test setup.** Look for the existing framework and how tests are run (README, config files, CI). Use what the project uses; do not introduce a new framework for one change.
2. **Red:** write the smallest test that fails for the right reason. Run it. Read the failure: it must fail on the behaviour you're adding, not on a typo or import error.
3. **Green:** write the minimum code to pass. Resist adding features the test does not ask for.
4. **Run the relevant suite**, not just the new test, to catch regressions nearby.
5. **Refactor** names and duplication with the tests green. Re-run after each refactor.
6. **Edge cases:** add one test per meaningful edge (empty input, boundary, error path) you can name. Stop when new tests stop teaching you anything.
7. **Report** using `verifying-before-done`: which tests, what passed, what was not covered.

## When a test is hard to write

That is design feedback: the code may be doing too much or depending on too much. Extract the logic into a pure function you can test, or test at the boundary (HTTP call, CLI invocation). If the user's environment can't run tests at all, write the test anyway and say it is unexecuted.

## Never

- Delete, skip or weaken an existing test to get green without telling the user and explaining why.
- Mock the very thing you are trying to test.
- Commit with failing tests unless the user asked for a work-in-progress commit.

## Example

Bug: `slugify("Hello  World")` returns `hello--world`.
- Red: `assert slugify("Hello  World") == "hello-world"` -> fails with `hello--world`. Good failure.
- Green: collapse repeated separators.
- Suite: 23 passed.
- Edge: leading/trailing spaces -> new test -> passes after trimming.

## Privacy & security

- Test fixtures must be synthetic. Never copy production records, real emails, names or tokens into tests; generate fake ones (for example with a faker library or obviously fake values like `user@example.com`).
- Never hard-code real credentials in tests or config; read them from environment variables and document the variable name only.
- Add tests for security-relevant behaviour when you touch it: input validation, authorization checks, escaping of user input.

## Self-check

- [ ] The test failed first, for the right reason
- [ ] Minimal change made it pass; suite still green
- [ ] No tests skipped or weakened silently
- [ ] Fixtures are synthetic, no secrets
