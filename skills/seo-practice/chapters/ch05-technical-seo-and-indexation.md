# Chapter 5: Technical SEO and Indexation

## Purpose
Make sure pages **can be found, fetched, understood and kept in the index**, and that the site loads and works well enough not to lose people. Technical SEO is a prerequisite, not a ranking trick: it removes blockers so that content and links can count. Three separate things happen, and they fail separately: **crawling** (the engine fetches the page), **indexing** (it stores and considers the page), **ranking** (it shows the page for queries).

## 5.1 Order of work
**Practitioner consensus**: fix indexation and technical blockers first, then keywords, content, on-page, links and experience. A beautifully written page that is blocked or excluded earns nothing.

Triage an audit by severity:
1. **Blockers**: pages cannot be crawled or indexed; the whole site or key sections are excluded; server errors; broken redirects.
2. **Warnings**: missing or duplicate titles and descriptions, heading problems, thin or duplicate pages, redirect chains.
3. **Notices**: speed opportunities, image weight, minor markup.
Fix in that order, and annotate every change with its date.

## 5.2 Indexation checklist
- **Is the site (or section) set to "do not index"?** A leftover noindex instruction from development is a classic cause of a site that "disappeared". Check page-level meta and response headers.
- **Does the crawl file block key paths?** A single "disallow everything" line left from staging blocks the entire site. The crawl file controls crawling, not indexing, and it must **not** be used to do redirects or to hide a page you also want removed from the index (the engine needs to fetch the page to see a noindex).
- **Is there a sitemap?** The content system usually generates one. Submit it once in the search engine's webmaster tool (and the second major engine's tool, since several smaller engines draw on it); declare it in the crawl file; keep it to canonical, indexable URLs only. Submission invites a crawl; it does not guarantee traffic or indexing.
- **Quick test**: search the site operator with the domain; a handful of results for a large site means a problem. Use the URL inspection tool to see whether a given page is indexed and which canonical the engine chose.
- **Status "discovered / crawled but not indexed"**: usually quality, duplication or weak internal links, not a bug. Improve the page and link to it from strong pages; do not request indexing repeatedly.
- **Request indexing** for new or *substantially* changed important pages; not for every edit. A new page needs a prepared home page and clear links first. Updates in the tool can take days to a few weeks to reflect.
- **Manual actions and security issues**: check the reports before chasing anything else if traffic has dropped sharply.

## 5.3 Duplicates, canonicals and redirects
- **Canonical tag** tells the engine which URL is the master among near-identical ones (tracking parameters, with/without slash, sorted lists, same product in two categories). The engine may choose a different one; compare declared and chosen versions in URL inspection. An "alternate page with canonical" notice is not a penalty.
- **Redirect rules of thumb**: use a permanent redirect when a page moves for good, and map each old URL to its closest equivalent. A temporary redirect does not pass the same signals. Do not send everything to the home page: that discards the value of the old pages. Avoid chains and loops. Redirect in the server or via a plugin; never by crawl file.
- **Check the destination** of a bulk redirect plan on a copy of the site, and **decide case by case** on a client's live site; automatic mass redirects can delete a page the owner wanted.
- **Before you delete content**, check which URLs have inbound links and traffic; merge, update, or redirect to a relevant page.
- **Migration and redesign**: crawl before and after; keep a redirect map; verify noindex, crawl file, sitemap, canonical and analytics tags after launch; expect temporary dips. Domain changes can reduce traffic for a period.
- **Duplicate content** is a diluted-link problem more than a penalty: consolidate.

## 5.4 Security and delivery
- **HTTPS** everywhere: valid certificate (usually the host's responsibility), redirect HTTP to HTTPS, no mixed content, internal links pointing to the HTTPS versions. A basic certificate is enough for most sites.
- **Server errors** (the 5xx family): fix the server cause first, then ask the tool to re-validate.
- **Mobile-first**: the engine mostly judges the mobile version; make sure the mobile page has the same content, links and markup as the desktop page.
- **JavaScript sites**: check that the content appears in the rendered page. Test by disabling JavaScript or by comparing "view source" with the rendered page and the URL inspection output. If key content only exists after scripts run, consider server-side rendering or static output.

## 5.5 Speed and Core Web Vitals
- **Measure before and after** every change; record both lab results and field data (real-user data) for mobile and desktop.
- **Core Web Vitals** measure loading, interactivity and visual stability. The published "good" thresholds and the interaction metric have changed over time (an older interactivity measure was replaced): **verify the current documentation** before quoting numbers. As a ranking factor it is best understood as a **tie-breaker**, with a bigger effect on conversion and bounce. **Practitioner consensus**, with the size of the ranking effect **Contested**.
- **Common wins**: compress and correctly size images, lazy-load below the fold, cache, a lightweight theme, fewer and deferred scripts, a content-delivery network for global audiences. Test after minification or script deferral; combining files can hurt on modern server protocols. Each added plugin or app has a cost: test it.
- **Pick a theme or builder** only after measuring.
- **Do not trade usability for a score.**

## 5.6 Structured data
- **Use schema types that match the visible content** (product, article, local business, breadcrumb, organisation, FAQ-style content where the guidelines allow). Validate with the official testing tool and re-check after theme changes.
- **Do not mark up content that is not on the page.** Misleading markup can lose eligibility for enhanced results.
- Support for some types changes over time; check the current documentation. For AI answers, structured data is a modest help and not a substitute for content: see `geo-ai-visibility`.

## 5.7 Crawl access for AI systems
Do not block legitimate AI crawlers by accident; some edge services block them by default, so check. Bots that gather training data and bots that fetch pages to cite are different; decide the policy on purpose. Everything beyond that (how answer engines cite, how to measure it) is in `geo-ai-visibility`; classic SEO is the base it builds on.

## 5.8 Platform checks (any system)
Confirm that you can control: the crawl file, sitemap, per-page title/description, canonical, noindex, redirects, structured data, image alternative text, and URL structure. Permalink structure is chosen at the start. Limit plugins to one per purpose; note that plugins can conflict. Keep a staging site for risky changes, and keep backups.

## 5.9 Search Console basics
Verify the domain property, submit the sitemap, read the coverage/indexing report, URL inspection, performance and the manual actions and security reports. Read monthly for trends; check weekly during projects. Set up analytics with one tag per page, and verify it in a real-time view before trusting reports. See [chapter 7](ch07-measurement-audit-and-reporting.md).

## 5.10 Core Web Vitals: what the platform states
- **Principle**: Page experience is judged on three metrics at the 75th percentile, separately for mobile and desktop; a page passes only if **all three** are met. **Evidence**: platform-statement (a web-performance reference); thresholds can be revised, so verify the current text before quoting.
- **Orientation figures**: the platform states largest contentful paint within about 2.5 seconds, interaction to next paint within about 200 milliseconds, and cumulative layout shift up to about 0.1.
- **Moves**: measure each important page on mobile and desktop with a speed tool and treat a page that misses any one of the three as failing; keep the earlier rule of measuring before and after (5.5). This does not change the reading in 5.5 that the ranking effect is small and contested.

## 5.11 Sitemap as a hint, ownership and domains
- **Sitemap**: submitting is only a hint; engines may not fetch it and it does not guarantee indexing. Submit, then read the report for last access and errors and monitor page coverage over time. A site in private or password mode cannot be read by crawlers. **Evidence**: primary-source.
- **Ownership**: verify the site in the search-performance tool **before launch**, so the sitemap can be submitted on the first day; connect the domain only when the site is ready (general).
- **Extra domains** that do not serve regional targeting should redirect to the main domain, otherwise the same content is reachable at several addresses; keep each regional domain with its own sitemap and its own verification. **Evidence**: platform-statement (read 2026-12-03).
- **Platform defaults**: confirm what your platform generates automatically (sitemaps, often canonical tags and some markup) by checking a page's source; titles, descriptions and category content remain the owner's job.

## 5.12 Redirects: when they fire
- **Principle**: Changing the address of an indexed page needs a permanent server-side redirect, and a redirect only fires when the old address no longer shows a valid page. Temporary redirects keep the old address visible, so avoid them for moves. **Evidence**: primary-source.
- **Moves**: create the permanent redirect from the old to the new address, then **test the old address after saving**. **Risk**: changing an indexed address with no redirect.

## 5.13 Structured data: additions
- **Principle**: Markup describes what the page shows in a standard vocabulary and makes a rich result **eligible, not guaranteed**. Use JSON-LD where possible, describe only content the user can see, include all required properties and only the recommended ones you can keep accurate, and do not create empty pages to hold markup. Validate before publishing and watch the performance reports afterwards. **Evidence**: platform-statement.
- **Risk**: marking up invisible or false content can lead to a manual action, after which the data is ignored. Validators check validity, not every violation (spam content is not detected), so review by hand.
- **Key properties**: for articles, author (name and URL), publication and modification dates in ISO 8601 with a time zone, a headline, and images in several aspect ratios; for a local business, name and address (required) plus recommended items such as coordinates with enough decimals, opening hours, telephone and URL. Choose the most specific type. Required and recommended lists are a snapshot dated 2026-12-04: verify the current text.
- **Sources disagree**: the sources opened give two different dates for when one question-and-answer rich result stopped being shown, and they could not be reconciled; re-check the current platform document. The gallery of supported types changes.
- Structured data is **not required** for AI features or to appear in local results; it still helps rich results (see also 5.6 and 5.7).

## 5.14 Interstitials
- **Principle**: Engines penalise interstitials that cover content right after arrival from search or while scrolling. Interstitials required by law (cookie or age checks) and small, easy-to-close banners are accepted. **Evidence**: platform-statement, as published when read; re-check.
- **Moves**: avoid full-screen popups on arrival from search; use small dismissible banners; delay sign-up popups until after an interaction.

## 5.15 Test variants and indexing
- **Principle**: Variants of a page used in a test can affect visibility if indexed as duplicates of the original.
- **Moves**: point the variant's canonical to the original, and use temporary (302) redirects, not permanent ones, when splitting traffic. **Risk**: indexed duplicates and permanent redirects confuse engines. **Evidence**: practitioner; check the current guidance for the specific setup.

## 5.16 AI search features rest on the same systems
- **Principle**: Answers generated by AI search features rest on the same indexing, ranking and quality systems as normal results, so the basics come first: make sure pages are indexed and eligible to show a snippet before any AI-specific work, then build topical coverage, content and structure and measure. Clear headings, scannable structure and good images help readers and systems; structured data is not a condition for visibility. **Evidence**: platform-statement, snapshot 2026-12-04. Details: `geo-ai-visibility`.

## Common Mistakes
- Forgetting noindex or disallow after launch.
- Blocking pages in the crawl file *and* expecting them to leave the index.
- Redirecting everything to the home page, or using a temporary redirect for a permanent move.
- Letting parameters, filters and print pages multiply URLs.
- Installing speed plugins that conflict, with no measurement.
- Marking up content that is not visible.
- Relying on lab scores while real users are slow.

## When NOT to Apply
- **Do not chase a perfect audit score**: a green report with the wrong content ranks nothing; and a score on a tool is not a Google metric.
- **Small brochure sites** need the basics only: HTTPS, mobile, speed, one sitemap, correct titles.
- **Do not apply a platform tutorial blindly**: interfaces change; use the vendor's current documentation.

## Handoffs
- System design, rendering strategy, hosting and caching: `software-architecture`, `software-engineering-practice`.
- Accessibility overlaps (alternative text, headings, contrast): `ux-ui-expert` ch21, ch22.
- Performance and implementation inside a CMS or a code base: the relevant engineering skills in the repo; building and testing agents that automate audits: `coding-with-agents`.
- Next: [ch06](ch06-link-building-and-outreach.md).
