# Chapter 11: Crawling, Indexing Controls and Status Codes

## Purpose
[Chapter 5](ch05-technical-seo-and-indexation.md) gives the order of work and the checklist. This chapter adds the **mechanics behind the checklist**: which stage fails, what each response code tells a crawler, which control does which job (and which controls cancel each other), and how to audit by crawling. Evidence levels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Platform documents change; every statement here is a snapshot dated 2026-12-04, so verify the current text before acting or quoting.

## 11.1 Three stages, diagnosed in order
- **Principle**: A page reaches results in three stages: it is **discovered and fetched** (crawl), **analysed and stored** (index), and **selected for a query** (serve). Passing one stage does not guarantee the next, and a compliant page is not guaranteed to be crawled, indexed or shown.
- **How it works**: crawling depends on the server, response codes, crawl rules, sitemaps and links; indexing on page-level directives, canonical signals, duplicates and rendering; serving on speed, mobile experience, structured data and relevance. There is no central registry of web addresses, so discovery rests on links and sitemaps.
- **Moves**: ask three questions in order. Can the site be crawled (is the URL reachable, are important pages linked, are crawl rules sane)? Is it indexed (read the indexing report and the exclusion reasons: noindex, canonical elsewhere, not found, broken redirect)? Is it shown with a good experience (quality metrics, then on-page elements)? If the first answer is no, later work is wasted. Sort findings by impact and by cost to fix, not as a flat list; weigh each issue by its effect on the pages that bring value.
- **Evidence**: platform-statement. Practitioners disagree on the starting point for some sites; read the order as a default.
- **Trade-off**: a stage-by-stage check is slower than a content rewrite, but a blocker removed is usually the fastest gain and unlocks the effect of content work.
- **Does not hold when**: the issue is a sharp drop after a known event; then start from [7.6](ch07-measurement-audit-and-reporting.md).

## 11.2 Discovery runs on real links
- **Principle**: Crawlers extract new addresses mainly from anchor elements that carry a destination attribute. Elements without one, and actions that exist only in a script, are not reliable paths. Internal links are how most new pages are found.
- **Moves**: use ordinary anchor links for navigation and for pagination; make every important page linked from at least one other page; check that menus built with scripts still expose real links (use the inspection tool's rendered view). Link text should describe the destination; for an image used as a link, the image's alternative text acts as the anchor. There is no ideal number of links per page, but a page overloaded with links looks unfocused; mark untrusted links with a link attribute. Large-site depth rules: [10.3](ch10-templates-catalogues-and-large-sites.md).
- **Evidence**: platform-statement.
- **Does not hold when**: content is rendered in unusual ways; verify in the inspection tool, because what a browser shows is not always what the crawler sees.

## 11.3 What the response code tells the crawler
- **Principle**: The status code decides treatment. Successful responses are usually indexed; permanent redirects move the signal to the destination; client errors remove pages from the index over time; server errors slow crawling. A **soft 404** (a success status on an error or empty page) misleads crawlers.
- **Moves**:
  - Moved for good: a permanent redirect to the closest equivalent. Removed with no replacement: a real not-found (or gone) status. Short maintenance: a temporary service-unavailable status ([12.3](ch12-launch-change-international-and-field-monitoring.md)).
  - A custom error page must return the real error status; check the status of the error page in the browser's developer tools. Where a page has moved, redirect instead of showing an error.
  - Keep redirect chains short: crawlers follow only a limited number in a row (the limit is a platform value; re-check). A too-many-requests response is treated by platforms as a server-side error.
- **Risk**: a custom 404 that returns success. **Safe alternative**: return the true status and verify it on the live site.
- **Evidence**: platform-statement and primary-source.

## 11.4 Crawl rules are not index rules
- **Principle**: The crawl rules file controls which URLs a crawler may request, mainly to manage load. It does **not** keep a page out of results: a blocked URL can still appear without a description. Page-level directives such as noindex control indexing, one page at a time; for non-HTML files (documents, video, images) the same directive can be sent as an HTTP header.
- **How it works**: to keep a URL out of the index, leave it crawlable and add noindex (or password-protect it), then confirm it drops out. If the URL is blocked in the crawl file, the crawler never reads the noindex. Platforms do not honour noindex rules written inside the crawl file. Not all crawlers respect the file, and different crawlers may read the syntax differently.
- **Moves**: use noindex for thank-you pages, internal search results and test pages; keep the same directives on the mobile and desktop versions; test every crawl-file change in a testing tool before publishing; keep the styles and scripts a page needs crawlable, because blocking them can stop the page being understood. When a site drops out of results, check crawl rules, noindex directives and status codes first.
- **Risk**: a blanket disallow left over from a test environment blocks the whole site; the crawl file used to hide pages or manage duplicates. **Safe alternative**: noindex or access protection, and a tested file.
- **Evidence**: platform-statement; the syntax examples are general knowledge and must be tested.

## 11.5 Duplicates: signal strength and the right tool
- **Principle**: Duplicate content is the same information at several URLs. It is not in itself a spam violation, but it wastes crawling and dilutes signals. The aim is one URL per piece of content. A canonical signal is a **hint, not a command**; the engine decides.
- **How it works**: signals differ in strength. A permanent redirect is strongest; the canonical link element (or its header form for documents) is strong; inclusion in the sitemap is weak. Combine methods only when they agree.
- **Moves**: make each canonical self-referencing, use absolute addresses, link internally to the canonical version, and place the canonical in the initial HTML, not through a script that changes it later. Consolidate with a permanent redirect when the duplicates should disappear, with a canonical when they must stay reachable; when pages are almost identical with no reason to differ, merging is usually better than canonicalising. Compare the declared and chosen canonical in the inspection tool. Before publishing, check that every page has a unique descriptive title and that internal links point to the preferred address.
- **Risk**: using the crawl file or the removal tool to manage duplicates (blocked URLs can still be indexed; the removal tool hides all versions); using noindex to choose a canonical inside the same site. **Safe alternative**: redirect or canonical.
- **Evidence**: platform-statement.
- **Does not hold when**: the duplicates are the filter and pagination families of a catalogue; see [10.6](ch10-templates-catalogues-and-large-sites.md) for the size-dependent choice.

## 11.6 Sitemaps: what they do and when they are worth it
- **Principle**: A sitemap lists the URLs you want found. It is a **hint**: it does not guarantee crawling or indexing, and leaving a URL out does not block it. It helps most for large sites, new sites with few external links, and sites with many media or news items.
- **Moves**: include only canonical URLs that respond with a success status and are not blocked or noindexed; exclude thank-you and duplicate pages; check that the file opens; submit it in the search console and read its status. Let the platform generate and update it, and use the error report instead of reading the file by hand. The platform states per-file limits (about 50,000 URLs or 50 MB uncompressed; verify), ignores priority and change-frequency values, and uses the last-modified date only when it is always accurate. To keep a page out of results use noindex, not the sitemap.
- **Risk**: submitting the sitemap of a site that is still set to noindex. **Safe alternative**: remove the noindex before submitting.
- **Sources disagree**: [5.2](ch05-technical-seo-and-indexation.md) tells you to submit a sitemap once; the platform statement read here says a small site of roughly 500 pages or fewer, well linked from the home page, probably does not need one. Both are kept: submission costs little and gives a status report, but do not treat a missing sitemap on a small well-linked site as a defect.
- **Evidence**: platform-statement and primary-source.

## 11.7 Mobile equivalence and transport
- **Principle**: With mobile-first indexing the mobile version of a page is the one indexed and ranked, so content must be equivalent on both versions. Accordions and tabs are acceptable; main content that loads only after a user action is not.
- **Moves**: compare text, links, images, headings, structured data, titles and descriptions on both views; do not block needed resources; responsive design (one address, one HTML) is the simplest to maintain. A mobile version is not strictly required to appear in results but is strongly recommended.
- **Transport**: where a site has both unsecured and secured addresses, the engine prefers the secured one for canonical choice, but an invalid certificate or a redirect from secured to unsecured can undo that. Keep unsecured addresses out of sitemaps and language annotations. Newer transport protocols (multiplexed requests, UDP-based transport) are expected to load pages more efficiently; the sources reviewed show no direct ranking gain.
- **Evidence**: platform-statement; primary-source for the protocol description.

## 11.8 Auditing by crawl, and what to do with the list
- **Principle**: A crawler visits the site as a bot and lists each URL with status code, title, canonical, robots directives, missing alternative text and redirect chains. The value comes from **comparing** that list with the sitemap and the search console.
- **Moves**: start from the home page; sort by status family (client errors, server errors, redirects); filter missing or duplicate titles; check canonicals and robots directives; compare the crawl with the sitemap to find important pages that are not linked and sitemap URLs that do not return success; pair with the console to see what the engine sees; verify key findings on the live page, since crawler tools vary.
- **Templates**: a flaw in a template repeats across hundreds of URLs, and so does a fix. Check how the title is generated (it may draw on other page elements and must stay unique and descriptive), the description, content order, descriptive anchors, alternative text and speed grouped by similar URLs; confirm the pages are indexed and not grouped as duplicates because the titles are identical. Engines may rewrite titles; check the rendered result.
- **Priority and recurrence**: rank issues by impact on valuable pages, not by warning count; treat cosmetic warnings (heading order is not a ranking factor) as low priority; technical issues tend to return, so **repeat audits** over time. Not every tool warning is a real problem.
- **Evidence**: general; platform-statement for the heading-order and prioritisation statements; the recurrence claim is practitioner experience.

## Common Mistakes
- Treating a crawl rule as an index control, or blocking a URL that carries a noindex.
- Custom error pages that return success.
- A canonical that points somewhere the page does not belong, or is set by script after load.
- Sitemaps full of redirected, blocked or duplicate URLs.
- Reading a tool's warning count as the audit.

## When NOT to Apply
- A site of a dozen well-linked pages: the checklist in [5.2](ch05-technical-seo-and-indexation.md) is enough.
- Rules for a platform that does not expose these controls: check what it allows ([5.8](ch05-technical-seo-and-indexation.md)).

## Handoffs
- Launch, downtime, URL changes, language versions, speed monitoring: [chapter 12](ch12-launch-change-international-and-field-monitoring.md).
- Rendering and server design: `software-architecture`, `software-engineering-practice`.
- Catalogue-specific crawl rules: [chapter 10](ch10-templates-catalogues-and-large-sites.md).
- Back to the map: [SKILL.md](../SKILL.md).
