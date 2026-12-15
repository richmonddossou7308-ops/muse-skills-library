# Chapter 6: APIs, Data Pulls, Webhooks, Bots and Scraping

## Purpose
Marketers connect a site to other systems: pull orders or articles, push events to automations, receive messages from bots. The recurring mistakes are incomplete data (only the first page), overloading a service, exposing an entry point, and using data beyond its terms. Evidence labels: primary-source, platform-statement, practitioner, general.

## 6.1 Pulling paginated data completely

- **Principle**: Paginated collections return a default number of items per page, so complete data needs the page controls and further requests. Summing only the first page and reporting the result as complete is a classic silent error.
- **How it works**: The service declares a pagination method: a counter parameter, or a next-page value in the response; many REST services also report totals (items and pages) in response headers.
- **Moves**: Check the default page size, set page and per-page parameters, read the total headers, request one page at a time, stop at the last page or when the next-page value is empty, and compare the total with the number of rows actually collected. Filter by date to limit the window. Convert text amounts to numbers before summing and handle broken data with a specific error catch.
- **Risk**: Reporting a partial sum as complete. Safe alternative: assert that collected rows equal the declared total.
- **Evidence**: platform-statement. Field names, defaults and maximum page sizes are platform-specific and change by version; check the current API documentation and verify each field you use.
- **Trade-off**: One request at a time is slower than parallel calls and safer for the service.
- **Does not hold when**: A service offers a bulk export; use it instead.

## 6.2 Respect the service's capacity

- **Principle**: Pulling data should respect the target's capacity so it is not overloaded.
- **Moves**: Send requests in batches with a delay between them (set a batch size and an interval); slow down when rate-limited; use the pagination method the service declares. A generic page-scraping set-up may need different handling from an API.
- **Evidence**: platform-statement.
- **Trade-off**: Longer run time.
- **Does not hold when**: An agreed bulk or partner channel exists.

## 6.3 Credentials for data jobs

- **Principle**: A reporting job needs a read-only credential kept outside the script.
- **Moves**: Use a key with read-only scope, held in an environment variable or secret store, never in the script. Automation against a content system should use a dedicated low-privilege account over HTTPS, not an administrator account. More in ch07.
- **Risk**: Credentials in scripts; a write-capable key on a reporting job. Safe alternative: read-only key in a secret store.
- **Evidence**: platform-statement; primary-source for content-system API behaviour. Authentication method and limits depend on version; check current documentation.
- **Trade-off**: Setup per credential.
- **Does not hold when**: Never use broader access than the job needs.

## 6.4 A content system's API as a map of the site

- **Principle**: A content system's API returns titles, URLs, slugs, categories and dates together, which is the practical way to map existing articles.
- **Moves**: Page through the list of posts, keep title, URL, category and date, and save the result as the allowed list for internal links (for example when a model suggests links). Refresh it on each run or when an article changes. When a model generates HTML for the system, fix the rules in the prompt: allowed tags only, no document wrapper tags, no inline styles, links only from the allowed list, no top-level heading when the title is a separate field; include a sample of the expected output and edge-case notes, and validate the output against the rules before publishing.
- **Evidence**: primary-source (API behaviour); general (prompt rules; they depend on theme and system).
- **Trade-off**: A stale list produces dead links; refresh cadence is a decision.
- **Does not hold when**: Content lives in a system without a read API.

## 6.5 Inbound webhooks and exposed services

- **Principle**: An inbound webhook URL can start a workflow for anyone who knows it, so it must be protected. A service that receives external webhooks must be reachable from the internet, so it needs authentication and HTTPS before exposure.
- **Moves**: Use an authentication method and, where possible, an allow-list of source addresses; keep test endpoints separate from production endpoints; keep the service behind HTTPS and authentication, store API keys in the tool's credential store rather than in prompts or documents, and keep the data volume persistent across restarts. Development tunnels are not meant for production.
- **Risk**: A public, unauthenticated trigger or an open service port lets anyone start runs. Safe alternative: authentication, HTTPS, a private network and an address allow-list.
- **Evidence**: platform-statement; general. Options and installation steps change by version; check current documentation.
- **Trade-off**: Extra configuration per integration.
- **Does not hold when**: A trigger that can do nothing harmful and is rate-limited; still prefer authentication.

## 6.6 Bots: polling or webhook, and tokens

- **Principle**: Bot platforms deliver updates either by polling or by a webhook; use one method at a time, because an active webhook stops polling from returning updates. Access tokens for bots and social accounts are secrets.
- **How it works**: Polling needs no public server and suits a script on your own machine. A webhook needs a public HTTPS address on an allowed port and can verify requests with a secret token. Updates that are not fetched wait in a queue for a limited time.
- **Moves**: Store the token in an environment variable or the system keychain and read it at runtime. If exposed, revoke or regenerate it.
- **Risk**: A token written into source code or committed to a repository is effectively public.
- **Evidence**: primary-source. Allowed ports, queue duration and request limits come from one dated API document; re-check before building.
- **Trade-off**: Polling is simple and slower; webhook is immediate and needs a public endpoint.
- **Does not hold when**: Platform rules differ; read the platform's own document.

## 6.7 Free and unofficial data sources

- **Principle**: Free unofficial data sources can change their output structure and limit request rates, so a script that worked before may fail or return different columns.
- **Moves**: Pin the library version, check the column names after each download and after every library update, and slow requests when rate-limited.
- **Risk**: Using a free unofficial source beyond personal or educational terms for client or commercial work. Safe alternative: licensed or official data for any commercial use.
- **Evidence**: practitioner. Use depends on the provider's terms, which apply to the user; snapshot 2026-12-04, Italy/EU; verify the current text.
- **Trade-off**: Official data costs money and is stable.
- **Does not hold when**: The provider grants an explicit licence for your use.

## 6.8 Scraping a website

- **Principle**: Scraping is governed by more than the robots file. The file says what crawlers may request; it is not an authorization to access the content.
- **Moves**: Read the robots rules, check the site's terms and the applicable law, use an official API when one exists, pause between requests, and treat any personal information in the data under data-protection rules.
- **Evidence**: primary-source. Legal positions vary by jurisdiction and change over time; for Italy and the EU verify the current text of data-protection, copyright and contract rules (snapshot 2026-12-04). This is theory, not legal advice.
- **Trade-off**: An API is limited and sanctioned; scraping is flexible and exposed to legal and technical breakage.
- **Does not hold when**: The data are your own site's; ownership still does not remove privacy duties for personal data.

## 6.9 Scheduled jobs and platform limits

- **Principle**: A platform document states that scheduled triggers can run within a time window rather than at the exact minute, and that platforms limit execution time and trigger counts.
- **Moves**: Use scheduled jobs for periodic updates where a window is acceptable, not for actions that need an exact minute. Check current platform limits before relying on them, and make each run safe to repeat.
- **Evidence**: platform-statement. Limits change over time.
- **Trade-off**: Convenient and approximate; an exact schedule needs a dedicated service.
- **Does not hold when**: The job is triggered by an event, where a webhook is the better fit (6.5).

## 6.10 A spreadsheet as a small data store

- **Principle**: A spreadsheet can serve as a low-volume archive for a minimum viable product, but it is not a database; as writes and users grow, move to a real database.
- **Moves**: Use a spreadsheet while volume is low, plan the migration before it becomes a bottleneck, and neutralise formula characters in submitted values (ch07, 7.14).
- **Evidence**: practitioner (small-scale reports; no limits verified).
- **Trade-off**: Free and visible against weak concurrency and access control.
- **Does not hold when**: Several writers at once, private data per user or any real volume.

## 6.11 HTTP methods and responses

- **Principle**: HTTP methods carry meaning: GET reads without side effects, POST creates and is not idempotent, PUT replaces a resource, PATCH changes part of it, DELETE removes it; PUT and DELETE are idempotent. Every handler must end the request by sending a response, otherwise the client waits indefinitely.
- **Moves**: Use the verb that matches the action and answer with status codes that describe the outcome (404 when a resource does not exist), including on errors; read identifiers from path parameters. Because a repeated idempotent call has the same effect, retry those safely and be careful retrying a POST.
- **Evidence**: platform-statement. Method semantics are standard; the choice of specific status codes is a convention.
- **Trade-off**: Strict verbs need discipline; a single catch-all endpoint is simpler and harder to cache or retry.
- **Does not hold when**: A third-party service dictates its own verbs.

## Practical checklist
1. Is the data set complete (rows equal the declared total)?
2. Are requests paced and the credential read-only and outside the code?
3. Is each inbound endpoint authenticated and over HTTPS?
4. Are the data's terms checked before commercial use?

## Common mistakes
- First page only.
- An open webhook.
- Admin accounts for automation.
- Assuming a quiet source never changes its columns.
