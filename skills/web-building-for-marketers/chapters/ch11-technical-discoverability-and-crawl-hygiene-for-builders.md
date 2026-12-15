# Chapter 11: Technical Discoverability and Crawl Hygiene for Builders

## Purpose
A page that is not crawled or indexed contributes nothing to search, whatever its content. This chapter is the builder's view: the choices made in markup, server responses, redirects and templates that decide whether a search engine can reach, understand and consolidate a page. Strategy, audits, content and structured-data programmes belong to `seo-practice`; this chapter only covers what a person who builds or edits the site controls. Statements describe a search platform's published documentation as of 2026-12-04; behaviour is revised often, so verify the current text. Evidence labels: primary-source, platform-statement, practitioner, general.

## 11.1 What technical discoverability covers

- **Principle**: Technical SEO makes a site discoverable, crawlable, indexable and fast. Discovery and crawling come first; indexing is not guaranteed after a successful crawl.
- **How it works**: The engine finds URLs through links and sitemaps, requests them, reads the response and decides whether and how to index the content. A rule or a server problem at any step stops the later ones.
- **Moves**: Check status codes, robots rules and sitemap, duplicate handling with canonicals and redirects, page-experience metrics (ch09), structured data and crawlable links. Fix blockers on important pages first.
- **Evidence**: platform-statement. Priorities depend on site size.
- **Trade-off**: A technically perfect site with weak content still earns little; the reverse is also true.
- **Does not hold when**: A page is meant to be private; then discoverability is the wrong goal (11.4).

## 11.2 Crawlable links

- **Principle**: Links an engine can follow are anchor elements with an `href` attribute; navigation that works only through script-driven clicks may not be followed.
- **Moves**: Use real links for navigation and pagination (ch02, 2.5), and check that important pages are reachable through them. Link internally to the canonical address (11.5).
- **Evidence**: platform-statement.
- **Trade-off**: Script-driven interfaces can feel smoother; keep a link underneath.
- **Does not hold when**: Pages behind a login, which are not meant to be crawled.

## 11.3 Status codes and redirects

- **Principle**: Status codes tell the engine what to do with a URL: success passes the content on for indexing (not guaranteed), a permanent redirect signals the new target, and missing content is removed over time.
- **Moves**: Use a permanent redirect for pages moved for good and avoid redirect chains. Return 404 or 410 for pages truly deleted. Check for soft 404s, pages that look like errors but return success. Plan redirects before a migration (ch10, 10.13). If the server fails under a traffic spike, crawling slows and resumes gradually; keep capacity in mind (ch10, 10.14).
- **Evidence**: platform-statement. Details of redirect handling may change; re-check the documentation.
- **Trade-off**: Redirect maps need upkeep; leaving old addresses to fail loses their links.
- **Does not hold when**: A temporary move, which needs a temporary redirect.

## 11.4 Robots rules control crawling, not visibility

- **Principle**: Robots rules control crawler traffic, not visibility: a URL blocked by them can still appear in results, without a description, when other sites link to it.
- **Moves**: To keep a page out of search use a `noindex` tag or header, or password protection. Do not block a page in robots rules and expect it to disappear: a blocked page is never read, so a `noindex` on it is invisible to the crawler.
- **Risk**: Blocking a page and expecting removal. Safe alternative: allow crawling and use `noindex`, or protect the page with a password.
- **Evidence**: platform-statement.
- **Trade-off**: Letting a crawler read a page you do not want indexed costs a little crawl budget.
- **Does not hold when**: The goal is only to reduce crawler load on unimportant URLs.

## 11.5 Duplicate URLs and canonicals

- **Principle**: Duplicate URLs arise by accident (tracking parameters, with and without the www prefix, several paths to one page) and should be consolidated into one preferred URL.
- **How it works**: The engine chooses a canonical itself and may choose differently from the one you set.
- **Moves**: Prefer, in order: a permanent redirect, a canonical link element (or header for non-HTML files), an indication in the sitemap. Keep signals consistent, use absolute URLs, make the chosen page self-canonical and link internally to the canonical URL. Check which canonical the engine selected. Make the www and non-www addresses lead to one version.
- **Risk**: Using `noindex` to choose a canonical removes the page from search, and robots rules do not consolidate duplicates. Safe alternative: redirects or canonicals.
- **Evidence**: platform-statement.
- **Trade-off**: A canonical is a hint; a redirect is stronger and removes the second address for visitors too.
- **Does not hold when**: Two pages with different content, which are not duplicates.

## 11.6 Sitemaps

- **Principle**: A sitemap lists the URLs you want indexed; it helps large, new, media-heavy or poorly linked sites but guarantees neither crawling nor indexing.
- **Moves**: Use one for large, new or poorly linked sites; a small, well-linked site often does not need one. Pages missing from the sitemap can still be found through links. List only the preferred addresses. Submit it after a launch or migration. Check size limits and submission methods in the current documentation.
- **Evidence**: platform-statement.
- **Trade-off**: A generated sitemap is cheap but can list pages you did not mean to publish.
- **Does not hold when**: A tiny site with a clear link structure.

## 11.7 Structured data

- **Principle**: Structured data gives explicit clues about what a page means and makes it eligible for enhanced results; it does not guarantee them.
- **Moves**: Use JSON-LD; describe only content visible on the page; do not create empty pages to host markup; include all required fields; test with the official validator before and after publishing. Read the documentation for the specific type before promising a result. According to the platform, structured data is not required for AI answer features.
- **Evidence**: platform-statement. Eligibility rules differ by markup type and change over time.
- **Trade-off**: Markup must be kept in step with the visible content.
- **Does not hold when**: No supported type fits the page.

## 11.8 Page experience in the builder's hands

- **Principle**: Page experience is judged on loading, interactivity and visual stability, measured at the 75th percentile of real visits, separately for mobile and desktop. Speed is part of page experience, but a faster page does not outrank a more relevant one.
- **Moves**: Use the targets and fixes in ch09 and the speed method in ch10 (10.11); a page passes only when all three metrics are within their limits. Real-user data differs from lab tests.
- **Evidence**: platform-statement. Thresholds may be revised.
- **Trade-off**: Speed work competes with design richness and with third-party tools.
- **Does not hold when**: Pages with too little traffic for field data (ch09, 9.1).

## 11.9 Working from a crawl

- **Principle**: Crawl findings must be sorted by impact, not treated as a list of errors to fix in full; a key page with server errors outranks a thousand long titles. A crawl gives evidence, not a grade.
- **Moves**: Export the crawl and sort by status code first (missing pages, redirects, chains), then check missing or duplicate titles and headings, canonicals and non-indexable pages. Group issues by type, prioritise by impact and effort, and hand tickets to developers. Free versions of crawl tools may limit the number of URLs; check before relying on a result.
- **Evidence**: general; platform-statement.
- **Trade-off**: Prioritising leaves low-impact issues for later.
- **Does not hold when**: A very small site, where a manual check of every page is faster.

## Practical checklist
1. Important pages reachable by real links; status codes correct; no redirect chains.
2. Pages to hide use `noindex` or a password, not robots rules alone.
3. One preferred address per page; canonicals consistent; www and non-www unified.
4. Sitemap lists preferred addresses and is submitted after launch.
5. Structured data matches visible content and validates.
6. Crawl sorted by impact; real-user metrics checked.

## Common mistakes
- Blocking in robots rules to "remove" a page.
- `noindex` used to pick a canonical.
- Redirect chains after a redesign.
- Structured data for content that is not on the page.
- Treating every crawl warning as equal.
