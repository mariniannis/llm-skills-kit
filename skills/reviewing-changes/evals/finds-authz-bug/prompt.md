---
tags: [reviewing-changes]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Review this change:

```python
@app.get('/export')
@login_required
def export(user_id: int):
    return db.users.get(user_id).to_csv()
```
