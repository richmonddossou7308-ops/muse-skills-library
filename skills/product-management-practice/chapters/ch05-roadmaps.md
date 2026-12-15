# Chapter 5: Roadmaps, Inputs and Communication

## Purpose
A roadmap communicates product strategy: what the team intends to deliver, why, and how progress will be measured. It is neither a list of every request nor a promise of dates. This chapter covers building it, feeding it, shaping its horizons, measuring it and presenting it. Most evidence here is **practitioner**; terminology differs between organisations.

## 5.1 Starting inputs and definition
- **Principle**: A roadmap starts from three inputs: a clear product direction, a few measurable goals and the right people, with stakeholders involved from the start. It is a prototype of the strategy that changes as the team learns.
- **How it works**: Before opening any tool write on one sheet the business goal for the period, the two or three user problems blocking it, and the people to involve. Stakeholders who join after the plan is finished must be persuaded rather than consulted. Show items on a timeline, each linked to its outcome and the metric that shows progress; themes are optional.
- **Moves**: Write items as outcomes ("help users find value on their first day") rather than outputs ("rebuild the dashboard"); the feature becomes one possible solution.
- **Evidence**: practitioner.
- **Trade-off**: Outcome wording leaves room for a better answer but is harder to staff.
- **Does not hold when**: Guides define the term slightly differently; this is a common working definition.

## 5.2 Roadmap versus delivery plan
- **Principle**: They answer different questions and are kept linked but separate. A delivery plan shows who does what by when for work already decided; a roadmap shows where the product is going and why. The delivery plan is the itinerary of the first stretch of the map.
- **How it works**: Strategy, initiatives, epics, stories and tasks form a hierarchy. An initiative is a set of epics pursuing a shared goal, often across teams and quarters; an epic is a large block split into stories; a story is a user-perspective requirement small enough for one or two weeks; a task is the technical work under a story. A theme sits above and answers "why". Executives need themes and initiatives; epics serve teams; stories in a strategic roadmap are excess detail.
- **Moves**: Use story format "as [user] I want [action] so that [benefit]" with the epic result and the metric it moves; if there is no measurable "so that", rewrite the epic. Agree acceptance criteria with the team (given/when/then or a rule list) and give direction without prescribing implementation.
- **Evidence**: practitioner. Terminology differs; the initiative-epic-story-task chain is a convention.
- **Trade-off**: A shared hierarchy speeds talk but fixes vocabulary many teams do not share.
- **Does not hold when**: A very small team; two levels are enough.

## 5.3 A strategic roadmap
- **Principle**: Build in three steps: anchor it to a strategic outcome, find the main problem blocking that outcome, structure items by problem. Every item must answer "why?"; an entry that cannot is a feature, not an objective.
- **How it works**: Turn the outcome leadership cares about into a product goal the team can influence (for example, reducing time to value). Identify the main blocking problem and check solving it would move the numbers. Group under goals and problem themes written as problem statements, not project titles. Each entry connects upward: item, user problem, product goal, business goal, vision; where the chain breaks, the item is not aligned or strategy is missing.
- **Moves**: Review by what changed, not by what shipped. Avoid: using it as a project plan, planning too far ahead, too much detail, treating it as a fixed commitment, using it as a brainstorm list. Remove items with no supporting evidence.
- **Evidence**: practitioner; general for the chain test (not a standardised method).
- **Trade-off**: Problem-based grouping needs real problem evidence first.
- **Does not hold when**: The strategy itself is missing; fix that before polishing the roadmap (ch02).

## 5.4 Ownership
- **Principle**: Ownership is shared. Leadership sets business goals, the product lead keeps the document coherent and curates priorities with evidence, engineering and design assess feasibility, sales and support bring input.
- **How it works**: One version of the truth with recorded decisions; nobody owns the "yes" alone.
- **Moves**: Write who decides what.
- **Evidence**: practitioner. The sources checked name no single owner; one testimony suggests the product lead should not hold a sales role because of conflicts of interest. The split is a convention, not a standard.
- **Trade-off**: Shared ownership slows decisions unless decision rights are explicit.
- **Does not hold when**: A company is so small that one person holds every role.

## 5.5 Inputs, requests and signals
- **Principle**: An input is information, not an instruction. Keep inputs separate from the decision. A request from one customer is a signal, not a mandate; a stated need is usually a solution in disguise; a request is a symptom to trace to its cause.
- **How it works**: Map each input channel (who feeds it, how often it is read, how it is recorded); a channel nobody reads is noise. Customer-facing teams know onboarding friction and reasons to buy or leave; mine existing records (support conversations, won and lost deal notes), tag consistently, and ask "why". Record every request with who asks, the underlying problem, how many others share it and its impact; add an "underlying problem" column, count signals per distinct customer (not per click), then always answer, even with "not now" and the reason. Review continuous interview findings every three or four interviews without reacting to any single one; usage data and interviews outweigh one forum vote. In B2B map stakeholder types from end user to economic decision-maker. Turn inputs into a comparable list of opportunities, not features. An idea that moves no product goal and has no confirmation from different customers stays in a parking lot. Market signals are easy to over-read: separate lasting change from fashion; read lost-sales notes monthly; if company and market inputs diverge, bring data and options to decision-makers.
- **Moves**: A request for a spreadsheet export may hide a need to share figures with a manager; check whether several solutions could answer it (then it is an opportunity).
- **Evidence**: practitioner (some from forum testimony, which are opinions, not rules).
- **Trade-off**: Always answering costs time but keeps trust.
- **Does not hold when**: A contractual or regulatory demand exists; that goes in a commitments section (5.7).
- **Risk**: Building a feature for one customer because a senior person asks. Quantify maintenance cost and value first and consider a reduced version to test. Do not build features only to close one deal outside the strategy.

## 5.6 Horizons and detail
- **Principle**: Certainty falls over time, so detail falls with it: near items concrete and validated, far items directional. Giving every feature a date assumes estimates hold, features work once built, and each deserves a date; these assumptions are often false while work is open.
- **How it works**: Dates only on the near horizon. One mapping proposed by one source: solutions in "Now", opportunities in "Next", outcomes in "Later". Now-Next-Later groups work into horizons without dates and conveys direction; once implementation starts a more detailed roadmap is needed, and the format does not specify results alone, so pair each horizon with measurable goals. Change the far part often, the near part rarely, and write down the reason for each change; re-plan on new evidence, a changed company goal or a new constraint.
- **Moves**: Keep feature-level dates for fixed commitments (contracts, regulation).
- **Evidence**: practitioner. No comparative study of the format was checked.
- **Trade-off**: Frequent priority switches lose context and leave work half-done; track that cost.
- **Does not hold when**: Teams fill every column with features, which defeats the format.
- **Risk**: Using the roadmap as a calendar commitment for uncertain work. Use a separate commitments section and outcome horizons for the rest.

## 5.7 Opportunity-solution tree and typical traps
- **Principle**: The tree has four levels connecting a desired outcome to tested solutions: outcome (ideally product-level, tied to customer behaviour), opportunity space (needs, pains, desires), solution space for the chosen opportunity, and assumption tests.
- **How it works**: A date-based roadmap lists solutions already tied to opportunities and validated; an outcome-based one can add opportunities and solutions from the tree plus outcomes to explore later.
- **Moves**: Do not confuse solutions with opportunities (several approaches to one need = an opportunity); do not discard an opportunity only because it looks hard; do not build one tree for the whole company (one small team, one outcome); do not start without good customer interviews. Watch for themes that are only containers for features; a theme must name a focus area. Feature teams should not restore detailed specs just because marketing or sales ask. An outcome-only roadmap can lack precision in regulated settings or with fixed deadlines; a hybrid is safer: separate dated commitments, outcomes for the rest, one near horizon with dates, whole-roadmap review each quarter.
- **Evidence**: practitioner. Hybrid advice is from one guide; no empirical comparison checked.
- **Trade-off**: A tree demands ongoing interviews.
- **Does not hold when**: No team owns a single outcome.
- **Risk**: Sales promising dated solutions before the problem is validated. Keep commitments separate and present problem and options.

## 5.8 Measuring what changed
- **Principle**: Measure whether something changed for users and the business, not how many items shipped. High adoption can hide absent impact.
- **How it works**: Compare last year's roadmap with the business goals and count items that reached them. Pick a few goal-linked metrics (retention, revenue, activation), avoid vanity metrics, fix them before work starts, and define the outcome and baseline before the feature is built. Review realised value a few months after launch (one author suggests about 90 days).
- **Moves**: When a metric does not move, change, reprioritise or withdraw the item rather than justify it.
- **Evidence**: practitioner (one author's experience, not a study).
- **Trade-off**: Waiting for outcomes delays learning; use leading indicators too.
- **Does not hold when**: Low adoption is not always failure: a feature used by a minority can be worth keeping if it delivers a clear benefit.

## 5.9 Audiences, updates, formats and tools
- **Principle**: Each audience needs a different view of the same roadmap; a progress update is short and about what changed.
- **How it works**: Leadership: progress on goals and budget. Engineering: current releases and capacity. Marketing: timing and dependencies. Sales and support: which customer ideas are in progress or shipped. Track success metric per initiative, status (on track or at risk), share completed and blockers flagged early; a live view beats static sheets. Report what was delivered, how metrics moved and what changes and why; smaller sessions on goals, plans and imminent releases beat data avalanches. Formats: hierarchical (impact and vision to goals, outcomes, discovery, delivery), quarterly-milestone (goals per quarter with placeholders for new ideas), release-based (date, goal, features, metrics per release); hard constraints in a separate dated area.
- **Moves**: Choose the tool after the method; test two or three against your requirements (where tickets live, who sees what, timeline or columns, viewer cost).
- **Evidence**: practitioner; general for tools. Ranking guides are often written by the vendors they rank. Sources fix no meeting frequency.
- **Trade-off**: One roadmap, many views, means upkeep.
- **Does not hold when**: A single stakeholder group exists; one view is enough.
