# Glossary — GEO / AI Visibility

**AEO (Answer Engine Optimization)** — term used interchangeably with GEO by most sources in this material to describe optimizing content for AI-generated answers; a minority of practitioners distinguish it as the older, pre-LLM discipline of optimizing for featured snippets/People Also Ask (Ch1, Ch7).

**AI Overview / AI Mode** — Google's generative-answer surfaces layered on top of classic search; AI Mode has the highest measured zero-click rate (93%) and the lowest referral rate (1.6-2.5%) of all surfaces analyzed (Ch2, Ch5).

**Answer Engine** — a generative platform (ChatGPT, Perplexity, Google AI Overviews/AI Mode, Copilot, Gemini, Claude) that returns a single synthesized answer instead of a ranked list of links (Ch1).

**ARO (Agent-Readable Optimization)** — an emerging umbrella framework combining llms.txt, "companion files," and credential verification to make a site reliably readable by AI agents (Ch3).

**Atomic content** — writing every page section so it can stand alone and be understood without the rest of the page, since LLMs chunk content and the content owner cannot control where chunk boundaries fall (Ch7).

**BLUF (Bottom Line Up Front)** — starting every section with the direct answer before any backstory, because both humans and AI models weigh the beginning of a passage more heavily than the middle (Ch7).

**Capsule Content Technique** — formatting a section as a question-form H2 heading followed immediately by a direct, self-contained answer with no preamble (Ch7).

**Chunk / Chunking** — the unit generative engines actually retrieve and cite: a semantic segment of a page (not the whole page) converted into a vector embedding and stored for retrieval; content should be structured so each chunk is self-contained and citable on its own (Ch2, Ch3).

**Co-occurrence (signal)** — a brand name appearing in the same paragraph/context as category keywords on third-party authoritative sites, which signals to the model that the brand belongs to that category (Ch1, Ch3, Ch6).

**Cross-web consensus** — the pattern by which LLMs infer a brand's authority from independent third-party sources repeating the same claim; without such consensus, the model cannot "verify" a brand and won't recommend it, regardless of on-site content quality (Ch3, Ch6, Ch7).

**Doorway page** — a near-duplicate landing page created only to rank for a keyword variant (e.g. one "agency X city" page per city or service with the same content); it cannibalizes the real service page and is treated as spam, so city sections should match a real presence (Ch8).

**E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness)** — Google's classic SEO authority framework, now also treated as a guiding principle for GEO even though it is not a directly measurable ranking factor (Ch3).

**Entity disambiguation** — making it unambiguous which real-world organization a name refers to (full name instead of a generic short form, `alternateName`, `sameAs`, consistent NAP), so a generative engine can attach services and proofs to the right entity (Ch8).

**Entity reinforcement** — repeating the same one-sentence entity definition (name + category + location + services), usually in the site footer, so every crawled URL carries the full entity description (Ch8).

**Entity-based content** — structuring content so it clearly identifies and explains the key entities (people, places, concepts, products) relevant to a topic, with consistent naming of the brand/entity across the site and external profiles (Ch3).

**GEO (Generative Engine Optimization)** — the practice of optimizing content and sites to increase the likelihood of being cited, mentioned, or summarized in the answers produced by generative engines, as opposed to ranking in a list of clickable links (Ch1).

**GEO-BENCH** — the 10,000-query benchmark (aggregated from 9 source datasets across 25 domains) built by the founding GEO paper (Princeton et al., arXiv:2311.09735) to test content-optimization techniques against a prototype generative search engine (Ch1).

**JSON-LD** — the structured-data markup format preferred over microdata for GEO because it is easier for crawlers to parse reliably (Ch3, Ch6).

**llms.txt** — a plain-markdown file placed at a site's root that provides a machine-readable summary of the site for AI agents, sparing them from crawling every page; an emerging bottom-up convention (not a W3C standard), adopted by 844,000+ sites as of 2026 (Ch3).

**LLMO (LLM Optimization)** — one of the terms used interchangeably with GEO/AEO in industry material to describe optimizing content for large language model outputs (Ch1, Ch7).

**Model Context Protocol (MCP)** — a complementary standard to llms.txt that lets AI agents take action on a site (e.g., check real-time inventory, place an order) rather than only read it (Ch3).

**NAP consistency** — identical Name, Address and Phone (plus the same short description) across the site, Google Business Profile, LinkedIn and directories; a core local-entity signal (Ch8).

**PAWC (Position-Adjusted Word Count)** — one of the two metrics proposed in the founding GEO paper: a word count of cited content weighted with exponential decay by citation position within the answer, so citations near the top of the answer count more (Ch1).

**Query coverage** — having a dedicated indexable surface (page or explicit section) for each commercial phrasing a user might search, such as "graphic design studio + city" or "web agency + city"; the main reason one business appears in AI answers across many query variants (Ch8).

**Query fan-out** — the mechanism by which a generative engine (notably Google AI Overviews/AI Mode) splits a single user query into multiple sub-queries and cites pages that recur across the sub-query results, which decouples AI citation from classic top-10 ranking (Ch1, Ch2).

**RAG (Retrieval-Augmented Generation)** — the shared architectural pattern behind all generative engines: query → retrieval → ranking/filtering of candidates → answer synthesis by the LLM → source citation (Ch2).

**Share of Voice** — a brand-visibility metric tracked by AI-visibility tools: how often a brand is cited/mentioned relative to competitors across a set of tracked prompts/topics (Ch4).

**Structured data / schema.org** — machine-readable markup (e.g., `FAQPage`, `Article`, `Organization`; FAQ rich results were retired by Google in May 2026, Ch8) added to a page; pages with correct structured data are cited 2.3x more often than those without (Ch3, Ch6).

**Subjective Impression (SI)** — the second metric proposed in the founding GEO paper: a composite 7-component score (relevance, citation influence, content uniqueness, positional prominence, perceived volume, click likelihood, source diversity) evaluated with GPT-3.5 (Ch1).

**Unlinked mention (brand mention)** — a mention of a brand by name in AI-generated or third-party content without an accompanying clickable link; treated as a citation signal in its own right and often more commercially important than linked citations (Ch1, Ch3, Ch6).

**WebMCP** — an emerging 2026 standard for exposing a site's functionality as MCP-style tools so AI agents can interact with it actively, part of the broader "agent-readable web" landscape alongside llms.txt (Ch3).

**Zero-click search** — a search result where the user gets their answer without clicking through to any website; the dominant outcome in 2026 (64.82% overall on Google, up to 93% with AI Mode), making citation/mention the new success metric instead of click-through (Ch2, Ch5).

## Added terms (chapters 9-14)

**Cited but not recommended** — a visibility state in which an engine uses a page of the site as a source but does not propose the brand as an answer; usually a positioning or comparison-content gap (Ch11).

**Cost-of-gap business case** — an explicitly labelled estimate of revenue lost because a brand is absent from purchase-intent answers: demand x share answered by AI x share without the brand x request and close rates x order value x winnable share (Ch11).

**Dark traffic (AI)** — visits and demand influenced by an AI answer that analytics cannot attribute (no referrer, later branded search or direct visit); partly recovered with self-reported attribution (Ch11, Ch12).

**Decision page** — a page that states what an offer is, for whom and not for whom, cost, alternatives, honest limits and the next step; the page type that continues an AI recommendation (Ch9, Ch12).

**Found but not cited** — a page that an engine retrieved but did not use in the answer; points to extractability or relevance problems (Ch11).

**Hyperlocal vs efficient structure** — two page plans for service businesses: one page per service in each area, or broader service pages with a local section (Ch14).

**Own-the-concept positioning** — choosing two or three concepts a brand wants to be associated with and repeating them across site, profiles and third-party sources, because models link brands to concepts that appear together (Ch10).

**Parasite placement** — hidden or poorly disclosed commercial content on a high-authority third-party site; a policy and reputation risk (Ch10, Ch13).

**Recommended with wrong data** — a visibility state in which an engine names the brand but states outdated or false facts; fixed by correcting the own site, adding specific counter-content, then asking the source to correct (Ch10, Ch11).

**Self-reported attribution** — asking customers "how did you hear about us?" with an AI option in forms, checkout and CRM, to recover traffic that referrers miss (Ch11).

**Sub-query map** — using the synthetic sub-queries of a fan-out as a map of themes to cover, rather than as a keyword list (Ch9).

**Crawler by function** — the split of a service's crawlers into search indexing, model training and user-triggered fetches, each controllable separately; blocking the search one removes the site from that service's AI answers (Ch15).

**Cited vs recommended** — two separate problems: being used as a source (technical readability and sourcing) and being proposed as the answer (clarity of who the brand is for and what it replaces) (Ch11, Ch15).

**Eligibility (snippet)** — the precondition for being cited in an AI summary: the page is indexed and allowed to show a snippet (Ch15).

**Gap score (competitive)** — a working score per competing domain from query overlap, intent match, formats owned and publishing cadence, used to queue briefs (Ch11).

**Run share** — the share of repeated runs of a prompt in which the site is cited or mentioned, with recent runs weighted more; the unit that replaces a single screenshot (Ch11).

**Training bot vs citation bot** — in server logs, crawlers that collect material for model training versus fetchers that retrieve pages to answer a live query; repeated visits by the second kind suggest a page is used (Ch11).
