# Chapter 3: Paid Lead Forms, Response Speed and the CRM Feedback Loop

## Purpose
How leads bought through advertising are judged, answered and fed back so that the platform learns who actually becomes a customer. Platform thresholds below are dated statements (snapshot 2026-12-04) and change; re-check the current documentation before relying on any figure.

## 3.1 A lead is not the sale
- **Principle**: In B2B (and any considered purchase) a lead is not a customer. Platform metrics (impressions, click rate, cost per lead) must be paired with pipeline metrics from the CRM.
- **How it works**: Define a qualified lead in advance. Follow the path lead, marketing-qualified, sales-qualified, appointment, opportunity, customer. Judge campaigns by cost per qualified lead, then cost per opportunity, pipeline value created and cost per acquired customer once the cycle closes.
- **Moves**: Track each campaign in a sheet with leads, qualified leads, appointments and sales. Read results over a window long enough to cover the sales cycle; a short default attribution window can hide sales that arrive weeks later. Scale only while cost per qualified opportunity stays under a ceiling set by margin. Value each funnel stage and avoid counting the same lead twice.
- **Evidence**: General and practitioner; no single benchmark is accepted, it depends on industry, contract value and attribution.
- **Trade-off**: Quality metrics arrive late and in small numbers; cost per lead arrives early and misleads.
- **Does not hold when**: Qualified events are so few per month that any ratio is noise; judge on quality review of individual leads.

## 3.2 In-platform form or your own landing page
- **Principle**: Both are routes to the same lead; testing decides, not assumption.
- **Moves**: Run both with the same ad and compare cost per *qualified* lead. Native forms are short and often pre-filled from the member profile, which lowers friction and raises volume but often lowers intent. A **review step** before submission trades volume for intent. Conditional questions can send people who do not qualify to a closing page. A platform states that document-style formats with a form complete at higher rates than other feed formats; treat it as the platform's own figure, orientation only.
- **Evidence**: Platform-statement (orientation only), general.
- **Trade-off**: Fewer but better leads versus more but weaker leads.
- **Does not hold when**: The offer needs long explanation; a landing page carries it better.

## 3.3 Targeting for lead campaigns
- **Principle**: Pick the lead objective and keep targeting to a few professional parameters (job title, function, company or sector), plus retargeting of site visitors; keep the audience as narrow as the offer requires.
- **Risk**: Default audience expansion widens targeting beyond the intended audience and fills the CRM with unqualified contacts. Safe alternative: review and restrict expansion settings before launch.
- **Moves**: When cheap leads turn out to be the wrong people, narrow the audience (for example by seniority) or add a qualifying question rather than scaling. A new lead campaign with no data can spend heavily before it has learned: set a planned budget and learning period first.
- **Evidence**: Platform-statement and practitioner.
- **Trade-off**: A narrow audience is costlier per lead and cleaner.
- **Does not hold when**: Sales qualification data does not exist; the quality judgement is then an assumption.

## 3.4 Respond fast
- **Principle**: The gap between form submission and first contact is often the largest leak. Response speed affects how many leads become customers, especially for consumer leads whose interest fades quickly.
- **Moves**: Set a response standard and measure it; answer within minutes rather than the next day, by a person or an automated first reply. Add one qualifying question that needs a little effort. Put a booking-calendar link on the thank-you page, because people forget they filled a form. Continue follow-up after the first attempt, with the date and channel of each attempt recorded and the next one already scheduled.
- **Evidence**: Practitioner; no reliable market data. Measure response time in your own pipeline.
- **Trade-off**: Instant response needs staffed hours or a well-designed automatic reply.
- **Does not hold when**: Messaging by SMS or phone needs local consent (see ch08); verify before contacting.

## 3.5 Feeding CRM outcomes back to the platform
- **Principle**: Optimising on the raw "form submitted" event finds people who fill in forms. Sending qualified outcomes (qualified, converted, sold) back lets bidding learn which clicks produce revenue.
- **How it works**: Keep the platform's lead or click identifier in the CRM (or send hashed contact data where allowed) and upload stages with values, one conversion action per stage, at least daily. Platform documents state requirements such as native forms, a minimum monthly lead volume, a stage reached within a set number of days, a stage conversion rate within a band, and a verification and learning period of days to weeks; one conversion cycle or more of steady uploads precedes use as the main target.
- **Moves**: Send qualified leads first as a secondary conversion to see which campaigns bring real leads. Verify an upload with a known lead before trusting it. Segment leads by status (unqualified, qualified, customer) and exclude existing customers from acquisition campaigns. A spreadsheet may be enough as the source, provided it is uploaded regularly. Retract spam leads with an adjustment (same conversion action name and lead identifier) and filter spam at the source, for example with a hidden trap field.
- **Risk**: Sending unqualified outcomes trains the system toward cheap form-fillers. Safe alternative: send only qualified outcomes; if volume is below the platform minimum, optimise on a higher, still meaningful funnel event and collect data first.
- **Evidence**: Platform-statement (thresholds dated; do not copy them as rules). Sources disagree on the adjustment window for retracting spam by one day (practitioner versus platform page); verify.
- **Trade-off**: Setup effort and personal-data handling (Italy/EU, verify the current text).
- **Does not hold when**: Volume is too low or the sales cycle exceeds the platform's attribution window.

## 3.6 Lead data lives briefly on the platform
- **Principle**: Platforms keep collected lead data for a limited time, and lead forms and offers wear out.
- **Moves**: Sync or export leads to the CRM promptly (batch retrieval, near-real-time notification, or manual export, chosen by latency need), and renew copy and offer regularly. Assign incoming leads by explicit fields (region, service, value), give unclassified leads a fallback owner, then notify the owner and record the assignment in the CRM.
- **Evidence**: Platform-statement.
- **Trade-off**: Real-time sync needs maintenance; manual export is slower and often forgotten.
- **Does not hold when**: Volume is a handful a month; manual handling can be reliable.

## 3.7 A recurring marketing-and-sales meeting
- **Principle**: A short recurring meeting between campaign owners and sellers turns results into decisions.
- **Moves**: Meet monthly with four questions: which leads did we get, which objections came up, which accounts were the right ones, what changes in the message. It only works if sellers record outcomes in the CRM.
- **Evidence**: Practitioner.
- **Trade-off**: One more meeting.
- **Does not hold when**: One person runs both sides; keep a written monthly note instead.

## 3.8 Check the raw leads before judging a channel
- **Principle**: Poor lead quality often comes from pre-filled one-tap forms, bot submissions and disposable email domains; examine the flow before deciding a channel fails.
- **Moves**: Read a sample of raw leads (about fifty is a suggestion, not a statistical rule), flag pre-filled one-tap entries, obvious bots and throwaway domains, and judge the channel only after separating them from genuine ones. Deliver each lead to the CRM quickly, since an uncaptured lead can be lost; check that automatic emails reach the inbox.
- **Evidence**: Practitioner (single operator comments).
- **Trade-off**: Reading leads costs an hour and prevents a wrong channel decision.
- **Does not hold when**: Volume is so high that sampling must be automated.

## 3.9 When the sale happens offline, and how to value stages
- **Principle**: When a product must be seen or touched before buying, the lead's real goal is an appointment and the sale happens offline, so measure through appointment to customer.
- **How it works**: Define stages (appointment, quote, sale) and measure cost per appointment and per customer; offer a booking step on the confirmation page. Send offline outcomes back to the platform (through server-side events or uploads, which the platform says improves lead quality) so campaigns learn from buyers, not form-fillers.
- **Moves**: In a multi-stage funnel give a small value to the form and larger values to later offline stages imported from the CRM; use incremental values per stage so one lead is not counted several times; check the days between form and signature; set as main goal the stage with enough volume. Measure cost per qualified lead rather than per lead and read qualifying questions as a volume-quality trade. Compare channels with more than one attribution view, since attribution models give different answers.
- **Evidence**: Platform-statement for server-side events (re-check documentation); practitioner for stage values (uplift anecdotes not used); practices transferred from digital services are hypotheses to test.
- **Trade-off**: Setup effort and personal-data handling (Italy/EU, verify the current text).
- **Does not hold when**: Volume or cycle length makes any stage rate noise.

## 3.10 Getting lead data out of a platform
- **Principle**: The method is chosen by latency and build effort: manual export for occasional leads, batch reads for periodic sync, notification by webhook when the next step must follow quickly.
- **Moves**: A custom integration needs the platform's lead-access permissions and an app review, so a ready-made partner connector is usually simpler. Assign by explicit fields with a fallback owner for unclassified leads, make assignment conditions mutually exclusive (flow branches can run in sequence and two rules may fire), then notify the owner with a task and record the assignment on the contact.
- **Evidence**: Platform-statement; permissions, review rules and branch behaviour change, verify in your own tool.
- **Trade-off**: Real-time sync needs maintenance.
- **Does not hold when**: A handful of leads a month.

## 3.11 Measuring what the CRM link adds
- **Principle**: The profit gain from linking a CRM to ad platforms can only be measured with your own data, by comparing a period before and after the change against a control period.
- **How it works**: Spend more where the cost per customer is low, less where it is high, and reduce the waste from leads nobody follows up. Keep a stage for each lead (new, contacted, appointment, customer) so the effect can be read stage by stage.
- **Moves**: Fix the comparison periods and the stage definitions before the change, and read results over a window covering the sales cycle (see 3.1).
- **Evidence**: General. Percentage gains quoted in case studies are unverified and not used; no published source quantifies the effect for a general business.
- **Trade-off**: A control period delays the verdict and keeps the result honest.
- **Does not hold when**: Volume is so small that any before-and-after difference is noise.
- Personal-data handling for uploaded identifiers: verify the current text (see ch08, 8.6).

## Checklist
1. "Qualified lead" defined with sales.
2. First response time set and measured.
3. Platform identifier stored in the CRM.
4. Only qualified stages fed back; test upload with a known lead.
5. Existing customers excluded from acquisition.

## Common mistakes
- Optimising on cost per lead.
- Expanded audiences left on by default.
- No owner for unclassified leads.
- Relying on platform storage instead of the CRM.

## Handoffs
Paid media planning, attribution, return per channel -> `conversion-and-paid-growth`. Pricing a deal -> `pricing-and-sales-negotiation`.
