# Chapter 10: Scheduled Runs, Routines and Non-Coding Agent Work

## Purpose
Many agents do office work, not code: triaging mail, preparing a daily list, drafting reports, summarising calls, running research on a schedule. This chapter covers how to introduce a routine safely, where a scheduled agent should run, how to write a prompt that stands alone, and how to monitor outputs. Evidence labels: **platform-statement**, **practitioner**, **primary-source**, **general**. Scheduling rules, intervals and availability change; re-check the current documentation.

## 10.1 Automate in this order: by hand, then draft, then schedule
- **Principle**: Run a new procedure by hand for several days before automating it. Correct the output, move stable corrections into the instructions, and only then schedule it.
- **How it works**: Doing the task manually with the written procedure shows what is wrong, missing or invented. Log each correction; when one repeats, add it to the instruction file. Schedule only after the output needs little change.
- **Moves**: A first automation should produce only drafts or files, never sends or deletions; direct outputs to a folder for review and widen scope only after reviewing several runs. Before scheduling, do a dry run: ask the agent to list every tool it would call and why, without calling them. Start at a low frequency and read the first reports by hand. Judge the trial week by time saved, errors and corrections.
- **Evidence**: general; practitioner (community consensus, not measured).
- **Trade-off**: Delay in automating against surprises in production.
- **Does not hold when**: The task is a one-off.

## 10.2 Where a scheduled agent runs
- **Principle**: Where a scheduled task runs decides what it can reach. A cloud run works while the machine is off but starts from a fresh copy without local files and only reaches remote connectors; a local run can use local files but only while the app is open and the computer is awake; in-session loops suit quick checks.
- **How it works**: A missed local run is usually recovered only once, as a single late run. Cloud runs have a minimum interval, and some cloud features were in preview at the time of the source.
- **Moves**: Choose the location from what the task needs: no local files and must run while the machine is off, cloud; local files and the machine will be awake, local. Add a rule for late runs, for example writing only a summary of what was missed after a set hour. Match the schedule to where the files live.
- **Evidence**: platform-statement (rules, intervals and availability change).
- **Trade-off**: Availability against access to local material.
- **Does not hold when**: The platform changed its scheduling behaviour.

## 10.3 A scheduled prompt must stand alone
- **Principle**: A scheduled prompt must carry everything: where the data is, which sections to produce, where to save the draft, what to do if data is missing or late, and to stop and report on any failure.
- **Moves**: Run it once by hand and check permission prompts first, since a pending permission blocks an unattended run. Let autonomous runs read and draft only; sending needs a person. Unattended tasks should pause for approval before sending messages or changing external data, and their first run should be checked against the execution log. Keep the number of background check-ins low.
- **Evidence**: practitioner (one experience, consistent with platform guidance on permission prompts).
- **Trade-off**: A long standalone prompt against fewer surprises.
- **Does not hold when**: A person is present to answer prompts.

## 10.4 What a periodic list should contain
- **Principle**: A daily list produced by an agent needs few priorities, a source for every item and visible uncertainties.
- **Moves**: Limit it to about three priorities. Cite the message or event behind each item so it can be checked in seconds. Mark missing or ambiguous information instead of guessing.
- **Evidence**: general.
- **Trade-off**: A shorter list omits lesser items.
- **Does not hold when**: The reader needs a full log; then produce one in addition.

## 10.5 Monitor the scheduled outputs
- **Principle**: A reviewer of scheduled outputs checks for skipped runs, empty outputs, broken formats and cost anomalies; a periodic human sample remains the real control.
- **Moves**: Check each run's status, output presence, format and cost against the previous period. Sample a few outputs each week against their sources. Review usage for the heaviest scheduled runs: monitoring and scheduled runs consume far more tokens than a single chat.
- **Evidence**: general; primary-source (token multiples, ch01 section 1.6).
- **Trade-off**: Monitoring costs time and tokens.
- **Does not hold when**: The routine has been stable for a long time and has low stakes; reduce the sampling, do not drop it.

## 10.6 Working with mail, calendar and tasks
- **Principle**: An assistant for mail, calendar and tasks starts read-only and prepares, never sends.
- **Moves**: Read-only access to calendar and mail until a task proves it needs more. Mail agent: read, classify, draft, no send (ch08). Meeting notes: extract decisions, owners and dates, check dates against the calendar, write to a task manager only after approval (ch09). An outreach tool may be connected only if a person approves a sample and the limits before real sending.
- **Evidence**: general; primary-source (injection through replies and files, ch08).
- **Trade-off**: Manual steps against exposure.
- **Does not hold when**: Never relax sending on external parties without approval.

## 10.7 First runs, credentials and recurring report prompts
- **Principle**: The first scheduled run is read against the execution log, and every connector's authentication is verified before scheduling.
- **How it works**: An expired token can make a task improvise a different path instead of failing visibly (one user's account). Cloud-scheduled tasks start from a clean copy of the repository and cannot read local files; desktop-scheduled tasks can use local files but need the computer on; a skill kept only in a personal folder may be unavailable to cloud runs, so keep it in the account or the repository. Scheduling options, minimum intervals and expiry rules change.
- **Moves**: After the first run read the log to see which tools were actually called. Give each recurring report a prompt with the data to analyse, a fixed report format and a named recipient; raise the frequency only after the first reports have been checked. Unattended tasks pause for approval before sending messages or changing external data. See ch13 for canary, heartbeat and count checks.
- **Evidence**: platform-statement (approval pause, cloud and desktop differences); practitioner (expired-token behaviour, dry run).
- **Risk**: Unattended tasks running with stale authentication. Safe alternative: verify connectors before scheduling and read the first log.
- **Trade-off**: A slower start against stalled routines.
- **Does not hold when**: A person watches each run.

## 10.8 Voice agents and call rehearsal
- **Principle**: A voice agent combines speech recognition, a language model that writes the reply and speech synthesis, and suits high-volume, low-stakes calls better than sensitive ones.
- **How it works**: Platforms add turn management, telephony, batch calls and transcript analysis. Predictable failures: background noise taken for speech, callers who want a human staying on the line angry, unusual words misheard, some callers hanging up on hearing a bot. Conversations break when a caller gives several facts at once or interrupts. Forum views on how far the limits go disagree and some are promotional; vendor speed claims are not verified here.
- **Moves**: Use it where speed and volume matter: answer at once, call back many leads, ask the same qualifying questions to everyone, record and transcribe each call. Write the script as a map of goals with short questions, not a text to read: say you are an automated assistant and why you are calling, ask two or three qualifying questions (role, need, timing), propose the next step, close; short sentences, one question at a time. Accept answers out of order, do not re-ask what was given, repeat and confirm critical data (phone number, name, callback time) before saving it. Keep the call state and outcome outside the model and log transcript, state and result (ch13); test interruptions and corrections by calling it yourself; review transcripts weekly; measure hang-up and handover rates from the first calls; keep a handover to a person for sensitive or emotional calls and test on real calls before scaling. A roleplay tool playing the prospect helps rehearse openers and objections without exposing real leads, though it cannot reproduce a real person's variability; then review real calls against a short checklist (reason stated at once, no generic opener, balanced share of talk, monologues of reasonable length). No open source measures how much rehearsal improves real calls, and the checklist items come from vendor data whose method is not disclosed.
- **Evidence**: general (script, structure); practitioner (failure modes, interruption test).
- **Risk**: A voice bot on sensitive or emotional calls with no route to a person. Safe alternative: route those calls to a person.
- **Trade-off**: Volume and speed against irritation and misrecognition.
- **Does not hold when**: Calls are few and sensitive; use a person.
- **Regulated topic**: recording, transcription and automated calling to individuals touch data-protection and consumer rules (Italy/EU, snapshot 2026-12-04); verify the current text before use.

## Practical checklist
1. By hand for several days; log corrections; move stable ones into instructions.
2. Dry run listing tools; drafts only at first.
3. Run location chosen from what the task needs.
4. Standalone prompt with missing-data, late-run and failure rules.
5. A weekly human sample.

## Common mistakes
- Scheduling a routine nobody has run by hand.
- A cloud task that needs local files.
- No rule for a missed run.
- A permission prompt that silently blocks the run.

## When NOT to apply
- Tasks with fixed steps that a plain script can do.
