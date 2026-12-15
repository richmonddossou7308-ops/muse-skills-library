# Chapter 1: Chat, Workflow or Agent: Choosing the Simplest System That Works

## Purpose
Most disappointment with AI assistants comes from using the wrong shape of system: an agent where one good request would do, a chat where a checked pipeline is needed, or a fixed script wearing the label "agent". This chapter sets out how to tell the shapes apart, how to pick the smallest one that solves the task, and how to decide how much of a task to hand over. Evidence labels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Figures are orientation only; the ratio depends on the task.

## 1.1 What the three shapes are
- **Principle**: A single request gets a single response. A **workflow** runs steps fixed in advance by code. An **agent** receives a goal, works in a loop, chooses its tools and decides the next step from what it finds. The difference is who decides the sequence of steps, not what the product is called.
- **How it works**: A chat answers once and leaves every next step to the person. A workflow follows predefined paths, so it is predictable and testable. An agent gets feedback from its environment at each step (a search result, a command outcome) and needs stop conditions. An agent with tools calls the model several times for one request (plan, call a tool, read the result, answer), so cost and delay grow with the number of steps.
- **Moves**: Ask of any product: does the model choose the next step, or is the sequence fixed? Write down what the tool takes as input, what it produces and what it changes, and compare tools on those three points rather than on labels.
- **Evidence**: primary-source (a published guide on building agents draws the workflow/agent line); general (vocabulary is used inconsistently across vendors).
- **Trade-off**: Flexibility against predictability, cost and compounding errors.
- **Does not hold when**: A product mixes both (fixed outer flow, agent inside one step); then judge each step by the same question.

## 1.2 The simplest system first
- **Principle**: Start with a single well-built request that has good context and examples. Add a fixed chain of steps when the task breaks down cleanly. Add agent behaviour only when the number of steps truly cannot be known beforehand and measured results improve.
- **How it works**: Agents suit open-ended problems and requests that must consult several sources. They cost more (more calls, more tokens) and errors can build up across steps. A fixed procedure that can be written as a list of steps is better served by a script or a plain checklist.
- **Moves**: Document which pattern is used and why. Common patterns: prompt chaining with checks between steps, routing of inputs to specialised paths, parallel subtasks, an orchestrator with workers, an evaluator that critiques a generator, and an autonomous agent (see ch05, ch06). Set a maximum number of iterations on anything open-ended.
- **Evidence**: primary-source (agent-design guide); practitioner (design rule: use the model for the messy parts, ordinary steps to validate and decide, a full agent only when the next step depends on what it finds).
- **Trade-off**: Simplicity is easier to test and cheaper to run, but a fixed path cannot adapt to a request nobody foresaw.
- **Does not hold when**: The task is genuinely exploratory and the cost of a wrong path is low; then an agent with limits is the right tool.

## 1.3 Where a model fits inside a process
- **Principle**: Give the model the messy, reviewable parts; keep the deciding rule in deterministic code or with a person.
- **How it works**: Map each step as messy input, validation or decision. Messy input with a cheap, checkable error (reading an unstructured email, classifying a ticket, summarising a transcript) suits a model. A rule that decides (an amount threshold, a branch, a payment) goes to code or to a person. A model suits ticket-style classification when labelled data is scarce, categories shift over time and the text is unstructured; test it on historical items and measure accuracy and how many items had to be escalated.
- **Moves**: Never let an unchecked model move money or speak to a client. Require human review before anything leaves the organisation. Recalibrate any quoted target to your own team; a target from a vendor guide is a reference for one use case.
- **Evidence**: practitioner (rule of thumb consistent with general risk management); platform-statement (classification fit).
- **Trade-off**: More code and more review steps against less risk.
- **Does not hold when**: The decision itself needs judgement over messy input and a person reviews every output; then the model can propose and the person decides.

## 1.4 Choosing the tool by the kind of output
- **Principle**: Pick the interface from the output needed, not by habit.
- **How it works**: Ask in order: only reasoning or drafting on text you paste in? A conversation. A finished document or spreadsheet built from local files, without programming? An agent that works on a folder of files. Scripts, API calls, version control, parallel agents or repeatable automations? A coding-style agent. When in doubt, start with the simplest option. A file-working agent treats the folder as the workspace: it reads, transforms, checks and retries, and a task is given as inputs, outputs and a check.
- **Moves**: Use a chat for single questions and an agent for repeatable pipelines that need sources and checks. Decide whether a task needs one answer or a sequence (a presentation built from a call involves reading, extracting, laying out and checking, so it suits an agent that can work on files). Skills and settings that exist in one environment do not automatically exist in another: when switching interface, re-add what you need and test one real task.
- **Evidence**: general (decision order); platform-statement (folder-as-workspace, configuration not shared across environments).
- **Trade-off**: A richer tool does more, but needs more setup and more supervision.
- **Does not hold when**: The boundary between tool types has moved since this was written; re-check current capabilities.
- **Handoff**: Building software with agents, harness design and code verification: `coding-with-agents`.

## 1.5 How much to delegate
- **Principle**: Delegate a task only if it is repetitive, well defined and verifiable.
- **How it works**: Repetitive: the same structure recurs. Well defined: you can describe the input and the expected result. Verifiable: you can check the outcome quickly against a list, a count or a file. Three questions for each task: what is the worst realistic outcome, how reversible is the action, how easily can the result be checked.
- **Moves**: Sort tasks on two axes, frequency and cost of error. High frequency and low risk: delegate now with spot checks. High frequency and high risk: delegate the preparation, keep approval. Low frequency and high risk: keep it yourself. Low frequency and low risk: use a chat when needed. A task that cannot be checked is not excluded, but it keeps human approval before any effect on the outside world (anything sent, published, paid or deleted). Legal or financial commitments stay with the person who signs them. Give autonomy where an error is cheap or quickly discovered. To pick candidates, ask for a long list, drop any without a verification method, and keep a few with the check written first.
- **Evidence**: general (grid and criteria are teaching syntheses, not standards); practitioner (the three questions); primary-source (autonomy trades cost and delay for performance, errors compound).
- **Trade-off**: Each step of autonomy saves attention and spends oversight.
- **Does not hold when**: The task has one-off high stakes; the grid is for recurring work.

## 1.6 What an agent costs
- **Principle**: Autonomous work consumes many more tokens than a chat, so its cost must be justified by the value of the task.
- **How it works**: One primary-source report states that single agents use roughly four times the tokens of a chat and multi-agent systems roughly fifteen times; those are one system's figures, not general rules. Usage limits on a subscription are usually shared between chat and agent work.
- **Moves**: Run a trial and record tokens or spend, then compare with the time the task takes by hand, counting review time. Scale only when the saving is real. Check the usage view before a large batch and split it if the limit is close. Review usage at a fixed interval, clear context between unrelated tasks and use the smallest model that does the job. Choose the model by the task: a balanced model for most work, a stronger one for complex reasoning, a small one for simple subtasks; reasoning tokens are billed as output and the effort level changes cost. A reasoning-oriented model suits multi-step tasks with several constraints but is slower and dearer; fast models suit explicit instructions, rewrites and summaries.
- **Evidence**: primary-source and platform-statement for the orientation figures and cost practices; model names, tiers and prices change, so check what your account offers.
- **Trade-off**: Quality and autonomy against money and waiting time.
- **Does not hold when**: The ratio differs for your task; measure your own.

## 1.7 Estimate the loop and draw the process first
- **Principle**: An agent's cost grows with its loop, not with a single call, so estimate it before building, and draw the process before choosing where an agent goes.
- **How it works**: An agent with tools calls the model several times for one request: once to plan, once to call a tool, once more to read the result and answer. Cost per request is roughly the number of model passes times the tokens per pass, and latency follows the same count. Errors accumulate across steps.
- **Moves**: Cap the number of iterations so a loop cannot run unbounded. Draw the process first: trigger, inputs, decisions, actions, error exits and human checkpoints. For each step ask whether a deterministic step is enough, and place an agent only where judgement across unknown steps is needed. Name the pattern each part uses (chaining with gates, routing, parallel subtasks, orchestrator with workers, generator with evaluator; ch12). For a recurring analysis start with one agent with a search tool; move to several only when the subtasks are independent and the value justifies the cost. Test every added layer on measured results, not impression, since each one adds latency, cost and debugging effort.
- **Evidence**: platform-statement (the call pattern, snapshot 2026-12-04; re-check exact pass counts); primary-source (simplest-first guidance, which does not measure any specific task).
- **Trade-off**: Planning time against a runaway loop and an unexplained bill.
- **Does not hold when**: The task is truly open-ended and the cost of a wrong path is low; an agent with limits then justifies itself.

## 1.8 Desktop interface or terminal: one architecture, two doors
- **Principle**: A desktop agent interface and a terminal coding agent share the same underlying architecture; they differ in how you reach it and how much you can configure.
- **Moves**: If you have never used a terminal, start with the desktop interface. If you need more control and portability, move to the configurable one; the choice is not final, and you can use both. When switching, re-add skills and settings and test one real task (1.4).
- **Evidence**: platform-statement; product lines and what each plan includes change, so check the current product page.
- **Trade-off**: The desktop route lowers the entry cost; the terminal route gives more control at the price of a learning step.
- **Does not hold when**: The two interfaces expose different features in your product version; check before assuming they match.

## Practical checklist
1. Write what decides the next step: you, code or the model.
2. Try one request with good context before building a chain; try a chain before an agent.
3. List which steps are messy input, validation, decision.
4. Check the task against: repetitive, defined, verifiable; worst outcome, reversible, checkable.
5. Record the cost of a trial run before repeated use.

## Common mistakes
- Calling a fixed script an agent and then expecting it to adapt.
- Giving an open loop a task whose steps were known all along.
- Scaling to a large batch without a cost trial.
- Assuming skills and settings follow you to another interface.

## When NOT to apply
- A one-off exploratory task with low stakes, where a quick agent run is cheaper than designing a pipeline.
- Work whose outcome is a decision for a human anyway; keep the model to preparation.
