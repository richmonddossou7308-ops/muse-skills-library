# Chapter 11: Launch Control, Diagnosis, Policy and AI-Assisted Analysis

## Purpose
What to check before launch, how to diagnose a drop, how to handle rejected ads and restrictions, and how to use AI and automation on campaign data without handing it the spending decision. Policy wording differs by language and country; check the current official text.

## 11.1 Prerequisites and pre-launch checklist
- **Principle:** Four prerequisites come before any ad: working tracking, an offer and landing page that convert, known unit economics, and enough creative variants to test. Paid traffic amplifies whatever the store or profile already does; it does not replace a good product and page.
- **How it works:** Efficiency improves by checking levers in a fixed order: tracking and data quality, offer and landing page, new creatives, exclusions, consolidation of fragmented campaigns, reduction of overlap between channels. A pre-launch checklist catches most problems before budget is spent.
- **Moves:** Go through a fixed checklist with real account data, not from memory: budget approved, stop threshold set, creatives and audiences ready, objective-format-audience-tracking aligned, a named person with a decision time for anomalies, a signed list of who verified what. Schedule a recurring checkout check in a real browser so a theme or app change that breaks checkout shows up the same day. Write a one-page plan including the optimisation rule. Decision rules are written before launch, not after reading the numbers.
- **Evidence:** general, practitioner.
- **Trade-off:** Checklists take time on small campaigns.
- **Does not hold when:** The campaign is a throwaway micro-test; still verify tracking.
- **Regulated note:** Consent and data protection in Italy/EU are regulated; snapshot 2026-12-04; verify the current text.

## 11.2 Diagnose before changing
- **Principle:** When results drop, diagnose before changing anything: stop frequent edits, then rule out tracking, then recent changes (creative, offer, site speed), then market conditions (seasonal cost peaks).
- **Moves:** Verify conversions are recorded; change one campaign at a time and leave the rest untouched. Wait at least one full conversion cycle before judging a change to targets. When cost per lead changes suddenly, read the qualification rate week by week, find the week it broke, and compare the account changes made in that week. Check the auction report: it separates budget limits from ranking limits. Rank ads on one value combining click-through and conversion, not click-through alone. Judge paid campaigns by cost per qualified lead or opportunity, not cost per click.
- **Evidence:** general; platform-statement for auction reports.
- **Trade-off:** Waiting delays fixes.
- **Does not hold when:** Spending runs far beyond the stop threshold; stop first.
- **Sources disagree:** Users report drops coinciding with platform updates; unconfirmed, a hypothesis only.

## 11.3 Rejections and restrictions
- **Principle:** A rejected ad is fixed by changing the ad or appealing an error, not by evading review. A disapproved ad concerns one piece of content; an account restriction is more serious and needs documentation and an appeal.
- **Moves:** Read the rejection reason and edit so the ad complies; an edited ad is reviewed again; request review if it looks like an error; keep payment and business identity details in order. Describe what the product does, not what the viewer is or has: copy must not assert or imply personal attributes (health condition, religion, sexual orientation).
- **Evidence:** general; the exact restricted list was not verified against the official policy.
- **Risk:** Buying accounts, or creating a new account, domain or page to keep advertising after a restriction, can be read as circumvention and worsen the position. Use the official review route.

## 11.4 AI and automation on campaign data
- **Principle:** AI can analyse exported reports and suggest patterns and tests; budget and pause decisions stay with a person, with enough data and recalculated numbers. Automate the alert and keep the decision that spends money in human hands.
- **How it works:** Platform-hosted scripts run on the platform's infrastructure, read account data, change campaigns and bids, and can be previewed before scheduling. Automation written with an AI assistant should start as a report or an alert, not a change, and be read and checked before touching live spend. Bulk edits are safer when prepared offline, reviewed before upload and recorded. An AI-generated starting list of search terms must be checked in the platform tool.
- **Moves:** Give the model context (target cost per acquisition, margin); remove identifiers before sending customer data; use an approved tool; recompute any figure it returns.
- **Evidence:** platform-statement (scripts), practitioner.
- **Does not hold when:** Data are too sparse to analyse.
- **Risk:** Sending customer search data to an unapproved tool; letting a script change spend unreviewed.

## 11.5 Safe bulk edits, scripts and weekly review
- **Principle:** Bulk edits and scripts change many items at once, so errors scale. Prepare edits offline, review as drafts, record them, and keep the original.
- **How it works:** When editing existing ads from a spreadsheet, mark the original column rather than deleting it and add a column with new values, so each ad keeps its history. Platform-hosted scripts have a time cap per run and an item cap per iterator, and changes already made remain if a run times out (dated limits; check the documentation); a timeout does not mean nothing changed.
- **Moves:** Review the preview and errors before applying and keep a copy of the original report; check the account after every timeout; run first versions of generated code in preview or report-only mode; use rules and scripts for alerts (budget ceiling, spike pause, overnight reports of useless search terms) and review any change that costs money. Change one thing at a time and wait one or two conversion cycles; compare two ads at the same time, budget and audience, reading cost per result, then volume, then quality, with the conversion delay excluded. Re-read the pre-launch checklist against the actual account on launch day.
- **Evidence:** platform-statement (limits, offline edits), practitioner (alert-only automation; one small agency).
- **Trade-off:** Review steps slow routine work.
- **Does not hold when:** The edit touches a handful of items.
- **Risk:** Fully automatic management of negatives, or AI-generated text published without review. Safe alternative: automate the warning, review the action.

## 11.6 Restriction evidence, rules and exported data for AI
- **Principle:** Prepare before a restriction happens: verified domains, direct links, documented claims, a second administrator on the business account. When one happens, record dates, screenshots and case numbers and appeal through the official route; outcomes vary and are not guaranteed.
- **How it works:** Automatic rules run when a condition is met and suit alerts and budget protection better than aggressive intervention, because early data is noisy and automated delivery already reduces spend on weak groups. Rules can be paused and reactivated without being deleted. AI-assisted analysis works on exported data (cost, clicks, click-through, conversions, acquisition cost, return, search terms), asking for outlier acquisition costs, search terms that waste budget, signs of fatigue, the best headline combinations and hypotheses for the next two weeks; recalculate key figures in a spreadsheet.
- **Moves:** Notify on a rise in frequency or cap spend after a minimum test period instead of pausing automatically; choose thresholds from your own data. Give AI exports, not screenshots, because models can invent ad identifiers from images; check every identifier against the account. Set the sample needed before deciding per test.
- **Evidence:** platform-statement (rules), practitioner (restriction handling, export advice).
- **Does not hold when:** Data are too sparse to analyse.
- **Risk:** Automatic pausing on early data can stop a good ad or fight the platform's optimisation. Safe alternative: alerts and spend limits. Opening a new account, domain or page after a restriction can be read as circumvention (11.3).

## Checklist
1. Four prerequisites met; levers checked in order.
2. Pre-launch list signed; stop rule and owner named.
3. Drop diagnosed in order: tracking, changes, market.
4. Rejections fixed by editing or appeal.
5. AI reads and suggests; a person approves spend.
