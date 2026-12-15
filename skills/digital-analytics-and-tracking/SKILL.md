---
name: digital-analytics-and-tracking
description: "Evergreen practice of measuring digital marketing and products: business question to KPIs and comparisons; the event-based analytics model, campaign parameters, cross-domain; tag management, data layer, audit, server-side tagging; cart, purchase, lead and form tracking with store reconciliation; consent, cookies and data governance (Italy/EU theory); ad-platform conversion signals; credit versus cause and mix modelling; search and SEO reporting; churn, LTV, RFM; KPI design; CRM measurement; experiments; store, email, SMS, event, PR and social KPIs; data strategy and quality; click-parameter trigger conditions, checkout step numbering, mix-model inputs, LTV curves; reports and assistant-assisted analysis. Use when the user sets up, audits, reads or reports on tracking and analytics, or asks why two numbers disagree. Labels evidence level. No legal advice; running campaigns goes to paid-media-management and conversion-and-paid-growth; SEO work goes to seo-practice."
allowed-tools: Read
argument-hint: [tracking problem, report, metric, or chapter number]
---

# Digital Analytics and Tracking
**Chapters**: 22 | **Corpus**: practitioner notes and platform documentation on web analytics, tag management, ad measurement, search reporting and customer analytics | **Snapshot**: 2026-12-04

## Role and Boundaries

This skill **structures how things are measured, wired, verified and reported**: what to define before tagging, how to read the numbers, where they break and what to say about them. The person owns the business goal, the client data and the decision.

| This skill decides | This skill hands off |
|---|---|
| KPI and denominator definitions, comparison method, event and parameter plans, tag and data-layer structure, QA and audit order, reconciliation, report structure | Running and optimising campaigns, budgets, creative -> `paid-media-management`, `conversion-and-paid-growth` |
| How to read search data, attribution, churn and LTV without over-claiming | SEO work itself (on-page, technical, local) -> `seo-practice`, `local-seo-and-service-sites`; AI-search visibility tactics -> `geo-ai-visibility` |
| What to test and how to read it | Experimental design and statistics -> `scientific-thinking`, `behavior-and-decision-science` |
| Where consent and personal data constrain tracking (dated theory, Italy/EU) | Legal assessment, DPIA, contracts -> a qualified professional |
| Report structure and chart rules | Visual design of decks and charts -> `presentation-design`, `graphic-designer`; custom scripts and pipelines -> `coding-with-agents`, `software-engineering-practice` |

**Stay in lane.** No legal advice, no promises of results. Platform names, defaults, limits, report menus and score scales change: they are dated snapshots (2026-12-04) and each chapter says what to re-check. Figures quoted as platform statements are orientation only.

## Facts vs Positions: how evidence is labelled

- **primary-source / platform-statement**: documented by the platform or by the method's publisher; dated, re-check.
- **general**: standard analytics or statistics practice.
- **practitioner**: one or a few practitioners; a checklist item, not a diagnosis.
- **vendor-benchmark**: a seller's figure; context, never a target.
- Where sources disagree, the section says "Sources disagree".

## How to Use This Skill

Diagnose first: what decision depends on the number, which system produced it, what changed (release, setting, consent banner, campaign), and what the business records say. Then start from the chapter.

| Task | Start with | Then |
|---|---|---|
| Defining KPIs, reading a number, comparisons, missing data | [ch01](chapters/ch01-measurement-foundations-and-honest-reading.md) | ch13 |
| Events, users, sessions, channels, UTM, cross-domain, reports | [ch02](chapters/ch02-analytics-platform-model-events-users-sessions-channels.md) | ch03 |
| Tag manager, data layer, preview, audit, server-side tagging | [ch03](chapters/ch03-tag-management-data-layer-and-server-side-tagging.md) | ch05 |
| Forms, purchases, store reconciliation | [ch04](chapters/ch04-ecommerce-and-lead-tracking.md) | ch03, ch02 |
| Consent, personal data, retention, access | [ch05](chapters/ch05-consent-privacy-and-data-governance.md) | ch03 |
| Ad-platform events, dedup, matching, offline sales | [ch06](chapters/ch06-ad-platform-conversion-signals.md) | ch07 |
| Models and windows, blended ratio, holdouts and lift, one reference source, diagnosing a drop | [ch07](chapters/ch07-attribution-incrementality-and-mix-modelling.md) | ch06 |
| Paid-media metrics on small budgets | [ch08](chapters/ch08-paid-media-metrics-and-unit-economics.md) | ch06 |
| Social and content measurement, sentiment | [ch09](chapters/ch09-social-video-and-content-measurement.md) | ch01 |
| Search data, brand split, seasonality, SEO reports, AI visibility | [ch10](chapters/ch10-search-and-seo-measurement-and-reporting.md) | ch13 |
| Activation, churn, LTV, RFM, referral, NPS, cohort payback | [ch11](chapters/ch11-customer-analytics-retention-ltv-and-referral.md) | ch12 |
| Quant plus qual, small samples | [ch12](chapters/ch12-experiments-and-qualitative-evidence.md) | ch01 |
| Recurring reports, assistant analysis, tool choice | [ch13](chapters/ch13-reporting-dashboards-and-assistant-assisted-analysis.md) | ch01 |
| Store KPI definitions, revenue levers, funnel steps, promotion periods | [ch14](chapters/ch14-store-kpis-promotions-and-funnel-reading.md) | ch04, ch07 |
| Email and content links, open rates, automation goals, content levels | [ch15](chapters/ch15-email-automation-and-content-link-measurement.md) | ch02, ch12 |
| Events, PR, brand indicators, ad attention | [ch16](chapters/ch16-event-pr-and-brand-measurement.md) | ch11, ch12 |
| Sample size, stopping, heatmaps, baselines | [ch12](chapters/ch12-experiments-and-qualitative-evidence.md) | ch15 |
| Profile audit, video judging, stories, competitor benchmarks | [ch09](chapters/ch09-social-video-and-content-measurement.md) | ch13 |
| Choosing KPIs, north star, leading indicators, monitoring versus analysis | [ch17](chapters/ch17-kpi-design-leading-indicators-and-monitoring.md) | ch14, ch13 |
| Analysis type by question, segments, drops, counting limits | [ch18](chapters/ch18-reading-data-by-question-segments-and-counting-limits.md) | ch07, ch02 |
| CRM data, pipeline stages, cost per customer by channel, sales reports | [ch19](chapters/ch19-crm-pipeline-and-sales-side-measurement.md) | ch11, ch06 |
| New product, fit survey, smoke test, churn warning, launch baseline | [ch20](chapters/ch20-early-stage-product-and-launch-measurement.md) | ch11, ch17 |
| Store data-layer pushes, trigger order and payload checks | [ch04](chapters/ch04-ecommerce-and-lead-tracking.md) (4.7) | ch03 (3.6) |
| Order-export questions, RFM variants, campaign uplift, model-based LTV | [ch11](chapters/ch11-customer-analytics-retention-ltv-and-referral.md) (11.12 to 11.15) | ch19 |
| Test split check, URL tests, segment wins | [ch12](chapters/ch12-experiments-and-qualitative-evidence.md) (12.8) | ch18 |
| Cart quantities, checkout options, lead steps, offline events | [ch04](chapters/ch04-ecommerce-and-lead-tracking.md) (4.8, 4.9) | ch03 |
| Automated bidding signals, installation order, imported-conversion lag | [ch06](chapters/ch06-ad-platform-conversion-signals.md) (6.11) | ch07 |
| Attribution model families, adstock, mix modelling, out-of-home, bookings | [ch07](chapters/ch07-attribution-incrementality-and-mix-modelling.md) (7.8, 7.9) | ch12 |
| Low-volume campaign blocks, early fatigue sign, CTR limits | [ch08](chapters/ch08-paid-media-metrics-and-unit-economics.md) (8.9) | ch07 |
| Weekly video review, hits versus misses, follower yield | [ch09](chapters/ch09-social-video-and-content-measurement.md) (9.16) | ch12 |
| Indexing status, competing pages, search analysis sequence | [ch10](chapters/ch10-search-and-seo-measurement-and-reporting.md) (10.14) | ch13 |
| Retention metric set, effort score, flows versus repeat orders | [ch11](chapters/ch11-customer-analytics-retention-ltv-and-referral.md) (11.16) | ch15 |
| Assistant analysis of exports, unused dashboards | [ch13](chapters/ch13-reporting-dashboards-and-assistant-assisted-analysis.md) (13.9) | ch21 |
| Payment methods, listing pages, peak period, vendor cases | [ch14](chapters/ch14-store-kpis-promotions-and-funnel-reading.md) (14.6) | ch04 |
| Email frequency, SMS metrics | [ch15](chapters/ch15-email-automation-and-content-link-measurement.md) (15.5) | ch11 |
| Audience and usage figures, podcast, virtual platforms, outdoor | [ch16](chapters/ch16-event-pr-and-brand-measurement.md) (16.6) | ch07 |
| Data strategy, data quality, architecture, measurement plan | [ch21](chapters/ch21-data-strategy-quality-and-operating-models.md) | ch13, ch19 |
| Cookies, browser policy, untracked share, server-side outline, retiring a platform | [ch22](chapters/ch22-cookies-browser-policy-and-platform-lifecycle.md) | ch05, ch06 |
| Ad traffic by click-parameter conditions, automatic versus manual tagging | [ch02](chapters/ch02-analytics-platform-model-events-users-sessions-channels.md) (2.12) | ch03 |
| Checkout step numbering, platform form versus landing-page conversion | [ch04](chapters/ch04-ecommerce-and-lead-tracking.md) (4.10, 4.11) | ch06 |
| Consent platform order, accept-all and reject-all preview test | [ch05](chapters/ch05-consent-privacy-and-data-governance.md) (5.9) | ch03 |
| Mix-model inputs, generalising tested lift | [ch07](chapters/ch07-attribution-incrementality-and-mix-modelling.md) (7.10) | ch12 |
| LTV curve by first source or launch week | [ch11](chapters/ch11-customer-analytics-retention-ltv-and-referral.md) (11.17) | ch02 |
| Quick checks and formulas | [cheatsheet](cheatsheet.md) | glossary |

## The Core Principles (recurrence order)

1. **Start from a decision**, then choose the metric.
2. **A number needs a comparison, a denominator, a period and a source.**
3. **Missing is not zero; estimates are labelled as estimates.**
4. **Different tools will not match**: reconcile by method, with business records as reference.
5. **One sender per event; one identifier per transaction.**
6. **Verify before trusting**: preview, live traffic, a real visit, a test order.
7. **Describing is not explaining**: causes are hypotheses until tested.
8. **Credit is not cause**: platform attribution is not incrementality.
9. **Consent applies on every path**, including server-side.
10. **Log every configuration change**; history depends on settings made earlier.
11. **Sum then divide; median beats mean** where outliers exist.
12. **A report ends with a decision and the next test.**

## Chapter Index

| # | Chapter | Covers |
|---|---|---|
| 01 | [Measurement Foundations and Honest Reading](chapters/ch01-measurement-foundations-and-honest-reading.md) | Questions, KPIs, denominators, missing data, ratios, hypotheses |
| 02 | [The Analytics Platform Model](chapters/ch02-analytics-platform-model-events-users-sessions-channels.md) | Events, users, sessions, scopes, channels, cross-domain, explorations, retention, reconciliation |
| 03 | [Tag Management, Data Layer and Server-Side Tagging](chapters/ch03-tag-management-data-layer-and-server-side-tagging.md) | Container, triggers, data layer, preview, audit, server container |
| 04 | [E-commerce and Lead Tracking](chapters/ch04-ecommerce-and-lead-tracking.md) | Forms, purchase integrity, store as source of truth |
| 05 | [Consent, Privacy and Data Governance](chapters/ch05-consent-privacy-and-data-governance.md) | Consent state, server-side limits, personal data, retention, access (Italy/EU, dated) |
| 06 | [Ad-Platform Conversion Signals](chapters/ch06-ad-platform-conversion-signals.md) | Browser plus server, dedup window, match quality, primary versus secondary, offline uploads, value rules, calls |
| 07 | [Attribution, Incrementality and Mix Modelling](chapters/ch07-attribution-incrementality-and-mix-modelling.md) | Credit versus cause, holdouts |
| 08 | [Paid Media Metrics and Unit Economics](chapters/ch08-paid-media-metrics-and-unit-economics.md) | Metric levels, pre-click and post-click, reach and fatigue, video chain, break-even, audits, custom metrics |
| 09 | [Social, Video and Content Measurement](chapters/ch09-social-video-and-content-measurement.md) | Appreciation versus conversion, sentiment, rubrics, social KPIs, video analytics, creators, dashboards |
| 10 | [Search and SEO Measurement and Reporting](chapters/ch10-search-and-seo-measurement-and-reporting.md) | Search data, brand split, seasonality, AI visibility, reports, forecasts |
| 11 | [Customer Analytics](chapters/ch11-customer-analytics-retention-ltv-and-referral.md) | Activation, churn, LTV, RFM, referral, NPS |
| 12 | [Experiments and Qualitative Evidence](chapters/ch12-experiments-and-qualitative-evidence.md) | Tool mix, small samples, controlled tests |
| 13 | [Reporting, Dashboards and Assistant-Assisted Analysis](chapters/ch13-reporting-dashboards-and-assistant-assisted-analysis.md) | Report production, data prep, tool choice, decision dashboards, review rhythms, report anatomy |
| 14 | [Store KPIs, Promotions and Funnel Reading](chapters/ch14-store-kpis-promotions-and-funnel-reading.md) | Metric definitions, revenue levers, KPI governance, funnel steps, promotion periods |
| 15 | [Email, Automation and Content Measurement](chapters/ch15-email-automation-and-content-link-measurement.md) | Tagged links for email and content, open rates, control groups, content levels |
| 16 | [Event, PR and Brand Measurement](chapters/ch16-event-pr-and-brand-measurement.md) | Event evaluation, survey timing, PR outcomes, brand indicators, ad attention |
| 17 | [KPI Design, Leading Indicators and Monitoring](chapters/ch17-kpi-design-leading-indicators-and-monitoring.md) | KPI tests, north star, leading and lagging, vanity, monitoring versus analysis |
| 18 | [Reading Data by Question](chapters/ch18-reading-data-by-question-segments-and-counting-limits.md) | Analysis types, cutting a drop, segments, cohorts, time between steps, counting limits, spread |
| 19 | [CRM, Pipeline and Sales-Side Measurement](chapters/ch19-crm-pipeline-and-sales-side-measurement.md) | Data governance, stage indicators, cost per customer, retention, CRM adoption, sales reports, lead-to-sale loop |
| 20 | [Early-Stage Product and Launch Measurement](chapters/ch20-early-stage-product-and-launch-measurement.md) | Channel cost, cohorts by source, fit survey, smoke test, churn warning, launch baseline |
| 21 | [Data Strategy, Quality and Operating Models](chapters/ch21-data-strategy-quality-and-operating-models.md) | Decision-first strategy, disciplines, analysis types, quality threats, architecture, operating models, measurement plan |
| 22 | [Cookies, Browser Policy and Platform Lifecycle](chapters/ch22-cookies-browser-policy-and-platform-lifecycle.md) | Cookies and users, browser policy, untracked share, server-side outline, retiring a platform (Italy/EU, dated) |

## Topic Index

- **Denominator, comparison, estimates**: ch01 (1.2, 1.3). **Ratios, median**: ch01 (1.4).
- **Sessions, users, key events**: ch02 (2.1, 2.2). **UTM and channels**: ch02 (2.4). **Cross-domain**: ch02 (2.5).
- **Retention, sampling, export, change log**: ch02 (2.7). **Reconciling tools**: ch02 (2.9).
- **Data layer**: ch03 (3.2). **Audit order**: ch03 (3.4). **Server-side**: ch03 (3.5).
- **Forms**: ch04 (4.1). **Duplicate purchases**: ch04 (4.2).
- **Consent**: ch05 (5.1). **Access hygiene**: ch05 (5.5).
- **Deduplication, matching, offline**: ch06 (6.5, 6.7). **Primary versus secondary conversions**: ch06 (6.6). **Attribution windows**: ch07 (7.2). **Blended ratio**: ch07 (7.3). **Holdout, brand pause, lift**: ch07 (7.4). **Diagnosing a drop**: ch07 (7.6).
- **Click-to-visit gap, tagged links**: ch02 (2.10, 2.11). **Pre-sale test**: ch04 (4.4). **Consent to ad tags, hashing, sensitive pages**: ch05 (5.6, 5.7).
- **Break-even, audits, custom metrics, video ad chain**: ch08 (8.2 to 8.8). **Social KPIs, video analytics, creators**: ch09 (9.4 to 9.9). **Cohort payback**: ch11 (11.8).
- **Brand versus non-brand, seasonality, AI visibility**: ch10. **LTV, churn, referral**: ch11.
- **Store event set, one signal per landing page**: ch04 (4.5, 4.6). **Consent proof by network test**: ch05 (5.8). **One tag source per platform**: ch06 (6.10). **Ask customers how they found you**: ch07 (7.7).
- **Profile audit, stories, video judging, benchmarking**: ch09 (9.10 to 9.14). **Tool families, traffic drop, trend index, third-party estimates**: ch10 (10.7 to 10.12).
- **Retention curve, voluntary versus involuntary churn, win-back, CAC with LTV**: ch11 (11.9 to 11.11). **Sample size, stopping, heatmaps, baseline**: ch12 (12.4 to 12.7). **Review rhythm, report anatomy**: ch13 (13.6, 13.7).
- **Metric definitions, revenue levers, KPI governance, funnel steps, promotions**: ch14. **Email opens, automation control groups, content levels**: ch15. **Event, PR, brand, attention**: ch16.
- **KPI tests, north star, vanity, monitoring**: ch17. **Analysis by question, segments, counting limits**: ch18. **Data governance, stage indicators, channel cost, CRM adoption, sales report**: ch19. **Fit survey, smoke test, churn warning, launch**: ch20.
- **Trigger order, payload check**: ch03 (3.6). **Store pushes**: ch04 (4.7). **Order export, RFM variants, uplift, model LTV, CSAT**: ch11 (11.12 to 11.15). **Split check, segment wins**: ch12 (12.8). **Spreadsheet dashboard**: ch13 (13.8). **Substantive comments, raw exports**: ch09 (9.15). **No volume is not no demand**: ch10 (10.13).

- **Cart events, lead steps, offline events**: ch04 (4.8, 4.9). **Automated bidding signals**: ch06 (6.11). **Model families, Shapley, adstock, mix modelling**: ch07 (7.8, 7.9). **Low-volume blocks, early fatigue sign**: ch08 (8.9).
- **Weekly video review, hits and misses**: ch09 (9.16). **Indexing, competing pages, analysis sequence**: ch10 (10.14). **Retention set, effort score**: ch11 (11.16). **Assistant analysis of exports**: ch13 (13.9). **Payment methods, peak period**: ch14 (14.6). **SMS, frequency**: ch15 (15.5). **Audience figures, offline media**: ch16 (16.6).
- **Click-parameter conditions**: ch02 (2.12). **Checkout step numbering, instant form versus landing page**: ch04 (4.10, 4.11). **Consent order and preview test**: ch05 (5.9). **Mix-model inputs, generalising lift**: ch07 (7.10). **LTV curve**: ch11 (11.17).
- **Data strategy, quality, operating models**: ch21. **Cookies, browser policy, untracked share, platform retirement**: ch22.

## Related Skills

- `paid-media-management`, `conversion-and-paid-growth`: running campaigns and improving conversion.
- `seo-practice`, `local-seo-and-service-sites`, `geo-ai-visibility`: the SEO work this skill measures.
- `scientific-thinking`, `behavior-and-decision-science`: evidence, statistics, tests.
- `marketing-mba`: strategy that the metrics serve.
- `coding-with-agents`, `software-engineering-practice`: custom scripts and pipelines.
- `presentation-design`: presenting results.
- `paid-media-management` (chapter 1): break-even and POAS arithmetic; this skill reads the numbers, that one sets them.

## Scope & Limits

Built from practitioner notes and platform documentation. Platform interfaces, defaults, limits, delays and score scales are snapshots (2026-12-04) and change; vendor figures are context, not targets. Consent and data-protection sections are dated theory for Italy and the EU, not legal advice: verify the current text. Brand, product and price information is deliberately excluded.
