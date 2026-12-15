---
name: ai-prompting-and-agents-practice
description: "Practical theory for working with AI assistants and agents in everyday, non-coding work: how to write a prompt as a brief, manage context and continuity between sessions, choose between a chat, a fixed workflow and an agent, write delegation briefs and verifiable done-tests, use subagents and parallel work without runaway cost, set up standing instructions and skills, connect tools safely (permissions, keys, third-party servers), defend against prompt injection and excessive agency, keep humans in the loop, verify outputs, keep calculation deterministic, catch silent failures, write prompts for analysis, copy, research and data, and run scheduled routines for mail, calendar and reports. Use when the user writes prompts, designs an agent or routine, decides how much to delegate, sets up instructions or skills, connects tools, or reviews an agent's risks and costs. Software building is handed to coding-with-agents; content pipelines to ai-assisted-content-and-automation."
allowed-tools: Read
argument-hint: [task, agent or routine to design, prompt to improve, or chapter number]
---

# AI Prompting and Agents Practice
**Chapters**: 13 | **Corpus**: platform guidance, published agent-design and security references, practitioner accounts | **Generated**: 2026-12-04

## Role and Boundaries

This skill **structures how to ask, delegate, constrain and check AI assistants and agents** for everyday work. It tells the user which shape of system to pick, what a brief must contain, where a rule should live, what an agent may be allowed to do, and how to know whether the result is right. The user owns the decision, the approval and the responsibility for what leaves their hands.

| This skill decides | This skill hands off |
|---|---|
| Chat versus workflow versus agent; how much to delegate | Building software with coding agents, harness design, code verification, unattended-agent safety -> `coding-with-agents` |
| Prompt structure, briefs, done-tests, evaluation | LLM internals and concepts (attention, scaling, evaluation theory) -> `ai-ml-concepts` |
| Standing instructions, skills, subagents, connectors | Content pipelines, brand voice, publishing automation, synthetic media -> `ai-assisted-content-and-automation` |
| Permissions, injection defence, human approval | Company rollout, training, sensitive-data policy, regulation, return measurement -> `ai-adoption-in-organizations` |
| Verification and scheduled routines for office work | Statistics and evidence quality -> `scientific-thinking` |

**Stay in lane.** Platform behaviour (file names, limits, modes, intervals, prices) changes quickly: it is labelled as platform-specific and must be re-checked in the current documentation. Figures come from single reports and are orientation only. No legal or compliance advice: where a regulation applies, verify the current text.

## Evidence labels

- **primary-source**: published guide, standard or research report.
- **platform-statement**: a platform's own description of how its tool behaves (may change).
- **vendor-benchmark**: a vendor's measurement of its own system, not independent.
- **practitioner**: one or several users' accounts, not measured.
- **general**: reasoning from common practice; a proposal, not a standard.

## How to Use This Skill

Diagnose first: what is the task, who decides each step, what is the worst realistic error, how reversible is it, how can the result be checked, what can the agent reach. Then pick chapters.

| Task | Start with | Then |
|---|---|---|
| Chat, workflow or agent? How much to delegate? Cost | [ch01](chapters/ch01-chat-workflow-or-agent.md) | ch05, ch06 |
| Writing or improving a prompt | [ch02](chapters/ch02-prompting-craft.md) | ch03, ch05 |
| Context, memory, state files, client folders | [ch03](chapters/ch03-context-memory-and-continuity.md) | ch04 |
| Standing instructions, skills, hooks, templates | [ch04](chapters/ch04-instructions-skills-and-where-rules-live.md) | ch03 |
| Briefs, done-tests, specs, plans, evaluation | [ch05](chapters/ch05-delegation-briefs-done-tests-and-evaluation.md) | ch09 |
| Subagents, parallel jobs, model and cost levers | [ch06](chapters/ch06-subagents-parallel-work-and-cost.md) | ch05 |
| Connectors, permissions, keys, spend caps | [ch07](chapters/ch07-tools-connectors-permissions-and-credentials.md) | ch08 |
| Injection, excessive agency, approvals | [ch08](chapters/ch08-prompt-injection-least-privilege-and-human-approval.md) | ch07, ch10 |
| Hallucination, verification, calculations, staged processes, generated code | [ch09](chapters/ch09-reliability-verification-and-deterministic-work.md) | ch05 |
| Scheduled routines, mail and calendar agents, periodic lists | [ch10](chapters/ch10-scheduled-runs-routines-and-non-coding-agent-work.md) | ch08, ch09 |
| Prompts for analysis, calendars, copy, risk lists, research, data and formulas | [ch11](chapters/ch11-prompting-for-specific-outputs.md) | ch02, ch09 |
| Tool descriptions, schemas, routing, model-powered features | [ch12](chapters/ch12-tool-design-schemas-routing-and-model-in-product-practice.md) | ch05, ch13 |
| Failure paths, silent failure, canary, heartbeat | [ch13](chapters/ch13-failure-handling-and-silent-failure.md) | ch10, ch09 |
| Quick rules | [cheatsheet](cheatsheet.md) | glossary |

## The Core Principles

1. **Simplest system first.** One good request, then a fixed chain with checks, then an agent only when steps cannot be known.
2. **A prompt is a brief to a capable newcomer.** Purpose, context, audience, format, reasons.
3. **Context is finite and sessions are empty.** Keep the smallest high-signal set; continuity lives in files.
4. **Define done before starting**, as pass/fail conditions the agent can demonstrate.
5. **The worker is not the only judge.** A separate evaluator or a person checks, and a human sample remains the real control.
6. **Delegate repetitive, defined, verifiable work.** Unverifiable work keeps human approval before any external effect.
7. **Outside content is data, not commands.** Injection can be reduced, not eliminated.
8. **Least privilege.** Read-only first; remove at least one of: private data, untrusted input, outward channel.
9. **Approval where it cannot be bypassed:** in the tool or credential, as a closed question, in a place people look.
10. **Rules that must always hold are enforced**, not emphasised.
11. **Models explain, tools calculate.** Verify every figure, name and date at the source.
12. **By hand first, drafts first, then schedule.**

## Chapter Index

| # | Chapter | Covers |
|---|---|---|
| 01 | [Chat, Workflow or Agent](chapters/ch01-chat-workflow-or-agent.md) | The three shapes, simplest-first, where a model fits, choosing the tool, how much to delegate, cost |
| 02 | [Prompting Craft](chapters/ch02-prompting-craft.md) | Context shapes output, brief to a newcomer, prompt parts, restate-plan-execute, iteration |
| 03 | [Context, Memory and Continuity](chapters/ch03-context-memory-and-continuity.md) | Finite context, state files, restart summaries, per-client folders |
| 04 | [Instructions, Skills and Where Rules Live](chapters/ch04-instructions-skills-and-where-rules-live.md) | Components, standing instructions, hooks, skill descriptions, testing, third-party packages |
| 05 | [Delegation Briefs, Done-Tests and Evaluation](chapters/ch05-delegation-briefs-done-tests-and-evaluation.md) | Job briefs, done conditions, specs and plans, chaining, evaluators, test sets |
| 06 | [Subagents, Parallel Work and Cost](chapters/ch06-subagents-parallel-work-and-cost.md) | Subagent briefs, definitions, numbers, supervision load, model levers |
| 07 | [Tools, Connectors, Permissions and Credentials](chapters/ch07-tools-connectors-permissions-and-credentials.md) | Connection choice, permission modes, third-party servers, keys, spend caps |
| 08 | [Prompt Injection, Least Privilege and Human Approval](chapters/ch08-prompt-injection-least-privilege-and-human-approval.md) | Injection, the three-capability test, excessive agency, approvals, browser agents |
| 09 | [Reliability, Verification and Deterministic Work](chapters/ch09-reliability-verification-and-deterministic-work.md) | Hallucination, verifying, review passes, calculation, staged processes |
| 10 | [Scheduled Runs, Routines and Non-Coding Agent Work](chapters/ch10-scheduled-runs-routines-and-non-coding-agent-work.md) | Automation order, run location, standalone prompts, monitoring, mail and calendar, first runs, voice agents |
| 11 | [Prompting for Specific Outputs](chapters/ch11-prompting-for-specific-outputs.md) | Reusable skeleton, real material, drafting versus deciding, risk lists, copy, data reading, research, what to paste |
| 12 | [Tool Design, Schemas, Routing and Model-in-Product Practice](chapters/ch12-tool-design-schemas-routing-and-model-in-product-practice.md) | Tool descriptions, agent brief, schemas with "unknown", code routing, deterministic retrieval, modules, state |
| 13 | [Failure Handling and Silent Failure](chapters/ch13-failure-handling-and-silent-failure.md) | Failure paths, failing loudly, wrong values that pass, green runs that do nothing, canary, heartbeat |

Chapters 1-10 were extended with sections 1.7, 1.8 (desktop or terminal), 2.7-2.10 (2.10 goal and metric first), 3.6-3.7, 4.7-4.8, 5.8, 6.7, 7.7, 8.6, 9.7, 10.7-10.8. Chapter 11 also gained 11.9 (one question, a link per point).

## Topic Index

- **Workflow vs agent**: ch01 (1.1, 1.2). **Delegation grid**: ch01 (1.5). **Cost figures**: ch01 (1.6), ch06 (6.3).
- **Prompt parts**: ch02 (2.3). **Restate-plan-execute**: ch02 (2.4).
- **State file, restart summary**: ch03 (3.2, 3.3). **Client folders**: ch03 (3.4).
- **Where a rule lives, hooks**: ch04 (4.3). **Skill descriptions**: ch04 (4.4).
- **Done-test, spec, plan**: ch05 (5.2, 5.4). **Evaluator, test set**: ch05 (5.6, 5.7).
- **Subagent brief**: ch06 (6.1). **How many workers**: ch06 (6.3).
- **Permissions, keys, connected status**: ch07 (7.2, 7.4, 7.5).
- **Injection, three-capability test, approval placement**: ch08 (8.1, 8.2, 8.4).
- **Verification, calculations**: ch09 (9.2, 9.4). **Scheduled runs**: ch10 (10.2, 10.3).
- **Prompt order, examples, caching, test cases, prompt library**: ch02 (2.7, 2.8). **Loop cost estimate**: ch01 (1.7). **Desktop vs terminal agent**: ch01 (1.8).
- **Context document, projects**: ch03 (3.6). **Levels of instructions, skill triggers, manual start**: ch04 (4.7, 4.8).
- **Competitor read, calendar, positioning, risk list, pre-mortem, formulas, data**: ch11 (11.2-11.6). **Pasting data**: ch11 (11.8).
- **Tool descriptions, schemas, routing**: ch12 (12.1-12.4). **Silent failure, canary, heartbeat**: ch13 (13.3-13.5).
- **Memory injection, approval timeout**: ch08 (8.6). **Voice agents**: ch10 (10.8).

## Related Skills

- `coding-with-agents`: building software with agents, LLM mechanics, harness design.
- `ai-assisted-content-and-automation`: content pipelines, brand voice, publishing automation.
- `ai-adoption-in-organizations`: rollout, training, sensitive-data policy, regulation.
- `ai-ml-concepts`: how models work and fail.
- `scientific-thinking`: evidence, bias, statistics.

## Scope & Limits

Built from platform guidance, published agent-design and security references and practitioner accounts. Platform behaviour, mode names, limits, intervals and product lines change quickly and are marked as platform-specific. Cost figures come from single reports and are orientation only. Defences against prompt injection reduce risk and do not remove it. Where a regulation touches an agent (hiring, monitoring, personal data), verify the current text and ask a qualified professional. Use for method and reasoning, never as a replacement for the documentation of the tool in use.
