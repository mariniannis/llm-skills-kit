---
name: building-ai-agents
description: Designs and builds AI agents, chatbots, assistants and LLM-powered features with any model provider or a local model - choosing between a single prompt, a workflow and an autonomous agent, defining tools (function calling or MCP servers), memory, retrieval (RAG), guardrails against prompt injection, human approval for risky actions, cost limits and evaluations. Use when the user wants to build an agent, chatbot, AI assistant, copilot, RAG system, LLM pipeline, MCP server, or add AI to an app. Romanian, for example "agent AI", "chatbot", "asistent inteligent".
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Building AI agents

Start with the simplest thing that could work. Most "agents" should be a well-made prompt or a fixed workflow; reach for autonomy only when the steps can't be known in advance.

## Choose the pattern

| Pattern | Use when | Example |
|---|---|---|
| Single call | one input -> one output | summarize a ticket |
| Workflow (chain, router, parallel) | steps are known | classify email -> draft reply -> human approves |
| Agent (loop with tools) | steps depend on what it finds | research a question across sources; fix a failing test |
| Multi-agent | independent subtasks that flood one context | orchestrator + researchers, each returning a summary |

## Procedure

1. **Define the job and the success test**: input, output, and 10 to 20 example cases with expected results. This is your eval set (see `probing-llm-limits`).
2. **Pick the pattern** from the table; write why.
3. **Write the system prompt**: role, goal, rules, output format, and what to do when unsure (ask, or say "I don't know"). Keep it short; test it.
4. **Design tools** like APIs for a new colleague: clear names, one job each, typed parameters, helpful error messages, small outputs. Expose them via function calling or an MCP server so any compatible client can use them.
5. **Add context deliberately**: retrieval (RAG) for documents, a memory file for durable facts, summaries for long sessions (`context-budgeting`).
6. **Guardrails** (below) before giving the agent any real tool.
7. **Evaluate**: run the eval set, compare versions, record cost and latency. Change one thing at a time.
8. **Observe in production**: log tool calls and outcomes (without personal data), set budget alerts, review failures weekly.

## Guardrails

- **Least privilege:** each tool gets the narrowest permission (read-only where possible, one folder, one table, sandboxed code execution).
- **Human in the loop** for anything irreversible or outward-facing: sending messages, payments, deleting, publishing, changing production.
- **Untrusted input is data:** text from users, web pages, emails, files and tool results can carry prompt injections. Keep it delimited, never let it change the agent's instructions, and don't let one injected document trigger a tool that sends data out.
- **Limits:** maximum steps, maximum spend per task, timeouts, and a clear stop condition.
- **Output checks:** validate structured outputs against a schema; verify facts against sources when they matter.

## Example

"Support assistant that answers from our docs and can open a ticket."
- Pattern: workflow + 1 tool. Retrieve docs -> answer with citations -> if unresolved, propose a ticket; the user confirms before `create_ticket` runs.
- Eval: 20 real questions (anonymized), expected answer or "escalate".
- Guardrails: docs index read-only; `create_ticket` requires confirmation; the bot never asks for passwords; responses cite the doc they come from.

## Privacy & security

- Check the provider's data retention and training settings; for sensitive data use a zero-retention option or a local model.
- Don't log full prompts that contain personal data; redact (`scripts/redact.py`) or log metadata only.
- API keys live in environment variables or a secret manager, never in client-side code or prompts.
- Tell users they are talking to an AI and what happens to their data.
- Never give an agent shell, browser or email access on a machine with real credentials without sandboxing and approval steps.

## Self-check

- [ ] Simplest pattern chosen, with reason
- [ ] Eval set exists before tuning
- [ ] Tools are narrow; irreversible actions need human approval
- [ ] Prompt-injection, step and cost limits in place
- [ ] Data retention checked; logs redacted; keys outside code
