# Chapter 9: Assistant-Supported SEO Workflows

## Purpose
Scripts and language assistants can collect result pages, read competitor pages, sort query exports, draft outlines and propose titles at a speed no person matches. They cannot know what is true, what exists on the site, or what a result page looks like today. This chapter sets out how to put them to work **without losing evidence**: every output is traceable to a URL, a data source and a date, and a person approves whatever reaches readers, customers or third parties. Evidence levels follow the source of each rule: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Chapter 3.7 covers the drafting rule in brief and chapter 2.7 the scaling guard; this chapter adds the working pipeline. Platform policies and data-access terms change: verify the current text.

## 9.1 Evidence travels with every finding
- **Principle**: A finding without a URL where it was seen and the data source behind it cannot be checked, so it cannot be trusted. Every recommendation in a report cites the data that produced it.
- **How it works**: the assistant is given real exports (clicks, impressions, click-through, average position by query, page, country and device) and real page text, and is asked to return structured rows: finding, URL, source, date, proposed change, priority.
- **Moves**: save each report with the date and the URL analysed; separate brand queries from generic ones; treat queries just below the first page as the cheaper gains; check the result on the **rendered** page, because a plain fetch may return the HTML before scripts have run; confirm the findings in the source tool before delivery, since one export is only one view.
- **Evidence**: practitioner; platform-statement for the rule that generated titles, descriptions and markup must be verified before use.
- **Trade-off**: slower than accepting a fluent summary, but a fluent summary with no source is the main way an invented problem reaches a client.
- **Does not hold when**: the task is a throw-away brainstorm; label it as a brainstorm and do not deliver it as an audit.

## 9.2 Getting result-page data legitimately
- **Principle**: Do not scrape result pages yourself: it usually breaks the search provider's terms and is fragile. Use an official or licensed data provider. **Risk**: scraping directly. **Safe alternative**: a provider whose terms allow the use.
- **How it works**: for each keyword, collect the top organic results with URL, title and related questions, with the **location, language and device** of the target audience set explicitly, because results change with each of them. Record the date of the analysis, since results move over time.
- **Keyword-research data** is licensed, rate limited and refreshed on a schedule (the platform behind one planner states that volumes are updated monthly). Start from a short list of seed terms, request ideas and historical metrics once, **save the responses to a local file**, load them into a table and work from the file for days or weeks instead of querying again.
- **Evidence**: general, with platform-statement for the refresh schedule.
- **Trade-off**: a provider costs money and has limits; a local copy ages. Date the file and re-pull when the decision depends on fresh data.
- **Does not hold when**: access tiers or terms have changed since the snapshot; verify the current terms of the access level you use.

## 9.3 Reading competitor pages as clean text
- **Principle**: Models read clean text better than raw markup. From the text of a competitor page, extract structured information rather than a free-form opinion.
- **How it works**: fetch the page as clean text; ask for a fixed output: title, heading structure, topics, questions answered, approximate length and format (guide, list, comparison). Use the title and description metadata as the starting point. Compare the structures of the top results to see which topics appear in almost all of them, which intent dominates (informational or transactional) and which formats dominate; use this to draft the outline ([chapter 1](ch01-search-intent-and-keyword-research.md)).
- **Moves**: check the site's terms and crawling rules before analysing a page (this was not verified in the source); treat the result as a snapshot of the analysis date.
- **Evidence**: general.
- **Does not hold when**: the page content is behind a login or rendered only after interaction; the fetch then sees little.

## 9.4 Build the term list before generating anything
- **Principle**: A list of generated titles is only as good as the search terms behind it.
- **How it works**: give each term columns for volume (if available), intent (informational, commercial or transactional), the existing page that already covers it, and its source. Add low-volume questions taken from real customer questions and comments. A keyword list works best when it uses the **customers' words, not internal jargon**; real queries can be added later from performance data.
- **Moves**: one vendor study reports that most sub-queries generated by AI tools have no recurring search volume, which would mean volume-only lists miss them. Treat that as a **vendor-benchmark**, check it against your own data, and keep question-style terms even when a tool shows no volume.
- **Evidence**: general; vendor-benchmark for the sub-query claim (no figure carried over).
- **Trade-off**: a term list with an existing-page column forces a decision to update before creating ([2.11](ch02-choosing-and-prioritising-keywords.md)).
- **Does not hold when**: the site has no pages yet; the "existing page" column is then empty and the cluster plan decides.

## 9.5 Outline in a chain with checks
- **Principle**: A good outline combines search intent, competitor gaps and real audience questions. Generate it in a chain: outline, check against verifiable criteria, then write; a failed check goes back to the assistant with corrections.
- **Moves**: example criteria are exactly one top-level heading; every section answers a sub-topic found in the results; the questions seen in the results are covered; at least one section no competitor has. Ask for the outline as a table with fixed fields so the next step reads it without interpretation.
- **Evidence**: platform-statement (the evaluate-and-retry pattern fits when the criteria are clear and the feedback improves the output).
- **Trade-off**: more steps, fewer silent errors.
- **Does not hold when**: the criteria cannot be checked mechanically; then a human review is the check.

## 9.6 Internal links drawn from an allowed list
- **Principle**: An assistant can propose plausible URLs that do not exist.
- **How it works**: give it the list of existing pages with title and URL; allow at most one or two links per section with descriptive anchors; verify every proposed URL against the list **in code** before publication. The number of links per section is an editorial choice with no sourced threshold.
- **Risk**: publishing invented URLs. **Safe alternative**: the allowed list plus a code check.
- **Evidence**: platform-statement.
- **Does not hold when**: the page list is stale; refresh it from the sitemap or the content platform.

## 9.7 Reading a sitemap for automation
- **Principle**: A sitemap is a machine-readable list of pages. Each entry has its full URL, and the last-modified date lets an automation read only the pages that changed.
- **Moves**: read the sitemap, follow the index file for large sites, and filter out pages that should not be linked (categories, service pages, archives) before passing the list on. A sitemap gives URLs but not titles; take titles from the content platform's interface. Per-file limits come from the sitemap standard; check the current version.
- **Evidence**: primary-source.
- **Does not hold when**: the sitemap includes non-canonical or blocked URLs; clean it first ([chapter 5](ch05-technical-seo-and-indexation.md)).

## 9.8 Generated titles, descriptions, alternative text and markup
- **Principle**: Generated fields can appear in search results, and markup must describe what the page shows, so a person approves each one.
- **Moves**: give the prompt explicit constraints (language, format, one specific and descriptive title, no repeated words); add an **approved** column filled in by a person after reading each row; check that no title promises what the page does not deliver. No fixed length limit exists in the guidance, but titles are truncated, so keep them concise. Engines may rewrite titles they judge unsuitable. For markup, use the type that matches the page and validate before release ([5.13](ch05-technical-seo-and-indexation.md)).
- **Evidence**: platform-statement.
- **Trade-off**: an approval step is the only throughput limit; accept it.
- **Does not hold when**: the volume is in the hundreds of pages; approve a sample per template and review the outliers by hand.

## 9.9 An article derived from a video or recording
- **Principle**: The article needs its own value: examples, verified data, sources, and a structure built around the question a reader searches for, not a summary of the video.
- **Moves**: sequence: transcript, main search question, outline with titles, draft, then add sourced data and direct experience; verify titles and descriptions by hand and state how the content was produced when relevant. **Risk**: publishing an unverified machine draft that summarises the video. **Safe alternative**: verify each claim and add original value before publishing.
- **Evidence**: platform-statement. Technical checks need dedicated tools and are not covered here.

## 9.10 What the policy says about assistants
- **Principle**: Search policy does not ban AI-written content as such. It targets **scaled content made to manipulate rankings without value for users, however it was created**.
- **Moves**: check facts, be transparent about how content was made where asked, verify titles and metadata, and publish fewer pages with real value rather than many generic ones. **Risk**: mass-generating pages to rank. **Safe alternative**: fewer pages with verified facts. Automatically generated near-identical pages from a template are a documented spam risk; the policy text is a snapshot dated 2026-12-04, so verify the current text.
- **Evidence**: platform-statement. A single founder's account of an anti-spam update is not proof of cause.

## Common Mistakes
- Accepting a summary with no URL, source or date.
- Scraping result pages instead of using a provider; reading data with the wrong location, language or device.
- Generating titles before the term list exists.
- Letting an assistant write internal links.
- Publishing generated metadata unapproved.
- Treating a vendor study on generated sub-queries as a universal figure.

## When NOT to Apply
- Small sites with a dozen pages: a spreadsheet and a careful read are faster than a pipeline.
- Regulated or high-stakes topics: use qualified authors and review; this skill gives no advice there.

## Handoffs
- Building agents, evaluation loops and guardrails: `coding-with-agents`; adoption and data handling: `ai-adoption-in-organizations`.
- Judging claims and numbers: `scientific-thinking`.
- Pages and templates at scale: [chapter 10](ch10-templates-catalogues-and-large-sites.md).
- Back to the map: [SKILL.md](../SKILL.md).
