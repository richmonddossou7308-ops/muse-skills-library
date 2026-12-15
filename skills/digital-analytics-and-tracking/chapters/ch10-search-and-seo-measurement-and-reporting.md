# Chapter 10: Search and SEO Measurement and Reporting

## Purpose
How to read search performance data, separate brand from non-brand demand, handle seasonality, measure visibility in AI answers, and write a report that leads to decisions. This chapter is about measurement and reporting; on-page, technical and local SEO work belongs to `seo-practice` and `local-seo-and-service-sites`. Report names, row limits and retention are platform-specific and change (snapshot 2026-12-04).

## 10.1 Search data is a sample

**Principle.** Search performance reports give a representative sample, not a complete inventory; many searches end without a click.

**How it works.** There are row limits and not every row is guaranteed to be returned. External statistics on no-click searches vary by region, device and period, so percentages from outside are not interchangeable with your own.

**Moves.**
- Aggregate by query, page, country, device or date before giving data to a model; use read-only access.
- Measure your own search-driven visits and impressions over time; when citing an outside statistic, state its country, period and source type.

**Evidence.** platform-statement (row limits); vendor-benchmark (clickstream study, dated and noted as such by its authors).

**Does not hold when.** The report is exported in full through an API with no limits; verify the current documentation.

## 10.2 Brand and non-brand

**Principle.** Brand queries show existing awareness; non-brand queries show the ability to attract people who do not know the brand. Mixing them can make a site look healthier than it is.

**How it works.** A query filter built with a regular expression covering the brand name, its variants and common misspellings, compared with the inverse filter, separates the two. Read brand for trust, non-brand on categories and products for acquisition, and non-brand informational content for support along the buying path.

**Moves.** Build the filter once and reuse it in every report; anchor and test the pattern (3.3).

**Evidence.** general (industry practice; the platform does not define brand or non-brand itself). Single reports of informational pages with impressions but almost only brand clicks are anecdotes.

**Does not hold when.** The brand name is a common word; hand-check the split.

## 10.3 Seasonality, windows and trend tools

**Principle.** Month-on-month comparisons mislead for seasonal products; the same period of the previous year and a longer window show whether a drop is seasonal or specific to the site.

**How it works.** A long range shows whether the same dip happened last year. A public trend index is a relative share of searches (a 0 to 100 scale scaled to place and period), not an absolute volume; rare terms can show as zero and small peaks can be sampling noise. Several years separate a recurring cycle from an isolated spike, and "trending" lists can lag behind. If overall demand fell, a seasonal cause is likely; if only your site fell, look at pages and rankings; if impressions hold but clicks fall, look at titles and snippets.

**Moves.**
- Compare the last three months with the previous three and with the same period a year earlier.
- Check main queries in a trend tool; read the curve, not the numbers.
- Do not interpret small monthly variations; wait several months before calling a trend.

**Evidence.** platform-statement (reporting range, trend index definition); vendor-benchmark (one guide on trend lists).

**Does not hold when.** The product is new and has no history; compare with a close category.

## 10.4 Rhythm of upkeep

**Principle.** Recurring checks work on a fixed rhythm scaled to the share of revenue coming from organic search.

**Moves.** Weekly: errors and sudden drops. Monthly: brand and non-brand review. Quarterly: technical setup and indexed filters. Yearly: review against previous years. Where a channel carries most sales, check key metrics daily; use automatic alerts for anomalies.

**Evidence.** practitioner (industry practice, not a search-engine rule).

## 10.5 AI answers and measuring visibility

**Principle.** When AI summaries appear, people click traditional results less, so traffic alone can understate or overstate performance; track conversions, and add visibility metrics of their own.

**How it works.** Visibility in AI search is the share of AI answers, for a group of queries, in which the site appears. Inside the search console use the generative-performance reporting and query-group insights where available; outside it track prompt checks, mentions, referrals from AI tools in analytics, and conversions. Third-party tools sample prompts, so their numbers are not comparable with each other. When a drop may come from search features that answer directly, split informational queries into those with and without an AI overview and compare trends (one practitioner's suggestion, to test on your data).

**Moves.** Read a drop in clicks together with visibility data and conversions before concluding performance fell.

**Evidence.** primary-source (one 2025 survey of US adults on click behaviour; effect size varies by query type); platform-statement (reporting names change).

**Does not hold when.** The reports are unavailable for the property; then rely on conversions and referral data.

## 10.6 Reports and forecasts

**Principle.** An SEO report exists to decide: start from the client's business goal, show a few measures with comparisons, end with actions, state the limits.

**How it works.** A useful structure: objective, three indicators (non-brand traffic, conversions, revenue), what happened and why, next actions, risks. Include comparison with the previous month and year, ranking winners and losers, new and lost links, technical status, opportunities (keywords just below the first page, pages losing traffic) and a roadmap; write the summary last. A forecast is a range from a time-series model, assumptions written down before it is made, compared later on the same basis (same period, same topic clusters, non-brand only). The model cannot see pages created or removed, keyword changes, SERP feature changes or CTR changes, and effort is assumed constant. For negative or ambiguous results show the data that explains them (queries, month and year comparison, conversions beside traffic: loss may be in early-stage discovery). State that third-party tool figures are estimates, that search platforms give no guarantee of lasting effects and that recovery after a core update can take months. Present early gains as provisional.

**Moves.**
- Add a short comment to every chart on what it means for the business; state an action after each observation.
- Re-run the forecast periodically; if results fall below it, ask which assumption failed: indexing time, competition, seasonality, updates.

**Evidence.** general (structure); vendor-benchmark (forecast approach, one example where the model predicted a steeper drop than happened); platform-statement (no guarantee of lasting effect).

**Trade-off.** Plain-language limits can weaken a pitch and protect trust.

**Does not hold when.** The client's goal is not search-driven; keep the report short.

## 10.7 Tool families and cross-checking

**Principle.** SEO tools fall into three families, and no single tool is the truth.

**How it works.** Free platform tools show what the search engine sees of your own site; crawlers visit a site like a bot; paid databases of keywords, links and competitors give estimates. Use the platform tools for your own site's truth and third-party tools for competitor estimates, and cross-check at least two sources.

**Evidence.** general. Third-party figures are estimates.

**Does not hold when.** Never: even your own platform report is a sample (10.1).

## 10.8 Reading search metrics by definition

**Principle.** Clicks, impressions, click-through rate (clicks divided by impressions) and average position (of the best result of the site) answer different questions; read each with its definition and compare equivalent periods.

**How it works.** Filter by date and search type. For pages in the top three with many impressions and a below-average click-through rate, work on title and description; before judging a low rate, check whether ads, panels or video explain it. Compare periods with seasonality in mind (10.3). A rule that positions 8 to 15 mean "candidate" is an unverified heuristic, not a documented threshold.

**Evidence.** platform-statement.

## 10.9 Diagnosing a sudden traffic drop

**Principle.** Diagnose in order: indexing first, then algorithm updates, then seasonality; check the clicks of a page before deleting or redirecting it; and find which sources fell before reacting.

**How it works.** Open a query, check which URL ranks and whether it matches the topic; sort pages by change between periods and look at the queries that lost clicks. Compare traffic by source and page over the same periods and separate changes in the channel from changes in content or search behaviour; survey answers about why traffic fell are self-reported and stay hypotheses. For AI answer features use the platform's reporting (10.5): a low share of answers on core topics can signal outdated or missing content. One practitioner holds that rankings alone hide AI-citation changes: one view.

**Evidence.** platform-statement (reports change); general.

## 10.10 Trend indexes: shape, not volume

**Principle.** A search-interest index is normalised to a relative 0 to 100 scale on a sample for a place and period, so it shows when interest rises and falls, not search volumes, and not a sales forecast.

**How it works.** Compare the term with a common one to read its scale; low-volume terms show zero or noisy values and a single spike is not real interest. For a new shop with no sales history it can shape seasonality: compare your category with the seasonal term over past years, note the weeks when interest rises and falls, and place those dates in the calendar. Compare the brand term with a reference term in the same period and location, tracked monthly beside two competitors, as an interest indicator read with a survey-based measure (16.4). Market-size figures from other countries do not apply to Italy.

**Evidence.** platform-statement (normalisation; check the tool's current help text); general.

## 10.11 Judging local activity on business signals

**Principle.** Where no platform statement links an activity to ranking, judge it on the business signals it should move.

**How it works.** There is no declared evidence that posting frequency improves local ranking, and practitioner views are split. Post at a sustainable frequency with useful content, and track calls and direction requests before and after a change instead of position. Asking customers how they found you adds a signal (7.7).

**Evidence.** general; no platform statement was found.

## 10.12 Third-party traffic and technology estimates

**Principle.** Third-party traffic and technology-profiling figures are orders of magnitude, especially for small sites; they show what is publicly visible, not what is right for you.

**How it works.** Pick five to eight competitors; use traffic estimates to compare channels and main countries and technology profiles to compare platforms and tools; put both in one table and read the conclusions qualitatively. Profiling tools see only public signals in a page; server-side tools (back-office systems, email services that leave no trace) are invisible. Where two tools disagree, verify by hand. A competitor's stack shows what the market uses. Some detection extensions send site names to their servers by default: check their settings (chapter 5).

**Evidence.** vendor-benchmark (provider methods not explained in the material read); general.

**Does not hold when.** The competitor site is large and the provider has panel data; still, treat figures as estimates.

## 10.13 No measurable volume is not no demand

**Principle.** Missing search volume does not show missing demand, and a peak in a search series does not show that a topic is a winner.

**How it works.** A term with too little volume to measure calls for another source: interviews or lists of companies. Trend tools give directional signals, not exact numbers; they show relative interest on a 0 to 100 scale within the chosen sample, rare terms show zeros and noise, and the tool adds no synonyms, so add spelling and plural variants yourself and compare a limited set of term groups. The data excludes searches made inside the platform's own AI features and does not match advertiser data (snapshot 2026-12-04). A model can describe seasonality and peaks in an exported series, but cannot know why a peak happened: ask for hypotheses and check each against news and event calendars before acting. Competitor traffic estimates from outside tools can be far off in either direction: a vendor-run test (single, possibly biased, re-check) found one estimator tended to overstate and another to understate organic traffic, with moderate rank correlation. Compare two estimators; when they disagree a lot, keep the rank order and drop the exact numbers; use them as a trend indicator, never as the basis for a large budget decision.

**Moves.**
- When a keyword shows no volume, switch to interviews or company lists.
- Label each peak explanation as a hypothesis and attach the check.

**Evidence.** platform-statement (relative scale, exclusions, assistant use stated in documentation); vendor-benchmark (estimator test).

**Does not hold when.** The term has enough volume for a stable series; read it as in 10.3 and 10.10.

## 10.14 Indexing status, cannibalisation and a fixed analysis sequence

**Principle.** Being crawled is not being indexed, and being indexed is not appearing in results; a site should have indexed the URLs that deserve it, not all of them, and a search analysis follows a fixed sequence: split, find, cross-check, report.

**How it works.** The search console lists which URLs are indexed and a stated reason for each excluded one: robots blocking, noindex, duplicates resolved by a canonical, server errors, not-found and soft-not-found pages, and "crawled, not indexed" for new or low-value pages (labels change). Sitemaps help large or new sites most. The four performance metrics (clicks, impressions, click-through rate and average position) are aggregated differently: chart and table totals may not match, the latest hours or days are preliminary, average position is an average over rows, not a fixed rank, and blank export cells are not zeros. When one important query returns two or more pages of the same site, they may compete: filter the query, see which pages appear and how positions move across periods; if two pages split the clicks, consider merging them or making intent and internal links distinct, but confirm with other evidence because several pages for one query are not always a problem. Sequence: use a three-month window by default, split brand from non-brand (10.2), find pages with many impressions and low click-through and queries at middling positions that better content could lift, cross with indexing status to see whether a loss comes from pages that left the index, check device and country breakdowns. After a change compare two consistent periods (for example 28 days against the 28 before, allowing for seasonality) and confirm the changed pages are still indexed before blaming the content. Your own console figures are measured data and outrank estimated volumes for your own site, read together over time. A sign-up spike credited to search can come from elsewhere: add a "how did you find us" question to the form and read it next to search data (7.7; one practitioner reports a spike credited to search that came from a third-party video, found only through that question). The report separates what happened (numbers, period, filters), the probable cause declared as hypothesis, and actions ranked by expected impact; keep views and filters in a sheet so months compare.

**Moves.**
- List indexed and excluded URLs with reasons; fix by reason, not by volume.
- Filter important queries for competing pages; record the positions per period.
- Keep a sheet of the views, filters and periods used.

**Evidence.** platform-statement (index statuses, metric definitions, preliminary data: labels and windows change, re-check); general (sequence, two-period comparison); practitioner (cannibalisation, the sign-up testimony).

**Trade-off.** Merging pages can lose a page that served a distinct intent: confirm first.

**Does not hold when.** The site is too small for the report to return enough rows to split.

## Handoffs
- Foundations and denominators: chapter 1. Analytics platform: chapter 2. Brand-versus-regex patterns: 3.3.
- SEO work itself: `seo-practice`, `local-seo-and-service-sites`, `geo-ai-visibility`.
