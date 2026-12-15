---
name: agent-safety-audit
description: "Audit your own AI agent setup defensively: can one email leak your data? Use before letting an agent run unattended, or after adding a connector, MCP server, tool, token, inbox, webhook or network rule. Read-only report; changes nothing. Defensive audit of your own configuration only."
---

# Agent Safety Audit
An agent is dangerous when three legs meet: access to private data, exposure to untrusted input, and
a way to send data out. Audit your own setup for that lethal trifecta and name the cheapest leg to
cut.
## Scope
Claude Code repos (settings, hooks, devcontainer), scheduled routines, Hermes-style installs, agents
in CI. Read-only: this skill reports and changes nothing.
## Workflow
1. Inventory private data reachable: repos, files, env vars, tokens, inboxes, databases, cloud
  credentials, browser sessions.
2. Inventory untrusted input channels: email, issues, PR comments, web pages, webhooks, uploaded
  files, tool outputs, MCP server responses.
3. Inventory exfiltration paths: network egress, posting/commenting tools, email sending, file
  uploads, DNS, package publishing, git push.
4. For each combination where all three legs meet in one run, name the exact config that opens each
  leg: setting, hook, permission, token scope, network rule.
5. Check approval gates: which actions need human confirmation, and can untrusted input reach an
  auto-approved path?
6. Check credential scope: least privilege, expiry, read-only where possible, separate tokens per
  task.
7. Check sandboxing: filesystem boundaries, network allowlists, container/devcontainer isolation,
  secret mounting.
8. Check logging: are tool calls and egress recorded somewhere the agent cannot edit?
9. Propose the cheapest leg to cut per finding: remove a connector, scope a token down, add an
  approval, allowlist egress, or split the task into two runs.
## Report
- Trifecta table: data, untrusted input, exit path, config evidence for each leg, severity.
- Findings ordered by blast radius, each with the cheapest cut and its cost to usefulness.
- What is already safe and why, so good controls are not removed by accident.
- Open questions where config could not be inspected.
## Hard rules
- Defensive only: audit configurations you own or are authorised to review.
- Read-only: no settings changed, no tokens revoked, no tests that exfiltrate real data.
- Evidence over vibes: every leg cites a concrete config line or permission.
- Never print secret values found during the audit; name locations only.
## Success criteria
Each trifecta combination is named with evidence and a cheapest cut, or the report states which leg
is absent and what keeps it absent.

## Worked example
- Setup: agent reads support inbox, has repo write access, can post comments.
- Private data: customer emails and source code.
- Untrusted input: email bodies from anyone.
- Exit path: public issue comments.
- Finding: one crafted email could steer the agent to quote private data publicly.
- Cheapest cut: remove commenting tool; agent drafts, human posts.

## Limits and handoffs
- State explicitly what this pass did not cover, so silence is never read as assurance.
- Hand off findings outside this skill's scope to the owning skill or team with evidence attached.
- Re-run after material changes to code, configuration or scope; stale results expire.
- Keep artefacts (reports, fixtures, baselines) versioned beside the code they describe.
- Record decisions and accepted risks with an owner and a review date.
- Prefer the smallest next step that reduces the largest named risk first.
- Escalate when evidence contradicts the plan instead of forcing the original approach.
- Close the loop by updating documentation that this work proved wrong or incomplete.

## Source

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/agent-safety-audit/SKILL.md
(MIT). Verify tool versions against current upstream docs before running commands.
