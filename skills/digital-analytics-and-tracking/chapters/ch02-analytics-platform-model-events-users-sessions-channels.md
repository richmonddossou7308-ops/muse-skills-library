# Chapter 2: The Analytics Platform Model: Events, Users, Sessions, Channels

## Purpose
How event-based web and app analytics counts things, where its numbers come from, and which settings and report types change what you read. Names, defaults, limits and menus are platform-specific and change; this chapter keeps the mechanism and tells you what to re-check (snapshot 2026-12-04).

## 2.1 Events, users and sessions

**Principle.** In event-based analytics every interaction is an event with parameters; users, sessions and conversions are derived from events. A "user" is a browser, device or assigned identifier, not a person.

**How it works.** Events fall into three groups: automatic (enhanced measurement), recommended (sent with prescribed parameters) and custom; important ones can be marked as key events. A session ends after a period of inactivity, so the timeout changes session counts; apps use a different mechanism from websites. Session counts use an estimation method and can differ from exported data. One person on several browsers or devices can be counted more than once, and "users" in many reports means active users, not total or new users.

**Moves.**
- Write a measurement plan before tagging: event names, parameters, key events. Check the platform's collection limits (name length, number of parameters) first.
- Check which events are automatic before adding your own, to avoid duplicates; create a custom event only when no standard event fits.
- Distinguish total, active and new users; for long periods with frequent cookie deletion, session counts can be more reliable.
- Check the inactivity timeout before comparing session counts across periods or tools.
- Unresolved identity across subdomains or placeholder user IDs can inflate user counts: treat that as a hypothesis to check.

**Evidence.** platform-statement (event groups, session timeout, estimation); general (user definition).

**Trade-off.** More custom events give finer questions and cost naming discipline and quota.

**Does not hold when.** The product has authenticated users and a user-identifier feature; then user counts can approach people, with consent and privacy limits (chapter 5).

## 2.2 Key events, conversions and the denominator

**Principle.** A conversion is defined from the business goal, marked on the one event that measures it, and kept to few solid key events rather than many weak ones.

**How it works.** A conversion rate has meaning only with its denominator: share of users or share of sessions give different stories. Counting a thank-you page URL is weaker than counting the event that confirms the action. A page view or a portfolio view is not a conversion. Micro conversions (viewing a product, adding to cart) help diagnose, but are kept apart from business outcomes.

**Moves.**
- Start from the goal (purchase, form, quote request), choose the event that measures it, and check it fires once per action; use a unique transaction identifier for purchases.
- Compare rates only within the same channel, device, landing page and period.
- Mark only events tied to goals as key events: if everything is a key event, nothing is.

**Evidence.** general; practitioner (duplicate sends as a frequent mismatch cause).

**Trade-off.** Few key events lose detail on secondary behaviour; use ordinary events for that.

**Does not hold when.** The offer is long-cycle and the real outcome is offline; see chapters 4 and 6.

## 2.3 Scopes, "(not set)" and poor dimensions

**Principle.** Dimensions and segments have a scope (user, session or event); mixing scopes gives misleading results, and "(not set)" means no value was received.

**How it works.** Use session source with session metrics, not event source. A segment holds the user's whole activity (user scope), only matching sessions (session scope) or only matching events (event scope); each condition carries its own scope, sequences exist for user segments, and exclusions are evaluated after inclusions. A custom parameter is usable in reports only after it is sent with events, registered as a dimension or metric, and given time to appear (about a day or two). Dimensions with very many distinct values (user, session or timestamp identifiers) fall into an "(other)" bucket.

**Moves.**
- When "(not set)" appears, check first whether a parameter is missing in the tag.
- Plan custom definitions before collecting data; do not register parameters the platform already predefines; keep unique IDs out of dimensions and use the user-identifier feature.
- Check values that look like numbers: the platform may convert them (a code read as scientific notation).
- Compare sessions-based engagement metrics with entry-page or landing-page dimensions, not a generic page dimension.

**Evidence.** platform-statement.

**Trade-off.** Registering definitions early uses quota; registering late loses history of that parameter.

**Does not hold when.** The tool is a different platform with other scope rules; re-read its glossary.

## 2.4 Channels, campaign parameters and direct traffic

**Principle.** Traffic is classified by source and medium; inconsistent tagging sends paid and social visits to the wrong channel, and a large Unassigned, Direct or "(not set)" share signals incomplete tagging.

**How it works.** Parameter values are case-sensitive and missing parameters appear as "(not set)". Redirects and in-app browsers can drop campaign parameters, so paid traffic may appear as direct. Paid traffic without parameters may land in organic. In custom channel groups a session takes the first matching channel, so paid rules go above their organic equivalents; changes to a channel group can apply to past data. Acquisition reads two ways: first source of each user shows which channels introduce people; source of each session shows which bring visits and returns. A page dimension that includes query strings splits one page into several counts.

**Moves.**
- One convention: a source, a medium and a campaign on every tagged external link, one lowercase style, a shared sheet of approved values, mediums aligned with the platform's default channel groups.
- Open each tagged link as a real user would and check source and medium in the real-time view before sending the campaign.
- Judge a source on quality (engagement, key events) as well as sessions.
- For content analysis use the page path, not the full location.

**Evidence.** platform-statement (parameters, channel groups, page dimension); practitioner (redirect and in-app loss).

**Trade-off.** A strict vocabulary slows ad-hoc campaign launches.

**Does not hold when.** Genuine direct traffic exists (typed addresses, bookmarks): a high direct share is a hypothesis to check, not proof.

**Risks and safe alternatives.**
- Inventing medium values: use a fixed set of standard mediums.
- Tagging internal site links can overwrite the original attribution: tag only external campaign links.

## 2.5 Cross-domain and internal traffic

**Principle.** Without cross-domain setup one visitor moving between two domains is counted twice, and team visits distort small sites unless excluded after a test.

**How it works.** Same measurement ID on all pages, domains listed in the tag settings, and the linking parameter must survive every step. Subdomains of one root domain do not need this. Symptoms of breakage: split sessions and the own site appearing as referral. Internal traffic is defined by rules (such as address ranges) and removed by a filter that should start in a testing state; only after validation does it become active.

**Moves.**
- After setup, check that a link to the other domain carries the parameter.
- Run the internal-traffic filter in testing first; allow a day or more for effect; combine address rules with a dedicated test account when staff work remotely or addresses are dynamic.

**Evidence.** platform-statement.

**Trade-off.** An active filter permanently discards data; testing delays cleanliness.

**Does not hold when.** Traffic is app-only: address rules do not apply to apps.

**Risks and safe alternatives.**
- Redirects that drop the parameter, click handlers that stop propagation, buttons that are not links, iframes, strict content-security policy and consent not shared across domains: preserve the parameter, configure non-link elements manually, share consent across domains.
- Activating the filter untested: validate in the testing state first.

## 2.6 Exploration reports: funnel, path, segment, cohort, user sequence

**Principle.** Each exploration type answers one kind of question; start from one dimension and one metric and grow step by step.

**How it works.** A funnel counts a user only through steps completed in order; open funnels allow entry at any step, closed funnels require the first step; steps are events or dimension values, not metrics. A path report needs one anchor (start or end, not both), clean node values (page-level values rather than automatic event names) and unique users. A cohort needs an explicit entry criterion and return criterion; standard, rolling and cumulative methods mean different things, and weekly cohorts follow calendar weeks. Overlap of device groups is a sanity check of cross-device identification, not proof. Reading one person's events in time order diagnoses a broken flow reported in a single case.

**Moves.**
- Match chart to question: lines for change over time, bars for categories, map only when geography matters, donut only with very few categories.
- Place segments side by side to compare groups.
- Build a segment from a problem sequence to find similar cases.

**Evidence.** platform-statement (funnel, path, segment, cohort rules); practitioner (overlap, user sequence, page-level nodes).

**Trade-off.** Deep nesting is powerful and unreadable.

**Does not hold when.** Demographic breakdowns hit privacy thresholds or cohorts depend on device data without user identifiers; verify before concluding.

## 2.7 Retention, sampling, export and the change log

**Principle.** The history you can read depends on settings made earlier; every configuration change should be logged.

**How it works.** User-level and event-level history is limited by a retention setting that starts at a short default; raise it early and enable the option that resets the counter on new activity. Sampling makes large analyses estimates; a data-quality indicator warns of it. A raw-event export to a warehouse keeps history beyond retention and enables joins with customer and spend data but starts from the day it is linked and is not retroactive. Changes to filters, retention and definitions affect future data only. Recent data can still change; reporting surfaces can show different numbers because of date range, filter or privacy thresholds.

**Moves.**
- Check retention and available date range before trend conclusions.
- When accuracy matters more than speed, narrow the date range, reduce dimensions or pick the detailed-results option.
- Write each configuration change with date and reason; when a figure jumps, read the change history before assuming a tracking failure.
- Test identity or counting settings on a separate test property before applying them to a client.
- Add one comparison at a time with clear names; check date range, filter and surface when two figures differ.

**Evidence.** platform-statement (retention, sampling, export). Sources disagree: a platform document says retention applies to data still held, a practitioner says it only helps going forward; nothing already deleted returns. Practitioners also disagree on whether small businesses need an export.

**Trade-off.** Longer retention is useful for history and relevant to data protection (chapter 5).

**Does not hold when.** The property is new: there is no deletion yet, but also no history.

## 2.8 Reading standard reports

**Principle.** Standard reports answer different questions and need context.

**Moves.**
- Read page views and entry pages together: content looked at versus pages that bring people in. Group pages by section using the path; a section read a lot with no key events needs a visible path toward the offer.
- A much lower engagement or key-event rate on mobile than on desktop points to a usability problem; compare within one channel and confirm on a real phone.
- Browser or system segments with few sessions cannot justify code changes. A one-page visit followed by an external click counts as a bounce even when the visitor was satisfied.
- Demographic reports are estimates and privacy thresholds hide rows; do not build strategy on a small segment.
- Engagement rate and bounce rate are complementary and tool-specific; do not compare with the bounce rate of an older tool.

**Evidence.** platform-statement (thresholds, definitions); general.

## 2.9 Reconciling tools

**Principle.** Totals from analytics, ad platforms and the business system will not match; reconcile by understanding methods, not forcing equality.

**How it works.** Differences come from attribution models and windows, consent, time zone, currency, bot filtering and processing delay. Structural differences stay stable week to week; implementation errors fluctuate and often coincide with one page, device or release.

**Moves.**
- Compare the same period, time zone and attribution window; compare trends rather than absolute values; take orders from the business system.
- Check duplicate purchase sends first, then attribution differences.
- Verify a new tag with a real visit from a second device and the network requests before using its numbers.

**Evidence.** platform-statement; practitioner (forum checks, not a confirmed diagnosis). Gap thresholds quoted by practitioners are rules of thumb.

**Does not hold when.** Never as an excuse: a large unexplained gap is an investigation, not a footnote.

## 2.10 Tagged links per channel, post and creator

**Principle.** Traffic from a post, a creator or a promotion is attributable only when its link carries parameters; each channel gets its own link and untagged visits are not counted.

**How it works.** Tracking links need one naming convention because analytics tools treat different capitalisation as different sources; always set source, medium and campaign, agree spellings before launch, use lowercase everywhere. A distinct tracked link per channel lets visits and sign-ups be compared; tagging every link shared in posts and checking channels at least weekly gives a cheap test between posts or campaigns, compared over the same period with the same formula. Creator results pass through a trackable path: a unique link and, where used, a unique discount code, with dedicated landing pages; brand searches and direct traffic are signs of awareness, not conversions. Build the measurement before launch.

**Moves.**
- Same source, medium, campaign vocabulary for paid, organic social and creators (2.4).
- Treat a code as one signal only.

**Evidence.** platform-statement (parameter rules of one analytics product's help pages; re-check); practitioner.

**Risk and safe alternative.** Discount codes shared on coupon sites within minutes make attribution unreliable: rely on links and landing pages, read code use as one signal.

**Does not hold when.** The channel strips parameters (in-app browsers, redirects); verify with a real click (2.4).

## 2.11 Clicks versus visits: traffic quality

**Principle.** Count traffic by people who arrive at the destination page, not by clicks recorded inside the platform, because many cheap clicks never reach the destination.

**How it works.** The share of link clicks that become fully loaded landing-page views (landing-page views divided by link clicks) is a measure of traffic quality separate from ad copy. A low ratio points to slow loading, in-app browsers, or a tracking event that fires late or is blocked by cookie choices; compare with sessions in the analytics tool. There is no official good threshold; use your own history. Reports of click-to-visit gaps come from individual users.

**Moves.**
- Divide landing-page views by clicks and compare across ads, placements and devices; check suspected causes one at a time.
- Read cost per landing-page visit next to cost per click.

**Evidence.** practitioner.

**Does not hold when.** The destination is not a page you measure (a profile, a store listing); then use the platform's own outbound metrics.

## 2.12 Isolating ad traffic with conditions on click parameters

**Principle.** Traffic from ads can be isolated in the tag manager with trigger conditions on the click identifier or the medium parameter, and the match type decides what is caught: "contains" and exact-match conditions behave differently.

**How it works.** A trigger or variable condition reads the parameter in the landing URL. A loose "contains" match also catches values that merely include the text, an exact match catches only the full value, and an unanchored pattern can match more than intended. When automatic click tagging and manual campaign parameters are used together, the analytics tool keeps one of the two values, and practitioners report that the automatic one can overwrite the manual one unless the manual overwrite option is enabled.

**Moves.**
- Write the condition on the click identifier or the medium parameter and anchor the pattern.
- Open a test URL carrying those parameters in preview and confirm which tags fire and which values the report shows.
- Check in the account which value is kept when both tagging methods are on, before reading channel reports.

**Evidence.** practitioner (the overwrite behaviour: not checked against a primary source); general (match types).

**Trade-off.** A strict match misses variants of the parameter; a loose one over-counts. Test both with real URLs.

**Does not hold when.** Only one tagging method is in use and parameters are never altered by redirects (2.4, 6.7).

Platform behaviour changes: verify it in the account (snapshot 2026-12-04).

## Handoffs
- Foundations: chapter 1. Tags and QA: chapter 3. Purchase integrity: chapter 4. Consent and retention: chapter 5.
- Search-specific data: chapter 10.
