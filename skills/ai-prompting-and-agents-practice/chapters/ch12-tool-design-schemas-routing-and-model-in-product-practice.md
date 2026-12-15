# Chapter 12: Tool Design, Schemas, Routing and Model-in-Product Practice

## Purpose
When an agent or an automated flow uses tools, the quality of the tool descriptions, the shape of the data passed between steps and the split between model and code decide most outcomes. This chapter covers how to describe tools, define schemas that allow "unknown", route with code rather than with the model, keep retrieval deterministic, and treat a model-powered feature as a module that can be measured and replaced. Evidence labels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Option names and parser behaviour are platform specifics (snapshot 2026-12-04); re-check the current documentation.

## 12.1 Tool descriptions are part of the prompt
- **Principle**: Tool descriptions shape agent behaviour as much as the main prompt. Design them with the care of a user interface: clear purpose, explicit parameter names, usage examples and clear boundaries between tools.
- **How it works**: The agent decides which tool to call and with what arguments from the description alone. Ambiguous names and overlapping tools produce misuse that no amount of prompt text fixes. One published example shows relative paths failing after a directory change until absolute paths were required.
- **Moves**: Write each description like a note for a new colleague: what it is for, when to use it and when not to, and the edge cases. Use unambiguous parameter names (a user identifier rather than "user"), typed or strict parameters, complete addresses, a narrow purpose per tool and a service prefix in the name. Return high-signal fields rather than opaque identifiers. Prefer one narrow tool per action (create a note on a contact) over a generic endpoint. Test each tool with many inputs, collect the recurring mistakes, and refine the description when the agent misuses it.
- **Evidence**: primary-source and platform-statement (engineering guidance from model developers; the size of the effect depends on the model and the tool).
- **Trade-off**: Many narrow tools take more context (ch07) and more upkeep; generic ones are cheaper to define and easier to misuse.
- **Does not hold when**: A single built-in tool covers the task; then keep it unchanged.

## 12.2 The five things an agent's instructions state
- **Principle**: An agent's instructions state its role and goal, the inputs it receives, the tools available with when to use each, the output format, and when to stop or ask a person.
- **How it works**: Anything missing is decided by the agent: an unspecified stop condition means it decides when it is finished; unspecified tools mean it explores. The same brief shape applies to subagents (ch05, ch06).
- **Moves**: Write the five lines, then add a rule only when an observed failure calls for it. For production use, keep the prompt in the application code, pinned to a model version, and re-run the tests before switching versions. Avoid both brittle if-else lists and vague phrases.
- **Evidence**: platform-statement (one developer's guidance).
- **Trade-off**: A tight brief reduces surprises and also reduces the agent's room to find a better path.
- **Does not hold when**: The task is exploratory by design; then state the exploration budget instead (ch05).

## 12.3 Schemas must allow "unknown"
- **Principle**: Output used by later steps follows a fixed schema, and the schema allows an explicit unknown value so the model does not invent missing data. Only validated output goes to the next step.
- **How it works**: If a schema is generated automatically from an example, every field can become mandatory, which forces the model to fill fields it cannot know. A field without a source stays empty rather than being filled by inference.
- **Moves**: Define the fields by hand. Mark optional fields as optional and allow a value such as "not determinable" or "not found". For enrichment, return a card of fields, each with its source and date; start with broad, short searches and narrow them. Require every generated item to trace back to the source sentence it came from, which is the fastest way to notice an invention. After the model, check in code that expected columns exist and totals add up; reject or re-run any output that fails.
- **Evidence**: platform-statement (parser behaviour of one platform, to be re-checked); primary-source (source tracing); general (code checks).
- **Trade-off**: More empty fields against fewer invented ones.
- **Does not hold when**: The field is derived by code, not by the model.

## 12.4 The model classifies, code routes
- **Principle**: In routing, a model classifies the input and deterministic code chooses the branch. This keeps behaviour predictable and testable. Do not let the model choose the branch.
- **How it works**: The classification field has a fixed set of values; each value is connected to a branch by a conditional or switch step. Illustrative branches for incoming feedback: positive (short thank-you draft), neutral (clarifying question), serious (alert a person plus a draft), suspicious (no reply, flag). Define the real branches from real cases.
- **Moves**: Name the pattern each part of a design uses before building it: chaining with gates, routing, parallel subtasks, orchestrator with workers, evaluator and generator. Confirm that every item has a valid classification before synthesising; if the check fails, stop or retry rather than continue. Use routing also to send easy requests to a small, inexpensive model and hard ones, or uncertain ones, to a more capable one. Sub-agents make sense only for independent subtasks that can run in parallel; keep retrieval and writes deterministic and check whether one agent is enough before adding several.
- **Evidence**: primary-source (patterns and routing); platform-statement (model routing for cost); the patterns are common vocabulary and do not guarantee an improvement on a given task.
- **Trade-off**: Fixed branches are testable and rigid; a case outside the branches needs an explicit "other" exit to a person.
- **Does not hold when**: The inputs cannot be classified in advance; then an agent with limits may fit better (ch01).

## 12.5 Retrieval and calculation are deterministic
- **Principle**: Retrieving records from a system is deterministic: the filters live in code, not in a model's choice. Models summarise; totals, averages and variations come from code or a spreadsheet formula and reach the model as ready figures.
- **Moves**: Use explicit filter states (for example status equals waiting list and not yet contacted). Follow the pagination cursor to the last page and keep the request rate within the system's limits. Compute counts and changes in a deterministic step, pass the totals to the agent for the narrative, and declare a small sample as small. Give an analysis agent read-only, least-privilege credentials so that it proposes (pause this campaign, change that budget) and a person executes; test in a protected environment before live use.
- **Evidence**: general (retrieval and calculation); primary-source (propose, do not act).
- **Trade-off**: More code to write against fewer silent omissions.
- **Does not hold when**: The lookup is a single known item with a visible result.

## 12.6 Model-powered features as swappable modules
- **Principle**: Build a model-powered feature as a module with clear inputs and outputs, so the model, the instructions and the evaluation can each be replaced and measured separately. Add complexity only when measured results improve.
- **How it works**: Each extra layer adds latency, cost and debugging effort. Frameworks speed up the start but can hide prompts and responses, which makes debugging harder. Techniques tied to one model must be re-tested before moving to another.
- **Moves**: Draw the process first: trigger, inputs, decisions, actions, error exits and human checkpoints; for each step ask whether a deterministic node is enough, and add an agent only where judgement across unknown steps is needed. Start with direct calls and log the prompts and responses. Keep the module swappable across models, route simple cases to a cheaper one and evaluate each change against a set of example cases (ch05). Replace a small part of a flow before rewriting the whole, to confirm you found the real pain point. When several people use prompts for the same work, keep approved prompts in a versioned library (ch02) and test before changing a prompt or switching model.
- **Evidence**: platform-statement (simplest-first, module guidance); general (portability and cost control are deductions from engineering practice, not measured results).
- **Trade-off**: Modularity costs setup time; it pays back at the first model change.
- **Does not hold when**: A one-off script that will not be reused.
- **Handoff**: Software architecture and harness design for coding agents: `coding-with-agents`.

## 12.7 State outside the model
- **Principle**: State that must survive belongs in a store you control, not in a model's memory or a single worker's memory.
- **How it works**: Conversation memory kept inside one worker is not guaranteed to be seen by the next request when different workers can handle requests; a queued or multi-worker setup shows the problem and a single process may not. Keeping call or run state and outcome outside the model also lets you tell, when something fails, whether the model, the input or the flow was at fault.
- **Moves**: Store conversation state in a shared database keyed by a session identifier, limited to a context window. Log the input, the tool call and the output of each run.
- **Evidence**: platform-statement (queue-mode behaviour of one platform; re-check); practitioner (state outside the model).
- **Trade-off**: A store to run and secure against lost context.
- **Does not hold when**: A single short conversation in one process.

## Practical checklist
1. Each tool: purpose, when and when not, typed parameters, edge cases; tested on many inputs.
2. Agent brief: role and goal, inputs, tools, format, stop condition.
3. Schema with "unknown" and source fields; validation before the next step.
4. Model classifies, code routes; an "other" exit to a person.
5. Filters, pagination and arithmetic in code.
6. Process drawn first; modules replaceable; prompts logged and versioned.
7. State in a store keyed by session.

## Common mistakes
- A generic tool with a vague name.
- A schema where every field is mandatory.
- Letting the model decide the branch.
- Letting the model apply filters or sum figures.
- Adding a framework before the plain call works, then not being able to see the prompts.

## When NOT to apply
- A single call with good context solves the task.
