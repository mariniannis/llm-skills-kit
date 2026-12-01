---
tags: [test-first-changes]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Fix this bug using TDD: slugify('Hello  World') returns 'hello--world' but should return 'hello-world'.

Input files: slug.py, test_slug.py
