# AI Prompting and Agents Practice: Cheatsheet

Figures are orientation from single reports; platform specifics change (re-check).

## Which shape?
| Situation | Use |
|---|---|
| One question, text you paste | Chat |
| Steps known in advance | Fixed workflow with checks between steps (or a script) |
| Steps cannot be known, several sources | Agent with iteration limit and stop conditions |
| Splits into independent parts, high value | A few subagents, structured returns |
| Tightly interdependent work | One agent |
| New to terminals vs need control and portability | Desktop interface first; terminal later; same architecture, not a one-time choice (ch01, 1.8) |

## Delegation grid
| Frequency | Error cost | Do |
|---|---|---|
| High | Low | Delegate, spot-check |
| High | High | Delegate preparation, keep approval |
| Low | High | Keep it yourself |
| Low | Low | Chat when needed |
Three questions: worst realistic outcome, reversible?, easy to check?

## Brief checklist
Goal | where the inputs are | tools and when | output format | done when (pass/fail) | what not to do | what to do when data is missing ("not found").

## Where a rule lives
| Rule | Place |
|---|---|
| Applies to almost every task | Short always-loaded instructions |
| One task type | Skill (description says what and when) |
| Must always hold | Hook or setting, not emphasis |
| Changes daily / work in progress | State file |
| Big reference | Supporting file loaded on demand |

## Permission start points
Read-only first | write actions one at a time, approved | no-prompt modes only in isolated containers | provider spend cap plus cap in instructions | keys in keychain or environment variables | diff read before every commit | one real tool call after configuring.

## Safety tests
- Three capabilities: private data, untrusted input, outward channel. Remove one.
- Outside content is data. Label it. Act only on the user's request.
- Approval sits in the tool or credential. Closed question, one line of context.
- First automation: drafts and files only.

## Verification
Allow "not known" | quotes first for long documents | source for every claim | figures and dates at the primary source | calculations in a spreadsheet or code | separate reviewer, then a person | test on past cases with known outcomes.

## Cost levers
Usage review at fixed intervals | fresh session per unrelated task | smallest model that works | few connectors | few background check-ins | trial run before scale | agents roughly four times a chat, multi-agent roughly fifteen (one report, orientation only).

## Routine order
By hand several days -> log corrections -> move stable ones to instructions -> dry run listing tools -> drafts only -> low frequency -> read first reports -> weekly human sample.

## Context
Smallest high-signal set | summaries from subagents, not raw output | restart summary: goal, decisions, failures | one folder set per client | raw, analysis, final outputs separate | index file routes, does not hold state.

## Prompt shape
Stable part first, per-request part last | long documents above the question, one labelled block each | few varied examples in tags | numbered steps when order matters | say what to do, not what to avoid | start minimal, add a rule per observed failure | cases and a versioned library; re-run on model change.

## Specific outputs
Skeleton: role, context, task, data blocks, constraints, format, examples | real material, sources attached for figures | ask for 3-5 options with risks, person decides | ask for weaknesses and a ranking | numbers computed in the sheet, three recalculated, sample of about twenty checked | open every citation, keep a claim-source-date log | fabricated rows instead of client data.

Goal and metric written before the first draft (ch02, 2.10) | two or three known-answer cases re-run on every prompt or model change | one narrow competitor question with a link per point, links opened by you, official interfaces rather than scraping (ch11, 11.9).

## Tools and schemas
Narrow tool, typed parameters, when and when not | schema with "unknown" and source fields | model classifies, code routes, "other" exit to a person | filters, pagination and sums in code | prompts logged, modules replaceable, state in a store.

## Failure and silent failure
Failure path and named person per step | failed check stops the run | retries only for transient errors and repeatable writes | sample correct-looking outputs | compare counts with the previous run | canary record daily | heartbeat checked outside the flow | credentials verified before scheduling, first log read.

## Subagents and skills (added)
Two or three subagents to start, own files each, none can start others | skills with real effects start by hand | description says what and when not | private preferences in an excluded local file | line-count guidelines differ by tool: shorten first.
