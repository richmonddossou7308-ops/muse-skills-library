# Chapter 19: CRM, Pipeline and Sales-Side Measurement

## Purpose
How to measure the part of the journey that happens after a form is filled: leads, stages, deals, channels, customers kept. This chapter covers data governance for the fields you use, stage indicators, cost per customer by channel, adoption of the CRM itself and the shape of sales reports. Break-even and ad-profit arithmetic are in 8.6 and in `paid-media-management` (chapter 1); customer-level lifetime value is in chapter 11. Ratios quoted as conventions are context, not targets (snapshot 2026-12-04).

## 19.1 Data governance: owner, source, standard

**Principle.** Data governance sets who owns the data, what quality standard it must meet and how it may be used; fields nobody uses are not collected.

**How it works.** For each critical field, state the decision it supports, an authoritative source and an owner. Validate data when the record is created rather than cleaning it later; clean only when cleaning unblocks a decision. Quality dimensions usually named are accuracy, completeness, consistency, timeliness, validity and uniqueness. Revenue operations become strategic when shared reliable data guides decisions on investment, segments and process; a practical test is that before a budget or segment decision someone asks the data and gets a trusted answer. If the same numbers are still debated meeting by meeting, governance and process come first.

**Moves.**
- Make a field register: field, decision supported, source, owner, quality rule.
- Add a required origin field at record creation so every lead has a source (7.7, 11.5).
- Stop collecting fields that no report or decision uses.

**Evidence.** general (the quality dimensions are standard; formal frameworks exist and are not detailed here); the maturity test is a synthesis.

**Trade-off.** Required fields slow data entry and raise data quality.

**Does not hold when.** A single person runs a very small pipeline; a short field list in one sheet is enough.

Regulated topic (personal data in a CRM, Italy/EU, snapshot 2026-12-04): a legal basis, a notice and retention limits apply; verify the current text (chapter 5).

## 19.2 One volume, one conversion, one speed per stage

**Principle.** Each funnel stage gets one volume indicator, one conversion indicator and one speed indicator, defined once and owned.

**How it works.** Typical CRM KPIs are conversion rates between stages, lead follow-up time, customer satisfaction, return and customer lifetime value. Keep the set small, define each indicator once, give each an owner. Closing rates come from your own history for each stage, not from assumed values: keep one row per deal with the date it entered and left each stage, and treat early rates as hypotheses. Around thirty to fifty cases per stage is a prudence heuristic, not a standard. For cold outreach, replies and booked meetings are the main results and clicks secondary, because opens are unreliable (15.2); segment by group, not only in total.

**Moves.**
- Build the deal table first; compute the rates from it.
- Say the sample size beside each rate; mark rates below the heuristic as provisional.
- Read stage conversions before volumes (14.4).

**Evidence.** general (stage indicators, deal-table method); vendor-benchmark (KPI list from a vendor article); practitioner (sample heuristic).

**Does not hold when.** The cycle is so long that few deals complete in the review window; read stage speed and stalled deals instead.

## 19.3 Cost per customer, by channel and in full

**Principle.** Compare channels by cost per acquired customer, not by cost per lead, and count all the cost, including the time of the people who run the channel.

**How it works.** Simple acquisition cost is marketing cost divided by customers acquired; full acquisition cost adds salaries, software and other sales and marketing costs. A channel with many cheap leads and few customers can cost more per customer than one with fewer, dearer, qualified leads. A channel run on the founder's time looks free but is not: attribute hours to each channel (an estimate, recorded consistently). Each channel is also described with the same four CRM numbers: opportunities generated, win rate, average value and cycle length; together they give pipeline velocity per channel and show where to move time and budget. If acquisition cost is above the margin you can actually earn per customer, the problem is the business model, not the ad (8.6). For an early product, separate paid from organic acquisition, because a blended average hides whether paid campaigns work (20.1).

**Moves.**
- Record source, campaign, status and deal value for every lead; divide each channel's total sales and marketing spend by its new customers.
- Map channels (outbound, advertising, existing clients, referrals, inbound) with identical stage definitions, review monthly and take an explicit decision on where to shift effort.
- Test a change to stage definitions for a fixed window before making it permanent.
- Compare lifetime value with acquisition cost by source and by segment (11.11); basic lifetime value is in 11.3.

**Evidence.** general (cost definitions, arithmetic); practitioner (four numbers per channel, pipeline velocity). The conventional 3-to-1 ratio of lifetime value to acquisition cost and the "below 1 to 1 loses money" statement are conventions, specific to subscription software in origin, and do not transfer unchanged to agencies or service businesses; adapt to margin and horizon.

**Trade-off.** Full cost is more honest and harder to collect; time attribution is rough.

**Does not hold when.** A channel has so few customers that cost per customer is one or two cases; read the cases.

## 19.4 Retention and churn for services

**Principle.** Retention and churn are computed over the same period: retention is the share of customers at the start still active at the end, excluding new ones; churn is one minus retention.

**How it works.** Count customers at the start of the quarter, count how many remain at the end without counting newly acquired ones, then compute both. For services, track average contract value beside order-based averages: a higher average value does not guarantee higher profit if margins or refunds get worse. Attrition can also include clients who keep using the service but less than before; define the rule in advance. Lifetime value from average revenue per account, gross margin and churn needs revenue and churn in the same period; few customers make the estimate fragile; past value is a snapshot, not a forecast.

**Moves.**
- Define "active" in writing before computing retention.
- Compare lifetime value across segments or acquisition sources to guide acquisition spend.

**Evidence.** general; primary-source (lifetime value formula from a published software-metrics definition).

**Does not hold when.** Contracts fix the term; churn then happens at renewal (11.2).

## 19.5 Measuring adoption of the CRM itself

**Principle.** Adoption is measured at fixed checkpoints against thresholds set before launch; login counts alone do not show whether the tool is useful.

**How it works.** Indicators fall into three families: adoption, data quality and commercial results. Check usage at around 30, 60 and 90 days against thresholds written in advance, and watch signals such as weekly login share and response time to leads. Useful indicators: task completion, conversion between stages, pipeline speed, data completeness, win rate and the share of deals without a next-action date. A sudden drop in win rate can reflect a badly maintained pipeline rather than weaker selling: check the data first. Define three to five indicators before launch, each linked to a decision. Thresholds in the sources are suggestions, not research; set them from your team's baseline.

**Moves.**
- Write thresholds and checkpoints before the tool goes live.
- Add health signals: deals without a next step, deals stalled for two to three weeks (the exact number depends on cycle length).

**Evidence.** platform-statement (vendor guidance; thresholds are suggestions); practitioner.

**Does not hold when.** The team is one person; track data completeness only.

## 19.6 The sales dashboard and the weekly report

**Principle.** A sales report shows a few metrics, always in the same way, each tied to a question, with one definition and one owner; the CRM is the single source of truth.

**How it works.** A useful set: conversion by stage, win rate, cycle length and pipeline velocity, plus health signals; about five to seven numbers, beyond which nobody reads. A broader structure covers pipeline health (coverage, stage conversion, cycle length), results (closed revenue, forecast, average deal value, win rate) and the activities that link to outcomes. Chart types follow questions: single values for current state, bars for comparison, lines for trend, funnels for stage conversion, tables for individual deals. Write what "qualified opportunity", "win rate" and "pipeline value" mean, with an owner for each definition. Different roles need different views: sellers watch daily activity, managers weekly pipeline health, leadership monthly revenue and forecast accuracy (cadences are a vendor suggestion). A report that depends on manual copying will die: connect each indicator to a live CRM field or view. Send one weekly report at a fixed time to everyone, in the same form, with a short comment; do not accept updates that exist only in spreadsheets or chat.

**Moves.**
- Break win rate and cycle time down by segment before deciding anything (18.3).
- Before building a report, confirm every number comes from a live field.
- Keep a shared place where definitions are written; every number needs a question, a threshold and an action (17.6).

**Evidence.** platform-statement (structures and cadences from vendor guides; mapping of charts is a convention); practitioner (about six or seven numbers; stalled-deal signals).

**Trade-off.** One shared report limits personalisation and ends version arguments.

**Does not hold when.** A team is too small for roles; one weekly sheet of five numbers is enough.

## 19.7 The loop from lead to sale back to the ad platform

**Principle.** When the sale happens offline, the ad platform sees only the form; the outcome can be sent back only if the click identifier was stored with the lead.

**How it works.** Mark the business actions (contact request, booking, purchase) as key events and confirm each with a real test submission from a phone, with and without consent. Save the click identifier with each lead in the CRM; when the lead becomes a customer, send the outcome back with conversion type, timestamp and, where supported, hashed first-party data. Keep one shared identifier from the click to the CRM to the sale, update lead status at each stage (booked, attended, sold) and start with one event: compare the platform's count with the business records before adding more. Dates and APIs for uploads change; windows are in 6.7. Consent applies to this data (chapter 5).

**Moves.**
- Test the form, the identifier capture and the CRM record end to end before sending outcomes.
- Add UTM tags to link each campaign to its visits (2.4).

**Evidence.** platform-statement (upload route; any vendor-reported uplift is not independent); practitioner (start with one event).

**Does not hold when.** The sales cycle outlasts the identifier's retention window (6.7).

Regulated topic (personal data sent to ad platforms, Italy/EU, snapshot 2026-12-04): verify the current text (5.6, 5.7).

## Checklist
1. Field register with source and owner; origin field required.
2. One volume, conversion and speed indicator per stage; rates from a deal table.
3. Cost per customer by channel, with time cost, on one stage vocabulary.
4. Retention defined over a fixed period; "active" written down.
5. Adoption thresholds written before launch.
6. Five to seven report numbers, each with owner and action.
7. Click identifier stored with every lead.

## Handoffs
- Customer-level analytics: chapter 11. Break-even and ad profit: 8.6, `paid-media-management`. KPI design: chapter 17.
- Pricing and sales method: `pricing-and-sales-negotiation`. Consent: chapter 5.
