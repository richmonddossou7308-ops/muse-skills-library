# Chapter 6: Subagents, Parallel Work and Cost

## Purpose
A subagent is a worker that starts with a clean context, does bulky work in isolation and returns a summary. Used well it keeps the main session readable; used carelessly it multiplies cost and supervision load. This chapter covers when to delegate to subagents, how to brief them, how many to run and how to keep their output usable. Evidence labels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**.

## 6.1 What a subagent is and why it needs a complete brief
- **Principle**: A subagent starts with an empty context, cannot see the main conversation, and returns only a summary, so its brief must contain everything it needs.
- **How it works**: Discarded attempts and long intermediate output (searches, logs) stay inside the subagent, so the main conversation stays readable. The price is that nothing the subagent needs is implicit.
- **Moves**: Put in each brief the objective, the files or sources it may use, the constraints, the output format and what to return, plus guidance on tools. Tell it to write "not found" for missing data instead of inventing a value. Vague instructions lead to duplicated or missing work.
- **Evidence**: platform-statement (behaviour); primary-source (one multi-agent research report on vague instructions).
- **Trade-off**: A long brief against a worker that works blind.
- **Does not hold when**: The task needs the whole conversation to be understood; do it in the main session.

## 6.2 Definitions, descriptions and models
- **Principle**: A subagent definition needs a name and description, may restrict its tools and choose a model, and the body of the file is its system prompt. The description decides when the main agent delegates, and descriptions use context, so keep them short and specific.
- **Moves**: Give a read-only research subagent only read tools. Use a cheaper model for collection and cataloguing and a stronger one for the final synthesis or coordination; simple subagents can use a small model. Write a short description that names the task it performs.
- **Evidence**: platform-statement (field names and model options are platform specifics).
- **Trade-off**: Restricted tools reduce risk but may block a step the agent legitimately needs.
- **Does not hold when**: The platform's definition format differs; adapt the principle, not the field names.

## 6.3 Match the number of subagents to the question
- **Principle**: Subagents multiply cost, so use one agent for a simple fact, a few for a direct comparison, and more only for work that splits into independent parts.
- **How it works**: One primary-source research report gives orientation figures: a simple fact needs about three to ten tool calls; a direct comparison two to four subagents; early versions of that system were reported to launch dozens of subagents for trivial questions. Without explicit effort rules, simple requests can spawn too many. Each subagent also needs an iteration limit, a fallback for errors and batches with delays that respect rate limits; without a limit a slow site can keep a subagent working indefinitely.
- **Moves**: Write effort rules into the coordinating instructions: how many workers for which kind of question. Parallel agents pay off mainly for high-value, parallelisable work; for tasks that need shared context, one agent is usually better. Avoid multi-agent setups for tightly interdependent work. One practitioner suggests cheap models for low-risk work and a stronger model as coordinator.
- **Evidence**: primary-source (orientation figures, one system); vendor-benchmark (cost ratios of a vendor's own system, not independent).
- **Trade-off**: Breadth and speed against tokens and supervision.
- **Does not hold when**: The numbers depend on your system and budget; measure your own.

## 6.4 A coordinator, independent directions and sourced claims
- **Principle**: Multi-agent research works when a main agent plans, delegates separate directions to subagents that return condensed results, and a separate step links each claim to its source before delivery.
- **Moves**: Give every claim a source and a date in the output. Use subagents for reading many items and bring back summaries. Split creative work into specialised roles (one proposes concepts, one writes prompts from a style guide, one evaluates outputs against a checklist without changing them) and test whether the roles actually improve results.
- **Evidence**: primary-source (one multi-agent research report); general (creative role split is a proposal).
- **Trade-off**: A claim-to-source pass adds a step and cost.
- **Does not hold when**: The question is narrow; one agent suffices.

## 6.5 Parallel work loads the supervisor
- **Principle**: Parallel work multiplies the load on the person supervising it. Keep simultaneous jobs few and each clearly bounded.
- **How it works**: Review attention is the scarce resource. Practitioners report different limits, from about three to about five simultaneous sessions; this is observed practice, not a measured or technical limit.
- **Moves**: Keep one list with each job's name, goal, status, expected result and where it is saved. Use one job per client with the same delivery format. Review one job at a time, starting with the most critical. Parallel workers should return only structured results (a table row, a fixed list of fields) so the main conversation receives compact, comparable answers; compare in one place before deciding.
- **Evidence**: practitioner (reported experience, not measured).
- **Trade-off**: Throughput against review quality.
- **Does not hold when**: Jobs are fully independent and cheap to discard.

## 6.6 Model and cost levers
- **Principle**: Cost is controlled by checking usage per skill, subagent and connector, running few and bounded workers, and using the cheapest model that does the job.
- **Moves**: Review usage on a schedule and check the heaviest scheduled runs. Keep background check-ins few, because each resends full context. Route easy requests to a small, inexpensive model and hard ones to a more capable one; routing keeps cost under control without weakening the hard cases. Mark costly batch workflows so they cannot start on their own (ch04).
- **Evidence**: platform-statement (cost practices); primary-source (figures in ch01 section 1.6).
- **Trade-off**: Monitoring itself has a cost.
- **Does not hold when**: Tool pricing or limits changed; re-check.

## 6.7 Limits of parallel subagents
- **Principle**: Each subagent uses its own tokens, so parallel subagents multiply cost; for simple tasks they are not faster, and a few targeted ones beat many.
- **How it works**: One platform's documentation gives an example: five parallel subagents cost about five times one. A subagent cannot start other subagents. Subagents that edit the same files can conflict. Vendor figures of about four times the tokens of a chat for one agent and about fifteen times for a multi-agent system apply to that vendor's own systems (vendor-benchmark; ch01 section 1.6).
- **Moves**: Start with two or three subagents, each with a complete brief (goal, inputs, output format, tools, boundaries), because a subagent starts with a clean context. Give each its own files or run them in sequence. Describe each subagent so the orchestrator knows when to delegate to it, keep retrieval and writes deterministic, state the expected depth per type of request and a maximum number of tool calls, and check whether one agent is enough before adding several. Tasks with many dependencies gain little from subagents.
- **Evidence**: platform-statement (example, nesting); vendor-benchmark (multipliers); primary-source (effort rules, independence).
- **Risk**: Parallel subagents writing the same files. Safe alternative: separate files per subagent, or run them in sequence.
- **Trade-off**: Speed on independent parts against tokens and supervision.
- **Does not hold when**: The numbers depend on your system; measure your own.

## Practical checklist
1. Brief with goal, inputs, constraints, output format, "not found" rule.
2. Number of workers set by the question: one, a few, many only if independent.
3. Iteration limit and error fallback per worker.
4. Structured returns; claims carry sources and dates.
5. Few simultaneous jobs, one status list.

## Common mistakes
- Assuming the subagent has seen the conversation.
- Many workers for a simple fact.
- Long free-form outputs returned to the main session.
- No limit on a worker that can keep browsing.

## When NOT to apply
- Tasks that need shared context throughout.
- Quick lookups where the brief costs more than the answer.
