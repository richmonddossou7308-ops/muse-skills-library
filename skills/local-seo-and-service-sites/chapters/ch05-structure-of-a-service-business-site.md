# Chapter 5: Structure of a Service-Business Site

## Core Idea
The site of a service business exists to make the listing stronger and to turn a visit into a call, booking or direction request. Its structure **mirrors the listing**: the home page is the landing page of the listing, each secondary category and each service has its own page, linked as in the listing, and location pages exist only for real locations or real differences (ch03). Content comes from the owner; AI drafts and speeds up; a person verifies.

## 5.1 Hierarchy
- **Principle**: Home -> category or hub pages -> service pages, with area pages hung from the services or from a served-areas block. One parent per page; readable, flat URLs that contain the service word; orphan pages are found and linked.
- **Moves**: Home page title, H1 and first paragraph carry the primary category and the real town. Secondary categories appear as short sections of the home page (a short paragraph each) linking to the detail page. Links inside the text matter more than a long menu: a long menu dilutes and anchors that do not match their destination confuse.
- **Page count**: Practitioners often quote 25-40 pages for a business with several categories and a few dozen services, and give small examples (a few categories plus some twenty services giving roughly twenty-six pages). This is **a rule of thumb, not a platform figure**, and some practitioners say the count matters less than the content; decision rule: one page per real service and category, no more.
- **Evidence**: Practitioner consensus for the mirror structure; the number is **Contested**.

## 5.2 Titles, H1 and the first screen
- **Title**: category or service + real town, brand last; never just "Home" or the brand. Fixing titles is the quickest correction available; its ranking effect is an estimate. Keep it short enough to display; length limits are approximate (they depend on pixel width).
- **H1**: category or service, town and a reason to call, written for the searcher.
- **First screen** (two-second rule): what is done, where, what the visitor gets and what to do now; one main action (call, book, directions), visible phone or button, a trust cue with real reviews; the company story goes lower. Test with a stranger, not the owner.
- **Avoid**: rotating hero banners, heavy moving backgrounds, entry pop-ups, long forms before value, text hidden behind folds. These are authors' observations, not public tests.
- **Evidence**: Practitioner consensus for title and clarity; conversion effects are observational.

## 5.3 Prices and proof
Show a price range and the factors that move it instead of only "contact us". Use real photographs of the team and the work, with descriptive file names and alt text; a short owner-recorded clip can sit on the matching service page. For restaurants and product businesses, keep menus and products as readable HTML and give each searched dish or product its own page.
- **Does not hold when**: Prices cannot honestly be given (variable scopes, regulated services); then explain how the quote works and what is included.

## 5.4 Multi-location businesses
- One location page per real location with its address, hours, phone, local reviews and its own service pages; location-specific schema; an address visible on the page.
- No page for towns without a location; no copied pages with the town replaced (ch03).
- **Evidence**: Practitioner consensus.

## 5.5 Structured data
- **Moves**: Use LocalBusiness (or the most specific subtype) with data identical to the listing, placed on the landing page of the listing; Service for each service page; Breadcrumb; FAQ only where real questions are answered on the page; `sameAs` to the verified profiles. Validate with the official testing tools until clean. Do not put the same generic schema on every page, and never mark up content that is not on the page.
- **Evidence**: Practitioner consensus for validation and consistency. Whether answer engines use schema is **Contested**; its use for data consistency is a safe reason to keep it. Rich results for some types have been reduced: check the current documentation.

## 5.6 Content from the owner, drafted with AI, checked by a person
- **Principle**: The raw material is what only the owner knows: recent jobs, jobs refused, price factors, mistakes found in others' work. A 45-60 minute interview, a recorded voice note or a set of customer questions beats generic research.
- **Sequence**: Collect real queries and customer questions (search suggestions, forums, competitor reviews, phone calls, Search Console); build a brief per page (intent, headings, facts); draft section by section with an AI assistant using the real facts; vary and check coherence; **person reviews every claim, price and technical figure**; add own photos; publish; request indexing once; review after a month or two.
- **Rules**: Answer in the opening lines; use the words customers use; one idea per heading. Do not run text through "detectors" and do not rewrite in loops to lower a score: scores do not measure quality. Do not generate customer testimonials or fake authors. AI has invented services, prices and categories in practice, so constrain it with a facts file and check against it.
- **Evidence**: Practitioner consensus. Google judging quality, not process, is a position consistent with its public statements; verify against current guidance.

## 5.7 Blogs and generic articles
A generic blog without local intent is not the main lever for map visibility and can bloat the index. Write articles that answer real local questions and link to a service page; weekly blogging as a fixed cost for map ranking is **Contested** and usually the last priority after the listing, service pages and local links.

## 5.8 Technical baseline
Text present in the HTML (not only after scripts); working sitemap submitted once; robots file not blocking pages or crawlers you want; canonical and `www` redirect consistent with the listing link; 404 or 410 for removed pages with 301 where a real replacement exists; secure connection; mobile speed (mobile is a large share of local traffic; the exact share is **Unverified**); contact forms connected to a real mailbox and tested; descriptive file names and alt text; tracking events on calls and forms. Staging and preview addresses are often set to `noindex`: remember to switch to the real domain at launch. Do not block answer-engine crawlers if appearing in their answers matters; bot blocks at the CDN or host are sometimes on by default, so check.

## 5.9 Building with agents or generators
Decide the page map first (a sheet with URL, type, keyword, H1, internal links), get approval, then build. Keep one folder and one facts file per client, no mixing of client data. Pause for human approval at each stage (brief, structure, design, images, pages, technical, review, launch). Run first deployments in a limited environment. Preserve design and images unless told to change them; test mobile; check the output rather than the agent's statement that it is done. See `coding-with-agents`.

## 5.10 A 30-day order (position)
Listing and landing page first (hours, not weeks); then structure and sitemap; then service pages and the owner interview; then links, mentions and indexing checks; then technical review. Re-read the map after about two weeks, then add neighbourhood pages. Real results are commonly said to take months; any specific timeline is **Unverified**.

## 5.11 Four questions a local page answers at once
- **Principle**: A local page answers where the business is, when it is open, how to contact it and what it offers, without scrolling for any of them.
- **Moves**: Address and opening hours in a prominent position; a call button that works on phones; a map; a gallery of work; reviews when available; online booking only if the business takes appointments. Which sections are needed depends on the business type.
- **Evidence**: general (broadly accepted practice, not a measured result).

## Common Mistakes
- Title "Home" or the brand name only.
- One page for all services; services unreachable by links.
- Slider, popup, moving background above the fold; story before the offer.
- Prices hidden behind "contact us" without any explanation.
- Schema copied everywhere or not matching the listing.
- Rebuilding the site without diagnosing it first (a rebuild without redirects can de-index working pages).
- Publishing unreviewed AI text; stock photos for the team.
- Staging address left indexable or noindex left on after launch.

## Checklist
- [ ] Home = landing page of the listing; title, H1 with category and town
- [ ] Page map approved: category and service pages, area pages only where real
- [ ] First screen passes the stranger test
- [ ] Price ranges and proof on service pages; real photos
- [ ] Schema identical to the listing and validated
- [ ] Owner interview done; every claim checked
- [ ] Technical baseline and tracking tested; redirects planned

## Connects To
- ch01, ch02, ch03 (inputs), ch06 (measure the result).
- `ux-ui-expert` for layout and first-screen review; `seo-practice` for technical and on-page depth; `software-architecture` and `coding-with-agents` for building; `creative-director` for tone of voice.
