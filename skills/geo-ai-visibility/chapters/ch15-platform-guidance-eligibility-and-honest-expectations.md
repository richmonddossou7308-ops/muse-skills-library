# Chapter 15: Platform Guidance, Eligibility and Honest Expectations

## Core Idea
Earlier chapters rest mostly on practitioner material. This chapter adds what search platforms themselves state about their AI answer features, and what that implies: AI features sit on top of the search index and ranking systems, so most of the work is ordinary search work, and several popular add-ons have no documented effect. It also covers crawler decisions by function, trust signals, product data for conversational matching, reputation questions such as employer brand, and what may honestly be promised. Evidence labels follow the brief: primary-source, platform-statement, vendor-benchmark, practitioner, general. Platform documents change; re-check the current text before applying anything here.

## 1. AI answer features run on the search index

**Principle.** AI summaries usually retrieve pages from the search index, write a summary and link the sources that support it. A page can be cited only if it is indexed and eligible to show a snippet. Optimising for these features is largely the same work as optimising for ordinary results.

**How it works.** The same ranking and quality systems that order ordinary results feed the AI feature. The feature may also send several related sub-queries in parallel (query fan-out, see [chapter 9](ch09-query-fan-out-and-citable-content.md)), so a cited page need not rank for the main query.

**Moves.**
- Check first: indexed, snippet-eligible, crawlable, text visible without scripts ([chapter 14](ch14-site-architecture-indexing-and-local-surfaces.md)).
- Improve the same pages for clarity, originality, accuracy and freshness; keep product and service facts current.
- Add what answer features lean on in practice: reviews, comparison pages, "best of" style lists that are honest about limits.
- Do not hunt for special files or AI-specific markup, and do not rewrite pages in a special "AI style".

**Evidence.** platform-statement. Platform guidelines state that AI features need no special files or AI-specific markup, that no ideal text length exists, and that appearing in these features is not guaranteed. A vendor study reports that cited URLs often fall outside the top 10 results and attributes it to fan-out; the vendor sells measurement tools, so treat the figures as indicative, never as targets.

**Trade-off.** Doing only "ordinary SEO" may miss gains from brand and third-party work ([chapter 10](ch10-third-party-mentions-and-earned-media.md)); chasing tactics instead risks effort with no demonstrated effect.

**Does not hold when.** Another AI product retrieves through its own index or crawler: platform statements about one search engine do not transfer automatically to every assistant.

Sources disagree: platform documentation says special markup, an llms.txt file or AI-specific rewriting are not needed, while [chapter 3](ch03-optimization-factors.md) reports higher cited rates for structured data and wide adoption of llms.txt, and industry tools recommend brand-mention tactics. Correlations from one vendor study are not proven causes. Cheap items can be added; do not expect or promise a lift from them, and test on your own pages.

**GEO as an extension of SEO.** The terms SEO, answer-engine optimisation and generative-engine optimisation overlap heavily. Treat GEO as an extension: base first (indexable pages, original and useful content, clean setup), then the additions above. Evidence: platform-statement for the base, practitioner for the additions.

**Content changes can matter, but measure.** An academic benchmark reports that optimising content raised visibility in generated answers by up to about 40% in its test, with effects that depend on the domain. Evidence: primary-source, based on the abstract only; the test used a simulated engine, not a live AI product. Use it as a reason to test content changes, not as an expected gain ([chapter 1](ch01-definitions-and-history.md) has the technique detail).

## 2. Clicks no longer measure visibility on their own

**Principle.** When an AI-generated summary appears above organic results, fewer users click through to the traditional results, so click counts alone understate or misread visibility.

**Moves.**
- Track queries that show an AI summary separately from plain results.
- Add goals such as being mentioned or being chosen as a source, next to visits.
- Report AI-assistant referrals as an estimate that undercounts (some visits arrive without a referrer and are filed as direct; clicks from AI summaries inside a search engine may be filed under organic search). Read them as a trend. Method in [chapter 11](ch11-measuring-ai-visibility.md).

**Evidence.** primary-source for the click effect. One study covered one search engine, one country and one month: about 18% of queries showed a summary, and clicks to traditional results fell from roughly 15% to 8% of visits. Orientation only; do not generalise the percentages. practitioner for the referrer undercount; a platform release note states that analytics added a dedicated AI-assistant channel group in 2026, so verify the current configuration.

**Trade-off.** Mention and citation goals are harder to measure than clicks and invite vanity reporting; keep them tied to business outcomes.

**Does not hold when.** Queries that rarely show a summary (short, navigational) still behave like classic search.

**Question-shaped queries.** In one 2025 survey of adults, summaries appeared more often on long, full-sentence queries than on short ones. Evidence: primary-source, single survey; re-check before relying on it. Move: write headings and sections as the full questions a real buyer asks, in their wording.

## 3. Crawlers by function

**Principle.** Services use different crawlers for search indexing, for model training and for user-triggered fetches, and each can be controlled separately. Blocking the search crawler removes the site from that service's AI search answers.

**Moves.** Decide per function, not per brand: allow search-indexing crawlers if you want to appear in answers; decide training crawlers as a separate business choice. Read each provider's current documentation for its control tokens. Remember that user-triggered fetches may not follow robots rules.

**Evidence.** platform-statement. Crawler names and tokens change; re-check. For a proposed llms.txt file, a major search engine states it is not needed for search, and its effect on other AI services is not demonstrated.

RISK: one rule that blocks "all AI bots" can remove visibility without protecting what you meant to protect. Safe alternative: decide crawler by crawler, log the decision and the date, and re-test appearance after any change.

**Trade-off.** Allowing training crawlers may conflict with content-licensing aims; blocking search crawlers costs visibility.

**Does not hold when.** Pages behind login or paywall: access control, not robots rules, is the tool.

Sources disagree: [chapter 3](ch03-optimization-factors.md) and [chapter 6](ch06-checklist-and-best-practices.md) say robots rules must not block AI crawlers as a block; the platform view is to decide by function.

## 4. Trust inside the site

**Principle.** Trust is judged as a whole and depends on showing who created the content, how it was made and why the site exists. No single signal guarantees inclusion.

**Moves.** Real author profiles with dates; a statement of method, including any automation or AI used; a plain statement of what the site is for; consistent terminology. Authors and credentials must be real: never invent them.

**Evidence.** platform-statement.

**Trade-off.** Disclosure invites scrutiny; accept it, it is the point.

**Does not hold when.** Pages with no editorial claim (pure catalogue entries) need less author material than advice pages; regulated topics need more ([chapter 9](ch09-query-fan-out-and-citable-content.md)).

## 5. Descriptive product data for conversational matching

**Principle.** When automated systems choose products to show, rich descriptive data matters more than keywords alone. A conversational request ("a light waterproof jacket for trekking") can only be matched if the attributes exist.

**Moves.** Fill descriptive attributes: colour, material, pattern, key selling points, product type. Keep titles and descriptions clear and accurate, and consistent with the page ([chapter 12](ch12-from-ai-visibility-to-conversion.md)).

**Evidence.** platform-statement. The attribute limits come from a product-feed specification; how AI shopping assistants use these fields was not verified.

**Trade-off.** Long attribute lists cost maintenance; stale data is worse than sparse data.

**Does not hold when.** Services and one-off items without a catalogue: describe in page text instead.

## 6. Reputation questions: employer brand and similar

**Principle.** An assistant answers "what is it like to work at X?" from pages and discussions across the web, not only the company site. Platform guidance still applies: no special markup or files; ordinary search requirements and original, accurate, up-to-date content.

**Moves.** Keep the careers page truthful, specific and current. Once a month ask an assistant the same question about the company, save the answer and note where it comes from; feed discrepancies into the correction path in [chapter 10](ch10-third-party-mentions-and-earned-media.md).

**Evidence.** platform-statement.

**Trade-off.** Candid pages can show weaknesses; a mismatch with what employees say elsewhere is worse.

**Does not hold when.** The company is too small to be discussed anywhere: the answer will be thin whatever the page says.

## 7. What may honestly be promised

**Principle.** Assistant visibility for local businesses depends on the same basics as local search: consistent data, a readable site, reviews and citations from trusted pages. No official guide for assistants was found.

**Moves.** Treat assistant visibility as an extension of local SEO ([chapter 14](ch14-site-architecture-indexing-and-local-surfaces.md)). Describe the work done and say that no outcome is guaranteed.

**Evidence.** vendor-benchmark: the trend of more customers using assistants to find local businesses comes from a self-reported US survey.

RISK: promising a client that a specific assistant will recommend the business. Safe alternative: state the work, the measurement plan and that results are not guaranteed.

RISK: publishing many thin pages only to influence search or AI answers; platform policy treats it as mass-produced spam. Safe alternative: one useful, original page per real service or location, fewer pages.

**Does not hold when.** Not applicable to promises of work only (hours, deliverables); those are normal commercial terms.
