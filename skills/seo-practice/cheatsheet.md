# SEO Practice: Cheatsheet

Figures are rules of thumb; re-measure in your context. Labels: consensus / position / contested / unverified. Full reasoning in the chapters.

## Intent (ch01)
Open the results. Note content type, format, angle, result-page features. If the top pages are not what you can build, change the query or the format. Re-check intent before every refresh.

## Keyword Screen (ch02)
| Step | Question |
|---|---|
| 1 Value | 0-3: would ranking first help the business? 0 = drop |
| 2 Intent | Do the results show a page type I can make? |
| 3 Demand | Total page traffic worth having? (not one phrase) |
| 4 Difficulty | Proxy score as filter, then open the results: match intent? links needed? credible topic? |
| 5 Click | Does the result page answer it inline? |
Order by value, then traffic, then difficulty. One primary target per page.

## Page (ch03)
Answer first, new angle, plain language, one top heading, stand-alone sections, descriptive title (distinct angle), unique meta description (not a ranking signal), real images with real alternative text. Refresh = real new content, not a new date. Draft with assistants, verify with people.

## Structure (ch04)
One page per intent. Hub plus cluster only where there is depth. New page: links in from relevant pages, links out. Local: honest profile, same name/address/phone everywhere, location pages with real differences. Shop: category hierarchy, canonicalise filter combinations.

## Technical (ch05)
Order: blockers, warnings, notices.
- noindex left on? blocking line in the crawl file?
- sitemap submitted, canonical URLs only
- permanent redirects mapped one to one; never everything to home
- HTTPS everywhere; mobile equals desktop content
- measure speed before and after; verify current Core Web Vitals thresholds
- validate structured data; mark only visible content
- do not block legitimate crawlers by accident

## Links (ch06)
Earn: improve-and-pitch, updated data, lost-link recovery, link gap, reference pages, relevant guest articles, expert requests, local organisations, studies, tools. Count referring sites. Mostly brand/generic anchors. Outreach: reason for contact, tailored opening, one question, one value follow-up, drafts approved by a person.

## Measure (ch07)
Baseline first. Annotate changes. One change at a time. Business outcome, then clicks, impressions, queries, positions by location and device. Optimise click-through only near the top. Diagnose in order: eligibility, content/intent, links. Drop: segment by brand/non-brand, device, page vs site, dates.

## Never (ch08)
Buy or swap links at scale. Private networks. Fake or incentivised reviews. Keywords in a business name. Cloned location pages. Mass low-value pages. Mass or guessed-address emails. Unreviewed automation to third parties. Promised positions.

## Pre-flight (ch08)
Helps the searcher? Showable to the engine and the client? Any bought or automated part? Measurable with baseline? Survives a rule change? Who approves what reaches third parties?

## Added 2026-12-04

### Query research (ch01 1.8-1.13)
- Result page in four steps: type and format, recurring sub-topics, features, angle. Positions that churn for months = ambiguous intent.
- Autocomplete: clue, not volume. Trend tool: relative 0-100, never absolute; zero is not "nobody searches".
- Seasonal page: publish or update two to three months ahead; one URL, refreshed yearly.
- Separate brand from non-brand before reading any report. Question boxes: count recurring questions across queries you already rank for.

### Strategy (ch02 2.8-2.11)
- SEO competitors = domains in your results, not your commercial rivals. Drop rivals with an unreachable authority gap. Tool traffic = estimate, label it.
- Content gap: domain gap (topic missing) vs page gap (covered less deeply).
- Vertical before horizontal. Topical authority = planning hypothesis.
- Before a new page: site-restricted search, then keep / update / merge / delete.

### Content (ch03 3.9-3.13)
- Information gain: does the addition change the reader's answer? If not, cut. Freshness = true facts, not a new date.
- Title: no fixed limit, about 60 characters prudent, engine may rewrite. Description: accurate, page-specific, may be ignored.
- Brief: keyword, intent, format, sub-topics, questions, what this page adds, links, markup.

### Large sites (ch10)
- Decide pages, then architecture, then templates, then text. Every page one ordinary link away; key pages few clicks deep.
- Category = one intent; filter combination gets a page only with its own demand. Pagination: own URL, self canonical, plain links.
- Blocked in the crawl file means a noindex is never seen. Address change = permanent redirect, tested.

### Technical additions (ch05 5.10-5.16)
- Page experience: all three metrics must pass, mobile and desktop separately; verify thresholds. Sitemap = hint. Verify ownership before launch.
- Markup only for visible content; validator is not a reviewer. No full-screen popups on arrival. Test variants: canonical to original, temporary redirects.

### Links and diagnosis (ch06 6.8-6.11, ch07 7.10-7.13)
- Paid or exchanged links carry a qualifier. Count referring domains. Velocity: compare with your own events. Manual actions and update dates before any disavow.
- After a core update: wait for completion plus a week, compare, then diagnose in layers (technical, intent, content, authority, external), one change at a time.
- Average position is per page across queries: check per query.

### Assistants (ch09)
- Every finding: URL, data source, date. Result data from a licensed provider with location, language, device; store locally.
- Term list first, then titles. Outline in a chain with checkable criteria. Internal links from an allowed list, checked in code. Approval column for every generated field.
- Policy targets scaled low-value content, not AI as such.

### Crawl, index and status codes (ch11)
- Diagnose in order: crawl, index, serve. Real anchor links; every important page linked at least once.
- Moved for good: permanent redirect to the closest page. Removed: real not-found. Short outage: temporary unavailable plus retry-after. A custom error page must return the error status.
- Crawl file = crawling only. To de-index: leave crawlable, add noindex. Never rely on noindex inside the crawl file. Test every crawl-file change.
- Canonical strength: redirect > canonical element > sitemap. Self-referencing, absolute, in initial HTML. Merge near-identical pages instead of canonicalising them.
- Sitemap: canonical, successful, indexable URLs only; a hint; small well-linked sites may not need one. Crawl audit: compare crawl, sitemap and console; rank by impact; repeat.

### Launch, change, language, monitoring (ch12)
- Launch list with named owners: remove the discourage-indexing setting, no leftover noindex or crawl block, console verified (keep the verification element), backup restore tested, error page, four widths.
- Address change: old-to-new map, direct permanent redirects, no chains, no home-page catch-all, keep about a year (verify). List not-found pages before structural changes. Sold-out: keep page or redirect to a similar one.
- Bulk change: about twenty pages first, compare with untouched, wait weeks. One SEO plugin at a time.
- Language versions: each lists itself and all others, reciprocal, complete addresses, fallback version; language is read from content. Vitals: three metrics at the 75th percentile; lab to test, 28-day field to confirm; target causes. Markup fix = every page of the template, then validate.

### Expectations and foundations (ch13)
- Three levels: technical, content, context. Goals and a 28-day baseline first; phases; effects take hours to months; no guarantees.
- Organic and paid are separate; payment buys no organic rank. Ranking-factor lists are correlations, not official. Technique first, content chooses.

### Topics and quality (ch14, ch15)
- Topics before keywords: discover, validate, prioritise; one line on what the reader does next. Volume is a band; visits = volume times click share. Ads competition is not organic difficulty.
- Long-tail: variant (section), theme (own page), prompt (question section). Cluster by result overlap. Programmatic: unique data per page, small batch, months of measurement.
- Title matches main heading; alt text describes; link text names the target. Quality questions: original? goal reached? worth saving? named author? Page by lifecycle stage: new, growing, plateaued, declining.
- Links (6.12): hypothesis with control pages; authority scores only as a first filter; keep a register of paid links and mark them.

### Article plan and images (ch03 3.15-3.16)
- Plan each article in three columns: topic, intent, commercial page it leads to; topics from impressions without clicks and pre-purchase questions; one article per cluster; no target page, no article.
- Images: resize to display size, pick format (consider WebP), then compress; keep a larger copy for zoom or print.

### Strategy, return and roadmap (ch16; ch03 3.14; ch10 10.12; ch12 12.10)
- Return = (value of organic conversions minus SEO costs) divided by SEO costs; all costs counted, organic-only conversion tracking, cautious and expected scenario over 12-24 months, assumptions written down.
- Each cluster gets a funnel stage; content must exist at all three (discover, compare, decide); compare conversions by stage.
- Roadmap at three speeds: quick fixes (technical, titles), medium (clusters), long (authority); owner, dependency, indicator, date; estimates as ranges.
- Priority: quick wins (positions 2-10 first), then high-impact long projects, then backlog.
- Report: summary written last, placed first; trend month on month and year on year; winners and losers, not every keyword; each observation paired with an action.
- Audit sheet: address, type, funnel stage, results; keep / update / merge / delete; one pillar per quarter.
- Shop: one stable address per product, hierarchy through links and breadcrumbs; category name as heading, hand-written text for the key categories; review markup only for visible reviews.
- Before an app: native tool first, one stated problem, total cost, clean uninstall.

## Reading a claim
What was measured, by whom, on how many cases, when, and what does the author sell? Single cases and tool estimates are hypotheses.

## Chapters
[ch01](chapters/ch01-search-intent-and-keyword-research.md) | [ch02](chapters/ch02-choosing-and-prioritising-keywords.md) | [ch03](chapters/ch03-content-and-on-page.md) | [ch04](chapters/ch04-site-structure-and-internal-links.md) | [ch05](chapters/ch05-technical-seo-and-indexation.md) | [ch06](chapters/ch06-link-building-and-outreach.md) | [ch07](chapters/ch07-measurement-audit-and-reporting.md) | [ch08](chapters/ch08-errors-and-risky-practices.md) | [ch09](chapters/ch09-assistant-supported-workflows.md) | [ch10](chapters/ch10-templates-catalogues-and-large-sites.md) | [ch11](chapters/ch11-crawling-indexing-controls-and-status-codes.md) | [ch12](chapters/ch12-launch-change-international-and-field-monitoring.md) | [ch13](chapters/ch13-how-search-works-and-what-to-expect.md) | [ch14](chapters/ch14-topics-keywords-and-page-roles.md) | [ch15](chapters/ch15-page-elements-quality-and-content-lifecycle.md) | [ch16](chapters/ch16-strategy-funnel-roadmap-and-return.md)
