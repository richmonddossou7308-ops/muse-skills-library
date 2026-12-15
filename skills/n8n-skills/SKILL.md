---
name: n8n-skills
description: "Use when building, editing, validating, testing, or debugging an n8n workflow through the n8n-mcp MCP server — designing a flow, configuring a node, writing an expression or Code node, wiring credentials, or fixing one that misbehaves. The entry-point skill for the n8n-mcp-skills pack: it routes you to the right specialist skill. Always consult it first on any n8n, workflow, node, or automation task."
---

# n8n Skills (pack)

This folder is the full **n8n-mcp-skills** pack from `aimansour/n8n-skills`
(15 sub-skills: 1 router + 14 specialists). There is no single upstream
`SKILL.md` at the pack root — the entry point is the router skill.

**Always start with the router:** read
[using-n8n-mcp-skills/SKILL.md](using-n8n-mcp-skills/SKILL.md) first on any
n8n task. It tells you which specialist skill owns the rules for what you
are about to do, and the specialist skill bodies hold the actual guidance.

## Specialist skills in this pack

- `using-n8n-mcp-skills` — router / entry point (read first)
- `n8n-agents` — AI agents in n8n
- `n8n-binary-and-data` — binary data and data handling
- `n8n-code-javascript` — JavaScript Code nodes
- `n8n-code-python` — Python Code nodes
- `n8n-code-tool` — Code tools
- `n8n-error-handling` — error handling
- `n8n-expression-syntax` — expressions
- `n8n-mcp-tools-expert` — n8n-mcp tools
- `n8n-multi-instance` — multi-instance setups
- `n8n-node-configuration` — node configuration
- `n8n-self-hosting` — self-hosting n8n (includes a Postgres bootstrap
  script `assets/init-data.sh`, copied as reference only, never executed
  by the agent — it is mounted by docker compose on the user's own VM)
- `n8n-subworkflows` — sub-workflows
- `n8n-validation-expert` — workflow validation
- `n8n-workflow-patterns` — workflow patterns
