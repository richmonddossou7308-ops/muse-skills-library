# Chapter 10: Templates, Catalogues and Large Sites

## Purpose
On a site with hundreds or thousands of similar pages (an online shop, a directory, a listings site) the decisions that matter are made **once, in a template or a rule**, and then repeated everywhere. This chapter adds the architecture-first order of work and the catalogue rules that [chapter 4](ch04-site-structure-and-internal-links.md) (structure, shops) and [chapter 5](ch05-technical-seo-and-indexation.md) (technical) only sketch. Evidence levels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Platform documents change: verify the current text.

## 10.1 Decide that a page should exist before optimising it
- **Principle**: The order of work is market and result pages first, then the strategy and the list of pages that must exist, then architecture and templates, then content, and last authority and measurement. Each later step repeats any mistake made earlier.
- **How it works**: five phases, one question each: who holds the results we want (competitive analysis), which pages must exist (strategy), how we build them in series (architecture and templates), which links we deserve, how we prove the result. For each keyword cluster write down the page that will host it, its intent and the templates involved; plan the basics from the start (secure connection, a sitemap submitted, a crawl file, crawlable links, canonical tags, structured data) and review the plan periodically.
- **Moves**: agree the business-level measures before starting (revenue from organic search, share of results against competitors); a simple return model compares current organic revenue, expected revenue and the monthly cost of the work, with every input an estimate.
- **Evidence**: general; practitioner for the return model. The five-phase scheme comes from guides written by tool vendors, who tend to present their own software as the answer; numeric thresholds in them are indications, not rules.
- **Does not hold when**: the site is small enough to be designed in one sitting.

## 10.2 Design the information architecture on paper
- **Principle**: Decide the structure before the visual design.
- **How it works**: four steps: group keywords into clusters by intent; assign each cluster a page, with a hub page that collects its subpages; sketch the scheme as a mind map or spreadsheet; check it against the best-performing paths of competitors. Build breadcrumbs around the typical user path, not as a copy of the URL structure.
- **Evidence**: general; the breadcrumb guidance comes from a platform document.
- **Does not hold when**: an existing structure already earns traffic; change it only with a redirect map ([5.3](ch05-technical-seo-and-indexation.md)).

## 10.3 Every page must be reachable by ordinary links
- **Principle**: Search engines discover pages mainly through standard links, so every product and category must be reachable by ordinary links, not only by on-site search or script-only navigation. Content loaded only after a user action (scrolling, a button) must still have a link path.
- **Moves**: check that menus, category pages and product pages use normal anchor links; place each product in at least one category with a normal link; link best sellers from the home page, blog and newsletter; use a sitemap or product feed as backup (they reinforce links, they do not replace them); keep key pages within about three clicks of the home page (an industry guideline, not an engine threshold; some guides say two or three). Simple sites stay shallow; complex sites need deeper structures with curated links. Map click depth for key pages and add links from menus, breadcrumbs, related-product blocks and editorial content.
- **Risk**: products reachable only through internal search or script events may never be crawled. Also, links to archived or draft products lead to not-found pages; check menus and articles before unpublishing.
- **Evidence**: platform-statement for the link and crawl behaviour; general for click depth.

## 10.4 Templates repeat their mistakes
- **Principle**: A template decides the blocks and rules for a whole family of pages (home, category, product, article, service page), so a mistake in it is repeated across thousands of pages.
- **How it works**: for each template decide the heading, text, filters, related links, breadcrumbs, author, and structured data. The product template carries product markup and the category template carries breadcrumb markup.
- **Moves**: use templates for titles and headings on most pages; write unique text by hand for the pages that already receive the most traffic (the traffic threshold is a suggestion); check for missing images on high-traffic pages; write important titles by hand and ordinary ones from a template.
- **Evidence**: general, from a vendor guide.
- **Trade-off**: speed against sameness; templated text that reads as a list of keywords is worse than none.

## 10.5 One intent per category, one page per cluster
- **Principle**: A category page owns one search intent, because two pages targeting the same query compete.
- **Moves**: list the real query terms (subcategories, attributes, synonyms), group them by intent, and assign each cluster to exactly one page. Give a filter combination its own page **only if it has its own demand** (a specific product type), not for a detail such as one colour or size. For a store starting search work: technical basics first (a sitemap, pages reachable in few clicks), then keyword research from competitors' category and product pages; on a small site prefer less competitive terms; optimise category pages for purchase searches first, then build guides linked to them.
- **Evidence**: general; practitioner for the sequence (a synthesis of vendor guides, no independent tests, no figures verified).

## 10.6 Facets and filters
- **Principle**: Facet combinations (colour, size, price) can create near-endless URLs that waste crawling; decide for each combination whether it should be indexable.
- **How it works**: if filtered pages need no index, keep them out of crawling through parameter rules or fragment-based filters, and keep unfiltered listing and product pages crawlable; keep sort orders and filters out of the index with a noindex directive or crawl rules. If a combination has real demand, give it a **stable clean URL with its own title and text** and make it indexable. Return a not-found response for empty or invalid combinations.
- **Sources disagree**: [4.6](ch04-site-structure-and-internal-links.md) says to canonicalise non-indexable combinations to a base page; the platform source read here says canonical tags and nofollow are **weaker signals** than blocking or removal, and that the right approach depends on the size of the site. Both are kept: on a small catalogue a canonical may suffice; on a large one prefer a stronger control.
- **Risk**: blocking a URL in the crawl file stops crawlers from seeing a noindex tag on it. **Safe alternative**: noindex on URLs that crawlers can still fetch when the goal is de-indexing.
- **Evidence**: platform-statement. Whether crawl budget matters depends on site size; practitioners disagree.

## 10.7 Pagination and infinite lists
- **Principle**: A long list needs crawlable pagination: each page has its own URL and standard links to the next page, otherwise items loaded only by script may be missed.
- **Moves**: unique URL per page with a **self-referencing canonical** (not a canonical to the first page); link to the next page with standard anchors; if infinite scroll or a load-more button is used, make later pages reachable through plain links. A platform document states that the older previous/next link attributes are no longer used, so do not rely on them (verify the current text).
- **Evidence**: platform-statement.

## 10.8 Product addresses, variants and moves
- **Principle**: Addresses should be short, lowercase and readable, decided once at launch; words in the address have little ranking effect beyond the breadcrumb display. Do not restructure a working scheme only for search, since engines already understand existing structures.
- **Moves**: use readable words without internal codes; group related pages in directories; give each variant its own URL with a canonical to the main product; give each listing page its own URL. When an indexed address changes, use a **permanent server-side redirect** from old to new and test the old address after saving: a redirect only fires when the old address no longer shows a valid page, and a temporary redirect keeps the old address visible. **Risk**: changing the address of an indexed page with no redirect.
- **Evidence**: primary-source. Whether a platform creates redirects automatically on an address change was not verified; check in the admin.

## 10.9 Product markup and generated descriptions
- **Principle**: Use the product markup that matches the page: product information for pages that cannot be bought; merchant details (shipping, returns, price, availability) for purchase pages. Valid markup does not guarantee a rich result, and a validator does not detect every violation, such as spam content; review by hand.
- **Moves**: for large catalogues, descriptions may be generated from a template provided each result reads naturally, varies, and is not a list of keywords; fill fields only from reliable data (name, material, main benefit) and read a sample for readability and duplicates before publishing. Add an approval step for every machine-written field ([9.8](ch09-assistant-supported-workflows.md)).
- **Evidence**: primary-source and platform-statement; documents list required properties, not outcomes.

## 10.10 Content from customer questions, linked to the catalogue
- **Principle**: Useful content starts from questions real customers ask, found in search-performance queries and support conversations, and it must be kept current.
- **Moves**: for each recurring question write a guide, comparison or use case; link it, in the body, to one main category and one or two relevant products, with an anchor that names the destination ("trail running shoes", not "click here"); link back from categories to the most useful guides; update or remove obsolete pages. Do not use identical anchors for different pages. Whether internal links affect how AI answer tools cite a site is **unverified**.
- **Evidence**: primary-source (starter guidance) and platform-statement.

## 10.11 Competing with large platforms and what the platform already does
- **Principle**: Against marketplaces and large platforms compete where they are weak: long-tail niches with thin generic pages, comparison and guide content the platforms do not publish, and what a platform cannot offer (expertise, support, a specialised range). If no specialist ranks near the top, the query may not be attackable yet. Single anecdotes of small specialists beating platforms are not evidence of a rule.
- **Moves**: check which technical elements your store platform handles (sitemap generation and updating are often automatic) and concentrate on titles, descriptions and category copy, starting with home, main collections and best sellers; confirm canonical tags and structured data in the page source, since defaults were not confirmed. Redirect extra domains that do not serve regional targeting to the primary one ([5.11](ch05-technical-seo-and-indexation.md)).
- **Evidence**: general; platform-statement for platform handling.

## 10.12 Flat product addresses, category pages and product markup: additions
Evidence: general and platform-statement; the guidance comes from a shop vendor and the ranges are rules of thumb. Platform documentation lists required properties: check the current text and test each template.
- **Flat product structure**: avoid redundant address levels for a product that belongs to several categories, because each path creates a duplicate page. Give each product one stable address and let the category hierarchy appear through links and breadcrumbs. Plan the hierarchy as home, category, subcategory, product, with each level linking to the next. The right depth depends on catalogue size (compare [10.8](ch10-templates-catalogues-and-large-sites.md)).
- **Category page as the commercial entry**: use the category name as the main heading; apply a template for title and description to most categories and write them by hand for the important ones; add a short introduction covering long-tail variants; feature subcategories (around three to ten per shop). For filter combinations, a beginner can point the canonical to the main category, while a filter with real search demand can canonicalise to itself ([10.6](ch10-templates-catalogues-and-large-sites.md)).
- **Product pages and markup**: tell apart a page that presents a product without selling it from one where it is bought, since each uses different details (reviews versus shipping and returns). Include price, currency and availability; add review markup only if the reviews are visible on the page; use breadcrumbs that reflect the typical path of the user; pair the on-page markup with the product feed where the platform supports one. Price-drop and delivery indicators are computed by the platform and not guaranteed.
- **Trade-off**: a flat structure gives up address-based grouping; breadcrumbs and links carry it instead.
- **Does not hold when**: a very large catalogue needs directories for operations; keep one canonical per product.

## Common Mistakes
- Optimising titles before deciding which pages exist.
- Products only reachable through internal search.
- Every filter combination indexable, or every one blocked with no thought for demand.
- A template that produces the same title on every page.
- Canonicals pointing every page of a list to the first page.
- Changing product addresses without redirects.
- Marking up price and availability on pages that cannot be bought.

## When NOT to Apply
- Small shops with a few dozen products: a flat structure and hand-written pages are enough.
- Sites where a platform fixes the template: check what the platform allows before planning rules it cannot carry.

## Handoffs
- Navigation, filters and findability as interface work: `ux-ui-expert`.
- System, rendering and hosting design: `software-architecture`.
- Conversion on product pages and checkout: `conversion-and-paid-growth`.
- Assistant-supported pipelines: [chapter 9](ch09-assistant-supported-workflows.md).
- Back to the map: [SKILL.md](../SKILL.md).
