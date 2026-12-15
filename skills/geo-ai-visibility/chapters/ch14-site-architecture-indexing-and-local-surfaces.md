# Chapter 14: Site Architecture, Indexing and Local Surfaces

## Core Idea
Citation requires that a page can be crawled, indexed, understood and matched to a precise intent. For service businesses, the architectural decision is how many pages and of what kind, followed by whether the engines and indexes can reach them. This chapter condenses practitioner guidance on page structure, indexing diagnosis, crawler access and local profiles. It complements [chapter 8](ch08-entity-geo-for-local-service-businesses.md) (entity and gap analysis) and the technical items in [chapter 6](ch06-checklist-and-best-practices.md). It is a principles chapter, not an implementation guide.

Labels: **consensus**, **position**, **contested**, **unverified**.

## Planning the structure

- Plan before building: home, service hub, one page per service, one page per service-and-place combination that the business can genuinely serve, with a single search intent per page and clean URLs (consensus).
- Two approaches (position): **hyperlocal** (a page per service in each area) or **efficient** (broader service pages with a local section). Choose by the strength of local competition and the number of pages the business can keep truthful.
- Sizing examples quoted by practitioners (12 pages from 4 areas and 3 services; around 10 areas and 4 services) are illustrations of arithmetic, not targets. Choose the number you can differentiate and maintain.
- Title, H1 and H2 name the service and the place, not only a slogan or the brand. One H1 per page, no skipped heading levels; replace builder defaults.
- Hub and spoke: link local pages from the service hub and related pages; do not put every local page in the main menu; no orphan pages; a few clicks from home.
- Cluster articles: a pillar plus satellites answering specific questions, all interlinked. An article with no internal links is hard to discover.
- Keyword research by concept and question, not by isolated words; classify by funnel stage and write the bottom-of-funnel pieces too. Transactional pages carry the business; informational pages build topical authority.
- Competitor gap analysis: start from who is on the first results page, list services they cover that you do not, and find lower-competition terms. Use a small, well-chosen set (3-4) and one data source per project so numbers are not mixed.

## Differentiating local pages

- Every local page needs different text based on real local content: area-specific problems, reviews from that area, team, opening hours, photos of real work, local regulations or context. Changing only the place name is the classic failure (consensus).
- Publish in stages on a new site. On sensitive (YMYL) subjects, scale only after other local and authority signals exist (position).
- Prefer a page that answers a precise intent over one page listing every service with anchors.
- Small numbers of pages can be written by hand; beyond roughly ten to twenty combinations, sheet-driven generation becomes practical, with separate steps for title, meta, sections and structured data, and a person reviewing every page. Verify names, phones, addresses and served areas against the real client.

## Indexing diagnosis

When a published page does not appear:

1. **Eligibility**: noindex, robots rules, manual actions, age. Check first.
2. **Status in the search console**: "discovered, currently not indexed" or "crawled, not indexed" usually signals quality, duplication or stronger competing pages (practitioner consensus).
3. **Actions**: add internal links from pages that already rank, improve and update the content, add relevant external references, add a real interactive or media element, then request re-indexing. A request without an improvement is rarely effective, and indexing is never guaranteed.
4. **Wait**: several months before judging; after six to twelve months without impressions or traffic, consider pruning or merging, and redirect to a relevant page, not to the homepage. Check backlinks before deleting.
5. **Opportunity first**: pages sitting at positions 4-20 are often cheaper to improve than new content.

## Crawler access and rendering

- Verify that robots rules do not block the crawlers you want, including rules inherited from a staging site and defaults in a CDN or firewall.
- Check the page with scripts disabled: if the text appears only after scripts run, many crawlers will not see it.
- Verify the site in the major engines' webmaster tools, including the second largest search index, because some answer engines retrieve through it. Upload the sitemap; import settings where offered.
- Validate structured data with a rich-results testing tool before publishing; an error in a shared template spreads to every page. Use the type that fits the business (local business, service, organization, person, FAQ). Automatic plugins often output the wrong type.
- Make sure an automated agent can complete the main action (form, booking) and that key information is in HTML, not only in documents.
- Speed: use the official Core Web Vitals thresholds, test mobile first with two tools, fix lazy loading and image weight, and measure before and after. Practitioner thresholds in different places disagree; use the official ones.
- llms.txt: cheap to add and low risk; evidence of benefit is weak (see [chapter 9](ch09-query-fan-out-and-citable-content.md)).

## Local profile and citations

- Claimed and verified business profile; precise primary and secondary categories; services listed and consistent with the site; real service area; real photos; regular posts (often reused from the blog); a direct review link and replies to all reviews. Platform length limits for descriptions and posts exist; check current limits.
- Negative local factors reported: listed as closed, wrong primary category, several businesses at one address, low ratings.
- Citations: identical name, address and phone on authoritative local directories and the site, tracked in a sheet and reviewed every 6-12 months. Skip directories that sell upgrades as a requirement.
- Local links from regional media, universities and institutions are worth more than generic links.
- The site is the canonical source for opening hours, services and contact; the profile is often the first impression. Check branded search from several locations without obsessing.
- Prepare presence before opening a new location.
- Do not use incentives for reviews, auto-reply to negative reviews, or auto-publish profile posts without approval (see [chapter 13](ch13-risks-and-safe-workflows.md)).

## Common mistakes

- One page for all services and anchor links.
- Clone pages by place name; publishing dozens of new pages at once on a young site.
- Treating "requested indexing" as an outcome.
- Applying homepage schema to every page.
- Ambiguous service-area names that match other regions.
- Trusting a single speed tool or a single authority score.

## When NOT to apply

- A business with one location and one service does not need a page grid.
- Do not create place pages for areas the business does not serve.
- Do not scale pages in a sensitive field before establishing authority, authorship and reviews.

## Handoffs

- Entity definition, schema properties and gap analysis for local competitors: [chapter 8](ch08-entity-geo-for-local-service-businesses.md).
- Page design and navigation: `ux-ui-expert`.
- Site architecture and performance engineering: `software-architecture`, `software-engineering-practice`.

## Key Takeaways
1. One page per real intent, differentiated by real local content, staged on young sites.
2. Plan the structure first: hub, service, service-and-place, cluster, internal links, no orphans.
3. Diagnose non-indexing by eligibility, quality, links and time, not by repeated requests.
4. Check crawler access, rendering without scripts, structured-data validity and the second search index.
5. Keep the local profile, citations and site consistent; never incentivise or automate reviews.
