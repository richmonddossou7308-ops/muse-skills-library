# GEO Cheatsheet

## Content structure
- [ ] Direct-answer block (40-60 words) near the start of every page/section
- [ ] Headings phrased as questions for Q&A sections
- [ ] Every section self-contained (understandable in isolation, like a chunk)
- [ ] Explicit named entities instead of pronouns in key passages
- [ ] Consistent brand/product naming across the whole site
- [ ] Technical industry terminology where appropriate
- [ ] Fluent, readable prose
- [ ] No keyword stuffing
- [ ] Quarterly freshness review of content
- [ ] dateModified updated whenever content is substantially revised

## Structured data
- [ ] FAQPage schema on Q&A pages (optional: since May 2026 Google no longer shows FAQ rich results; the Q&A text is what counts)
- [ ] Article/BlogPosting schema with author (Person) and dateModified
- [ ] Consistent Organization schema across the whole site
- [ ] JSON-LD (not microdata) as the preferred format

## Citability
- [ ] Statistics/numerical data added where relevant
- [ ] Citations of authoritative sources in the text
- [ ] Expert quotations with clear attribution

## Authority signals
- [ ] Digital PR / mentions on independent third-party sources (Wikipedia/Wikidata, trade publications)
- [ ] Co-occurrence of brand + category keyword on authoritative external sites
- [ ] Coverage of the full topic cluster (not only the main keyword)

## Entity and local business (see [chapter 8](chapters/ch08-entity-geo-for-local-service-businesses.md))
- [ ] Full, unambiguous name used in titles, schema, profiles and directories (not the generic short form)
- [ ] Definition sentence under the homepage H1: entity + category + place + services
- [ ] Entity mini-description + links to the services in the footer of every page
- [ ] One strong page for each "service + city" query (explicit title/H1/first sentence), no duplicated doorway pages
- [ ] City sections only where there is a real office or presence
- [ ] Most specific `LocalBusiness` subtype (or Organization) on the homepage with a single `@id`, `alternateName`, `address`, `sameAs`; `Service` with `provider` → same `@id`; `BreadcrumbList`
- [ ] Identical NAP and description on the site, Google Business Profile, Bing Places, LinkedIn, directories (Clutch, Sortlist, DesignRush…)
- [ ] Textual case studies (client → problem → intervention → services → result) linked to and from the service pages
- [ ] Author/team pages with bio, skills, projects and external links
- [ ] Informational content supporting every money page
- [ ] Credits/mentions on client and partner sites; authentic reviews
- [ ] A niche vertical owned where the business has real credentials
- [ ] No "best X" ranking that puts its own author in first place

## Query fan-out and citable content (see [chapter 9](chapters/ch09-query-fan-out-and-citable-content.md))
- [ ] A list of real customer prompts (long, descriptive) with purchase stage
- [ ] Sub-questions per prompt mapped to a page or a headed, self-contained section
- [ ] Answer in the first lines under every question heading; paragraph still makes sense out of context
- [ ] Every figure tied to a checkable source; no generated reference left unverified
- [ ] First-hand cases, own data or expert input on the pages that matter
- [ ] Decision pages: for whom and not for whom, cost, alternatives, honest limits, next step
- [ ] Real updates (new data, corrected facts), not just a changed date
- [ ] Named author with credentials on regulated topics (health, law, finance)

## Third-party mentions (see [chapter 10](chapters/ch10-third-party-mentions-and-earned-media.md))
- [ ] Two or three concepts to own, repeated consistently on site, profiles and placements
- [ ] Target list built from sources that cite competitors, filtered by relevance
- [ ] A repeatable, rules-compliant review request process; replies to all reviews
- [ ] Participation in forums under a transparent identity
- [ ] Threads chosen for a clear question, concrete answers and a title matching a real search (not for popularity); links treated as a side effect, mentions counted as presence (ch10)
- [ ] Wrong AI statements logged and corrected: own site, counter-content, source correction, re-test
- [ ] Client approval for every outreach or public participation on their behalf

## Measurement (see [chapter 11](chapters/ch11-measuring-ai-visibility.md))
- [ ] Prompts classified into four states: recommended, wrong data, cited-not-recommended, invisible
- [ ] Mentions, citations, recommendations, share of voice and sentiment reported separately
- [ ] Small, valuable prompt set, repeated over several days and platforms, clean sessions
- [ ] Baseline after at least a week; gap analysis filtered by business relevance
- [ ] Analytics channel group for answer-engine referrals, plus bot log review
- [ ] "How did you hear about us?" with an AI option, recorded in the CRM
- [ ] Business impact stated as a labelled estimate; no promised visibility number

## Conversion (see [chapter 12](chapters/ch12-from-ai-visibility-to-conversion.md))
- [ ] Top pages for recommended visitors pass the three-second test (what, why trust, next step)
- [ ] Page repeats the claim the engine made; prices and terms are current
- [ ] One main call to action, a lower-commitment secondary, stated next step
- [ ] Main action completable by an automated agent; human fallback
- [ ] Brand and generic traffic reported separately; lead quality reviewed with sales

## Risks to avoid (see [chapter 13](chapters/ch13-risks-and-safe-workflows.md))
- [ ] No bought links or mentions, no fake or incentivised reviews, no hidden text
- [ ] No mass-published generic content; staggered release of reviewed pages
- [ ] No near-duplicate place pages
- [ ] AI assistants fed with real data; every external action approved by a person
- [ ] Secrets outside chats, prompts and repositories; one credential set and project per client

## Architecture and indexing (see [chapter 14](chapters/ch14-site-architecture-indexing-and-local-surfaces.md))
- [ ] Page plan: hub, service, service-and-place, cluster; one intent per page; no orphan pages
- [ ] Local pages differ by real local content; staged release on young sites
- [ ] Non-indexed pages diagnosed by eligibility, quality, links and time before re-requesting
- [ ] Text visible with scripts disabled; no crawler blocks from staging rules or CDN defaults
- [ ] Verified in the second major search index's webmaster tools; sitemap uploaded
- [ ] Structured data validated and of the right type per page
- [ ] Business profile complete; NAP identical in citations

## Platform guidance and expectations (see [chapter 15](chapters/ch15-platform-guidance-eligibility-and-honest-expectations.md))
- [ ] Indexed and snippet-eligible before anything AI-specific; no special files or AI-only rewrites expected to help
- [ ] Crawlers decided per function (search, training, user fetch); no blanket "block all AI bots"; provider tokens re-checked
- [ ] Real authors and dates, stated method (including automation), stated purpose of the site
- [ ] Product pages carry descriptive attributes (colour, material, use, selling points), accurate and consistent with the page
- [ ] Careers or reputation pages truthful and current; monthly assistant check saved with sources
- [ ] Queries with AI summaries tracked apart from plain results; mention and source goals next to visits
- [ ] No promise that an assistant will recommend a client; no thin pages made only to influence answers

## Audit run (additions to chapter 11)
- [ ] 20-30 real buyer prompts by type (problem, comparison, "best X for Y", brand), run on each tool
- [ ] Share of runs with the site present, recent runs weighted; search-engine AI and chat tools reported apart
- [ ] Citation (readability, sourcing) and recommendation (positioning) audited as two problems
- [ ] Competitor gaps scored on overlap, intent match, owned formats and update cadence, then queued as briefs

## Technical / llms.txt
- [ ] robots.txt does not block AI crawlers (GPTBot, PerplexityBot, ClaudeBot, Google-Extended)
- [ ] Critical content does not depend on client-side rendering
- [ ] Solid load speed and crawlability
- [ ] llms.txt present and in sync with the real content
- [ ] Up-to-date sitemap.xml

## Per-platform notes
- [ ] An active AI-visibility tool (Otterly/Peec/Profound/AthenaHQ)
- [ ] Separate monitoring per platform (ChatGPT, Perplexity and Google AIO cite different domains)
- [ ] Sentiment tracking, not only presence/frequency of the mention
