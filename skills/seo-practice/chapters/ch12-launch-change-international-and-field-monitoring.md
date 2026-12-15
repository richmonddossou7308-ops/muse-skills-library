# Chapter 12: Launch, Change, International Versions and Field Monitoring

## Purpose
Most visibility is lost not by weak content but by **events**: a launch that leaves the site hidden, a rebuild with no address map, an outage served as a normal page, a language version nobody annotated. This chapter collects the routines that prevent those losses, plus the handling of language and regional versions, page-experience monitoring and structured-data reports. Evidence levels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Platform behaviour and thresholds are snapshots dated 2026-12-04: verify the current text.

## 12.1 A launch checklist with owners
- **Principle**: The "discourage search engines" setting used during construction must be removed at launch, and forgetting it is among the commonest launch errors. A launch checklist covers security, performance, search settings, privacy and functional tests, and **each item has a named owner**.
- **Moves**: check platform and database versions, secure connection, updates, strong accounts and a **tested backup restore**; performance on the home page and an inner page; unique titles, descriptions and alternative text; the sitemap; a verified search console; no leftover noindex or crawl block; a cookie banner that blocks tags before consent; links, a real form submission, the error page; the layout at 390, 768, 1024 and 1440 pixels. Verify the search settings right after publishing, not before.
- **Evidence**: general (a compilation of advice, not an official list); the location of the setting depends on the system version, so check the current admin screens.
- **Does not hold when**: the site is an internal tool not meant for search; then keep it blocked on purpose.

## 12.2 Free subdomains and ownership verification
- **Principle**: A page on a free subdomain of a site builder may take a long time to appear in results (one practitioner reports months; a forum report, not general data). **Safe alternative**: connect a domain you own, make sure indexing is allowed and the page has a title and description.
- **Verification**: ownership in a search console rests on a DNS record, a file or a tag, and removing that element can cost you the verification. Use a domain-level property if you control the DNS, otherwise a prefix property verified by a tag; **leave the verification element in place** and add a second method as a safeguard. If every verified owner loses access, access to the property is lost for everyone.
- **Evidence**: practitioner for the subdomain report; platform-statement for verification (methods may change).

## 12.3 Planned downtime
- **Principle**: During planned downtime the crawler should see a **temporary service-unavailable status** rather than a normal page or an error page, so that the outage is read as temporary.
- **Moves**: return that status with a retry-after header giving the expected duration, keep it only as long as needed; for a live site being rebuilt use a staging environment, not a public outage page. Verify the real response code with a header check, because outage plugins and pages were not verified here.
- **Risk**: a success or not-found response during downtime can damage presence; a service-unavailable status left for a long time can be read as permanent removal. **Safe alternative**: short, with retry-after, or staging.
- **Evidence**: platform-statement.

## 12.4 Changing addresses: map, redirect, monitor
- **Principle**: When a site replaces an older one with different addresses, each old address goes **directly to its new equivalent** with a permanent redirect: not to the home page, not through chains.
- **Moves**: compile the old addresses from sitemaps, server logs and search-console data; map each to its closest new page; use direct permanent redirects; remove temporary noindex and crawl blocks left from the work phase; submit the new sitemap; keep the redirects for a long period (the guidance read suggests at least a year; verify). Wider migration steps: [5.3](ch05-technical-seo-and-indexation.md).
- **Not-found pages**: a not-found page appears when a product is deleted or set to draft, a collection is hidden or an address changes; a redirect only works on an address that now returns not-found ([5.12](ch05-technical-seo-and-indexation.md)). Before a structural change, list the not-found pages in the console, export them and create redirects for those that had traffic or links. A single catch-all redirect to the home page can stop the custom error page from showing and sends visitors somewhere unrelated; map each address to the most similar page.
- **Sold-out products**: hiding or deleting a sold-out product turns its page into a not-found page, so choose the out-of-stock display deliberately. Keep the page visible with a back-in-stock notification when it will return; if it must disappear, redirect to the most similar page.
- **Evidence**: platform-statement (behaviour as documented on 2026-12-03). **Risk**: catch-all redirects and chains.

## 12.5 Test a bulk change on a small set first
- **Principle**: A bulk change to titles or descriptions is an experiment: apply it to a small set of pages (for example about twenty), compare them with untouched pages over several weeks in the performance report, and extend only if the result holds.
- **Evidence**: general. Single practitioner views say that metadata work alone rarely helps without commercial keywords and links; treat that as opinion.
- **Trade-off**: slower rollout against a protected site; a template error is repeated on every page it touches ([10.4](ch10-templates-catalogues-and-large-sites.md)).
- **Does not hold when**: the fix is a plain defect (a wrong status code, a leftover noindex); fix it everywhere.

## 12.6 Plugins and modules
- **Principle**: An SEO plugin's traffic-light scores are guidance, not measures of ranking (practitioner; one forum comment consistent with common practice). Enable only the modules the site needs and keep **one** SEO plugin active at a time.
- **Moves**: run the setup, switch on redirects or advanced markup only when needed; when moving from one plugin to another, back up the site, deactivate or remove the old one before activating the new one, then check titles, sitemap and redirects. Running two causes conflicts.
- **Evidence**: platform-statement for the setup advice; feature lists change, so check the plugin's current page.

## 12.7 Language and regional versions
- **Principle**: Engines detect the language of a page from its content; they do not take it from the language annotation or the page's language attribute. The annotation's job is to tell the engine that pages are **versions of one content** so each user sees the most suitable one.
- **How it works**: implement it through head link tags, HTTP headers or the sitemap, whichever is easiest to maintain. Each version lists **itself and all the others**; annotations must be reciprocal; addresses are complete with protocol; a default fallback version can serve users who match no language. Language codes use the two-letter standard with an optional region (for example a language plus country); a region alone is not valid, and some generic regional codes are not supported.
- **Structure**: country-code domains are clear to users but costly to run; subdomains and subfolders are easier to manage but less evident to users; avoid address parameters for regional versions. If the same content in the same language sits on several regional addresses, choose a preferred version with canonical and language annotations. Extra domains that do not serve a region redirect to the main one ([5.11](ch05-technical-seo-and-indexation.md)).
- **Moves**: check the source of a translated page for the annotations (whether the platform generates them was not verified); keep unsecured addresses out of the annotations.
- **Evidence**: primary-source and platform-statement; cost and management trade-offs are general.
- **Does not hold when**: the site has one language and one market.

## 12.8 Page experience: thresholds, causes and monitoring
- **Principle**: Core Web Vitals measure loading (largest element), responsiveness and visual stability. A page passes when all three meet the "good" thresholds at the **75th percentile** of loads, separately for mobile and desktop; a group of addresses takes the status of its worst metric. A platform document states these are the only page-experience signal used by ranking systems, that other experience aspects give no direct boost, and that **relevance remains first**; good scores do not guarantee high positions. This is compatible with the tie-breaker reading in [5.5](ch05-technical-seo-and-indexation.md).
- **Orientation figures** (platform-statement, snapshot 2026-12-04; re-check before quoting): largest element good within about 2.5 seconds and poor beyond about 4; responsiveness good within about 200 ms and poor beyond about 500; layout shift good up to about 0.1 and poor beyond about 0.25. The responsiveness metric replaced an earlier one.
- **Field vs lab**: field data shows what users experience, lab data shows what may go wrong. Test fixes in the lab, then confirm them in a **28-day field window**. Sites with little traffic may show no field data, which is not an error.
- **Causes to fix** (general; measure to confirm which applies): for the largest element, slow server response, redirects, heavy or late images and late fonts, so identify the largest element on each key page and size images responsively (a large image at the top can become that element); for layout shift, reserve space for images, banners and ads; for responsiveness, reduce script work that blocks the response to clicks. Start with the poor groups and the most important addresses.
- **Risk**: optimising scores only for ranking. **Safe alternative**: fix the pages users actually struggle with.
- **Does not hold when**: a page already meets the thresholds; further work is cost without a stated benefit.

## 12.9 Structured-data reports
- **Principle**: Reports show a sample of items, and a fix must be applied to **every page that shares the markup**.
- **Moves**: open the problem, read the examples and first-detected date, fix all pages that use the markup, then request validation (a platform document says revalidation typically takes about two weeks). Before implementing a type, check it is still supported, because platforms retire rich-result types. Use JSON-LD (kept separate from visible text), include all required properties, validate with the platform's test, monitor the enhanced-results reports. On separate mobile sites, the same markup goes on both versions.
- **Risk**: marking up content users do not see (invented reviews). **Safe alternative**: markup describes what is visible ([5.13](ch05-technical-seo-and-indexation.md)). Eligibility is not a guarantee; case studies a platform reports are not guarantees.
- **Evidence**: platform-statement.

## 12.10 Native tools before an app
- **Principle**: Before installing an SEO app, check whether native tools (the preview editor, redirect management, the import file) can do the job, then pick an app that solves one stated problem (compare 12.6).
- **Moves**: state the problem first (duplicate titles, incomplete product data, redirects to import); read recent reviews; compare total monthly cost and speed impact; confirm that uninstalling leaves no code in the theme; avoid stacking overlapping apps.
- **Evidence**: general.
- **Does not hold when**: the native tool cannot do the job at the scale needed, such as thousands of redirects.

## Common Mistakes
- Hiding the site at launch and not checking after go-live.
- A rebuild with no old-to-new address map; everything redirected to the home page.
- A normal page or an error page served during planned downtime.
- Language versions that do not list each other.
- Chasing a vitals score on pages nobody visits.
- Fixing one page of a broken markup template.

## When NOT to Apply
- Single-language, single-region small sites need only the launch checklist and the address map.
- Do not rebuild a working address scheme only to add words to it.

## Handoffs
- Crawl and index mechanics: [chapter 11](ch11-crawling-indexing-controls-and-status-codes.md). Wider technical checklist: [chapter 5](ch05-technical-seo-and-indexation.md).
- Performance engineering, hosting, rendering: `software-architecture`, `software-engineering-practice`.
- Cookie consent and tracking behaviour: `digital-analytics-and-tracking`; consent law needs a professional (verify the current text).
- Back to the map: [SKILL.md](../SKILL.md).
