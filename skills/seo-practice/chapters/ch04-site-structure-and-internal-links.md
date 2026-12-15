# Chapter 4: Site Structure and Internal Links

## Purpose
Arrange pages so that engines can **find them**, understand **what each one is for**, and pass authority to the ones that matter, and so people can reach the right page in a few clicks. This chapter also covers how structure differs for local-service and online-shop sites.

## 4.1 Principles
- **One page per intent, one primary target per page.** Map every important query group to exactly one URL ([chapter 2](ch02-choosing-and-prioritising-keywords.md)). Two pages for one intent compete and dilute links (cannibalisation). **Practitioner consensus.**
- **Internal links do three jobs**: discovery (crawlers follow links), distribution (authority flows from strong pages to others), and context (the anchor and surroundings tell what the target is about). **Practitioner consensus.**
- **Informational pages earn links; commercial pages rarely do.** Use useful pages as a bridge: link from them to the commercial pages they naturally lead to, with relevant anchors. **Position**, widely taught.
- **Structure is a map, not a tree you hide.** Every important page should be reachable within a few clicks of the home page. A page that only the sitemap knows about (an *orphan*) is weak.

## 4.2 Topic hubs
- **Hub (pillar) plus cluster**: a broad hub page that covers a topic and links to detailed sub-pages, each linking back to the hub and to relevant siblings. Works when a topic has enough depth (a handful to a couple of dozen sub-pages) and enough search interest. It is not suited to narrow queries that fit on one page. **Practitioner consensus.**
- **Build by topic, not post by post.** Plan the cluster, then publish in an order that lets each new page link to and from existing ones.
- **Commercial clusters**: a "best" or comparison page linked to detailed reviews and to brand comparisons, with reciprocal links; trust and authority pages linked from where they are relevant. A tool or calculator hub with cross-links and a distinctive function works the same way.
- **Homepage**: says what the site does, leads to the pages that convert, and passes authority with clear links. Minimal is fine; the work happens deeper.

## 4.3 Practical internal-linking rules
- **Every new page**: at least a few links *in* from existing relevant pages (some practitioners say at least three; **Position**) and several links *out* to relevant pages. Retro-link older pages to the new one.
- **Anchors** are descriptive and varied, not always the exact keyword and not "click here".
- **Opportunity method**: list the important pages that are close to ranking; find strong, relevant pages with traffic or links; add a contextual link with a fitting anchor; log the date and the target in a rank tracker. If the target page is weak, improving it matters more than adding links. Expect results over weeks, not hours; a link from one page is a small change.
- **Navigation and footer**: curate; avoid hundreds of sitewide links. Archive or paginated listings should not bury articles; link important articles from the home page and category pages.
- **Check with a crawl**: find orphans, broken links, redirect chains, duplicate or near-duplicate URLs, and pages that are more than a few clicks deep.
- **Do not over-engineer**: one link per page does not "sculpt" authority in a way you can measure; focus on clarity and usefulness.

## 4.4 URL and taxonomy decisions
- Readable, short, hierarchical URLs; decide the pattern at the start because changing it later needs redirects ([chapter 5](ch05-technical-seo-and-indexation.md)).
- Categories and tags: use them to organise, not to produce thousands of thin archive pages. On small single-author sites, archives by date and author often add nothing; consider keeping them out of the index.
- Keep one canonical version of every page (with or without a trailing slash, with or without a prefix, secure version) and make internal links point to it.
- Before a redesign or migration, crawl the old site, map every old URL to its new one, and crawl again afterwards ([chapter 5](ch05-technical-seo-and-indexation.md)).

## 4.5 Local and service sites
- **Three local factors** that practitioners cite: relevance, proximity and prominence. Proximity cannot be changed; the other two can. **Practitioner consensus.**
- **Business model first**: customers visit, you deliver, you go to them, or it is an online service with a local angle. Choose service area vs address-shown accordingly.
- **Structure**: a home page, one strong page per service, and pages for places only where you really operate and can say something specific (staff, projects, local detail, photos, prices, answers to local questions). Pages that are the same text with another city name are doorway-style copies: avoid ([chapter 8](ch08-errors-and-risky-practices.md)).
- **Google Business Profile** is the base of local visibility. Claim it if it exists; use the real business name as on the sign and documents (no keywords added); a precise main category and relevant secondary ones; address or service area as appropriate; hours, phone and site consistent with the website; a services list with honest descriptions; real photos; replies to every review, kind and fast, including negative ones.
- **NAP consistency**: name, address and phone identical on the site, the profile, social profiles and every directory. Inconsistent data weakens trust. Keep the data in one master file owned by the client.
- **Reviews**: ask regularly and honestly from real customers, never only the happy ones, never with rewards, and never write or edit them yourself (see [chapter 8](ch08-errors-and-risky-practices.md)); check current platform policy for how requests may be sent.
- **Structured data**: a local-business type with name, address, phone, hours and links to official profiles helps entity clarity; validate before relying on it. For entity-level local visibility in AI answers, see `geo-ai-visibility` ch08.
- **Credentials and access**: never ask a client for passwords or verification codes; use delegated access so they remain the owner.

## 4.6 Online shops
- **Hierarchy**: home, categories (optionally sub-categories), products. One different primary keyword per category and per product; titles are not one template filled with a product name.
- **Product pages**: original descriptions with real details and benefits, good images, and relevant structured data (product, rating, breadcrumb) that you validate; descriptions written by hand rather than in bulk; a cautious approach to fixed word counts.
- **Filters and faceted navigation** create endless URL combinations: decide which combinations deserve an indexable page (demand exists), canonicalise the rest to a base page, and keep filter links out of the crawl where needed. Do not leave every combination indexable. **Practitioner consensus.**
- **Same product in several categories**: one canonical URL (canonical tag or redirect).
- **Content marketing for shops**: guides and tools attract links more than product pages; link them to categories and products. Education that matches the product problem can drive discovery. Do not invent stories; use real customer data.
- **Speed and app weight**: measure before and after adding scripts or apps.

## 4.7 Platform and builder notes
The checks are identical across content management systems and hosted site builders; only the interface changes. Check what the platform allows: control over the crawl file, redirects, canonical tags, structured data, JavaScript rendering, and per-page SEO fields. Limits on these affect long-term SEO. Always check the current documentation and interface, as screens change. Use a free development site only for practice or portfolio, never for client sites.

## 4.8 Internal links: placement, wording and checks
- **Principle**: Internal links spread value between pages and help crawlers find them, so placement and wording matter. **Evidence**: general (the per-link value arithmetic in vendor guides is a simplification, not a measured fact) and primary-source for descriptive anchors.
- **Moves**: start with a few contextual links per article, since each link dilutes the others; prefer links inside the body to footer or sidebar links; use descriptive, varied anchors that name the target; avoid identical anchors for different pages; link each article to the category or product it supports; find **orphan pages** and link to them from pages that already get traffic; monitor orphans and click depth first.
- **Balance**: 4.3 suggests a few links in to every new page, while vendor guidance stresses that links dilute one another. Add the links a reader needs; do not scatter them.
- **Does not hold when**: the site is a dozen pages; navigation already covers every page.
- Click depth, crawlable pagination and links on large sites: [chapter 10](ch10-templates-catalogues-and-large-sites.md).

## 4.9 Local additions
- **Principle**: There is no way to request or pay for a better local placement; the platform names three levers: relevance, distance (as data) and prominence (links from other sites, number and score of reviews). Spend effort there, not on paid placement offers. **Evidence**: platform-statement; expert-panel rankings of individual signals are opinions and vary by year.
- **Services**: a separate page for each distinct service works better than one generic page; group synonyms on that page; link service pages to area pages and to each other; add what people in the area want to know (certifications, areas covered, urgency). **Evidence**: practitioner (guides and expert surveys, no control).
- **Service-area businesses** that travel to clients should declare the service area instead of showing a fake address, should not create separate listings for the same business in several cities, and should build area pages only with real projects completed there; service-area limits are product rules, so verify the current text (platform-statement).
- **Restaurants**: publish the menu as readable text, not only an image or PDF; keep holiday hours current, because open status at the moment of search is reported by an expert survey as a strong factor in map results (general).
- **Structured data** for local business requires name and address and recommends further fields (opening hours, telephone, coordinates); use the most specific subtype and avoid area pages that differ only by city name. Structured data is not required to appear in results.
- Listing fields, categories, posts, competitor grids: `local-seo-and-service-sites`.

## Common Mistakes
- Many pages, one intent; no clear primary page.
- Orphan pages and pages 5+ clicks deep.
- Location pages cloned with a city swapped.
- All filter combinations indexed.
- Moving or renaming URLs without redirects.
- Linking from only one page and expecting results in 48 hours.
- Keywords in the business-profile name.

## When NOT to Apply
- **Small sites with a dozen pages**: a flat structure is fine; hubs add nothing.
- **Single-page sites and one-purpose landing pages**: keep to one goal.
- **Sites with one location and no service area**: skip area pages.

## Handoffs
- Page layout, navigation, information architecture, content models: `ux-ui-expert` ch19, ch29, ch36.
- Site system architecture, URL and data design: `software-architecture`.
- Local entity visibility in answer engines: `geo-ai-visibility` ch08.
- Next: [ch05](ch05-technical-seo-and-indexation.md).
