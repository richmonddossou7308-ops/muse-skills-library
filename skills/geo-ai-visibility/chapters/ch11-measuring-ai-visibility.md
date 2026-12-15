# Chapter 11: Measuring Visibility in AI Answers

## Core Idea
AI answers are probabilistic, vary by platform and user, and expose no official impression counts. Measurement is therefore a method problem more than a tool problem: choose prompts that matter, separate different metrics, repeat the test, read the trend, and connect it to business outcomes with honest uncertainty. Tools and their market are described in [chapter 4](ch04-tooling-and-measurement.md); this chapter is the method that sits above them.

Labels: **consensus**, **position**, **contested**, **unverified**.

## Four visibility states

Diagnose each prompt, platform and purchase intent as one of:

1. **Recommended** (named as a good answer).
2. **Recommended with wrong data** (named, but prices, features or facts are outdated or false).
3. **Cited but not recommended** (a page is used as a source; the brand is not suggested).
4. **Invisible** (neither).

Each state implies a different fix: invisible needs coverage and third-party presence; cited-but-not-recommended needs positioning and comparison content; wrong data needs a correction path ([chapter 10](ch10-third-party-mentions-and-earned-media.md)).

## Keep the metrics separate

| Metric | Meaning | Caution |
|---|---|---|
| Mention | Brand named in the answer | Can occur without any link |
| Citation | A page of the site used as source | Can occur without the brand being recommended |
| Cited pages | Which URLs are used | Reveals what the engine finds extractable |
| Recommendation | Brand proposed for the user's need | The commercially important one |
| Share of voice | Brand mentions relative to competitors across the prompt set | Unstable if the prompt set is large and unfocused |
| Sentiment | Tone of the description | An indicator, not a scientific score; read the underlying text |
| Average position | Order within a list answer | Not meaningful in prose answers |
| Visibility score | Vendor composite | Never the only KPI; daily movement is mostly noise |

A report that merges these hides the diagnosis. A dip in a composite score tells you nothing about which state changed.

## Choosing prompts

- Types to track: target audience, core function, problem solved, comparison, and purchase-ready prompts. Use real, long, descriptive wording taken from customers, sales calls, support mail and forums.
- Select commercial prompts with three questions: is it relevant to the offer, what purchase stage does it represent, and what is a lead from it worth?
- A few dozen well-chosen prompts beat thousands of arbitrary ones; large unfocused sets make share of voice unstable (consensus).
- Set the right location, language, direct competitors (not large players from other sectors) and the platforms the target audience actually uses.
- Re-run the set across several days and several platforms. Sources can change from one day to the next; the same source reappearing on consecutive days was reported in only a small minority of cases (figure unverified).
- Test in clean sessions. Do not ask an assistant whether your brand is "the best": the answer reflects the framing of the question.

## Baseline, gap and perception

1. **Baseline** after at least a week of repeated runs. Four questions: where are we visible, where are we missing, who appears instead (including software, directories and marketplaces), which gaps matter to revenue.
2. **Gap analysis** by prompt and topic: categories such as missing, weak, shared, strong and unique. Filter by business relevance before acting.
3. **Source gap**: pages and domains cited for competitors but not for you; the result feeds the target list in [chapter 10](ch10-third-party-mentions-and-earned-media.md). "Found but not cited" pages (the engine retrieved your page but did not use it) point to extractability problems ([chapter 9](ch09-query-fan-out-and-citable-content.md)).
4. **Perception review**: what the engines say about tone, price, competitors and positioning; compare with the intended message. Every discrepancy becomes a content or correction task.

## Measuring traffic and demand

- **Referral traffic** from answer engines exists in analytics but is under-counted: some visits arrive without a referrer, and many people search the brand name afterwards. Use it for trend, not for totals (consensus).
- **Custom channel grouping** in the analytics tool: a separate group for referrals from known answer-engine domains, placed above generic referral. Referrer behaviour differs by platform and changes; re-verify the domain list regularly.
- **Server log analysis**: distinguish training crawlers from retrieval and citation fetchers. A citation fetcher returning repeatedly to one page suggests it is used. Important pages never fetched may need internal links or crawl access ([chapter 14](ch14-site-architecture-indexing-and-local-surfaces.md)).
- **Self-reported attribution**: add "how did you hear about us?" with an AI option in forms, checkout, phone scripts and CRM fields, and record it. This catches the dark traffic that referrers miss (consensus).
- **Search console data**: impressions and branded queries are visibility indicators, not business outcomes. Answer-engine features usually have no separate report; their clicks may sit in organic totals, which should be stated in reports.
- **Branded search and direct traffic** often rise after a recommendation; track them alongside referral.

## Connecting to business

- Build a funnel for AI-origin traffic to revenue: sessions, requests, qualified leads, customers, value per visitor. Separate brand from generic traffic.
- A **cost-of-gap business case** can be modelled as an estimate: demand for purchase-intent prompts, share answered by AI, share without the brand, request and close rates, order value, winnable share. State every input and label the result as an estimate, not a forecast.
- Report to management in money and share of conversations, not in vendor scores; adapt the message to developers, legal, brand and executives.
- Reports monthly (share of voice, mentions, citations, found-but-not-cited pages, sentiment), a competitive audit quarterly, a short pilot with a before-and-after for larger organisations.

## Practical rules

- Start measuring on day one even if numbers are under-counted; the trend and the quality of traffic matter more than the absolute count.
- Record every test with date, platform, prompt, location and result so runs can be compared.
- Never promise a client a specific visibility number. The measure is qualitative and distributional.
- Export data and have a model help find stories in it, but check conclusions against the raw export.

## Common mistakes

- Judging from one prompt, one day or one platform.
- Using the visibility score as the sole KPI.
- Reporting rankings and visits only; cutting pages that generate demand because they do not generate clicks.
- Attributing everything to AI clicks, or everything to the CRM.
- Claiming that more AI visibility produces more revenue without an attribution model.

## When NOT to apply

- Very small businesses with few queries: a monthly manual test of ten prompts plus a "how did you hear about us?" field is enough.
- Do not buy tracking before the content and third-party basics exist; measuring an invisible brand produces zeros.
- Do not feed client data or customer conversations into external tools without consent and a privacy check.

## Audit method: additions

**Principle.** A visibility audit tests a fixed set of real prompts across several AI answer tools and records whether the site is cited, mentioned or absent. Because answers vary between runs, one result or screenshot is noise; compare shares over many runs.

**Moves.**
- Write 20-30 prompts from real buyers, grouped by type: problem, comparison, "best X for Y", brand. Run each on every tool; record citation, mention or absence and which domains are cited. Repeat the same prompts after a few weeks.
- Run the same prompt many times and count the share of runs in which the site appears, weighting recent runs more. Keep a few fixed questions to repeat monthly.
- Compare search-engine AI results and chat-style tools separately; they retrieve pages differently.
- Audit two problems separately: being cited as a source (technical readability, sourcing) and being recommended as the answer (how clearly the brand says who it is for and what it replaces).
- Page checklist order: indexing and snippet eligibility, crawler access, clear answers, accurate sourced facts, disclosed authors, linked clusters, one intent per URL, no mass production without value. Record pass or fail per item per page.
- Choose what to create or update from the query groups where pages already appear in AI features and from core topics where the share of AI answers is low; use search console reports that group queries and show generative-feature impressions, and study pages with high click-through.

**Evidence.** general (the prompt method and the checklist order are composed by the writer; each checklist item rests on platform guidance); practitioner for run-to-run variation (one testimony claims a weak correlation between crawler access and citations, unverified); platform-statement for the console reports, whose names and availability change.

**Trade-off.** More runs give steadier shares at higher cost; a small fixed set is comparable over time, a big one drifts.

**Does not hold when.** Very low-volume niches: a monthly manual test of ten prompts is enough (see above).

## Competitive gaps by query group

**Principle.** The competitors that appear in search results and AI answers can differ from your market competitors; identify them from the results.

**Moves.** List the queries where they appear and you do not. For each domain score query overlap, intent match, formats owned (snippets, "people also ask" boxes, citations inside AI answers) and how often it publishes or updates. Compare format, depth, freshness, author and original data; look for weak points (outdated information, missing comparisons, missing practical answers). Label every gap with intent and format and queue it as a brief. Imitate structure, never wording.

**Evidence.** general. Criteria and weights are a working method, not a standard; practitioner testimony recommends the same approach.

**Trade-off.** Scoring gives order, not truth; weights depend on the business.

**Does not hold when.** The query group has no business value: skip it ([chapter 14](ch14-site-architecture-indexing-and-local-surfaces.md) on small competitor sets).

## Handoffs

- Evidence, sampling, causal claims: `scientific-thinking`, `behavior-and-decision-science`.
- Channel groups, referral attribution and tracking setup: `digital-analytics-and-tracking`.
- Organic query research and page-level optimisation: `seo-practice`; local profiles: `local-seo-and-service-sites`.
- Funnel, pricing and revenue modelling: `marketing-mba`, `pricing-and-sales-negotiation`.
- Dashboard and chart design: a data-visualization skill if available in the environment.

## Key Takeaways
1. Diagnose by state (recommended, wrong data, cited-not-recommended, invisible) and by platform and intent.
2. Keep mentions, citations, recommendations, share of voice and sentiment as separate metrics.
3. Use a small, valuable prompt set, repeated over days and platforms; read the trend.
4. Combine referral groups, log analysis and self-reported attribution; none alone is complete.
5. Present business impact as a labelled estimate; never promise exact visibility.
