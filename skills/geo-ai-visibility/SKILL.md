---
name: geo-ai-visibility
description: "GEO (Generative Engine Optimization) / AI-visibility knowledge base: how to get content cited by ChatGPT Search, Perplexity, Google AI Overviews/AI Mode, Copilot and Gemini. Covers the founding GEO research and technique impact data, how answer engines retrieve, rank and cite (RAG), optimization techniques (quotations, statistics, structured data, entity content, llms.txt), AI-visibility tools (Profound, Peec AI, Otterly, AthenaHQ), GEO vs. SEO, and audit checklists. Use when planning content for AI answer engines, auditing a page for AI citability, explaining GEO/AEO/LLMO, choosing a tracking tool, or diagnosing why an AI recommends a competitor over a local business or agency (entity disambiguation, 'service + city' coverage, LocalBusiness schema with sameAs, NAP consistency, third-party corroboration). Also: query fan-out, third-party mentions, measuring AI visibility, conversion of AI traffic, risks, platform guidance. Not SEO how-to."
allowed-tools:
  - Read
  - Grep
  - WebFetch
argument-hint: [topic, technique name, or "audit <url/file>"]
---

# GEO / AI Visibility Expert

## How to Use This Skill

- **Without arguments** — load Core Frameworks below for reference.
- **With a topic** — ask about `llms.txt`, `structured data`, `tooling`,
  or another indexed topic; I find and read the relevant chapter.
- **With "audit <url or file>"** — I follow the procedure in
  [patterns.md](patterns.md) to score the content against
  [cheatsheet.md](cheatsheet.md) and return prioritized fixes.
- **Browse** — ask "what chapters do you have?" to see the full index
  below.

When you ask about a topic not covered in Core Frameworks, I read the
relevant chapter file before answering.

## Chapter Index

| # | Chapter | Covers |
|---|---|---|
| 1 | [Definitions and history](chapters/ch01-definitions-and-history.md) | What GEO is, the founding paper, GEO vs SEO |
| 2 | [How generative engines work](chapters/ch02-how-generative-engines-work.md) | How ChatGPT Search, Perplexity, Google AIO/AI Mode, Copilot and Gemini retrieve and cite |
| 3 | [Optimization factors](chapters/ch03-optimization-factors.md) | Concrete optimization techniques, llms.txt |
| 4 | [Tooling and measurement](chapters/ch04-tooling-and-measurement.md) | AI-visibility measurement tools |
| 5 | [Case studies and data](chapters/ch05-case-studies-and-data.md) | Data, statistics, market signals |
| 6 | [Checklist and best practices](chapters/ch06-checklist-and-best-practices.md) | Consolidated checklist and anti-patterns |
| 7 | [Cross-source consensus](chapters/ch07-cross-source-consensus.md) | Where practitioners agree and disagree, and which repeated figures share one origin |
| 8 | [Entity GEO for local service businesses](chapters/ch08-entity-geo-for-local-service-businesses.md) | Anonymised Agency A vs Agency B case: why an LLM recommends one agency and not another, gap analysis against the competitor |
| 9 | [Query fan-out and citable content](chapters/ch09-query-fan-out-and-citable-content.md) | Reading sub-queries as an editorial brief, extractable passages, first-hand experience, what is and is not settled on freshness, length and markup |
| 10 | [Third-party mentions and earned media](chapters/ch10-third-party-mentions-and-earned-media.md) | Choosing concepts to own, tiers of external authority, target lists from competitor sources, reviews and community, discussion threads and links as a side effect, correcting wrong AI statements |
| 11 | [Measuring AI visibility](chapters/ch11-measuring-ai-visibility.md) | Four visibility states, separate metrics, prompt selection, baseline and gap analysis, traffic and attribution, business case as an estimate |
| 12 | [From AI visibility to conversion](chapters/ch12-from-ai-visibility-to-conversion.md) | Compressed journeys, landing pages for recommended visitors, agent-readable actions, paid as a stable base |
| 13 | [Risks and safe workflows](chapters/ch13-risks-and-safe-workflows.md) | Practices to avoid with safe alternatives, misleading efficacy claims, rules for AI-assisted SEO work, credentials and client data |
| 14 | [Site architecture, indexing and local surfaces](chapters/ch14-site-architecture-indexing-and-local-surfaces.md) | Service and place page planning, indexing diagnosis, crawler access, local profile and citations |
| 15 | [Platform guidance, eligibility and honest expectations](chapters/ch15-platform-guidance-eligibility-and-honest-expectations.md) | What platforms state about AI features, crawlers by function, trust signals, product data, employer-brand questions, what may be promised |

See also [cheatsheet.md](cheatsheet.md) (audit checklist), [glossary.md](glossary.md) (terminology), [patterns.md](patterns.md) (audit procedure).

---

## Core Frameworks & Mental Models

**GEO vs SEO shift**: SEO optimizes a whole page to rank in a list of 10 clickable links; GEO optimizes the semantic chunk to be selected as a citation inside one synthesized answer. Click-through is often absent entirely (zero-click) — the win is being mentioned even without a click — and a single answer can cite 3-10 sources at once, so there's no exclusive "position 1." A solid technical SEO base (crawlability, speed, no robots.txt blocks on AI crawlers) remains a prerequisite: GEO builds on top of SEO, it doesn't replace it ([chapter 1](chapters/ch01-definitions-and-history.md)).

**Princeton technique-impact ranking**: the founding GEO paper (arXiv:2311.09735) tested 9 techniques on Position-Adjusted Word Count (PAWC) and Subjective Impression (SI). Quotation Addition is the top performer at +41% PAWC / +28% SI; Statistics Addition follows at +33% PAWC / +22% SI (validated on real Perplexity at +37% SI). Keyword Stuffing is the one negative result, at -8% PAWC in the paper (down to -10% on real Perplexity) — it's measurably counterproductive, contradicting classic SEO practice ([chapter 1](chapters/ch01-definitions-and-history.md)).

**Per-platform divergence**: an analysis of 680M+ citations found only 11% of domains are cited by both ChatGPT and Perplexity. Implication: no single-platform strategy is sufficient — GEO work has to be measured and optimized per engine, which is also why multi-platform AI-visibility tooling exists ([chapter 2](chapters/ch02-how-generative-engines-work.md)).

**Answer-first / BLUF structuring**: the most-repeated tactical pattern among practitioners — start every section with the direct answer before any backstory (Bottom Line Up Front), because both humans and AI models weigh the start of a passage more heavily than the middle. Explicit in five of the nine practitioner sources surveyed ([chapter 7](chapters/ch07-cross-source-consensus.md)).

**Branded mentions as top factor**: off-site brand mentions are the single strongest AI-visibility factor in practitioner material — an Ahrefs study of 75,000 brands found branded web mentions correlate more strongly with AI Overview visibility than backlinks, Domain Rating, or referring domains. An independent practitioner-reported figure says 82% of what AI cites is "earned media" (third-party articles, listicles, Reddit threads), not self-published content. Earned mentions outweigh backlinks ([chapter 7](chapters/ch07-cross-source-consensus.md)).

**SEO-as-prerequisite (with a caveat)**: classic Google ranking still correlates with AI Overview citation, but that correlation is weakening — only 38% of AI Overview citations now come from top-10 Google pages (2026 data), down sharply from 76% in mid-2025, as query fan-out decouples AI citation from classic ranking ([chapter 5](chapters/ch05-case-studies-and-data.md)). The 76% figure is also the statistic practitioners repeat most, but it traces to a single Ahrefs study rather than independent confirmation — attribute it as "Ahrefs data," not consensus ([chapter 7](chapters/ch07-cross-source-consensus.md)).

**llms.txt reality check**: llms.txt is a plain-markdown file at a site's root giving AI agents a machine-readable summary of the site — an emerging bottom-up convention, not a W3C standard. Adoption has passed 844,000 sites, including Stripe, Cloudflare, Vercel, and Anthropic. It only enables reading, not action — it's a convention, not a citation guarantee ([chapter 3](chapters/ch03-optimization-factors.md)).

**Citation concentration**: a realistic-expectations note — an aggregated study of 680M+ citations found the top 1% of cited domains (~12 sites: Wikipedia, Reddit, Forbes, Healthline, Investopedia, NYT, and large .gov/.edu domains) capture 47% of all AI citations ([chapter 5](chapters/ch05-case-studies-and-data.md)).

**Retrieval before persuasion (local services)**: an LLM recommends the business its retrieval returns with enough corroboration, not the "best" one. In an anonymised case of two communication agencies, Agency A, with the stronger portfolio, never appeared in "agency + service + city" answers, while Agency B appeared even when the city changed, because Agency B had a literal page or section for every "service + city" phrasing, the same entity definition in every footer, textual case studies, author pages, and fresh informational content. Agency A had an ambiguous name, a brand-first hero with no who/where/what sentence, a gallery-style portfolio, and almost no third-party sources. Fix order: disambiguate the entity and align NAP and description everywhere, add third-party corroboration, add schema with a shared `@id`, then rework the service pages, and lead with a vertical niche where you have real credentials. Avoid doorway pages and self-ranking listicles ([chapter 8](chapters/ch08-entity-geo-for-local-service-businesses.md)).

**Fan-out as an editorial brief**: a prompt becomes many sub-queries, mostly with no measured volume. Read them as a map of themes, give each concept a page or a headed self-contained section, open every answer with the answer, and tie every figure to a checkable source. First-hand experience and original data are what a model cannot generate ([chapter 9](chapters/ch09-query-fan-out-and-citable-content.md)). Freshness is practitioner consensus; the effect of length, schema and llms.txt is contested, so test locally.

**Mentions are off-site work**: choose two or three concepts to own, build the target list from the sources that cite competitors, earn placements with data and expertise, and correct wrong AI statements in order: own site, specific counter-content, source correction, re-test ([chapter 10](chapters/ch10-third-party-mentions-and-earned-media.md)).

**Measure by state and by metric**: recommended, recommended with wrong data, cited but not recommended, invisible; keep mentions, citations, recommendations, share of voice and sentiment separate; use a small valuable prompt set repeated over days and platforms; combine referral groups, bot logs and self-reported attribution; present business impact as a labelled estimate and never promise a visibility number ([chapter 11](chapters/ch11-measuring-ai-visibility.md)).

**Conversion and risk**: AI-referred visits are reported to be fewer and better qualified, so the landing page must continue the recommendation (what, why trust, next step), and paid and owned channels stay as the stable base ([chapter 12](chapters/ch12-from-ai-visibility-to-conversion.md)). Bought links and reviews, hidden text, mass generic content and doorway pages are risks, each with a safe alternative; AI-assisted workflows need real data, human approval of external actions, secret hygiene and client separation ([chapter 13](chapters/ch13-risks-and-safe-workflows.md)). Page architecture, indexing diagnosis and local profiles are in [chapter 14](chapters/ch14-site-architecture-indexing-and-local-surfaces.md).

**Platform statements first (chapter 15)**: search platforms state that AI answer features run on the search index and need no special files or AI-specific markup, and that appearing is not guaranteed. Treat llms.txt, schema and length as cheap, unproven add-ons; where platform text and practitioner material disagree, both are kept and marked "Sources disagree". Decide crawlers by function (search, training, user fetch), never with one "block all AI bots" rule, and never promise a client that an assistant will recommend them ([chapter 15](chapters/ch15-platform-guidance-eligibility-and-honest-expectations.md)). Audit method additions (run shares over many runs, citation vs recommendation, competitor gap scoring) are in [chapter 11](chapters/ch11-measuring-ai-visibility.md).

**Evidence labels used in chapters 9-14**: consensus (repeated across practitioner notes), position (one coherent school), contested (practitioners or measurements disagree), unverified (plausible, no solid evidence). Figures quoted from practitioners are orders of magnitude to verify, not facts.

---

## Supporting Files

- [cheatsheet.md](cheatsheet.md) — audit checklist by category
- [glossary.md](glossary.md) — terminology (GEO, AEO, LLMO, RAG, PAWC, etc.)
- [patterns.md](patterns.md) — content-audit procedure

## Scope & Limits

This skill covers GEO/AI-visibility strategy and research: how generative answer engines retrieve and cite sources, concrete content/technical optimization techniques, AI-visibility measurement tooling, and cross-source consensus on best practice. It does not cover hands-on implementation of schema markup, CMS-specific publishing workflows, or general SEO practice beyond what's needed to understand GEO as a layer on top of it — check a dedicated SEO skill or tool documentation for that. Chapter 8 does list the schema properties and NAP fields that matter for local entity disambiguation, as a checklist rather than an implementation guide.

| This skill decides | Hand off to |
|---|---|
| How passages are built to be retrieved and cited, how to read sub-queries, which mentions to seek, how to measure visibility and diagnose its state | `brand-strategy-storytelling`, `marketing-mba` for positioning and message |
| Which practices are risky and what to do instead | `software-engineering-practice`, `coding-with-agents` for secrets, access and automation hygiene |
| What to expect from AI-referred visitors and how a landing page should continue a recommendation | `ux-ui-expert` for layout and interaction; `pricing-and-sales-negotiation` for what happens after the lead |
| Which claims are consensus, contested or unverified | `scientific-thinking` for testing a claim on your own data |
| What platforms state about AI features, crawler choices by function | `seo-practice` for ordinary search work; `local-seo-and-service-sites` for local profiles; `digital-analytics-and-tracking` for channel groups and attribution setup |

Chapters 9-14 give no legal, tax, medical or financial advice and treat practitioner figures as orders of magnitude to verify. Corpus: practitioner notes.
