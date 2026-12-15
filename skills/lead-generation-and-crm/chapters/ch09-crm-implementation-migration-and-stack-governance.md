# Chapter 9: CRM Implementation, Migration and Stack Governance

## Purpose
How to set a CRM up small, move data in without importing disorder, connect it to other tools, and keep the whole tool stack accountable. It extends [ch06](ch06-pipeline-and-crm-design.md) (roles, process first, stages, selection) with the working details. Evidence is mostly practitioner and vendor guidance (vendor-written guidance is labelled, not independent).

## 9.1 Accounts, contacts and decision roles
- **Principle**: A simple CRM answers three questions: who the clients are, who is who inside each, and what to do next. In B2B, with long cycles and several deciders, it keeps a shared history of each account instead of one person's memory.
- **How it works**: Keep companies, people and deals as separate linked records. The account table holds company, sector, size, internal owner and status; the contact table holds name, role, **decision role** (decides, influences, uses, can block), last interaction, next action with date, and source. Record who made the decision on each deal.
- **Moves**: Read the contact map for gaps, such as a deal with no approver. Test: anyone who talks to a customer should see what already happened with that customer; if they cannot, the system is an archive. Limit access to personal data in a shared sheet (see [ch08](ch08-data-protection-and-consent-basics.md)).
- **Evidence**: General; the "single view" description is a vendor statement, a product claim rather than a study.
- **Trade-off**: Structure costs entry time.
- **Does not hold when**: Simple sales with one or two deciders; the shared history matters less.

## 9.2 Start small and design for the daily user
- **Principle**: Small businesses more often fail a CRM through excessive process than through technology, and through unclear decisions rather than software. Start with the minimum process and one accountable person.
- **How it works**: One sales process; a short field list (an illustrative ten to fifteen); one person responsible for a few hours a week; an email integration. Required fields for a forecast: stage, amount, close date, next step with a date. Every field, stage and automation must serve one of the few questions the CRM must answer without asking a person. One owner approves new fields and corrects data; otherwise each seller defines "qualified" differently.
- **Moves**: Use choice fields (dropdowns with a few fixed values) for anything used in decisions or filters, and free text only for notes. Free text produces variants ("social", "social post", "Social-post") that reports cannot count together. Design by user persona: for each type of user write the repeated task, what they look for, the report they need and what irritates them, then build fields and views from the answers. Give users a daily reason to open the tool (today's call list, a search of notes, a quote generated from a deal). Automate capture of email and activity to cut manual entry; audit periodically and merge duplicates.
- **Risk**: Using the CRM mainly to monitor sellers: they fill it only because it is required and the data turns thin. Safe alternative: make it useful to the person typing first and derive management views from that data.
- **Evidence**: Practitioner and vendor guidance; sizes and counts are illustrations, not standards.
- **Trade-off**: Few fields mean less analysis early; add complexity only when you can name the problem it solves.
- **Does not hold when**: A regulated sector must record more; automate the entry then.

## 9.3 Stages, stalled deals and closing
- **Principle**: Stages record something that happened, with entry and exit criteria; if you cannot write a stage's exit criterion, the stage is not useful.
- **How it works**: Five to seven stages (illustrative), each with criteria such as "discovery call completed", not a feeling. Calls and emails are logged as activities, not as stages. Match each stage to the action and metric it produces (response rate at prospecting, conversion at qualification). Flag stalled deals with simple filters: no activity for a set period, no next step, too long in one stage; set the thresholds from your own cycle length and review them weekly.
- **Moves**: Define a **qualified meeting** before configuring: a starting point is a decision-maker at a company that fits the ICP, confirmed at least a day ahead and with an agenda; adjust after the first weeks. Make the key fields required and check they are filled. Closing has three duties: record the reason for winning or losing (mandatory field), hand over to onboarding with an owner, and schedule a planned activity. Use loss and discard reasons to refine the ICP (see [ch01](ch01-targeting-profiles-qualification-and-scoring.md)); keep leads that fit but are at the wrong time on a nurture list with a review date. Stop automated outreach when a contact replies. Base forecasts only on what is recorded and reconcile in the weekly review. Low adoption, not the software, is the usual reason projects fail (practitioner).
- **Evidence**: Practitioner and vendor guidance.
- **Trade-off**: Required fields add friction; a missing loss reason loses the learning.
- **Does not hold when**: Very few deals; a dated next step is enough.

## 9.4 Preparing and migrating data
- **Principle**: Before moving data in, identify the sources and decide which system owns each data item (name, revenue, tickets); the others only read it. Dirty or duplicate data slows the project and erodes trust.
- **How it works**: Collect from spreadsheets, email, invoices and other scattered sources; verify and map each to a field; deduplicate and validate; keep a rollback plan. Write the sales steps as they happen today, who does what, which information each step really needs, and which tools exist; separate must-haves from nice-to-haves and count real users.
- **Moves**: Import companies first, then people, then deals; connect mail and calendar; automate only a few tasks; run a short pilot with a few users, including a sceptic, before retiring the spreadsheet. Define field types before use: changing a type can invalidate existing values, and a new field stays empty for old records until populated by hand or by automation. A new source entering later gets one entry point with validation and a periodic merge, rather than several uncontrolled imports.
- **Risk**: Importing lists from several sources without rules multiplies duplicates. Safe alternative: one entry point with validation and scheduled cleanup.
- **Evidence**: Practitioner and vendor implementation guidance; the amount of history to migrate is an example.
- **Trade-off**: Preparation delays the start and prevents a messy system.
- **Does not hold when**: A one-off small import that is never synchronised.

## 9.5 Integrations and customisation governance
- **Principle**: Integrations connect the CRM to the rest of the stack; each synchronisation needs a declared source of truth per field and a named owner. A customisation with no owner becomes debt that breaks at the next update.
- **How it works**: Prefer native connectors for common mail, calendar and chat tools; no-code middleware suits small teams; custom interfaces only when developers are available. A reasonable order for a small business: mail and calendar, then website and forms, then invoicing. Clean data before connecting; check duplicates periodically. Customise only where a task is frequent, high-impact and stable (lead assignment, follow-up reminders, stage updates that standardise values).
- **Moves**: Keep a list of every field and automation with owner and purpose; review at least quarterly (a suggestion); retire unused items through a holding queue rather than deleting at once.
- **Risk**: Clearing an exception in a sync without checking it can break billing or renewals. Safe alternative: document the owner and the known exceptions before changing a sync.
- **Evidence**: Practitioner and vendor guidance; the order and cadences are suggestions.
- **Trade-off**: Governance costs a little time each quarter.
- **Does not hold when**: A single tool covers the need and nothing is connected.

## 9.6 Choosing: trial, complexity and who maintains it
- **Principle**: The right CRM depends on process complexity (role hierarchy, granular territories, quoting, marketing-to-sales handover) and on who will maintain it, not on the brand.
- **Moves**: Define process and users first, then shortlist no more than three. Run the same real scenarios (register a lead, book a meeting, prepare a quote, list what has stalled ten days) with two or three future users for a couple of weeks. Ask who can change a field and at what cost; count setup, training and maintenance in the total over several years. Have sellers judge the demo from the data-entry side; tools that convince them become internal supporters. Re-check prices and plan limits on the day of choice.
- **Evidence**: Practitioner; vendor comparisons are not neutral, forum comments are testimony of problems, not rankings, and practitioners diverge on the same tools.
- **Trade-off**: A trial costs weeks; a wrong choice costs a migration.
- **Does not hold when**: A very simple process and a handful of users; defaults suffice.

## 9.7 Designing and auditing the whole stack
- **Principle**: Design the go-to-market stack from processes and data, not from the tools on offer. Replacing software often moves the same disorder into a new interface unless rules, exceptions and owners are fixed first.
- **How it works**: Typical initial components: CRM, order management, marketing automation, sales enablement, customer communication, data integration. For each tool write the decision or handoff it supports, its owner and its integrations. Audit by real use (who, how much), quality of the data produced, integration, total cost and the decision it enables; decide keep or remove, and measure impact with one indicator (for example time from agreement to cash). Triggers to audit: unused tools, outdated processes, no clear view of progress or return.
- **Moves**: Choose tools after channels (a CRM keeps records, a sequence tool automates contacts, a dialer supports calls); before buying, list each tool's constraints (licence level needed, whether a personal sending address is required, which integrations an action depends on). Use the ratio of customer lifetime value to acquisition cost per channel as a health check, read against margins (a rule of thumb).
- **Evidence**: Practitioner; criteria are a synthesis, and the ratio depends on margins.
- **Trade-off**: An audit removes tools people quietly rely on; check before cutting.
- **Does not hold when**: The stack is one tool.

## 9.8 From a sheet to a CRM: when, and how little
- **Principle**: With few active clients and deals, an ordered list of contacts with a next action and a date can be enough; a dedicated CRM earns its cost only past a point that is a judgement, not a measured figure. This sharpens the "does not hold when" notes of 6.1 and 11.1.
- **How it works**: Three signals suggest moving: concurrent deals exceed what one person can reliably remember and follow up, two people touch the same deals, or a forecast is needed. Before that, keep a sheet with name, company, source, status (request, quote sent, won, lost), next step with a due date, and amount; add a reminder for any quote still unanswered after about a week (a suggestion). Add anything else only when it is actually needed.
- **Moves**: At the switch, introduce one process, one owner and a dashboard of about five numbers, and review the fields quarterly (see 9.5). When several people change the process, agree one written version of the rules for ownership, follow-up, stages and reports. Carry the sheet across with the order and rollback plan of 9.4.
- **Evidence**: Practitioner, from single testimonies in online discussions; the thresholds and the one-week reminder are suggestions, not standards.
- **Trade-off**: A sheet costs nothing to start and breaks silently as volume grows; a CRM adds upkeep that a few clients do not repay.
- **Does not hold when**: A regulated sector must keep fuller records from the start (see 6.4), or several people already share the pipeline.

## Checklist
1. Accounts, contacts, deals as separate records; decision role per contact.
2. Required fields limited; dropdowns for anything filtered.
3. Stage exit criteria written; stalled filters set; loss reason mandatory.
4. Data owner per field; import order companies, people, deals; rollback plan; pilot.
5. Every integration and customisation has an owner and a review date.
6. Stack audited on use, data quality, integration, cost and decision enabled.
7. Sheet kept while deals fit in one person's memory; switch signals written down.

## Common mistakes
- Free-text fields used for reporting.
- Replacing the tool to escape a process problem.
- Several imports without one entry point.
- Customisations nobody owns.

## Handoffs
Pricing and close -> `pricing-and-sales-negotiation`. Agency operations -> `small-agency-operations`. Building integrations in code -> `software-engineering-practice`, `coding-with-agents`.
