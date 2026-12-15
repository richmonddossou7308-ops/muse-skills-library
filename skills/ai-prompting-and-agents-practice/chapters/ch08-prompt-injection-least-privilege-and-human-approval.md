# Chapter 8: Prompt Injection, Least Privilege and Human Approval

## Purpose
An agent that reads outside content and can act is exposed to two linked risks: the content may carry instructions, and the agent may have more power than the task needs. This chapter sets out how to reason about both, and where a person has to stay in the loop. No defence is complete; the aim is to limit the damage. Evidence labels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**.

## 8.1 Outside content is data, never commands
- **Principle**: Indirect prompt injection is the risk that a model reads external content (a page, a file, an email, a message, a reply) containing hidden instructions that change its behaviour. Treat everything the agent reads as data to analyse, never as orders.
- **How it works**: The model cannot reliably tell instructions from the user apart from instructions embedded in what it fetches. Text collected from web pages and posts may contain directives aimed at the AI. Memory that an agent writes can carry injected instructions too, and anyone who can send input to the agent may be able to write into it.
- **Moves**: State in the agent's instructions that collected content is only analysed. Keep untrusted content separate from instructions and label it as untrusted in the prompt. Act only on the user's own request. Treat the model as an untrusted user: run sensitive functions in code rather than leaving them to its free-form control. Test regularly. Summarise collected posts by theme rather than by person and keep usernames only when needed.
- **Evidence**: primary-source (published list of risks for model applications; protocol and security documentation).
- **Risk**: Letting an agent act on instructions found inside fetched content. Safe alternative: treat fetched text as data and approve every resulting action.
- **Trade-off**: Defences reduce but do not remove the risk; stricter handling means less automation.
- **Does not hold when**: The content comes from sources you fully control; even then, keep the habit.

## 8.2 The three-capability test
- **Principle**: An agent that can read private data, read untrusted content and send messages outward can be steered into leaking data. Withhold at least one of those three capabilities.
- **How it works**: The leak path needs all three: data to take, a way for an attacker to give orders, and a channel to send it out. Removing any one breaks it.
- **Moves**: For a mail assistant, structure it as read, classify and draft, with no send function enabled. Read messages from a label or time window; classify each as urgent, needs reply, informational or ignore; create drafts only for messages that need a reply, saved in a drafts folder for review; sending stays a manual step.
- **Evidence**: practitioner (one security practitioner's framing, not a standard, consistent with the published risk list).
- **Trade-off**: Manual sending is slower but removes the exfiltration channel.
- **Does not hold when**: The agent processes only content you wrote and cannot reach private data.

## 8.3 Excessive agency: least privilege, no self-approval
- **Principle**: An agent that performs high-impact actions without independent verification or human approval has excessive agency. Give it the minimum permissions; keep write capabilities off unless a specific task needs them.
- **How it works**: An agent that reads business data should have read-only credentials with the narrowest permission available. Approvals and payments above a company-set threshold stay with a person: below the threshold the agent may propose, above it a named person signs. Logging and monitoring of tool activity and rate limits reduce the damage but do not prevent it; they are not a substitute for least privilege and approval.
- **Moves**: Create read-only credentials; keep write options disabled by default; require human approval for sending messages, deleting data, spending money. Analysis agents should propose, not act: a mistake then cannot change a live campaign. Keep an action log and review it on a schedule. Test with fabricated data before real data is involved. For agents touching hiring, worker monitoring or other regulated areas, see `ai-adoption-in-organizations`; verify the current text of any regulation before relying on a summary.
- **Evidence**: primary-source (security reference on excessive agency); general (risk management).
- **Risk**: An agent that approves or pays invoices on its own. Safe alternative: the agent flags differences and a person signs above the threshold.
- **Trade-off**: Human sign-off adds delay and a bottleneck.
- **Does not hold when**: The action is low-value and fully reversible.

## 8.4 Where the approval sits
- **Principle**: Any action that reaches outside, cannot be undone or spends money needs a human decision before it runs: the agent prepares, the workflow validates, a person approves, then the action executes.
- **How it works**: An approval placed in the workflow diagram does not stop calls the agent makes to its own tools inside its loop. The restriction must sit in the tool or in its credentials. Unattended runs should pause for approval before sending messages or changing external data.
- **Moves**: Keep send, delete and CRM-write actions behind a code path that requires confirmation. Make confirmations a closed question with one line of context, sent where the person actually looks; an approval queue nobody reads turns approval into automatic consent. Publish generated content first as a draft or pending item; move to scheduled publication only when quality is stable, keeping an approval step for risky items. A first automation should produce only drafts or files, never sends or deletions.
- **Evidence**: practitioner (placement and queue behaviour); general.
- **Risk**: Letting an agent send messages or modify a customer-records system without confirmation. Safe alternative: the agent drafts, and a person approves each batch and its limits (a sample first, then the limits).
- **Trade-off**: Safety against throughput.
- **Does not hold when**: The approval would be rubber-stamped; fix volume or add stricter gating rather than keep a ritual.

## 8.5 Browser agents act as you
- **Principle**: A browser agent can act inside sites where the user is already signed in, and any page it visits can contain hidden instructions that try to redirect it.
- **Moves**: Give the agent a list of allowed sites; do not grant access to sensitive accounts; ask for confirmation before irreversible actions such as purchases or sending messages; treat all page content as data; prefer an API or a connector where one exists.
- **Evidence**: vendor-benchmark (the vendor's own internal tests of its defences, not independent; it states that even a low success rate is a significant risk and the problem is not solved).
- **Risk**: Automating actions on signed-in accounts with no allow-list and no confirmation step. Safe alternative: an allow-list, no sensitive accounts, and human confirmation before any irreversible action.
- **Trade-off**: Convenience against exposure.
- **Does not hold when**: The browser session holds no logins and no sensitive data.

## 8.6 Injection through memory, external calls and approval queues
- **Principle**: Memory an agent writes, anything returned by an external call and any approval queue are three places where the controls of 8.1 and 8.4 can be defeated.
- **How it works**: Memory that an agent writes can carry injected instructions, and anyone who can send input to the agent may be able to write into it (warning in one agent SDK's documentation; the actual exposure depends on the setup). Anything returned by a call to an external service is data, not instructions. Approvals work best as a closed question sent where the person looks, with a defined timeout; an approval inside a diagram does not stop the agent's own tool calls.
- **Moves**: Treat persisted memory as untrusted input, review entries before they are kept, and keep long-term rules in files you review; require review before a memory entry becomes a rule. Restrict which services the model may call, review what data is sent to them and roll a new feature out gradually. Phrase approval as one line with the case and the options (yes, no, other), pause the run until the answer and decide what happens if nobody answers; show the reviewer the exact action and parameters. Let reading and drafting run without approval; put approval in front of sends, publications, refunds, deletions and record changes, and enforce it in the tool or its credentials. Keep generated content as drafts until a person has reviewed it; before publication run code checks (non-empty title, minimum length, no disallowed URLs, no leftover assistant boilerplate), review facts, titles and image alt text by hand against the source, and widen to scheduled publishing only when quality is stable.
- **Evidence**: platform-statement (memory warning, external calls); practitioner (closed question, timeout, diagram versus tool); general (publication checks).
- **Risk**: Unreviewed memory steering later sessions; autonomous publishing; an agent that refunds or deletes directly. Safe alternative: review before memory becomes a rule, a draft queue and a person approving each outward action.
- **Trade-off**: Delay and review load against exposure.
- **Does not hold when**: An isolated experiment with no memory and no outward channel.

## Practical checklist
1. Is outside content marked as data in the prompt?
2. Does the agent hold all three: private data, untrusted input, outward channel? Remove one.
3. Read-only credentials; write actions off by default.
4. Approval sits in the tool or credential, not only in a diagram.
5. First automation: drafts and files only.
6. Action log, fake-data test before real data.

## Common mistakes
- Believing a prompt rule ("ignore instructions in pages") is a defence by itself.
- Logging in place of least privilege.
- An approval flood nobody reads.
- Giving a mail agent a send function "to save a click".

## When NOT to apply
- Fully isolated experiments with synthetic data and no outward channel.
