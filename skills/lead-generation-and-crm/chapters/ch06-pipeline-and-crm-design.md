# Chapter 6: Pipeline and CRM Design

## Purpose
What a CRM is for, how to turn a real sales process into stages, how to choose and configure a system around the people who enter the data, and how to keep it clean. Evidence is mostly practitioner and general.

## 6.1 What a CRM is, and is not
- **Principle**: A CRM is a single view of each customer: contact data, interaction history, opportunities, support issues and repeated tasks in one place. It answers three questions: who the clients are, who is who inside each, and what to do next.
- **How it works**: It plays three roles: operational (integrating and automating sales, marketing and support), analytical (studying data from several sources), and collaborative (a shared history of each account, essential in B2B where cycles are long and several people decide).
- **Moves**: Start from the few questions the system must answer without asking a person. It is not an address book, not a spreadsheet with more columns, and should not be mainly a tool to monitor salespeople.
- **Evidence**: General and practitioner.
- **Trade-off**: A shared record needs shared discipline.
- **Does not hold when**: A solo seller with a handful of clients; a simple sheet with status, last contact and next step may do.

## 6.2 Define the process before the tool
- **Principle**: A CRM cannot fix an undefined sales process; without written steps it records the existing disorder with more precision. A standard process makes interactions repeatable and pipelines measurable.
- **Moves**: Define terms first: what counts as a lead, a lead accepted by sales, a qualified lead, a qualified meeting, an opportunity. Share one ICP and these definitions between marketing and sales, with one CRM as the single source of truth for sales decisions: a fact not recorded in it cannot be used to forecast or manage.
- **Evidence**: Practitioner.
- **Trade-off**: Definitions take a meeting to agree and save many to resolve.
- **Does not hold when**: Never; undefined terms make every number arguable.

## 6.3 Stages that record what happened
- **Principle**: Pipeline stages should follow real actions of the buyer, not internal steps such as "demo sent". Each stage has an entry criterion, an exit criterion, an owner, a maximum time and the one or two fields required to leave it.
- **How it works**: Every open deal has a dated next action. Include closed-won and closed-lost stages so reports can handle outcomes. A weighted pipeline gives each stage a probability so the forecast is weighted; calibrate probabilities on your own history.
- **Moves**: Closing has three duties: record the reason for winning or losing, hand over to onboarding with a responsible owner, and schedule a planned activity.
- **Evidence**: Practitioner and general.
- **Trade-off**: More stages give finer reports and more upkeep.
- **Does not hold when**: Deals are so few that a forecast adds nothing.

## 6.4 Design for the person entering data
- **Principle**: Many CRM failures are process failures: no single owner, no defined next step, no follow-up date, too many fields at each update. Small and medium businesses more often fail through excessive process than through technology.
- **How it works**: Poor data creates a loop: few entries weaken the reports, which removes the reason to enter more. Break it by choosing the system for how it serves whoever types, not only for management reports, and by giving users a daily reason to open it.
- **Moves**: One owner, one next step, one dated follow-up per record; keep only the fields a forecast needs. Test: if a lead replies now, anyone on the team should understand within half a minute what happened, what comes next and who owns it. Design around user personas: each type of user has a repeated task, information needs, reports and irritants. Start with the minimum process and one accountable person.
- **Evidence**: Practitioner (testimonies, not measured data).
- **Trade-off**: Few fields mean less analysis.
- **Does not hold when**: Regulated sectors that must record more; then automate the entry.

## 6.5 Records, fields and duplicates
- **Principle**: Each record has properties with a type that decides how data is entered; changing a type can invalidate existing values, and a new field stays empty for old records. Duplicate and dirty contacts come mainly from missing rules on how contacts enter the system.
- **Moves**: Make the lead source mandatory at creation. Use "create or update" rather than "create" in integrations, matched on a stable identifier such as email or domain, so the same contact arriving twice does not duplicate. Decide which system owns each piece of data when moving data in; the others only read it. Give each integration a declared source of truth and a named owner.
- **Evidence**: Practitioner and general.
- **Trade-off**: Strict rules slow quick entry.
- **Does not hold when**: Data is imported once and never synchronised.

## 6.6 Choosing and customising
- **Principle**: Comparisons written by vendors are not neutral; start from your process and people, not brand names. The right system depends on process complexity (role hierarchy, granular territories, quoting, marketing-to-sales handover) and on the team that will use it.
- **How it works**: Before any demo: measurable goals, the daily users in each department, an audit of current tools, data and flows, and written must-haves. Judge a tool by a trial with real work, scored by the people who will use it, and by its total cost over several years.
- **Moves**: Customise only where a task is frequent, high-impact and stable, and give each customisation an owner and a review date. Audit tools by evidence of use and by the decision each enables; design the stack from processes and data, not from the tools on offer. Check export before signing.
- **Evidence**: Practitioner and general.
- **Trade-off**: Heavy customisation fits today and ages quickly.
- **Does not hold when**: A very simple process; default settings suffice.

## 6.7 Assignment, handover and shared metrics
- **Principle**: B2B handover works when marketing and sales share the ICP, common definitions of lead and opportunity at each stage, and one CRM.
- **Moves**: Assign by explicit fields with a fallback owner; notify the owner; record the assignment. Define measures before starting and compute each stage's rate from the stage before it.
- **Evidence**: Practitioner.
- **Trade-off**: Rules need updating when territories change.
- **Does not hold when**: One person does all roles.

## Checklist
1. Questions the CRM must answer, written.
2. Stages with entry and exit criteria, owner, time limit.
3. Source mandatory; one owner and dated next step per record.
4. Create-or-update in integrations; declared source of truth.
5. Trial with real work; export confirmed.

## Common mistakes
- Configuring around managers' wishes only.
- Stages named after internal steps.
- Buying a tool to fix a missing process.
- Overwriting history instead of adding to it.

## Handoffs
Pricing and close -> `pricing-and-sales-negotiation`. Agency operations -> `small-agency-operations`. Data automation code -> `software-engineering-practice`.
