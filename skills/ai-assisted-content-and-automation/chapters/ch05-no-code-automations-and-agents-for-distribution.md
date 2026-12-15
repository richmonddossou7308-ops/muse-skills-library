# Chapter 5: No-Code Automations and Agents for Publishing and Distribution

## Core Idea
Automate **fixed steps with a workflow tool and call a model at named points**; use an agent only where the path varies and a mistake is cheap. Every automation needs a queue, a state, an error path, an approval gate, a spend cap and a way to see what really happened. The aim is to remove typing and waiting, not judgment.

## 5.1 Workflow or agent
- **Principle**: A workflow has fixed steps and branches: predictable, debuggable, cheaper. An agent plans at run time with tools and memory: flexible, slower, costlier, less predictable.
- **Decision rule**: Repeatable and low-risk -> workflow. Variable, many cases, tolerant of error -> agent with guardrails. They combine well: an agent as one node inside a workflow.
- **Position**: Use a dedicated orchestration tool for schedules, logs and permissions, and use a coding assistant to build and fix the flows; a chat agent that publishes directly is a demonstration, not a production design.
- **Evidence**: Practitioner. Build and test mechanics: `coding-with-agents` ch09-ch10.

## 5.2 The standard building blocks
Trigger -> source -> model call -> approval -> publish -> log.
- **Queue in a shared table**: columns for title, media link, caption and status. The flow takes one "ready" row at a time, uploads, publishes, and writes "posted". The person who sets "ready" is the approval.
- **Curator instead of feed**: you choose the items and paste the link; a feed that republishes everything publishes noise (and raises rights issues, ch08).
- **Spreadsheet functions that call a model** (classify, extract, rewrite, translate, tag, draft titles and descriptions in bulk): try on about twenty rows, check, then extend; work in blocks to avoid rate limits and surprise cost when a formula is dragged down.
- **Email and chat assistants**: export past questions and answers, keep the answers in a knowledge file, improve it whenever an answer is weak, create **drafts** in the mailbox, test on old messages before real recipients. Keep answers short with exact links.

## 5.3 Asynchronous generation
- **Principle**: Image, voice and video generation take time. Pattern: create the job (get an id and a "queued" state), wait, read the result by id, then continue.
- **Moves**: Choose the wait by output type; poll with wait -> check status -> branch; if not ready, loop back with a **cap on attempts**; read the API's status values from its reference. Do not make a chat agent wait: move the waiting and the publishing to a following workflow.
- **Does not hold when**: The service offers a completion callback; use it instead of polling.

## 5.4 Errors, retries, formats
- Use retry with a pause for transient failures; add a separate error branch that logs and notifies; keep success and failure paths distinct. A credentials error is the most common cause of a failed run.
- Model output is not always valid structured data: one failure in twenty will break an unprotected flow. Validate, repair or fall back to a second model. In some tools a double quotation mark inside a prompt breaks the JSON: use single quotes.
- Check current limits (rate, size, characters) in the documentation; interface and module names change often.

## 5.5 Testing without hurting anyone
- Use a **test account**; schedule test posts far in the future or use one platform at a time; limit each run to a few items; run once, save each step, pin sample data so earlier steps are not re-run; disable unused steps; delete test posts before going live.
- Test with dummy data before connecting real accounts or customers. Do not change the prompt or the output format on the first run, before the base flow works.
- Mistakes seen in the field: a skill that published immediately instead of scheduling; a post published to the wrong place. **Always verify the calendar and the live account before approving.**

## 5.6 Platform requirements
- Typical needs: page or board identifiers, publicly reachable media addresses (test in a private window), a media file uploaded to the publishing service rather than a generator's temporary address, limits on characters and number of media per platform (rules of thumb, **verify current limits**), permissions on the business page. A public-link folder is readable by anyone with the link: use it only for material meant to be published.
- Template libraries: import, read every step, check credentials and connections before activating; never trust imported flows that carry someone's client data.

## 5.7 Autonomy in steps
- **Principle**: Raise autonomy only after evidence. Trust ladder: read only -> draft -> action in a sandbox -> real action only if low-risk and reversible. Spending, sending, deleting, publishing and changing a customer system keep a human approval.
- **Moves**: Calibrate by channel; reduce autonomy when product, audience or staff change. A scheme of "one proposed change, three options, one recommendation with risk level" speeds approvals. A default of "I will do X by time Z unless you object" is **Contested**; use it only for internal, reversible tasks.
- **Evidence**: Practitioner consensus for the ladder; percentages of autonomy quoted by individuals are illustrative.

## 5.8 Loops that earn the name
- **Principle**: A loop has a measurable target, a current state, a source of observation, a rubric, an action policy, constraints, a trail of evidence, a log of learning, and **stop criteria with human gates**. Without measurable receipts it is theatre; without a stop it runs away.
- **Moves**: Keep the **producer and the checker separate**: the checker reads an explicit goal ("tests pass, lint clean", "post matches the rubric"), not "do it well". Cap attempts. Verify the real state (logs, live page, results), not the agent's summary: agents have reported work they never did. Two agents agreeing is no guarantee. Local scheduled tasks run only while the computer is on and may expire; cloud schedules have minimum intervals and daily limits; check current terms.
- **Habits**: Review recurring jobs monthly; close a job that produced no action for several weeks; connect each job to a business result.
- **Evidence**: Practitioner; implementation detail in `coding-with-agents` ch08-ch10.

## 5.9 Reduce before you automate
- Order of work: question the requirement -> delete the step -> simplify -> speed up -> automate last. Audit repeated tasks (for example quarterly) to see where an agent helps, from your own notes and tools, **never by monitoring the screen or keystrokes of a person**.

## 5.10 Browser-driving agents
- An agent that controls a browser works inside a session where you are logged in and can do unintended things (a case: liking comments already liked). Use a separate browser profile with only the needed apps, supervise, give no access to finance or personal mail, avoid unattended use on professional networks and short-video platforms (account blocks), and let it **draft, not publish**.

## 5.11 Costs
- Use a cheap model for tests and the better one for the final output; set spend limits before production; audit models and scheduled jobs monthly; include fixed costs of third-party services (publishing keys, avatar plans, scraping, conversion) in quotes. Subscription limits and prices change; quoted figures are snapshots.

## Common Mistakes
- Wait loops without an attempt cap.
- Publishing live without test or approval.
- Changing prompts and format before the base flow runs.
- Keys left in a shared workflow (ch07).
- One huge agent with all tools; no error branch.
- Judging the system by the agent's own report.

## Checklist
- [ ] Workflow vs agent decided, with reason
- [ ] Queue with states; approval gate; one item per run during tests
- [ ] Async jobs have a wait, a cap and an error branch
- [ ] Test account, dummy data, test posts deleted
- [ ] Platform requirements and limits verified at the source
- [ ] Spend cap set; monthly job review scheduled
- [ ] Real state checked on the live account

## Connects To
- ch04 (pipeline), ch06 (generated media), ch07 (keys and permissions), ch08 (rules and over-automation).
- `coding-with-agents` ch07-ch10 for building, testing and operating agents; `ai-adoption-in-organizations` ch04 for customer, lead and staff assistants on messaging channels; `software-architecture` for boundaries and storage; `social-algorithm` for platform behaviour.
