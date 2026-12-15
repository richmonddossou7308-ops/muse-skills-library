# Chapter 8: Rollout, Migration and Delivery

## Purpose
Getting a tool, process or platform adopted is a product problem too. This chapter covers staged rollouts and platform-to-platform migration. Part 2 extends it with delivery methods (Scrum, Kanban), project planning and closure. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 8.1 Staged rollout
- **Principle**: A rollout must answer three questions first: where we want to arrive, in what order, and who decides. Build in stages: first one focused result, then use cases and teams.
- **How it works**: Sequence: define scope and strategy, design the solution and governance, build and configure, test, prepare training and go-live, then release, measure and improve. Smaller teams keep the sequence and shorten each step. Launch first with a small, representative pilot of a few typical users, kept short; after go-live assign one person to sort problems daily for a few weeks.
- **Moves**: Record new feature requests during the build and prioritise them without letting them change the initial goal; each gets a place in a later stage. Split into small milestones, each with an observable result and one number to watch. Measure a baseline before launch and move on only when the number improves (illustrative sequence: every deal gets an owner and a next date first, then lead sources use a dropdown).
- **Evidence**: platform-statement (guidance written for large enterprises; period lengths are recommendations, not research); general for the milestone method.
- **Trade-off**: Staging delays full benefit but limits damage.
- **Does not hold when**: Timings from enterprise guidance do not transfer to small teams; for very small projects the first stage may be the whole project.

## 8.2 Start with the minimum data
- **Principle**: Start with the minimum that lets work move: only the stages and fields users need to advance. In the first weeks record only the next action and its date.
- **How it works**: For every open item require an owner, a next action and a due date. Add stages and fields only when the team is comfortable with the current set, and make each field serve a decision or an organisational need; after about a month widen if the routine is stable.
- **Moves**: Ask of each new field which decision it serves.
- **Evidence**: platform-statement (guidance for teams starting out); practitioner for the one-month timing (an online-discussion testimony, a judgement).
- **Trade-off**: Thin data limits early reporting.
- **Does not hold when**: Larger organisations have reporting and compliance needs from day one.

## 8.3 Platform-to-platform migration
- **Principle**: Start with an inventory of what the current platform does (payments, member areas, email), then map every data item and URL.
- **How it works**: Phases: backup, export, test import, a pilot with a few members, switch-over, and only then closing the old platform, after verifying paid access and renewals. Export data types separately (content and video, member data, purchase history, subscriptions). Audit member data, content, billing and the video library before exporting.
- **Moves**: Tell members in advance what stays the same, what changes, the timing and what they must do, including billing.
- **Evidence**: general; practitioner for the communication advice (from a competing platform's guide; its commercial claims were excluded).
- **Trade-off**: A slow, staged migration costs double running time.
- **Does not hold when**: An active subscription does not move by itself; confirm the procedure with each platform's documentation. Where personal data is exported, data-protection rules may apply; verify the current text.

## 8.4 Delivery as building to learn
- **Principle**: Delivery turns a validated solution into a released product: take the work, organise it, build it, release it, measure it. It works best as building to learn: release often, measure the value of each release, scale gradually from a small audience, and keep the whole team responsible, not only those writing code.
- **How it works**: Discovery and delivery run in parallel as a weekly habit, not as sequential phases: while the team delivers the current sprint, discovery works on the next one or two. Treating delivery as a sequential phase drifts into waterfall.
- **Moves**: Measure the value of every release; link each to the outcome it was meant to change (ch05, 5.8). The tech lead, designer and data analyst share responsibility for shipping.
- **Evidence**: practitioner.
- **Trade-off**: Overlap needs steady communication and some rework.
- **Does not hold when**: The cadence is common practice, not a rule. Shipping features on time without measuring their value is the risk. A discovery-effort figure in a source is unverified and not used.

## 8.5 Scrum
- **Principle**: Scrum organises delivery for complex problems whose results cannot be predicted, using short fixed time-boxes with regular inspection and adaptation; it does not decide what is worth building, which is the job of discovery. Its pillars are transparency, inspection and adaptation.
- **How it works**: Three accountabilities: the Developers create the Sprint Backlog and ensure quality through the Definition of Done; the Product Owner maximises product value and manages the Product Backlog; the Scrum Master helps the team and organisation use Scrum. Sprints last at most one month, with planning, a short daily check, a review of the working result and a retrospective.
- **Moves**: Use the Product Goal, Sprint Goal and Definition of Done as the commitments for backlog, sprint and increment.
- **Evidence**: primary-source (the framework's official guide).
- **Trade-off**: Fixed cadence gives rhythm but needs work that can be sliced into a time-box.
- **Does not hold when**: Check the current version of the guide before quoting specifics.

## 8.6 Kanban and choosing a method
- **Principle**: Kanban is a strategy for optimising the flow of value through three practices: visualise and define the flow, actively manage the items, improve the flow.
- **How it works**: Four metrics: work in progress (started, not finished), throughput (items finished per period), work item age (time since start) and cycle time (start to finish). Limit WIP so new work starts only when there is capacity, which creates a pull system; the limit is a team choice.
- **Moves**: Choose the method by the type of work first, not by habit. Practitioner rule of thumb: Scrum for predictable work on a fixed cadence, Kanban for unplanned requests that arrive continuously, some find it better for maintenance.
- **Evidence**: primary-source (the framework's guide); practitioner (the rule of thumb, individual opinions).
- **Trade-off**: Flow without time-boxes gives less natural review points.
- **Does not hold when**: Both work where there is trust and communication; the rule of thumb is not a standard.

## 8.7 Software-delivery indicators
- **Principle**: A research programme defines five indicators: speed (lead time from commit to production, release frequency, time to restore after a failed release) and instability (share of releases needing immediate fixes, share of unplanned releases caused by incidents). Speed and stability are not in conflict; the best teams do well on both.
- **How it works**: Set a baseline and work on the largest bottleneck, often by reducing batch size.
- **Moves**: Track your own baseline over time.
- **Evidence**: primary-source.
- **Trade-off**: Few numbers keep attention but can hide context.
- **Does not hold when**: They are designed for software; for a content product they need adapting, and that is not verified. Using them as targets or to compare teams invites gaming.

## 8.8 Predictive, adaptive or hybrid planning
- **Principle**: Choose the approach by how stable requirements and constraints are. Fixed constraints (launch date, approved budget) guide predictive parts such as the critical path; uncertainty about what users need guides iterative parts, planned in review cycles.
- **How it works**: Stable requirements and rigid constraints point to phases run in sequence, each closing before the next; problems found early in requirements cost far less to fix than late ones. Uncertain requirements with frequent feedback point to short iterations, each ending with a working result shown to stakeholders; for design work, cycles of prototype, test and brief revision. When both apply, use a hybrid. Put the cycles into schedule and budget.
- **Moves**: State which parts of the plan are fixed and which are cycles.
- **Evidence**: general.
- **Trade-off**: Predictive plans give traceability; adaptive plans give learning.
- **Does not hold when**: Sources disagree. A historical review suggests predictive planning suits stable requirements, clear scope and traceability needs; one practitioner view holds the two cannot be mixed, another that hybrid works when change is cheap. Evidence on agile benefits is limited and inconclusive. Verify before choosing.

## 8.9 Working method, communication and tools
- **Principle**: Effectiveness (doing the right work) comes before efficiency (doing it cheaply). A regular working method matters more than the tool that runs it. A project needs one current plan and a written communication plan assigning a channel to each kind of message.
- **How it works**: Check each activity contributes to a deliverable in the work breakdown structure or reduces a risk, then choose methods and tools. Decide channels in advance (email for external parties, chat for quick questions, the work tool for official updates) and name at kickoff the single source of truth for documents and milestones. Choose a tool by the features the method needs (dependencies and timeline, board, workload, comments, reports, integrations, cost per user); a simple tool often suffices for a small team.
- **Moves**: Trial any tool on a real project for about two weeks and note unused features (rule of thumb from one community discussion). A quick win is a visible result in a short time; score candidates by minutes saved per person per week, and prioritise what removes work from people entering data before management reporting. Check estimates with users. Sort tasks by urgency and importance separately (do now, schedule, delegate, eliminate).
- **Evidence**: general; practitioner for tools and channels.
- **Trade-off**: Upfront rules cost setup time.
- **Does not hold when**: A very small team may need only a simple setup. A quick win that removes no one's work is not one.

## 8.10 Closing a project and learning from it
- **Principle**: A project is closed only when every deliverable is shown to be accepted, not when the work seems finished. Unfinished work is recorded as out of scope with a proposal for a next phase, never left as an unrecorded gap.
- **How it works**: Check three lists: deliverables in the work breakdown structure, approved requirements, accepted change requests. Each item is delivered and accepted, or a residual with an owner and a plan. Close procurement (supplies received, invoices paid, contracts ended), hand over access, reassign people and equipment. Put even small suppliers under a written agreement so disputes have a reference point. Scope decisions are approved by the sponsor.
- **Moves**: Write each lesson as a cause and a next-time action linked to a clause in the charter or plan (example: client materials arrived three weeks late, so make delivery a written condition). Run a retrospective soon after the project or phase, with a survey to the whole team and a facilitator who is not the project manager, asking what went well, badly and could improve; store results where they will be read before similar projects. Final report, in order: results against objectives; successes and failures; lessons; in-scope items incomplete with a plan; out-of-scope items with who takes them; follow-up actions; a request for stakeholder feedback.
- **Evidence**: general; practitioner for the retrospective and report template.
- **Trade-off**: Closure work costs time when attention has moved on.
- **Does not hold when**: Contractual requirements depend on each agreement; verify the current text of yours. Lessons from one project may not transfer, and over-general ones mislead. Results help only if consulted.

## 8.11 Build, buy or extend
- **Principle**: Build what differentiates your product and buy what is a commodity (email sending, data analysis, payments rarely make a product unique). Build versus buy is not binary: a bought core can be extended with a custom layer.
- **How it works**: List the needed technical capabilities and ask of each whether it creates competitive advantage. Compare options on total cost over about three years, including maintenance, updates and people, and fix a review point in advance. A technology strategy answers three questions: which capabilities, which to buy and which to build, in what order.
- **Moves**: Write one page: twelve-month business goals, capabilities needed, a build, buy or extend decision per capability with estimated total cost, main risks (single-vendor dependence, technical debt), a review date and a decision log. If keeping a half-built internal tool needs a dedicated person or takes time from the core product, buy instead.
- **Evidence**: general; practitioner for the regret observation (one CIO, not a statistic).
- **Trade-off**: Buying gives speed and dependence; building gives control and upkeep.
- **Does not hold when**: A commodity used in a differentiating way needs its own judgement; large or regulated systems need more detail than a one-page template. Architecture detail goes to `software-engineering-practice`.

## 8.12 B2B projects: approvals as milestones
- **Principle**: Business-to-business projects have more decision-makers, contracts and approvals than consumer ones, so these steps belong in the plan as milestones, not as surprises.
- **How it works**: Map the stakeholders and the approval each must give, including procurement and legal review, and schedule them as dated milestones with an owner. Keep the project charter with scope, out-of-scope items and a written change process.
- **Moves**: Ask the client at kickoff who approves what and in which order; add a buffer to the approval steps rather than to the build.
- **Evidence**: general.
- **Trade-off**: Early mapping slows the start and removes late blocks.
- **Does not hold when**: Approval times vary widely by client and cannot be assumed from one case. Contract and procurement terms depend on each agreement; verify the current text.
