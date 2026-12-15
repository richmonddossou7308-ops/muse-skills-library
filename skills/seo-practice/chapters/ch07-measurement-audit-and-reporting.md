# Chapter 7: Measurement, Audit and Reporting

## Purpose
Know whether SEO is working, find out why a page or site is stuck or has dropped, and report honestly. The skill here is **separating what you measured from what you suppose**, and choosing metrics that connect to the business.

## 7.1 What to measure
- **Business outcomes first**: leads, orders, calls, bookings, revenue from organic visitors. Visits are a means. A blog is an acquisition channel; the KPI is what it produces. **Practitioner consensus.**
- **Search performance**: impressions, clicks, click-through rate, average position per query and per page (Search Console); total organic traffic and the *number of queries a page ranks for*. Report total traffic and breadth, not only first-position wins.
- **Baseline before action.** Connect Search Console and analytics at the start, verify the tracking in real time, and note the date of the first reliable data. Do not read historical traffic before tracking was active. Use one tag per page.
- **Attribution**: ask "how did you find us?" in forms or at checkout to catch what analytics miss. Use campaign tags for other channels. Measure each channel separately; if you start from zero, focus on one channel at a time.
- **Position is location- and device-dependent.** One manual check is not a measurement; set the location and device in the tracker, keep history, and compare against named competitors.
- **Tool limits**: Search Console reports averages (not exact positions), limits exports, shows no orphans or real volumes or competitors. Estimated traffic figures from third-party tools are models: compare, do not quote as truth.
- **Annotate everything**: every change, with date and target page, in the tracker or the project log. Change **one thing at a time** where practical, and wait before judging.

## 7.2 Reading the click-through curve
- Click-through falls sharply after the first few positions; the curves quoted by practitioners differ widely by study, result features and device (**Contested**; do not publish one as fact).
- **Improve click-through only for pages already near the top.** In Search Console, filter by low average position (roughly top five to ten, the cut-offs vary), sort by impressions, and look for click-through well below what neighbouring queries get. Rewrite the title (not the URL), keeping it descriptive and distinct. If a page already ranks top three with weak clicks, look at result-page features (answer box, media, ads) before changing anything.
- **Zero-click and AI summaries** reduce clicks for simple informational queries (reported cuts vary widely: **Unverified**). Tool pages, comparisons and local intent are less exposed. For visibility inside AI answers, see `geo-ai-visibility`.

## 7.3 Time and expectations
- **There is no fixed time to rank.** Practitioners say months; a page that is in the top ten is often more than a year old. Faster for low-competition queries with a few links; slower for competitive ones. Claims like "in 45 days" are commercial claims, not facts. **Practitioner consensus**; any number is **Unverified**.
- **SEO is cumulative and continuing.** Stopping SEO loses ground to competitors who continue; it is not a one-off project.
- **The first-days peak is mostly people who already know you** (your own audience arriving). Separate known-audience traffic from search traffic in reports.
- **Clients with tiny budgets**: clarify the goal and the realistic volume first; do not promise outcomes.

## 7.4 The audit sequence
An audit lists **problems with evidence**; the proposal that follows lists solutions. Keep the two separate, and distinguish what is *verified* (a tool or the page source shows it) from *judgement*.
1. **Brief**: goal, target pages, markets and locations, current rankings, access.
2. **Eligibility and indexing** ([chapter 5](ch05-technical-seo-and-indexation.md)): site operator, noindex, crawl file, sitemap, canonical, redirects, HTTPS, mobile, speed.
3. **Content and intent**: do target pages match the result page? Compare with the leaders: coverage, freshness, formats.
4. **On-page**: titles, descriptions, headings, image text, internal links, duplicates, thin pages.
5. **Structure**: orphans, depth, cannibalisation ([chapter 4](ch04-site-structure-and-internal-links.md)).
6. **Links**: referring sites, anchors, lost links, broken inbound links, sudden spikes ([chapter 6](ch06-link-building-and-outreach.md)).
7. **Competitors**: at least three real competitors for the same location and queries; compare links, content, speed, mobile.
8. **Measurement**: tracking installed, goals set, access granted.
Keep a sheet with a status per item (ok / to work on / not started / not applicable). Audit and competitor analysis are **two documents**; do not deliver one in place of the other. Do not trust a single tool score without understanding the individual checks. An initial audit can be done without account access; actual data requires the client's authorised access.

## 7.5 Diagnosing a page that will not move
Check in this order, because earlier causes make later ones irrelevant:
1. **Eligibility**: noindex, crawl block, manual action, duplicates, canonical mismatch, or simply too new.
2. **Content and intent**: does the page match the result page? Is it complete, fresh, and better than those above?
3. **Links**: referring sites and strength of the page relative to those above.
4. Then: internal links, title and snippet, result-page features, location and device.
Do not rewrite a young page at random. A page at positions 4-10: compare with the leaders, find missing topics, improve the title, link it internally, request indexing after substantial changes, and check from several locations.

## 7.6 Diagnosing a drop
- **Segment first**: brand vs non-brand queries; mobile vs desktop; one page vs the whole site; indexing and crawl reports; date against known algorithm updates (check the engine's official announcements). Do not decide from one number or one day.
- **Whole-site step change** suggests a technical event (release, migration, noindex, redirects) or a quality update. **A few pages** suggests competitors, intent shift, or a lost link.
- **Do not panic at an update.** Keep publishing useful content on a steady rhythm; do not change strategy with each rumour.
- **Concentration risk**: a few pages often carry most of the traffic. Diversify sources, capture email from search visitors, and have more than one revenue source. A single channel and a handful of pages is the main business risk.
- **Redesign or migration**: crawl before and after, with a redirect map.
- **Recovery cases** (single anecdotes) emphasise: a clear summary and verdict above the fold, evidence that is truly yours, comparisons, native purchase paths, presence outside one search engine, and making only one change at a time. Treat them as hypotheses.

## 7.7 Is SEO worth it here?
SEO pays when people search for what you sell or the problems you solve. Check: is there demand? Can the business wait for months? Is the content capability in place? In a downturn, organic traffic is a lower-cost, steadier source than paid, but it still needs investment. If demand is thin, choose other channels; if budget is limited, SEO or paid depends on the time horizon (paid for urgency, SEO for long-term). Paid campaigns can also validate which queries convert before you commit pages. Choose one channel at a time if resources are scarce. Do not buy ads to improve organic rankings; there is no such mechanism.

## 7.8 Reporting to clients
- **A few metrics, fixed intervals**: impressions, clicks, ranked queries, target-page positions, conversions; compare with the prior period and, where useful, with several months earlier.
- **Mark verified, supposed and open.** Examples and benchmark figures are not guarantees. Explain the three levels of a result (crawled, indexed, ranked), the lag, and what you will do next.
- **Shared sheet or dashboard** with dates and changes; confirm each agreed change back to the client; warn early if a deadline is at risk.
- **Case studies** use your own data and the client's consent, with context, period, goals, metrics from Search Console, queries, URLs. Use dummy example figures only if clearly labelled as such.
- **Access**: the client grants access (analytics, Search Console); you never ask for or store passwords, codes or recovery data. Remove access at the end of the engagement.
- **Wellbeing and capacity** matter: set workload limits next to targets.

## 7.9 Tools, honestly
Free tools (Search Console, webmaster tools of the other major engine, analytics, trend tools, speed tests, free audit and backlink checks on sites you have verified) cover most small projects. Paid suites help with competitor data, link data and rank tracking; verify cost and plans before proposing them, because plans change. Browser extensions: few, for specific tasks, and cross-check traffic estimates between two tools. Automation scripts for bulk edits need backups and verification; use code to speed repetitive tasks, and keep a human in the approval loop.

## 7.10 Business measures and a layered workflow
- **Principle**: Agree business-level measures **before starting** (revenue from organic search, share of results against competitors), so the work can be judged by results. A simple return model compares current organic revenue, expected revenue and the monthly cost of the work; every input is an estimate. **Evidence**: practitioner.
- **Moves**: reduce the method to one question per phase (who holds the results we want, which pages must exist, how we build them, which links we deserve, how we prove it); see [10.1](ch10-templates-catalogues-and-large-sites.md).

## 7.11 Reading the performance report: averages and patterns
- **Principle**: The average position in a performance report is an average across all queries a page appears for, so a page-level figure can hide what happens per query. Follow the trend of the average over time and check the position for each important query separately. The documented definition uses the highest position per query before averaging; one practitioner reports that page-level averages are of little use. **Evidence**: platform-statement.
- **Pattern to action**: many impressions with few clicks suggests improving the title or snippet; queries on the second results page suggest strengthening an existing article; uncovered topics need new content. Export page and query data to a sheet, filter for the three patterns and decide by hand which to act on; use the engine's report on AI features and its growing query groups to find new topics. The mapping is a practical reading of guidance, not a rule.
- **Sources disagree**: 7.2 and the common mistakes list say to optimise click-through only on pages near the top; the card-based reading here names pages with high impressions and low click-through, or average positions roughly 8 to 20, as the first candidates for revising **title and structure**. Both are kept: for page-two pages, the work is structure and content (see 2.4), with the title as part of it; for pages in the top five, the work is the snippet. The band is an editorial choice; test it on your own site.
- **Brand and non-brand**: segment before concluding anything ([1.12](ch01-search-intent-and-keyword-research.md)).

## 7.12 Evidence in audits and reports
- **Principle**: Every audit finding carries the URL where it was seen and the data source behind it; every recommendation in a report cites the data that produced it. **Evidence**: practitioner and platform-statement.
- **Moves**: base the audit on real performance exports (clicks, impressions, click-through, position by query, page, country and device); check the rendered page, not only a plain fetch; include gaps against competitors, the dominant intent, concrete title and description changes, new sections and priorities; save the report with the date. Details of an assisted pipeline: [chapter 9](ch09-assistant-supported-workflows.md).

## 7.13 After a core update, and when results beat the forecast
- **Update**: do not react before the update has finished and the effect is visible. Confirm completion, wait at least one week, and compare with the week before it started. For a small drop avoid drastic actions; for a large one review the whole site and make sustainable improvements; removing content is a last resort. Recovery can take months; if nothing changes, the platform suggests waiting for the next core update and gives no guarantees. **Evidence**: platform-statement, dated guidance: re-check the current documents.
- **Layered diagnosis, one variable at a time**: technical (indexing, errors, canonical tags, recent releases), then search intent (has the result page changed?), then content (are competitors more useful?), then authority, then external factors. Change one thing, then measure before changing the next. **Evidence**: general.
- **When results beat the forecast**, find out why before doing anything else: identify which template, cluster or link produced the gain, do not credit one variable when many changed at once, and keep the log so a good result can be repeated (general).

## Common Mistakes
- Reading first-days traffic as organic success.
- Deciding from one position check or one tool's number.
- Optimising click-through on pages that rank on page two.
- Changing several things at once and not annotating.
- Treating correlation as proof of cause.
- Reporting visits without outcomes.
- Handing over an audit as a competitor analysis.
- Using sample dashboard figures as benchmarks.

## When NOT to Apply
- **Tiny sites** with little data: do not over-interpret small numbers; use a longer window.
- **Brand-new sites**: wait for data before rewriting; check indexation and basics.
- **Reporting to non-specialists**: keep to a few metrics and plain words.

## Handoffs
- Impact measurement, audits from the user's side, research buy-in: `ux-ui-expert` ch10, ch13, ch41.
- Experiments, evidence and statistics: `scientific-thinking`, `behavior-and-decision-science`.
- Pricing, proposals and retainers for SEO work, client communication: `pricing-and-sales-negotiation`, `freelance-designer-ops`.
- Next: [ch08](ch08-errors-and-risky-practices.md).
