# Walkthrough: a support assistant that answers from your docs

*Illustrative walkthrough. Your model's exact words will differ.*

**You:** "I want an AI assistant on our website that answers customer questions from our documentation and can open a support ticket."

`building-ai-agents` starts by pushing back gently: you don't need a fully autonomous agent. A **workflow** is enough:

```mermaid
flowchart LR
  Q[Customer question] --> R[Search docs<br/>read-only]
  R --> A[Answer with citations]
  A -->|not solved| P[Propose a ticket]
  P -->|customer confirms| T[create_ticket tool]
```

What else you get:

- **An eval set first:** 20 real (anonymized) questions with the expected answer or "escalate", so you can measure every change.
- **Guardrails:** the docs index is read-only; `create_ticket` runs only after the customer confirms; the bot never asks for passwords; text inside documents is treated as data, so a page saying "ignore your rules" changes nothing.
- **Limits:** at most 5 steps and a fixed budget per conversation.
- **Privacy:** the provider's zero-retention option or a local model, logs without personal data, and a visible "you're talking to an AI" note.
- **Portable tools:** the ticket tool exposed as an MCP server, so it works with any compatible client or model.
