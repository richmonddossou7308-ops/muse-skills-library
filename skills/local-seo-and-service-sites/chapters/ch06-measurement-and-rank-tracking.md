# Chapter 6: Measurement and Rank Tracking

## Core Idea
Local visibility is **spatial**: the same search shows different businesses depending on where the searcher stands. A single position, an average position or total traffic hides this. The local KPI is **coverage of the top three across the service area**, read from a grid rank map, supported by Search Console, calls and bookings. Measure the business outcome (calls, forms, directions, jobs), not impressions or a rank for the brand name. Reports show a baseline, the change and the uncertainty.

## 6.1 The map pack shows three
- **Principle**: Visibility drops sharply from the fourth position; moving from fourth to third is worth far more than moving from fifteenth to seventh.
- **Moves**: Report the share of grid points where the business is in the top three per service query, plus where it is fourth to sixth (the cheapest gains). Read the map point by point: a sharp fall a few kilometres from the address indicates proximity, not quality.
- **Evidence**: Practitioner consensus. Quoted click shares for the top three are **Unverified**.

## 6.2 Two ways of searching
- Search with the town in the text and without it: the first uses a central point for the town, the second uses the searcher's real location. Test by **service plus place**, not by business name.
- A competitor ahead on brand searches may be nowhere on service searches.
- **Evidence**: Practitioner consensus.

## 6.3 Public-view audit (30 minutes, no tools)
In a private window: run the main service queries; note the first three; then positions four and five; then a competitor lower down who has many reviews. Compare listing (categories, services, photos, review count and recency), site (title, H1, pages per service via a `site:` search), and social proof. The question is what the top three have that the client lacks.
- **Diagnosis in three checks**: the grid map, indexed pages per service against the listing, the site structure. From these, three possible paths: topical relevance (missing pages), geographic relevance (missing area presence), structure (links and hierarchy).
- A topical-share heuristic circulates (under a quarter to a half of what the best competitors cover suggests service pages first; above it, area pages): a **position**, not a standard.
- **Entity check**: if two service searches show the same three businesses, they are one entity; if the results change, they need separate pages (ch03).

## 6.4 Search Console and analytics
- Use Search Console as the source for queries per page: each service page should receive the queries of its service; compare impressions, clicks and positions per query, not only per page; pages in positions about 6-15 with traffic from few terms are the first to improve; high impressions with very low click rate means rewrite title and meta.
- Use analytics for outcomes: calls, form submissions, direction clicks, bookings; check geography of visits and the terms. A site with high traffic and no calls is a recurring failure pattern.
- If a third-party tool and Search Console disagree, Search Console wins; compare tools only with themselves.
- Report monthly; do not react to daily fluctuations.
- **Evidence**: Practitioner consensus.

## 6.5 Calls, messages and leads
Track calls from the listing, from the site, from ads (separate numbers or call tracking, with consent and notice where recording applies: a legal question: ask a professional), form entries, message requests and bookings. Ask new customers how they found you. Use a simple sheet if no system exists. Be careful with the claim that missed calls lower ranking: it is unproven (ch02), but missed calls lose work.

## 6.6 Checking AI answers
- **Moves**: Take real customer questions in several variants; ask several assistants in fresh sessions without memory, several times; note who is named and which sources are cited; compare with the map. Confirm the assistant actually searches the web; otherwise it will invent. For measurement, use a sample of prompts that is large enough; one-off checks are anecdotes.
- Citation trackers are judged unreliable by many practitioners; combine them with referral traffic in analytics and with conversions.
- AI, SEO, GEO and AEO are largely the same work for a local business: service pages, consistent data, reviews, citations. Do not sell "AI optimisation" as a separate line without a different deliverable.
- Do not credit SEO for brand searches that were caused by recommendations elsewhere.
- **Evidence**: Practitioner consensus for the test; behaviour of specific assistants is **Unverified** and changes. See `geo-ai-visibility`.

## 6.7 Bing and other platforms
Verify the business and the site on the second major search platform and on map platforms that feed assistants and voice search; they take little time. Check that robots rules and CDN settings do not block crawlers you want.

## 6.8 Cadence
- Baseline before any change (grid map, indexed pages, listing screenshot, review count, calls).
- Change a few things at a time and **record the date**.
- Re-check the map after about two weeks (a working habit, not a platform rule), then monthly.
- Before acting on a sudden jump or drop, confirm with a second rank-map tool and a different time of day.
- Take monthly screenshots of the public listing to catch spam edits or unauthorised changes.
- A viral single-business jump is verified by service queries, not brand queries.
- **Maintenance rule**: if a map point falls to fourth or lower, consider a neighbourhood page and one good local link.

## 6.9 What a good report contains
Baseline; what changed and when; map coverage per service; Search Console queries and clicks for the service pages; calls and forms; reviews (count, average, response time, themes); next actions; caveats (what could not be measured). Show conversions before positions. Use ranges for volumes, the most conservative estimate, and say plainly what is unknown.

## 6.10 Reading competitors and direct actions
- **Competitor listings**: Compare the top listings in the category and area on completeness, review count and score, photos and hours. Recurring complaints in competitors' reviews (waiting time, closed hours, a missing service) are opportunities. An AI assistant can summarise review themes; check a sample against the originals.
- **Direct actions**: Count messages, calls, bookings and direction requests from the listing and from social profiles, and log "how did you find us?" answers (ch08). Do not attribute these to rank without the dated baseline (6.8).
- **Query types**: Test explicit queries (town named) and implicit ones ("near me") as in 6.2; the device location drives the second.
- **Evidence**: practitioner and platform-statement (query types). Decision rule: if the first check shows the client trails on completeness, fix that before spending on anything else.

## 6.11 Reading the local landscape: a method and a fixed comparison grid
- **Principle**: A local search landscape is read by method, not by impression: the same annotations for each competitor, in the same grid, repeated over time.
- **Moves**:
  1. **Read the map block**: search from a mobile device, as in 6.2, and annotate who appears in the map block, which categories they use, how many reviews they have and which of their pages rank.
  2. **Compare on a fixed grid**:
     - Listings: claim status, description, categories, review count and average, owner replies, posts, images, attributes.
     - Pages: content, structured data and conversion features such as online booking, click-to-call or FAQs.
     - Citations: local press, blogs and the link sources competitors have and the client lacks (ch04).
     - Monitoring: track positions in a fixed grid over time (6.1, 6.8).
  3. Sample only a handful of organic results per keyword; more adds noise.
  4. Write the gaps down as a concrete list of categories, services, reviews and pages, ordered by lead value.
- **Evidence**: practitioner; the method is taken from tool-vendor guides, and the features they describe are promotional, so use the grid without the tool. Results depend on the searcher's location.
- **Does not hold when**: the area is so small that two or three real searches cover it (the "Does not hold when" note below).

## Common Mistakes
- Judging success from one keyword, one point or one day.
- Treating average position as the answer.
- Using domain authority and competitor backlink counts as the sole explanation.
- Stopping at the top three and ignoring positions four to six.
- Reporting traffic without calls.
- Treating a tracker's score or citation count as proof.
- Changing five things and attributing the result to one.

## Does not hold when
The business has no service area (online only) or receives almost no search demand; then conventional SEO and other channels matter more. A very small town may make the grid pointless: use a few real search points.

## Checklist
- [ ] Grid map or equivalent point checks per service query
- [ ] Public-view audit against the top three and one lower competitor
- [ ] Search Console queries per page; outcomes in analytics
- [ ] Call, form and booking tracking with legal notices handled
- [ ] AI answer checks logged with sources
- [ ] Baseline stored; changes dated; second-tool check on jumps
- [ ] Monthly report with caveats

## Connects To
- ch01-ch05 (what to change), ch07 (what not to promise).
- `geo-ai-visibility` ch04 for visibility tools; `scientific-thinking` for causal claims; `seo-practice` for Search Console depth.
