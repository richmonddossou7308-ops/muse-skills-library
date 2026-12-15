# Product Management Practice: Cheatsheet

Figures are orientation from single sources; verify on your own product.

## Before building
| Check | Action |
|---|---|
| Three lines | Who it is for, which problem, current alternative |
| One trio | One user, one action, one outcome |
| Job | "When [situation], I want [action], so I can [result]" from real quotes |
| Platform rules | List review and account-deletion rules in constraints (verify current text) |

## Requirement checklist
Unambiguous, testable, clear, correct, feasible, independent, atomic, no implied solution. Ban: robust, user-friendly, quickly, etc., to be defined. Split sentences with "and"/"but". Add a number or acceptance criterion. Write non-functional needs separately with a target and a test.

## Per-requirement questions
Who, when; data and source; failure or missing data; test; exceptions; maintenance. Scenarios: distracted user, no network, payment error, missing data, peak, changed rule.

## Roadmap rules
| Rule | Detail |
|---|---|
| Item = outcome | Not a feature name |
| Each item answers "why?" | Chain: item, user problem, product goal, business goal, vision |
| Dates | Near horizon and fixed commitments only |
| Review | By what changed, not by what shipped |
| Request | Signal, not mandate; count per distinct customer; always answer |
| Commitments | Separate dated section |

## Which ranking tool
| Question | Tool |
|---|---|
| What goes in this release | MoSCoW (write "won't") |
| Order within a category | RICE = R x I x C / E |
| Quick experiments | ICE (1 to 10) |
| Where to delight | Satisfaction versus investment |
| First step always | Filter: serves a customer job? moves a goal? |

## Test before investing
Premortem -> top 3 to 5 risks -> owner and action -> minimum version with behavioural signal -> hypothesis "We believe [change] for [users] will solve [problem] and reach [result]" -> support or rewrite.

## Rollout
Minimum fields, owner plus next action plus date; pilot of typical users; one number per milestone; baseline first; daily triage after go-live for some weeks; migration: inventory, backup, export, test import, pilot, switch, close old only after paid access verified.

## Strategy and objectives (ch02)
Four questions: for whom, which problem, why us, how measured. Three parts: diagnosis, guiding policy, coherent actions. Check four risks (value, usability, feasibility, viability). Test: does it exclude anything? Three people summarise it alike? Rank assumptions by impact and uncertainty. Business goal becomes user behaviour; few objectives, one owner each; each initiative has objective, owner, risk, success signal. Write trade-offs with owner and review date.

## MVP and fit (ch04)
Question first, cheapest form after. Landing page = interest; clickable prototype = comprehension; micro-MVP = behaviour. Remove-test: if removed, is the main task still done well? Feature proposed: which problem, for whom, how do you know? Design sprint: fix question and continue/change/stop criteria before day one. Fit link = pain or gain it addresses, confirmed by behaviour; set the threshold before interviewing.

## Launch (ch07)
Target and reason to win agreed first. One primary metric, 2 to 3 supporting, threshold plus window. Phases: before, day, after. Go/no-go criteria written beforehand when reversal is costly. Open next group only on a pre-set signal. Work backward from the date; mind the critical path. Below fit, no fixed date. Review at several weeks; postmortem names a contradicted belief. Activation action found from retained versus churned users.

## Delivery choice (ch08)
Predictable cadence: Scrum. Continuous unplanned requests: Kanban. Fixed date plus uncertain need: hybrid. Delivery indicators: own baseline, never team targets. Close only on accepted deliverables; unfinished goes to out-of-scope with owner. Build the differentiator, buy the commodity; compare about three-year total cost.

## Added checks
Design thinking writes the problem, lean testing puts a threshold on the answer; stop if the problem is not felt. Score each idea on desirability, feasibility, viability; test the weakest first. Growth experiments: agree measurement with data, run an A/A test to check it, choose a meaningful metric (saved profile, not a click on "next"). Small-company objectives: company and team levels only, cycle follows how often direction changes, real planning inside the framework. Promise must match what the product sustains; measure progress, not time spent. B2B: map approvers, procurement and legal review as dated milestones; keep charter with out-of-scope and change process.

## Traps
Theme = container for features; one-customer feature; high adoption but no outcome; vanity metrics; sunk-cost pressure in onboarding; hats or scores sold as quality proof.
