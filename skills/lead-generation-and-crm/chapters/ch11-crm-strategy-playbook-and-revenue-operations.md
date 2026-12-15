# Chapter 11: CRM Strategy, Sales Playbook and Revenue Operations

## Purpose
How to decide what a CRM and its automation are for before choosing software, how to write down the way sales are made, and how marketing, sales and customer teams share one set of data and handoffs. It extends [ch06](ch06-pipeline-and-crm-design.md) and [ch09](ch09-crm-implementation-migration-and-stack-governance.md). Evidence is mostly practitioner and general; vendor-authored descriptions are labelled and treated as hypotheses.

## 11.1 A CRM strategy is a way of working, not a software choice
- **Principle**: Decide the data you collect, the segments you derive from it, the action for each segment and how you measure the result before choosing tools.
- **How it works**: Four written lines are enough to start: data sources, segments, one action per segment, one success measure. Software is then judged against these lines instead of the other way round.
- **Moves**: Write the four lines before any demo. If a feature does not serve one of the lines, it is not needed yet. Revisit the lines when the first measure comes in.
- **Evidence**: General.
- **Trade-off**: Writing it first delays tool selection by a short meeting; skipping it tends to produce a tool that records disorder (see 6.2).
- **Does not hold when**: A solo seller with a handful of clients; a simple sheet with status, last contact and next step may be the whole strategy.

## 11.2 Integrate, then segment, then automate
- **Principle**: Follow a fixed order: join customer data first, then build segments, then switch on automation. Automating on fragmented data sends wrong messages faster.
- **How it works**: Before any flow, check that customer records from sales, orders and support are joined into one base (one record per person or account, one owner per field, see 9.4 and 9.5); then create segments on that base (see 10.4); then turn on flows, starting in shadow mode (see 10.1).
- **Moves**: Treat the order as a gate: no flow goes live while the data behind its trigger is split across tools.
- **Evidence**: General. The order is a method choice, not a measured result; it rests on one vendor-reported case that could not be checked independently.
- **Trade-off**: Data work comes before visible output, which can feel slow.
- **Does not hold when**: The task is one-off and small; do it by hand.

## 11.3 The sales playbook
- **Principle**: A playbook writes down how sales are made: who the ideal customer is, the questions asked, the steps, and one clear action for each pipeline stage. It is a working document, not a manual.
- **How it works**: Three or four pages: the ideal and excluded customer (see 1.2), the stages with the criterion to move from one to the next, the questions for each stage, and the standard messages. Stages are few and tied to real events in the customer's process, such as "has seen the proposal", not to vague labels; too many vague stages make forecasts unreliable (see 6.3 and 9.3).
- **Moves**: Write it so it can be applied the next working day. Update the stage as soon as something changes. Review it after the first weeks of real use.
- **Evidence**: General; common practice from pipeline guidance, not measured.
- **Trade-off**: A short document is easy to follow and leaves cases uncovered; a long one is not read.
- **Does not hold when**: One person sells alone and the stages fit on one page already.

## 11.4 Sales materials built from real calls and lost deals
- **Principle**: The most useful sales materials come from real calls and from the reasons deals are lost, and they are updated after each lost deal.
- **How it works**: Record the best calls (with consent, see ch08), keep a one-page "why we lose" document updated after each lost deal, and have sellers build their own comparison with competitors. Include the words and reasons customers actually give. This reuses the mandatory loss reason of 9.3.
- **Moves**: Review the one-page document in the recurring meeting of 3.7; feed repeated reasons back into the ICP and the playbook.
- **Evidence**: Practitioner; field opinions from sales teams, not measured data. Validate them within your own team.
- **Trade-off**: Keeping it current costs minutes after every lost deal.
- **Does not hold when**: Too few deals have closed to show a pattern; read each one individually.

## 11.5 Revenue operations: one set of data, process and goals
- **Principle**: Revenue operations (RevOps) puts sales, marketing and customer success under one set of data, processes and revenue goals, so the customer does not meet inconsistent systems.
- **How it works**: Work covers three axes: **processes** (the customer path and its handoffs), **systems** (CRM, data, automation) and **people** (roles, training, shared goals). A typical order: audit fragmented teams and data silos; unify data in one place with normalised names; agree shared KPIs and data-quality standards; inventory the tools (see 9.7); map the customer path and design handoffs with service levels (see 11.6); meet regularly. Obtain each function head's agreement by showing what that function gains.
- **Moves**: In a small company one person may hold RevOps duties, to be distributed as it grows; in a large one a single owner consolidates existing processes.
- **Evidence**: Practitioner. Descriptions are vendor-authored with no cited data, so treat the stated benefits as hypotheses; the three-axis split is a synthesis, not a standard.
- **Trade-off**: A shared owner removes finger-pointing and adds one more role to staff.
- **Does not hold when**: One person runs every function; the ch06 minimum process is enough.

## 11.6 Handoffs need rules and timing
- **Principle**: Cross-team processes break at their handoffs, so each handoff needs defined rules and a time limit.
- **How it works**: List every handoff between teams (marketing to sales, sales to onboarding, sales to finance): who delivers, who receives, what must exist in the record, and within what time. Write these as service levels and hold regular cross-team meetings, which also show which marketing actions convert best.
- **Moves**: Use the fallback owner of 6.7 for anything that matches no rule. Check the handoff on the record, not by message: if the required fields are empty, the handoff has not happened.
- **Evidence**: Practitioner; sources are vendor material and forum discussion.
- **Trade-off**: Service levels add small admin and make delays visible.
- **Does not hold when**: One person covers both sides of the handoff.

## 11.7 Shared credit between product-led and sales-led acquisition
- **Principle**: When a product has a free tier or trial, sales teams cooperate with product-qualified leads (see 1.7) only if they are credited for them.
- **How it works**: Agree in advance how product-qualified leads are credited to sales, and route readiness signals to the sales team. Published examples report better conversion when sales receives fewer but better-qualified leads.
- **Moves**: Write the credit rule and the signal definition together, and review them after a full sales cycle.
- **Evidence**: Vendor-benchmark; examples come from individual companies, are not verified and may not suit every business.
- **Trade-off**: Fewer leads reach sales, so volume targets must change with the rule.
- **Does not hold when**: There is no free tier or trial, or one team owns both motions.

## 11.8 Sales enablement judged on one result
- **Principle**: Sales enablement (training, materials, coaching for sellers) should start from one measurable result, such as ramp-up time of new sellers, win rate, deal size or sales cycle length, and be judged by comparing trained and untrained sellers.
- **How it works**: Choose a single result to improve, measure it before the programme, then compare people who took it with people who did not, over the same period and on the same kind of deals (see the formulas for win rate and cycle length in `pricing-and-sales-negotiation`). Completion rates of training courses say little about sales results. The materials themselves are built as in 11.4 and the stage criteria come from the playbook in 11.3.
- **Moves**: Write the target result and the comparison group before the programme starts. Keep the other changes (new pricing, new territory, new tool) out of the same window, or note them next to the result.
- **Evidence**: Practitioner; guidance on practice, not benchmark data.
- **Trade-off**: A comparison needs enough sellers and deals to show a difference, and holding some people back from training has a cost.
- **Does not hold when**: Only one or two sellers exist; compare each person with their own earlier results and read deals one by one (see 11.4).

## Checklist
1. Four lines written: sources, segments, action per segment, one measure.
2. Order respected: data joined, then segments, then flows.
3. Playbook of a few pages with exit criteria and the questions per stage.
4. "Why we lose" page updated after every lost deal.
5. Each handoff has deliverer, receiver, required fields and a time limit.
6. Enablement has one target result and a trained-versus-untrained comparison.

## Common mistakes
- Choosing software before the four lines exist.
- Switching on automation over split customer data.
- A playbook written once and never reread.
- Stages named by feeling instead of an observable event.

## Handoffs
Pricing, discount approval and negotiation -> `pricing-and-sales-negotiation`. Agency operations -> `small-agency-operations`. Building integrations in code -> `software-engineering-practice`, `coding-with-agents`.
