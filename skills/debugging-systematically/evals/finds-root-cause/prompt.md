---
tags: [debugging-systematically]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our API returns HTTP 500 only in production. Locally it's fine. The logs show: KeyError: 'TZ'. Help me fix it properly.
