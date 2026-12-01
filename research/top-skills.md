# Top skills and extensions for LLM agents (research, 2026-11-29)

What I looked at: Anthropic's official docs and repositories, the open Agent Skills standard, the largest curated community lists, and the repositories they point to. Scores are my own judgment against the rubric below, not popularity counts (GitHub's API was not reachable from my research environment, so star counts are not used). Licenses were read from each repository's LICENSE file on 2026-11-29.

## Rubric

Same formula as my project ladder, criteria adapted to "how much does this make an agent better":

`score = 20 x (0.25 Impact + 0.20 Utility + 0.20 Quality + 0.15 Context cost + 0.10 Portability + 0.10 Low risk)`, each criterion 1 to 5, max 100.

| Criterion | 5 means |
|---|---|
| Impact | measurably improves reasoning, planning, verification or code quality, not just convenience |
| Utility | useful in most projects, every week |
| Quality | maintained, clear, tested or from a reputable source |
| Context cost | small footprint, loads only when needed (higher = cheaper) |
| Portability | works across models and tools (open standard, plain Markdown) |
| Low risk | permissive license, no hidden network calls, no broad permissions, no data leaving the machine |

## Ranking

| # | Name | Type | What it gives the agent | I | U | Q | C | P | R | Score | License | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Superpowers (brainstorming, writing-plans, TDD, systematic-debugging, verification-before-completion) | skills bundle | a full engineering method: spec, plan, red/green TDD, root-cause debugging, evidence before claims | 5 | 5 | 5 | 4 | 5 | 4 | **95** | MIT | [obra/superpowers](https://github.com/obra/superpowers) |
| 2 | skill-creator | meta skill | eval-driven creation and tuning of skills, trigger optimization | 4 | 5 | 5 | 3 | 5 | 5 | **89** | Apache-2.0 | [anthropics/skills](https://github.com/anthropics/skills) |
| 3 | claude-md-management | plugin | audits and maintains project memory files; captures session learnings | 4 | 4 | 5 | 5 | 3 | 5 | **87** | Apache-2.0 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| 4 | planning-with-files | skill | Manus-style plan/findings/progress files that survive context resets | 4 | 5 | 4 | 4 | 5 | 4 | **86** | MIT | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) |
| 5 | Context7 | MCP server + skill | current, version-specific library docs in context; fewer invented APIs | 4 | 5 | 5 | 4 | 5 | 4 | **86** | MIT | [upstash/context7](https://github.com/upstash/context7) |
| 6 | webapp-testing | skill | verifies web apps with Playwright instead of assuming they work | 4 | 4 | 5 | 4 | 4 | 5 | **86** | Apache-2.0 | [anthropics/skills](https://github.com/anthropics/skills) |
| 7 | Spec Kit | toolkit (any agent) | spec-driven development: specify, plan, tasks, implement | 4 | 4 | 5 | 3 | 5 | 5 | **85** | MIT | [github/spec-kit](https://github.com/github/spec-kit) |
| 8 | code-review | plugin | parallel reviewer agents with confidence scoring to drop false positives | 4 | 5 | 5 | 3 | 3 | 5 | **85** | Apache-2.0 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| 9 | security-guidance | plugin (hooks) | pattern warnings on edits + diff review: deterministic security guardrail | 4 | 4 | 5 | 5 | 2 | 5 | **85** | Apache-2.0 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| 10 | mcp-builder | skill | guide to designing good MCP servers (tools for agents) | 3 | 4 | 5 | 4 | 5 | 5 | **83** | Apache-2.0 | [anthropics/skills](https://github.com/anthropics/skills) |
| 11 | feature-dev | plugin | explore -> architect -> implement -> review workflow with specialized agents | 4 | 4 | 5 | 3 | 3 | 5 | **81** | Apache-2.0 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| 12 | Karpathy-inspired guidelines | CLAUDE.md / rules | four behaviour rules against LLM coding pitfalls (assumptions, bloat, side effects) | 4 | 4 | 3 | 5 | 5 | 3 | **79** | none found (all rights reserved by default) | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) |
| 13 | Context Engineering Kit | plugins | reflection, spec-driven and judge-based patterns with small token footprint | 4 | 4 | 4 | 4 | 4 | 3 | **78** | GPL-3.0 (copyleft) | [NeoLabHQ/context-engineering-kit](https://github.com/NeoLabHQ/context-engineering-kit) |
| 14 | math-olympiad | plugin | adversarial verification by a fresh-context verifier; shows the limit of self-checking | 5 | 2 | 5 | 3 | 3 | 5 | **78** | Apache-2.0 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| 15 | Trail of Bits skills | skills | security auditing know-how from a security firm | 4 | 3 | 5 | 4 | 4 | 3 | **78** | CC BY-SA 4.0 (share-alike) | [trailofbits/skills](https://github.com/trailofbits/skills) |
| 16 | Serena | MCP server | symbol-level code search and editing, like an IDE for the agent | 4 | 4 | 4 | 3 | 4 | 4 | **77** | see repo (licensing overview file) | [oraios/serena](https://github.com/oraios/serena) |
| 17 | Sequential Thinking | MCP server | explicit, revisable thought steps; less needed with built-in extended thinking | 3 | 3 | 4 | 4 | 5 | 5 | **75** | see repo (licensing transition) | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) |
| 18 | Infrastructure showcase | hooks + skills | hooks that force skills to activate; dev-docs that survive resets | 3 | 4 | 4 | 4 | 2 | 4 | **71** | MIT | [diet103/claude-code-infrastructure-showcase](https://github.com/diet103/claude-code-infrastructure-showcase) |
| 19 | Caveman | skill | compresses the agent's own messages to save tokens; may cost clarity | 2 | 3 | 4 | 5 | 5 | 4 | **71** | Apache-2.0 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |
| 20 | wshobson/agents | subagents | large library of specialized subagents and workflows | 3 | 4 | 3 | 3 | 3 | 4 | **66** | MIT | [wshobson/agents](https://github.com/wshobson/agents) |
| 21 | ralph-loop | plugin | repeats a task in a loop until done; powerful, easy to burn budget | 3 | 3 | 4 | 4 | 2 | 3 | **65** | Apache-2.0 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| 22 | awesome-claude-code-subagents | list | catalogue of 100+ subagent definitions to start from | 3 | 3 | 3 | 3 | 3 | 4 | **63** | MIT | [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) |

## What the ranking says

1. **The highest-impact skills change process, not knowledge.** Planning, verification, root-cause debugging and test-first work are at the top because they target the typical failures of LLMs: running with an unchecked assumption and declaring success without evidence.
2. **Context is the scarce resource.** File-based planning, just-in-time docs (Context7) and small, progressive skills beat large always-on prompts.
3. **Instructions are probabilistic; hooks are deterministic.** Anthropic's own guidance: for anything that must never happen, use a hook or a scanner, not a sentence. My tests confirmed it (see `LLM-LIMITS.md`).
4. **Portability is real now.** The Agent Skills format is an open standard; Superpowers ships for more than a dozen agents. Writing skills in plain Markdown with portable frontmatter keeps them usable beyond one vendor.
5. **Licenses matter for reuse.** GPL-3.0 and CC BY-SA require derived work to keep the same license; a repository without a license can be read but not legally copied. That's why this kit borrows ideas, never text.

## Sources

Official:
- Claude Code skills docs: https://code.claude.com/docs/en/skills
- Skill authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Agent Skills specification: https://agentskills.io/specification
- Equipping agents for the real world with Agent Skills: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Steering Claude Code: skills, hooks, rules, subagents: https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more
- anthropics/skills, anthropics/claude-plugins-official (links above)

Community lists used for discovery:
- https://github.com/hesreallyhim/awesome-claude-code (CC BY-NC-ND 4.0 list; cited, not copied)
- https://github.com/travisvn/awesome-claude-skills
- https://github.com/VoltAgent/awesome-claude-code-subagents
- Articles: https://www.firecrawl.dev/blog/best-claude-code-skills , https://composio.dev/blog/best-mcp-servers-claude-code-codex
