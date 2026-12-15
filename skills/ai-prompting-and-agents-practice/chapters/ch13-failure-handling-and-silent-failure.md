# Chapter 13: Failure Handling and Silent Failure

## Purpose
An automated flow fails in two ways. The visible way (an error, a stop) is the easy one. The dangerous way is a run that looks green while the output is wrong, empty or missing. This chapter covers designing failure paths with the flow, failing loudly, retries and checkpoints, and the checks that catch silent failure. Evidence labels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Thresholds are local choices; platform options and retention windows change, so re-check the current documentation.

## 13.1 Design the failure path together with the flow
- **Principle**: Every automated flow needs a defined path for a failed step and a named person who is notified. Failure handling designed afterwards is usually missing where it matters.
- **How it works**: Errors compound in long-running agent systems; each step inherits the previous step's mistakes. A flow with no error exit fails somewhere nobody looks.
- **Moves**: For each step write what happens if it fails and who is alerted. Route failures from the whole flow to one error path that records the run identifier, the error message and the last step that ran. Structure long flows in stages with saved state between them and resume from the checkpoint rather than from the start. Combine safeguards rather than choosing one: an output schema, a fallback model, an iteration cap and an error path. Let an agent adapt when a tool fails, but keep deterministic safeguards around it. Trace decisions in production without reading every conversation, for privacy.
- **Evidence**: general (the error path); primary-source (compounding errors, checkpoints, combined safeguards, from one vendor's long-running system; the right balance depends on the task).
- **Trade-off**: More structure and storage against faster recovery.
- **Does not hold when**: A one-off run that a person watches.

## 13.2 A check that fails must fail the run
- **Principle**: A validation that does not pass should stop the run loudly and trigger the alert path, rather than letting later steps continue with bad data.
- **Moves**: Add an explicit fail step after each validation that must stop the run and route it to the error path. Use retries for transient errors only, and make writes repeatable before adding retries, because a retry can repeat a side effect. Give each worker an iteration limit and a fallback model for errors, and put delays between batched requests (ch06).
- **Evidence**: general (retry caveat); platform-statement (limit and fallback options differ by platform).
- **Trade-off**: A stricter stop interrupts work that might have been fine.
- **Does not hold when**: The step is advisory and its result is not used downstream.

## 13.3 The most dangerous failure is a wrong value that passes
- **Principle**: A wrong value that passes every check silently does more harm than an error, because nobody looks. A validation that reads the wrong field can report success for weeks.
- **How it works**: Checks confirm what they were written to confirm. If the check targets a field other than the one that matters, the flow is green and wrong.
- **Moves**: Log the input, the tool call and the output of each run. Sample outputs by hand on a schedule, not only the errors, and confirm that the validated field is the one you intend. Run deterministic checks first (formats, numbers, required fields) and send only the risky claims to a model-based verifier; sharing words with a citation is not enough, because a changed negation reverses the meaning, so compare what the citation means.
- **Evidence**: practitioner (one testimony about a wrong invoice row; two opinions from a discussion; the pattern is general).
- **Risk**: Trusting a green check that reads the wrong field. Safe alternative: sample outputs and verify the field itself.
- **Trade-off**: Sampling takes recurring human time.
- **Does not hold when**: The output is low-stakes and fully reversible; reduce the sampling, do not drop it.

## 13.4 A green run that does nothing
- **Principle**: A run with no errors does not prove that the work was done. An empty or partial run can finish successfully.
- **Moves**: Compare output counts with the source or the previous run, and alert on sharp drops. Keep an outcome log in durable storage, because run histories are pruned after a retention window. Check that each connector's authentication is still valid before scheduling and read the first run's log: an expired credential can make a task improvise a different path instead of failing visibly (ch10).
- **Evidence**: practitioner (one discussion and one user account; not a rule).
- **Trade-off**: A little storage and a recurring comparison against missing a stalled routine.
- **Does not hold when**: The run legitimately produces nothing on some days; then record that expectation and alert on the unexpected case.

## 13.5 Canary and heartbeat
- **Principle**: Two light checks catch silent failure: a canary record and a heartbeat.
- **How it works**: A canary is a test record passed through the whole path each day and checked at the end. A heartbeat is a timestamp written after the last step; a separate check alerts when it is missing or older than expected. The heartbeat must be checked by something other than the flow itself.
- **Moves**: Pass a test record through the full path every day and confirm it arrived. Write a timestamp after the last step and alert when it is older than expected. Check right after the trigger that the expected fields exist, and fail the run on purpose if they do not. Choose thresholds locally.
- **Evidence**: practitioner (methods from practice; thresholds are local choices).
- **Trade-off**: Test records and alerts to maintain.
- **Does not hold when**: The flow runs rarely and a person always reads its result.

## 13.6 Keep outcome state outside the model
- **Principle**: Log the transcript, the state and the result of each run in a store you control, so that a failure can be attributed to the input, the model or the flow.
- **Moves**: For conversational agents such as voice (ch10), test interruptions and corrections yourself and check that the old statement is dropped, and review transcripts every week. Record cost and parameters per run to catch cost anomalies (ch10).
- **Evidence**: practitioner (one testimony for the interruption test; sensible check, not a benchmark).
- **Trade-off**: Storage and a privacy question about what you keep; keep what you need.
- **Does not hold when**: Throwaway runs.

## Practical checklist
1. Failure path and named person written for each step.
2. Failed checks stop the run; retries only for transient errors and repeatable writes.
3. Logs of input, tool call, output; a scheduled hand sample, including correct-looking ones.
4. Count comparison with the previous run; alert on sharp drops.
5. Canary and heartbeat, checked outside the flow.
6. Credentials verified before scheduling; first log read.

## Common mistakes
- A flow with no error exit.
- A validation reading the wrong field.
- Retrying a write that is not repeatable.
- Reading only the errors, never the successes.
- Believing a green run.

## When NOT to apply
- A manual one-off task watched live.
