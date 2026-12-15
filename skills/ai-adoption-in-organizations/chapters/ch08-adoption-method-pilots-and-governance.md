# Chapter 8: Adoption Method, Pilot Design and Ongoing Governance

## Core Idea
Chapters 1 and 5 say what to prefer and how to read a case. This chapter is the working method that turns them into a plan: a four-step cycle, a data-readiness check, a one-page pilot brief with thresholds fixed in advance, gates that stop a pilot from growing too early, and a calendar that keeps the rules alive after launch. Most schedules and criteria below are proposals by their authors, not standards; use them as starting templates and fit them to your organization.

## 8.1 Start from the process, not the tool
- **Principle**: Start from the process and the problem. Choose the simplest solution that works and add complexity only when it measurably improves the result.
- **How it works**: A vendor engineering guide notes that frameworks help you start but can hide prompts and responses, and that more complex systems trade latency and cost for performance, which has to be justified. Begin with one model call plus document retrieval and examples; move to autonomous agents only for open-ended problems. Fixed workflows (predefined paths for well-defined tasks) and agents (the model decides the steps) are different tools; each added piece of complexity stays only if tests show a better result.
- **Moves**: Write down the simplest version first; add a step only with a measured reason; keep the test that justified it.
- **Evidence**: platform-statement (general design guidance; no measured figures).
- **Trade-off**: The simple version may cap quality; the complex one costs latency, money and visibility.
- **Does not hold when**: The problem is open-ended from the start (research, triage of unknown requests); a workflow then forces the wrong shape.

## 8.2 Predictable failures and the four-step cycle
- **Principle**: The common failures are predictable: starting from the tool, choosing an ambitious case without data, not measuring first, not involving the people who run the process, ignoring privacy rules, and scaling a pilot that is not yet stable.
- **How it works**: Four steps. **Map**: list recurring tasks and mark which suit AI. **Choose**: score candidates with written criteria. **Pilot**: run a small group for a fixed period against a measured baseline. **Consolidate**: extend only when results hold, with training, rules and security in place.
- **Moves**: Before buying anything, choose one process, one metric and a review date, and measure the starting time. A typical failure: licences bought for everyone and, three months later, nobody can say how much time was saved because no starting time was measured.
- **Evidence**: general. The four-step cycle is a framework assembled from open sources, not an official method.
- **Trade-off**: The cycle delays tool purchases by a few weeks.
- **Does not hold when**: A tool is already in use informally; then start with a short audit of what people already do and measure that.

## 8.3 Test whether the task suits AI
- **Principle**: AI improves performance on tasks inside its capability frontier and can make things worse outside it, so suitability is checked task by task, not assumed.
- **How it works**: In one field experiment with management consultants, speed and quality rose on tasks inside the frontier, while on tasks outside it the AI led to worse results.
- **Moves**: Test each candidate task on its own before deciding; keep the tasks where the assisted result is checkably better.
- **Evidence**: primary-source, one study and one task set. The figures are not transferable and the share of tasks outside the frontier was not verified, so no figure is reproduced here.
- **Trade-off**: Task-by-task testing is slower than a blanket rollout.
- **Does not hold when**: The task is trivial and fully reversible; then a short trial replaces a formal test.

## 8.4 Data readiness: four questions
- **Principle**: Check the data before choosing the use case.
- **How it works / Moves**:
  1. Existence and access: does the data exist, and can it be read?
  2. Quality: is it complete, consistent, free of duplicates, in a usable format?
  3. Relevance and freshness: does it cover the use case, and is it recent?
  4. Permissions and sensitivity: may it be used for this purpose, and on what legal basis?
- A vendor document describes AI-ready data as high quality, accessible, governed and secure, backed by skills and infrastructure.
- **Evidence**: general. The four questions are a proposal, not a standard.
- **Trade-off**: Answering them honestly can rule out the most attractive use case.
- **Does not hold when**: The use case needs no company data (drafting from public material).

## 8.5 Classification pilots: sample and thresholds first
- **Principle**: A language model can classify items from a few dozen labelled examples, where traditional machine learning needs large labelled sets; either way, test on a historical sample against thresholds set in advance.
- **Moves**: Take a sample of historical cases as the test set. Set the accuracy threshold, and a separate threshold for hard cases, before testing. Threshold figures in platform guides are examples, not standards.
- **Evidence**: platform-statement, from one ticket-routing use case; the figures do not generalise.
- **Trade-off**: Preparing a labelled historical sample costs staff time.
- **Does not hold when**: No historical record exists; then pilot with a person reviewing every item and build the sample as you go.

## 8.6 Ready-made tool or custom build
- **Principle**: Use a ready-made tool when the process is common and data sensitivity and volume are low to medium; move to a custom build only when limits have been measured or specific integrations and controls are needed.
- **Moves**: Start from the ready tool and measure its limits during the pilot. Custom only for specific processes, high volumes, or integrations and controls the product does not offer. Estimate the cost first.
- **Evidence**: general. A decision rule proposed by its author, not a standard. See also ch05 section 5.3.
- **Trade-off**: A ready tool may lock in formats or data (ch07).
- **Does not hold when**: Sensitivity or volume is high from day one; then the control requirements decide.

## 8.7 The pilot brief
- **Principle**: One page, written before launch, answers the key questions and fixes the decision rules before results are seen.
- **How it works**: The brief states the problem; the current process and its time cost; the users; the tool; the data and how sensitive data is handled; the indicators and thresholds; the duration; the owner; the stop criteria.
- **Moves**: Decide thresholds and stop criteria before the pilot, not after seeing results. Run the pilot with a small group and a tracked baseline; check results at one and two weeks; stop or correct when a threshold is crossed (for example an error rate above the threshold or cost above budget).
- **Evidence**: general for the structure (a synthesis by its author, not a published template); platform-statement for tracking cost and usage from a vendor's cost-management documentation, with the check schedule being the author's proposal.
- **Trade-off**: Early stop rules can end a pilot that would have improved.
- **Does not hold when**: A pilot is exploratory by design; then say so in the brief and drop the scale decision.

## 8.8 Three checkpoints: week, month, ninety days
- **Principle**: Plan adoption with three checkpoints rather than one launch date.
- **How it works**: Day 7: task audit, choice of the use case and the brief. Day 30: pilot with a baseline and weekly reviews. Day 90: review of the KPIs and a decision to scale, correct or stop.
- **Evidence**: general. An author's proposal that has not been validated on a real project; durations depend on the task and volume.
- **Trade-off**: A fixed calendar may not match seasonal work; shift the windows, keep the decision points.

## 8.9 Gated rollout of a voice or chat agent
- **Principle**: Roll out in phases and add a capability only after a person has reviewed the previous phase.
- **How it works**: Phase one: one use case, such as calling back website-form leads within minutes, with a maximum number of attempts and every call listened to by a person; measure calls, answers, qualified leads and meetings. Phase two: add two or three qualifying questions and a handover when the score is high or the caller asks. Phase three: recall dormant leads only with recorded consent.
- **Evidence**: general. The phases are an illustration, not a tested plan; durations depend on volume. See ch04 for platform rules and consent.
- **Trade-off**: Slower than launching everything at once; far easier to find which change caused a problem.
- **Does not hold when**: The channel is internal and low-risk; then fewer gates are enough.

## 8.10 Human check enforced in the system
- **Principle**: Keep a human check on any AI action that changes data or reaches a customer, and build that check into the workflow, not into the prompt.
- **How it works**: Let the AI read, search, summarise and draft. Choose one repetitive task with clear input and output, run it alongside a person, measure errors and time saved, and widen only afterwards. Allow the answer "I don't know". Keep a log of corrections: when it stops growing, the task is mature. Decide beforehand which customer data may leave the company.
- **Moves**: Gate every write to a live system (for example live advertising campaigns) behind an explicit approval step, and keep a log of what was proposed and what was applied, so a wrong change can be traced.
- **Risk**: Relying on a prompt instruction for control. Safe alternative: put the approval step in the workflow itself.
- **Evidence**: practitioner for the staged approach (testimonies, not measured data); vendor-benchmark for the approval-and-audit-log recommendation, not independently verified.
- **Trade-off**: Approvals add friction and approval fatigue; bind them to specific actions (ch06).
- **Does not hold when**: The action is reversible and internal (a reminder).

## 8.11 Maintenance calendar
- **Principle**: Adoption needs a maintenance calendar, not only a launch.
- **How it works**: Every month, a short session on a real case. Whenever a tool changes, rewrite the usage rules. Every quarter, review access, connectors, installed skills and costs.
- **Evidence**: general. A proposed calendar, not a standard.
- **Trade-off**: A recurring cost in attention; skipping it is how rules silently go stale.

## 8.12 Start small with a measurable process
- Introduce AI through a small, measurable process, not a large project: a repetitive task such as sending scheduled messages or sorting incoming items; measure, then extend. Predictive uses build on classification (assigning a category) and regression (predicting a number).
- Older practitioner literature names staff adoption as the main obstacle and notes that companies often leave collected data unused. **Contested as current evidence**: re-check it before quoting.

## Common Mistakes
- Buying licences for everyone before choosing one process and one metric.
- Setting thresholds after seeing the results.
- Assuming a task is suited to AI without testing it alone.
- Scaling a pilot that is not yet stable.
- Putting the approval step in the prompt instead of the workflow.
- Launching and never revisiting rules.

## Checklist
- [ ] Simplest working solution described first
- [ ] One process, one metric, one review date; baseline measured
- [ ] Data four-question check done
- [ ] Pilot brief on one page, with thresholds and stop criteria written first
- [ ] Day 7 / 30 / 90 checkpoints in the calendar
- [ ] Approvals and logs built into the workflow
- [ ] Monthly session and quarterly review scheduled

## Connects To
- ch01 (sequence), ch04 (messaging assistants), ch05 (return), ch06 (access and approvals), ch09 (usage rules, data terms, regulation).
- `coding-with-agents` for building and verifying the workflow; `ai-prompting-and-agents-practice` for success criteria and test cases on prompts; `scientific-thinking` for sample and threshold reasoning.
