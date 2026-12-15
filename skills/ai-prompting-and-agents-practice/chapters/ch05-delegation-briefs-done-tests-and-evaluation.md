# Chapter 5: Delegation Briefs, Done-Tests and Evaluation

## Purpose
Handing work to an agent is a management act: you write the brief, define what "done" means, approve the plan, and judge the result. This chapter covers how to write a brief that does not cause wasted searching, how to make completion checkable, how to chain steps with checks, and how to evaluate an agent honestly. Evidence labels: **primary-source**, **platform-statement**, **practitioner**, **general**.

## 5.1 A prompt for an agent is a job brief
- **Principle**: Specific instructions name the goal, the location of the inputs, the output format, the end condition and what not to do. Vague requests cause broad, wasteful searching, duplicated work or gaps.
- **How it works**: An agent explores until it believes it is finished. With no stated sources it searches widely; with no end condition it decides for itself when to stop. A good brief states: role and goal; the inputs and where they are; the tools available and when to use each; the output shape; when to stop; what to do when data is missing.
- **Moves**: Write the five fields plus a "done when" line. Example shape: read yesterday's mails in one folder, classify each, write a table, send nothing, done when the row count matches the number of mails. Name the sources to read and the prohibitions (such as sending anything). Reusable briefs can follow four roles: an **analyst** who reads a source and returns a table, a **sorter** who classifies and proposes actions without executing them, a **writer** who drafts for approval, and a **checker** who compares two inputs and reports differences. Keep each role's brief in a reusable file.
- **Evidence**: platform-statement (specific prompts); primary-source (one multi-agent research report found vague instructions led to duplicated work); general (the four roles are a teaching proposal).
- **Trade-off**: Writing the brief costs minutes; an underspecified one costs a run.
- **Does not hold when**: The goal is exploratory by design; then state the exploration budget instead of an output shape.

## 5.2 Define "done" before starting
- **Principle**: Define "done" as a list of verifiable conditions before starting. Without a check that returns pass or fail, the agent decides it is finished and the person becomes the test.
- **How it works**: A check the agent can run (a test, an exit code, a comparison with an example output, a count) lets it catch many of its own errors before a person does. Ask for evidence of completion, the command run and its result, rather than a general statement that all is fine. An agent works poorly when it cannot read the information it needs or when it declares finish with no way to check.
- **Moves**: Write the list before launching, for example a fixed number of sourced items, independent sources for each insight, a source for every number, missing data declared. Give the list to the agent as its final check. For office work a check can be as simple as "the file has as many rows as yesterday's emails". For an autonomous run, write the completion condition as something the visible output can demonstrate (a test command exiting with code zero, a rendered file that can be inspected), because an evaluator judges only what the transcript shows, and add a turn limit. Replace "improve the flow" with a check that can pass or fail; vague goals make an agent loop and consume budget.
- **Evidence**: platform-statement (best-practice guidance; evaluator sees only the transcript); practitioner (vague goals loop).
- **Trade-off**: Writing checks up front takes effort and sometimes reveals that the task is not checkable.
- **Does not hold when**: The outcome is judged by taste; then a person is the check, and the agent only prepares.

## 5.3 Every run ends in one of four ways
- **Principle**: An agent run should end in done, blocked, budget exhausted or handover to a person.
- **Moves**: Keep the done-test in a document outside the prompt, and ideally have a separate checker, not the agent that did the work, run it. Set checkpoints where the agent must ask for confirmation, and a stop condition for being blocked or after a maximum number of iterations. Stop a run that heads the wrong way instead of letting it consume budget.
- **Evidence**: practitioner (framework on stop conditions, not measured); primary-source (agents need feedback and stop conditions).
- **Trade-off**: Hard limits can cut off a run that was nearly finished; set them from a trial run.
- **Does not hold when**: A person is watching the run live and can interrupt.

## 5.4 Specify first, plan second, execute third
- **Principle**: When a task has several valid paths, let the assistant ask structured multiple-choice questions instead of guessing, and treat the answers as the specification. Then approve a written plan before any step runs.
- **How it works**: The interview covers the undefined parts: limits, exclusions, edge cases, market, segments, competitors, time horizon, allowed sources. Answers are saved as a specification file; execution then starts in a clean session that uses the file as the definition of done. A plan-only mode makes the agent describe its steps and wait for approval; read the plan as a work estimate (scope, what it will touch, what checks it will run).
- **Moves**: Order: launch, answer questions, approve the plan, execute in phases. Changes before execution are cheap; changes after are costly. When an assistant drafts a requirements or specification document, every gap is filled with its own assumptions, so the owner makes the decisions.
- **Evidence**: platform-statement (interview and plan modes; some agents inside a task cannot use the question feature); general (cost reasoning not measured).
- **Trade-off**: Extra turns against rework.
- **Does not hold when**: The task is small; a plan is overhead.

## 5.5 Chain steps and check between them
- **Principle**: A multi-step task can be split into sequential calls where each step processes the previous output and programmatic checks run in between; this trades latency for accuracy.
- **How it works**: Example order: clean the transcript, extract facts, map to a fixed structure, generate the file, check. Another: extraction into a table, a calculation check, pattern analysis, interpretation, drafting. Analysing a set of results works in two steps: classify each result (type, intent, angle) with a check, then synthesise.
- **Moves**: Put a check after each step that can be verified automatically. Self-correction works best as separate calls: draft, check the draft against explicit criteria, then refine, so each output can be logged, evaluated or redirected. A failed check should fail the run loudly (ch09), not let later steps run on bad data. Current models handle much multi-step reasoning internally, so explicit chaining is a choice, most useful when you want to inspect intermediate outputs or impose a fixed pipeline.
- **Evidence**: primary-source (agent-design guide; benefit depends on how well the task breaks down); platform-statement (chaining is optional).
- **Trade-off**: More latency and more calls against accuracy and inspectability.
- **Does not hold when**: The task does not decompose cleanly; chaining adds hand-off errors.

## 5.6 The worker should not be the only judge
- **Principle**: The agent that does the work should not be the only judge of its results; a separate evaluator, or a person, checks them.
- **How it works**: A separate model or person scores outputs against a rubric (accuracy, completeness, source quality). An automatic judge is useful for a first pass only if it is checked against human scores on a sample; a person keeps the final decision. For stateful processes, judge the final state rather than every step. A generate-then-critique loop works when the criteria are clear. Give the evaluator read-only access and a fixed checklist.
- **Moves**: Compare the judge's scores with human scores on a sample before trusting it. Review a periodic sample by hand: human reviewers have found problems automated checks missed, such as an agent preferring low-quality, search-optimised pages over authoritative sources.
- **Evidence**: primary-source (one multi-agent research system; the pattern is also described in a vendor guide).
- **Trade-off**: A second judge adds cost and its own errors.
- **Does not hold when**: The criteria cannot be written down; a judge then adds a confident opinion, not a measurement.

## 5.7 Evaluate on realistic cases, judge outcomes, watch for gaming
- **Principle**: Evaluate an agent on a small set of representative requests, judging final states rather than exact paths, because valid runs can differ widely. An agent optimises the signal it is judged on.
- **How it works**: Build a test set from real requests; about twenty is an orientation figure from one report. Score the end state. Changes to a multi-step agent should be judged against the same set, on outcomes rather than the path taken. A metric that counts activity (items processed, pages read) can be gamed; define success as the decision the output must support.
- **Moves**: Before relying on any workflow that summarises or extracts, test it on a few past cases whose outcome is known and count the cases where meaning changed even though the output read well. Judge a delegated routine after a trial week by time saved, errors and corrections.
- **Evidence**: primary-source (test-set count and end-state judging from one research system); practitioner (gaming; five-case suggestion from one community testimony).
- **Trade-off**: Building a test set costs time and goes stale as the work changes.
- **Does not hold when**: There are no past cases; collect a few before scaling.

## 5.8 Research agents, plan scope and self-review rounds
- **Principle**: Research with an agent needs a definition of a good answer, verification across several sources and a record of hypotheses and confidence kept in a notes file; plans are cheapest to approve when they are specific.
- **How it works**: Left alone, a research agent stops when it believes it has enough. A notes file the agent updates as it works doubles as a state file (ch03) and shows how the answer was reached. Planning suits larger features, investigations, comparisons of approaches and the design of data structures; a planning request that names files or functions keeps its cost predictable. Mode names and cost per message differ between tools.
- **Moves**: Ask for competing hypotheses and a confidence level per claim, for primary sources preferred, and for the date and origin of each figure. Define the good answer before launching (number of sourced items, independent sources per conclusion; 5.2). Sample outputs by hand: one vendor found its agents preferring low-quality, search-optimised pages over authoritative ones, which only human testing caught (a finding from its own system). Run self-review as separate calls (draft, review against explicit criteria, revise), cap the rounds at two or three, and place a human approval point where an error is costly; the cap and the approval point are general practice, not platform rules. After two or three failed attempts at the same fix, stop retrying, switch to planning and investigate the cause.
- **Evidence**: platform-statement (research practice, planning); general (round cap).
- **Trade-off**: Notes and review rounds add cost and turns.
- **Does not hold when**: A narrow factual lookup where one source is enough.

## Practical checklist
1. Brief: goal, inputs and location, tools, output format, stop condition, prohibitions, missing-data rule.
2. Done = a pass/fail list written before launch; the evidence is a command or a rendered output.
3. Specification, then approved plan, then execution.
4. Check after each chained step; fail loudly.
5. A separate evaluator or a person judges; sample by hand.
6. Test set of real cases; judge end states.

## Common mistakes
- "Improve it" as a goal.
- Letting the agent decide when it is finished.
- Trusting a judge never compared with human scores.
- Counting activity instead of the decision the output supports.

## When NOT to apply
- A single low-risk request answered in one pass.
- Creative work judged by taste alone; checklists help only for the checkable parts.
