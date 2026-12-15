# Chapter 11: No-Code Automation Mechanics and Messaging Flows

## Core Idea
Ch05 decides workflow versus agent and sets the guardrails. This chapter is the **mechanics underneath**: the trigger and action shape, how operations are counted, how an endpoint is trusted, how filters and branches fail on dirty data, how to debug from run history, what to automate first, how emails are parsed, and how message flows behave inside platform windows. Product names, plan limits, intervals and retention are platform-specific snapshots dated 2026-12-04: check the current documentation.

## 11.1 Shape of an automation
- **Principle**: An automation is a **trigger** that starts it plus one or more **actions**, with data passed step to step through **field mapping** (a field is taken from a previous step, not typed as a fixed value).
- **Moves**: Define the trigger event first, list the actions in order, map every field. Build the simplest case first (one or two steps), test each step, then add.
- **Evidence**: general.

## 11.2 Cost is counted per operation
- **Principle**: No-code is not free: cost depends on how each tool counts operations, and **checks that find nothing can still be billed**.
- **Moves**: Estimate monthly record volume and trigger frequency, including empty polling checks, and compare it with each tool's counting model. Prices and plan limits change; read the current pricing page.
- **Evidence**: general.

## 11.3 APIs, webhooks and trusting an endpoint
- **Principle**: An API is a contract between programs: a request goes out, a structured response comes back, access usually needs a token or key. When a tool has no built-in integration, use an **incoming webhook** (the sender pushes data to a URL on each event) or a generic API module.
- **A webhook URL works as a secret**: verify each incoming request with a **signature** (for example an HMAC computed with a shared secret) and a **timestamp** to prevent spoofing and replay; keep the URL private; rotate it if it leaks.
- **Risk**: Accepting unauthenticated payloads from a public URL lets anyone trigger the automation. Safe alternative: verify signature and timestamp before any action.
- **Evidence**: general (mechanism); keys and secrets: ch07.

## 11.4 Instant triggers versus scheduled checks
- **Principle**: Choose by how fast the result must arrive. Instant triggers when a lead waits for a reply; scheduled checks for reports and batch work. Polling intervals depend on the plan and the app's minimum, and some "instant" triggers are hybrids that can take minutes.
- **Evidence**: general.

## 11.5 Test, publish, then watch
- **Principle**: A successful test confirms the set-up, not the live behaviour.
- **Moves**: Build the simplest case, test each step, publish, then **wait one polling interval and read the run history** before concluding it is broken. Test samples can differ from real data, and a deleted test record can affect later detection.
- **Evidence**: practitioner.

## 11.6 Filters are only as good as the data
- **Moves**: Hidden spaces or line breaks, empty fields and similar field names break exact matches. Clean the text before the filter, add an explicit check for missing values, and test the rule with your own sample values.
- **Sources disagree**: whether an exact-match filter ignores capitalisation. One practitioner report says it does; the case is disputed. Test case differences with your own data; do not rely on either claim.
- **Evidence**: general / practitioner.

## 11.7 New records only: backfill deliberately
- **Principle**: Automations act on new records only; existing records need a separate backfill.
- **Moves**: Check the volume, the app's rate limits and a small sample; run the backfill once, verify, then leave the live automation running for new records. Procedure and limits are tool-specific.
- **Evidence**: general.

## 11.8 Branching: exactly one route, plus a fallback
- **Moves**: Define an explicit rule per branch and a **fallback route** for records that match none. Steps shared by several branches are duplicated in each or moved before the split. Branches often run in sequence, so a delay in one postpones the next. Branch and step limits differ by tool.
- **Evidence**: general.

## 11.9 Debug from run history
- **Moves**: Filter the history by date and status, open the failing run, find the **first failing step**, read the input it received, fix the cause, then re-run **only the failed runs**. History is kept for a limited period; export it if you need longer.
- **Evidence**: general.

## 11.10 What to automate first, and what to keep manual
- **Principle**: Automate first what repeats often, follows a clear "when X, do Y" rule, is cheap if it goes wrong, and where a delay costs money. Estimate the saving as minutes per run times runs per week. Screening questions: does it repeat, does it follow a rule, is it close to revenue, does a delay cause harm.
- **Standardise first**: Agree one way of doing the task and one system of record before automating; automating a task done three different ways repeats the disorder. Keep **relationship, money, contract, dispute and rare tasks manual**. Write the process step by step with inputs, outputs and decision points, and mark where a person's judgement stays. Start with one process, measure, then move on; document the procedure before automating and do not let an AI apply changes on its own, because it does not know margins or the reasons behind past decisions.
- **Evidence**: practitioner (criteria come from vendor and practitioner sources whose figures are not used here); general (the process write-up).
- **Does not hold when**: The task is rare or changes every time; the setup time exceeds the saving.

## 11.11 Parsing emails into data
- **Principle**: Rule-based (template) parsers are precise while the format stays fixed and fragile when it changes; AI-based parsers tolerate format variation but still need tuning. Choose by format stability.
- **Moves**: Ask senders to use a constant layout (one field per line, fixed delimiter). Build the template on the most frequent format, run **real samples including forwards, signatures and thread replies**, add a check for empty required fields, and check whether attachments are read or only passed on.
- **Risk**: Trusting one successful parse. Safe alternative: a sample set and empty-field checks.
- **Evidence**: practitioner (the main source has a commercial interest in its own parser).

## 11.12 Message flows inside platform windows
Regulated by platform terms and, for personal data and marketing messages, by EU/Italian rules (theory, snapshot 2026-12-04; verify the current text).
- **A bot is a sequence of messages, waits and rules.** A button click signals interest and moves the person to another branch. Draw the flow on paper first; write rules in advance (if buyer, exit; if no reply in a set time, one reminder inside the allowed window); keep the number of rules small, because each is a failure point. Draw a large flow as a **map of states**, keep each branch short enough to test alone, and log which branches were tested.
- **Windows**: On many messaging channels free-form replies are allowed only within a short window after the user's last action (platform statement: a standard 24 hours, longer after a click-to-message advertisement). Outside it only pre-approved templates, approved message tags or a one-time permission may be used; the provider can review or pause templates and misuse of tags can restrict sending. Plan reminders that fall outside the window as templates; keep templates approved and check their status before a campaign; hand over to a human only under the platform's allowed label and time limit.
- **Risk**: Broadcasting promotions to people who have not opted in, or repeating the same pattern, can lead to restrictions or bans. Safe alternative: explicit opt-in, business accounts, varied wording, messages only inside the window.
- **Delivery truth**: A send can be reported as successful and still fail later. Record **status events from the provider** (sent, delivered, failed) against the message identifier, review exceptions daily, alert when failures rise above normal.
- **Test the failure path on purpose**: let a window expire on your own number and check the failure appears in the log; use a second number in a morning check to detect inbound messages stopping (practitioner suggestions, not verified methods).
- **Evidence**: platform-statement (windows, templates, tags); practitioner (status events, failure tests); general (state map).

## Common Mistakes
- Judging by a passing test and not reading the live run history.
- Exact-match filter on uncleaned text; no fallback branch.
- Backfilling without a sample or rate check.
- Webhook endpoint with no signature check.
- Automating a process nobody has standardised.
- Treating "send accepted" as "delivered".

## Checklist
- [ ] Trigger, actions and field mapping written down
- [ ] Operation count estimated, including empty checks
- [ ] Endpoint verified by signature and timestamp
- [ ] Filters tested on dirty and missing values; fallback branch exists
- [ ] Live run history read after one interval; failed runs re-run only
- [ ] One standardised process, one system of record; manual list written
- [ ] Message flows stay inside windows; delivery events logged; failure path tested

## Connects To
- ch04 (gates), ch05 (workflow vs agent, errors, testing), ch07 (secrets, permissions, consent), ch08 (platform-rule risks), ch10 (status lines, identifier-only notifications).
- `ai-adoption-in-organizations` ch04 for customer and sales assistants on messaging channels; `coding-with-agents` for testing and operating; `lead-generation-and-crm` for lead flows.
