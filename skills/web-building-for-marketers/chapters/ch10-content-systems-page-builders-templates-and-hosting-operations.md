# Chapter 10: Content Systems, Page Builders, Templates and Hosting Operations

## Purpose
Most small business sites are not hand-written: they run on a content management system (CMS) with a theme, a page builder, plugins or apps, and shared hosting. The recurring failures are operational: an unsupported server version, a default admin account, two caches, a shared component edited live, a template that looks right in preview and is missing on the live page. This chapter covers choosing the layer, setting up and hardening the host, theme and builder choices, templates and display conditions, kits, plugins, caching, speed work, going live and handover. Names of products are mechanisms only; limits, plan names and menu paths change and are not given. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 10.1 Choose the cheapest layer that does the job

- **Principle**: Before writing code, check whether the platform already provides the feature. Choose in order of increasing cost: native setting, theme feature, app or plugin, custom development.
- **How it works**: Each step up adds maintenance. An app has a recurring fee and receives updates from its maker; custom code is yours to maintain and can break when the theme or an app changes.
- **Moves**: For each request ask how much value it brings, what it costs to maintain, and what happens when the theme or an app changes. Use native style controls before custom CSS, and keep any custom CSS in one commented place so whoever updates the site can find it; native controls also let the client edit without code. Verify platform limits in the current documentation before promising a feature.
- **Evidence**: general; practitioner (native controls first).
- **Trade-off**: Native options can be less flexible than a tailored solution.
- **Does not hold when**: The feature is the product's core differentiator; then custom work is the point.

## 10.2 Hosting baseline: supported versions, HTTPS, renewal

- **Principle**: A host must run current, supported versions of the server language and database and serve HTTPS, because end-of-life versions expose a site to known vulnerabilities. Running a supported language version is both a security and, usually, a speed measure.
- **How it works**: The CMS publishes minimum and recommended versions; hosts publish what they run and how. Support calendars move with each release.
- **Moves**: Before buying, check that the host confirms the CMS's minimum versions, HTTPS and the web-server rules the CMS needs; prefer hosts that run each account as its own user and can say which security measures they apply. Before changing a language version, take a backup and test the site, because older plugins can break. Enable the opcode cache if the host offers it. Compare hosting and domain on the renewal price, not the introductory price; register the domain in the name of the client or owner, not the provider, and turn on automatic renewal. Check that the page builder's memory and execution limits fit its stated minimum and recommended values, since a limit that is too low can produce a blank editor.
- **Evidence**: platform-statement (CMS requirements, hardening and optimisation guidance); general (renewal and registrant).
- **Trade-off**: A host with current versions and tighter rules may cost more and may break old plugins.
- **Does not hold when**: Never run end-of-life software on a public site; instead, retire or upgrade the plugin that blocks the upgrade.
- **Note**: Hosting terms, registrant rules and consumer duties are partly regulated: snapshot 2026-12-04, Italy/EU; verify the current text.

## 10.3 Hardening a fresh installation

- **Principle**: Default and obvious credentials are among the first things attackers try, and software that is not updated stops receiving security fixes. Give each person the least privilege they need and one account per person, so access can be removed without affecting anyone else.
- **Moves**: Avoid obvious administrator names such as "admin" or "webmaster" (rename an existing account if needed), use a long password unique to the site and turn on two-factor authentication. Enable automatic updates for the core, plugins and themes, or schedule them with a test step (10.5). After installation check that the site opens over HTTPS and remove plugins the host installer added that you did not ask for. Use the author or contributor role for writers, editor for people who manage content, and administrator only for those who manage plugins, themes and settings; create the client's own administrator account before handover. Keep file write permission only where the site needs it: a common scheme makes files readable, directories readable and traversable, and only the uploads area writable; some hosts need different values, so check with the host.
- **Risk**: Broad write permissions let an attacker change site files. Safe alternative: grant write access only to the folders that require it.
- **Evidence**: platform-statement (the CMS hardening guide and roles page; check the current version).
- **Trade-off**: Automatic updates can break a site; manual updates can leave it exposed. Use staging and backups to make automatic updates safe.
- **Does not hold when**: A managed host takes over updates and permissions; confirm in writing what it covers.

## 10.4 Theme, builder and one place per setting

- **Principle**: A theme sets the header, menu, sidebar and footer of every page, so when a page builder draws the layouts the theme should be light and neutral. Use one page builder per site.
- **How it works**: The theme customiser (or the site editor in block themes) shows a live preview so changes are published only when right, and settings made there survive theme updates; theme files are overwritten by updates. When a builder and the theme both control one setting, the result is confusing.
- **Moves**: Test candidate themes on the home page, category pages and single articles, not only the home page; check the date of the last update and the compatibility with your CMS version; measure speed after activation. Set site identity, menus and home options in the customiser, check the mobile preview, then publish. Keep small tweaks in the additional CSS area, not in the theme files. Choose one place for each setting. Add a paid builder add-on only for features the site needs (for example a custom header, footer or popup) and only if the free version does not cover them; check licence terms before handover because licences are tied to a site and a plan.
- **Risk**: Two page builders on one site create conflicts and a future maintenance problem. Safe alternative: one builder per site.
- **Evidence**: platform-statement (optimisation guidance: a lightweight theme performs better; the specific choice is product-specific); general (one builder).
- **Trade-off**: A neutral theme means the design work happens in the builder.
- **Does not hold when**: A fully custom theme replaces the builder.

## 10.5 Shared components, global settings and staging

- **Principle**: Define colours, fonts and default element styles once as global settings, so one change reaches every page. The same sharing makes a shared component a single point of failure: one bad edit or update changes every instance at once.
- **How it works**: Per-element manual overrides make a rebrand slow. Platforms differ in how they name and scope global settings, and newer component types may use a separate variables system that must be defined by hand.
- **Moves**: Set a small set of global colours (primary, secondary, text, accent) and one or two typefaces, then the defaults for headings, buttons, images and form fields; add more only when the design needs them; use element-level styles only where an element must differ. Check that the version in use applies the global settings to every element type before relying on them. Back up before editing a shared component, change and test on a copy (staging), then publish; test platform updates on a copy before applying them to the live site, and keep the previous version available to roll back to (ch01).
- **Risk**: Editing or updating a shared component directly on the live site can break every page that uses it. Safe alternative: back up, change on a copy, then publish.
- **Evidence**: platform-statement (global settings); general (single point of failure). Reports of display or editing regressions after platform updates are user testimonies without technical analysis; treat them as a reason to test, not as confirmed fact.
- **Trade-off**: Staging adds steps and may not reproduce live data exactly.
- **Does not hold when**: A one-page site with nothing shared.

## 10.6 Templates, display conditions and archives

- **Principle**: A template only appears where its display conditions match, so a template that looks right in preview can still be missing on the live site. Site-wide parts (header, footer, page templates) need an explicit scope, with an exclusion for pages that need none, such as a landing page.
- **How it works**: The display-condition window usually warns when two templates target the same content. A missing element can also come from publication status, a page layout setting, hiding at certain widths or a cache, and the editor preview can differ from the live page.
- **Moves**: When an element shows in the editor but not on the published page, check in this order: display scope or conditions, publish status, page layout template, responsive hiding, caching. Verify on the published address after clearing caches and on a real phone. For listings, use an archive template when items share one layout (consistent and easier to maintain) and a custom page with its own list when one listing needs a unique design; either way keep one address per piece of content. Categories are a taxonomy of the same content type, not a separate type, so one archive template can serve all of them: assign the template to the taxonomy, show the items of the current category with a dynamic title, and keep the category menu short with descriptive links.
- **Evidence**: platform-statement (a vendor's help articles; the cause list may be incomplete and names change by version); practitioner (archive versus custom list).
- **Trade-off**: An archive template gives consistency and less design freedom.
- **Does not hold when**: A single, one-off listing page.

## 10.7 Custom content types and sample content

- **Principle**: Register custom content types in a plugin rather than in the theme, so the content survives a theme change. A template should be tested against deliberately varied sample content before the real content exists.
- **Moves**: Use a short prefix, keep the identifier within the CMS's length limit, avoid generic names such as "product" and avoid the prefix the CMS reserves. Create drafts with a very long text, a very long title, no image, and several categories and authors, to see how the template copes. Work on a non-public site until the content is ready and delete the samples before launch.
- **Evidence**: primary-source (CMS developer documentation; limits and reserved prefixes depend on the CMS and version); general (varied sample content).
- **Trade-off**: Content types in a plugin add one more component to maintain.
- **Does not hold when**: Content that is tied to one theme by design and will never be moved.

## 10.8 Ready-made kits and site templates

- **Principle**: A ready-made kit or site template copies pages, menus and media and often requires extra plugins, so choose it for structure, dependencies and weight, not for how its demo looks.
- **Moves**: Check whether the template already has the pages and sections you need, how many extra plugins it requires, whether it matches the current version of your builder, the update frequency, page weight and the clarity of the licence. Import on an empty or test copy, never a live site, and take a backup first. After import replace text, images, colours and fonts so only the structure remains, then deactivate and delete plugins the kit required but the site does not need and remove unused demo content.
- **Risk**: Importing a full template onto a live site can overwrite content or duplicate pages, menus and media. Safe alternative: an empty or staging environment with a backup.
- **Evidence**: general; platform-statement (import behaviour). Plugin requirements, licence terms and import steps change between versions; the preference for lighter templates is a practitioner view, not a measured result.
- **Trade-off**: A kit saves layout work and imports its dependencies.
- **Does not hold when**: You will rebuild every section anyway; start from a blank layout.

## 10.9 Plugins and apps: goal first

- **Principle**: Every plugin adds maintenance cost, and overlapping or unused plugins slow the site and widen its attack surface. Choose a plugin from the goal it serves, not the other way round.
- **Moves**: Write down the goal first, then check the last update date, compatibility with your CMS version, active installs and ratings, quality of support, performance impact and overlap with other plugins. Keep one plugin per function (one cache, one backup tool, one SEO tool) and remove those you no longer use. To find a slowdown, deactivate plugins one at a time while measuring the page.
- **Risk**: Installing plugins by trend creates overlapping functions and conflicts. Safe alternative: goal first, one plugin per function.
- **Evidence**: general (the criteria are good practice, not official rules); platform-statement. Sources disagree: the platform guidance links plugin count to slowness, while a practitioner report describes fast sites with many plugins on a well-tuned server and a CDN; measure rather than count.
- **Trade-off**: Fewer plugins can mean writing a small piece of custom code.
- **Does not hold when**: A plugin is required by the host or by the CMS version.

## 10.10 Caching: one layer, simplest mode

- **Principle**: Page caching saves static copies of pages so the server does not run code on every visit. Use one page-caching layer, either the server's or a plugin's, because two stacked page caches conflict and make problems hard to diagnose.
- **Moves**: Choose the host's server cache or a cache plugin, add a CDN where it helps, start with the simple mode, and measure the page before and after with a performance tool. Modes that change server rewrite rules are faster and riskier. When a change does not appear, clear all caches before concluding it failed (10.6).
- **Risk**: A misconfigured rewrite-based cache can take the site offline. Safe alternative: the simple mode with a tested backup.
- **Evidence**: platform-statement. Requirements and exclusions are plugin-specific; check the plugin's current page. One practitioner comment reports that on very high-traffic sites caching alone is not enough and database and query work matter; this chapter is about brochure sites.
- **Trade-off**: A cache can serve stale pages after an edit.
- **Does not hold when**: Pages that must be personalised per visitor.

## 10.11 Speed work as an experiment

- **Principle**: Speed work is best done one change at a time, with the same test repeated, because scores fluctuate between runs. A speed score published by a hosting or plugin vendor is marketing unless the method is published.
- **How it works**: Slow pages are often caused by third-party scripts (payment, reviews), oversized images or hosting rather than by the page builder itself. Community opinions on builders and hosts are divided.
- **Moves**: Test the home page and an inner page on mobile, record the three page-experience metrics (ch09), apply one change (a cache, the images, one removed plugin), and test again on the same device and connection, comparing several runs. Check the network requests in the browser's developer panel, use one cache setup, resize images, and defer loading of anything below the fold. Before switching builder, build the same page in both tools and measure with the same tool; decide on measured results and maintenance time, not forum opinions. Measure real-user speed before a promotion, not during it, and re-test after adding any new app or tag, because each one can worsen the metrics.
- **Evidence**: platform-statement (one change at a time); vendor-benchmark (vendor scores); practitioner (typical causes). Check each site.
- **Trade-off**: One change per test is slow; bundled changes hide which one worked.
- **Does not hold when**: A fix is obviously safe and independent (a broken script), in which case apply and verify once.

## 10.12 A landing page on your own domain

- **Principle**: A landing page on one's own domain keeps the data and avoids a per-page subscription of hosted builders, but moves maintenance, updates and performance work to the owner.
- **Moves**: Compare on measured speed, maintenance time and what happens to the data if you leave; decide with numbers from the same speed tool.
- **Evidence**: general.
- **Trade-off**: Ownership against convenience.
- **Does not hold when**: A short campaign page that will be retired soon; a hosted builder's convenience wins.

## 10.13 Going live and migrating

- **Principle**: Going live is safest as one ordered sequence with a fresh backup and one change at a time, and a temporary drop in traffic during a move is expected.
- **Moves**: Take a full backup of files and database stored off the server, with a tested restore. Point the DNS to the new host and wait for propagation. Check that the site opens over HTTPS and that the www and non-www addresses lead to one version (ch11). Clear all caches, test the forms again, confirm the cookie banner works on the real domain, and submit the sitemap. Plan the redirects before switching and compare the old and new address lists (ch11).
- **Evidence**: platform-statement. Propagation times and the host's steps vary; verify the host's procedure. Cookie and consent duties are regulated: snapshot 2026-12-04, Italy/EU; verify the current text.
- **Trade-off**: A slow, ordered launch against a quick switch with surprises.
- **Does not hold when**: A new site replacing nothing, which needs no migration.

## 10.14 Plan for success

- **Principle**: A successful launch can overload infrastructure as much as a failed one.
- **Moves**: Check provider quotas and limits before launch, do not run production on a single server, and make sure more than one person can act on critical operations, including limit increases that only the account owner can approve.
- **Evidence**: practitioner (one team's published post-mortem, not a benchmark; its figures are not used).
- **Trade-off**: Extra capacity and extra people cost money before they are needed.
- **Does not hold when**: A small internal site with a known user count.

## 10.15 Delivering video

- **Principle**: Delivering video to many viewers needs four blocks: encoding into several renditions, a content delivery network (CDN), adaptive streaming and monitoring; outbound bandwidth is usually the dominant cost.
- **How it works**: Each upload is encoded in parallel into several resolutions and formats, with monitored queues and automatic retries. A CDN copies the video to servers near viewers, lowering latency and easing the origin; a backup CDN can be planned. The player picks quality from measured bandwidth (HLS or DASH). A platform document states that HLS adapts to network conditions and works with ordinary web servers and CDNs.
- **Moves**: Before choosing a CDN, check the video format and where the viewers are, then compare delivery costs for the expected traffic; managed services can bundle upload, encoding, delivery and signed links in one interface. Monitor load latency, encoding errors and cache hit ratio.
- **Evidence**: platform-statement (adaptive streaming); practitioner (cost share). Sources disagree on how many renditions to produce: more renditions switch more smoothly but cost storage and encoding. A vendor blog's cost-share figure has no primary source and is not used.
- **Trade-off**: A managed service is quick and can be costly at scale.
- **Does not hold when**: A single short clip on one page; an embed from a video platform is enough.

## Practical checklist
1. Native setting, theme feature, app, custom code, in that order of cost.
2. Supported server versions, HTTPS, renewal price, domain in the owner's name.
3. No obvious admin name, two-factor on, least-privilege roles, updates on with staging.
4. One theme, one builder, one cache; one place per setting.
5. Shared components and updates tested on a copy; backup restorable.
6. Templates imported on a copy, tested with varied content; display conditions checked on the live address.
7. One change per speed test, same device, several runs.

## Common mistakes
- Judging a theme or kit by its demo.
- Two page caches, or two builders.
- Editing a shared component on the live site.
- Introductory price taken as the real price; domain registered in the agency's name.
- Concluding a change failed before clearing every cache.
