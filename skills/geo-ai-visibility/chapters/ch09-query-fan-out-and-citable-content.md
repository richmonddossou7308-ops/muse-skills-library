# Chapter 9: Query Fan-Out and Citable Content Design

## Core Idea
A generative engine does not answer one query. It splits the prompt into several sub-queries, searches an underlying index for each, and synthesizes what comes back. Content therefore competes on two levels: covering the sub-questions a topic generates, and being built so that a single passage can be lifted out and trusted. This chapter turns that mechanism into editorial decisions. Mechanism background is in [chapter 2](ch02-how-generative-engines-work.md); the Princeton technique data is in [chapter 1](ch01-definitions-and-history.md).

Evidence labels used below: **consensus** (repeated independently across practitioner notes), **position** (one coherent school of thought), **contested** (practitioners disagree or measurements conflict), **unverified** (plausible, no solid evidence).

## Where an answer comes from

- **Two knowledge routes (consensus).** A recommendation can come from live retrieval (a web search run at answer time) or from what the model absorbed in training. The two need different work: retrieval rewards classic SEO plus well-structured pages; training-data presence rewards being described consistently in many independent places over a long period.
- **A brand can be recommended without its own site being cited (consensus).** The model may name a business because third parties describe it, while citing none of its pages. Measure mentions and citations separately ([chapter 11](ch11-measuring-ai-visibility.md)).
- **Answers are probabilistic (consensus).** The same question can return different sources on different runs. The unit of analysis is a distribution of visibility, not a fixed position.
- **Funnel compression (position).** Problem, comparison and purchase questions collapse into one long prompt with one synthesized reply. A brand not named in that reply loses the contact in the middle of the journey.

## Reading sub-queries as an editorial brief

- Sub-queries are synthetic and usually have near-zero measured search volume. Treat them as a **map of themes**, not a keyword list; do not discard a topic because a keyword tool shows no volume (consensus).
- Ways to see them: engines that expose their search steps, manual prompting with the same long, descriptive question a real customer would ask, and reading the "people also ask" style questions around a seed topic.
- Group sub-questions by concept and give each concept either a dedicated page or a clearly headed, self-contained section. A pillar page with linked satellite pages answering specific questions is the common structure (consensus).
- Depth on a few themes before breadth across many (position). A site that covers thirty topics thinly is easier to ignore than one that covers three completely.
- Build questions from real sources: customer-service tickets, sales-call notes, review text, forum threads, search-console queries. Use the customer's words, not the industry's jargon (consensus).

## Building a passage that can be extracted

- **Answer first (consensus).** The heading is a question; the first lines under it give the answer; reasons follow. The test: read the paragraph alone, without the page. If it still makes sense and names its subject, it is extractable.
- **Short, declarative sentences with one idea each, and named entities instead of pronouns (consensus).**
- **Answer block length.** Practitioner notes give 30-50 or 40-60 words as a working range for the direct answer; treat it as a heuristic, not a measured threshold (unverified as a threshold).
- **Structure for extraction:** short blocks, lists, comparison tables, a summary at the top of long pages. Key information in HTML text, not only in a downloadable file or inside images.
- **Reading level.** Plain language at a general-audience level; keep the source's own terminology in technical, medical or legal topics.
- **Facts with their source.** Each number is attached to a named, checkable source. Ask a model with web access to list claims lacking data, then verify every proposed figure and link yourself: generated references are sometimes invented.
- **One-answer-per-intent pages.** Short pages aimed at the exact question can outperform long general guides on that question (position, small samples). Check what the results page for the query actually rewards before choosing length.

## First-hand experience is the scarce input

- Generic text can be summarized without citing its author. What a model cannot generate: your cases, measurements, failures, interviews with the people who do the work, and original data (consensus).
- Name and distribute your own frameworks and data under your brand label; otherwise the idea is absorbed without attribution (position).
- Decision pages work well: what it is, who it is for and who it is not for, cost, comparison with alternatives, honest limits, next step. Middle-of-funnel pages (comparisons, alternatives, "X versus Y") must be updated whenever the products change.
- Interactive assets (calculators, checkers, configurators) answer "action" queries that an AI reply cannot complete, and attract links. They need real input data, validated outputs and a usage disclaimer where advice-like results could be misread.
- Regulated topics (health, law, finance, education): named author with verifiable credentials, a reviewed-by note, official sources for each claim. This is an opportunity for signed, reviewed content, not a place for anonymous volume.

## Freshness, length and format: what is and is not settled

| Question | Position | Strength |
|---|---|---|
| Do engines prefer recent pages? | Yes, especially on time-sensitive topics; cited pages tend to be newer than average | consensus |
| Does changing the date count as an update? | No; new data, current examples and corrected facts are needed | consensus |
| Does longer content get cited more? | Aggregated studies reported in [chapter 3](ch03-optimization-factors.md) say yes; other practitioner analyses find almost no correlation and many cited pages are short | contested |
| Do lists, comparisons, reviews and original data get cited most? | Repeated across notes | consensus (figures vary) |
| Does schema markup or llms.txt raise citation? | Cheap to add; evidence of effect is thin or absent in several practitioner analyses, while [chapter 3](ch03-optimization-factors.md) reports higher cited rates | contested |
| Is there a separate "AI-optimized" version of a page? | No. One page serving people and passages | consensus |

Because length and markup claims conflict, test them on your own pages rather than adopt either side.

## Practical rules

1. List 10-30 real customer prompts (long, descriptive, with a stage of purchase) before writing anything.
2. For each, list the sub-questions an engine would need answered; assign each to a page or a headed section.
3. Open every answer with the answer. Cut introductions that restate the topic.
4. Replace generic claims with a number, a source, or a first-hand example; delete what cannot be supported.
5. Update the pages that already earn impressions or citations before creating new ones; rewriting an old article is usually faster than writing a new one.
6. Keep the page's intent consistent: an informational article should not push a product in every paragraph; calls to action match the reader's stage.
7. Add a visible author, credentials, publication and revision dates.

## Common mistakes

- Mass-producing generic AI-written articles that restate what engines already say. They dilute authority and are not cited.
- Abandoning classic search work to chase chatbots (consensus: SEO is the base, GEO builds on it).
- Covering the keyword and ignoring the surrounding questions.
- Writing for the first-ranking page's format without checking whether the engine's sub-queries are different.
- Treating a text-detector score as a quality criterion: detectors disagree on the same text and measure nothing about usefulness.
- Reusing a competitor's structure without understanding why it wins.

## When NOT to apply

- Pages whose job is transactional or navigational and already convert: do not rewrite them into long answer pages.
- Topics with no commercial or reputational link to the business: informational traffic there is being absorbed by answer surfaces and rarely converts; do not spend effort chasing it.
- Small sites with few resources: a full cluster is not required; start with the five to ten prompts that matter commercially.

## Passage-level retrieval and sub-query coverage: additions

**Principle.** Answers are retrieved from passages, so each paragraph should make sense on its own. Search systems understand synonyms and intent, so special phrasing is not needed.

**How it works.** The prompt is split into hidden sub-queries and the results are merged. Visibility therefore depends on covering related angles, comparisons, implicit questions and purchase stages, not only the main query.

**Moves.**
- Self-contained paragraphs with an explicit subject and one idea each; add the year and the source to data points; keep terminology consistent across the page.
- Map the recurring patterns across the angles around a product or topic. Cover comparisons, problems and first-hand use, not only the head term. Treat individual sub-queries as weak keyword targets.
- Write headings and sections as full questions a real buyer would ask, in their wording (summaries appear more often on long, full-sentence queries, see [chapter 15](ch15-platform-guidance-eligibility-and-honest-expectations.md)).

**Evidence.** platform-statement for the fan-out technique; general for the paragraph advice (the writer's inference from how retrieval works, not a specification; the retrieval principle is described in the foundational research on retrieval-augmented generation).

**Trade-off.** Covering many angles thins depth; keep depth on few themes first (see above).

**Does not hold when.** Counts of sub-searches quoted in case studies are illustrations, not averages; platform documents describe the technique but not its volume.

## Handoffs

- Brand voice, message and positioning: `brand-strategy-storytelling`, `marketing-mba`.
- Evidence quality and how to test a claim: `scientific-thinking`.
- Page layout and reading flow: `ux-ui-expert`.
- Local entity and "service + city" coverage: [chapter 8](ch08-entity-geo-for-local-service-businesses.md) and [chapter 14](ch14-site-architecture-indexing-and-local-surfaces.md).

## Key Takeaways
1. Fan-out turns one prompt into many sub-queries; cover the theme, not the keyword, and read sub-queries as a theme map.
2. Extractable passages are answer-first, self-contained, plain, and tied to checkable sources.
3. First-hand experience and original data are what a model cannot generate and therefore what earns citation.
4. Freshness is consensus; length and markup effects are contested, so test locally.
5. One page for people and passages; no separate machine-only version.
