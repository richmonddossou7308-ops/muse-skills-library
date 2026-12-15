# Chapter 22: Cookies, Browser Policy and Platform Lifecycle

## Purpose
What a "user" really is, how browser and device rules thin the browser signal, which measurement routes remain, and how to handle a platform being retired or replaced. Regulated topic: consent and data protection are dated theory for Italy and the EU, snapshot 2026-12-04, not legal advice; each section ends with "verify the current text". Browser and platform policy changes often: statements here are dated snapshots to re-check.

## 22.1 What a cookie and a "user" are

**Principle.** A cookie is how a site recognises a browser; in reports a "user" is a browser-and-device label, so clearing data or switching browser creates a different user.

**How it works.** First-party cookies belong to the visited site (session, cart); third-party cookies are set by embedded content and can follow a person across sites. Cookie attributes and browser behaviour change over time, so planning starts from the current HTTP cookie documentation. User counts are approximate; check them against your own sales records.

**Moves.**
- Read "users" as devices-and-browsers, not people; use customer identifiers from your own system where you need people.
- Re-check cookie documentation at each planning cycle.

**Evidence.** primary-source (cookie specification: attributes change, re-check); general.

**Does not hold when.** Users sign in on every visit; then identifiers from your own system replace the browser label.

Regulated topic (cookies and similar technologies, Italy/EU, snapshot 2026-12-04): verify the current text (chapter 5).

## 22.2 Browser policy changes and what replaces third-party cookies

**Principle.** Browser policy on third-party cookies is not uniform and changes, so a plan built on one prediction about a date can be wrong, and no single technology replaces them one for one.

**How it works.** A platform update of October 2025 and browser statements are the snapshot used here; the share of users who block cookies was not verified; verify each browser's current status before planning. Options after cookies are first-party data, server-side hashed signals, aggregated measurement and contextual targeting; some specific replacement technologies were withdrawn by their vendor in 2025, so no plan rests on one named tool. Choose by how direct the customer relationship is: with logins, purchases and newsletters first-party data is the main route; businesses selling through intermediaries lean more on contextual targeting and modelling. In practice measurement moves to three places: first-party data sent to ad platforms in hashed form (only with consent), server-side conversion events when volume justifies the effort, and aggregated modelling that does not follow individuals (7.9). Expect more modelled conversions and less visibility of individual paths. When users must grant tracking permission on their devices, the signal available to ad platforms falls, lowering targeting precision and reporting accuracy: complement browser tracking with server events that the device permission does not limit, expect aggregate and less precise reports, and keep business decisions anchored to real results; opt-in rates vary widely between studies and no average is used.

**Moves.**
- Build measurement that does not depend on one browser mechanism; review policy each planning cycle.
- Raise the share of measurable conversions with matched first-party data (6.2) and add independent measurement (experiments, mix models) that does not rely on individual tracking.

**Evidence.** platform-statement (browser and platform updates: dated, re-check); general (options).

**Trade-off.** Server events and hashed data recover signal and add cost, consent duties and places to break.

**Does not hold when.** The business sells without ads or tracking; then the issue is analytics counting only (22.3).

Regulated topic (Italy/EU, snapshot 2026-12-04): verify the current text on consent, hashed identifiers and device permissions.

## 22.3 How much of the sale you cannot see

**Principle.** Platforms lose clicks they cannot link to a person, so their conversions are undercounted or modelled, and the untracked share can be roughly estimated from your own records.

**How it works.** The shorter the window between ad click and return visit, the less can be tied back to the ad; cookie lifetimes differ by browser and can be capped at days, so the usable window depends on the browser. Client-side analytics also miss real conversions through ad blockers, refused consent and thank-you pages not reached after redirects; a gap between orders and tracked purchases is normal and must be explained, not ignored. A rough correction: divide the difference between your total sales and the sales the tool records by your total sales (10,000 against 8,000 tracked: about 20 percent untracked); it assumes untracked sales look like tracked ones and comes from one practitioner. Where it matters, send key events from the server with an identifier linking them to the online session; server-side tracking can carry hosting cost (the gaps cited come from a few practitioner reports, not measurements). When consent is denied, measurement tools can use anonymous signals and modelled conversions, while tags that wait for consent lose that modelling: pass the choices to the tools, keep consent records and re-check on each site change.

**Moves.**
- Compare the order system with tracked events regularly and note the known causes (2.9, 4.3).
- Apply the untracked-share correction as an approximation, labelled so.

**Evidence.** platform-statement (modelling under refusal, cookie caps); practitioner (untracked share, gap size).

**Does not hold when.** Untracked buyers differ from tracked ones (for example privacy-minded segments): the correction then misleads.

Regulated topic (consent and measurement, Italy/EU, snapshot 2026-12-04): verify the current text (chapter 5).

## 22.4 Server-side tagging in outline

**Principle.** Server-side tagging moves tag execution from the browser to a server container you host, with the same tag, trigger and variable model; the site owner remains responsible for what is sent, and consent still gates every forward.

**How it works.** The site sends its measurement request to your server endpoint; the server offers the request to its clients in priority order; the first client that recognises it claims it and turns it into events; triggers decide which tags run on each event; the server then answers the requester. The platform lists three benefits (faster pages, finer privacy controls, better data quality) and recommends a custom domain for full benefits; hosting costs depend on the chosen hosting and are not covered here. Use the server to remove or change data before it reaches vendors and to forward an event to an extra vendor only when consent allows. Consent updates must be sent before the visitor leaves the page, or pending requests may be cancelled and reports incomplete. Moving tracking to the server can weaken ad attribution if events lose the signals that link them to the right user: compare data before and after, check that events respect consent, document hosting and costs, and review the whole set when rules change (one practitioner comment about an early launch; the context has changed). Details and checks: 3.5; consent: 5.3.

**Moves.**
- Test the flow with the preview and debug tools; make every forwarding step check the consent state.
- Keep a before-and-after comparison of events and attribution.

**Evidence.** platform-statement (request flow, benefits, consent timing); practitioner (attribution effect: not measured).

**Risk and safe alternative.** Routing data the visitor refused through the server: check the consent state at every forward; no technical setup replaces a legal evaluation of transfers and legal basis.

**Does not hold when.** Volume or spend is small; the fixed cost may not pay off (3.5).

Regulated topic (data protection, Italy/EU, snapshot 2026-12-04): verify the current text.

## 22.5 When a platform is retired or replaced

**Principle.** When an analytics property or platform is retired, its historical data is lost once access ends, and its goals, links and tags must be rebuilt on the successor; platform defaults also change in updates.

**How it works.** Before a shutdown export the reports you need, use the reporting interface or the programming interface for bulk export, and note the last date the old data is still served; the dated sunsets in the sources are past, the card is the principle for future retirements. Migrating moves the measurement model from sessions and hit types to events: recreate each old goal and transaction as a conversion (key event) in the new model, reconnect ad-platform links and audiences to the new property, and install the measurement tag directly or through a tag manager rather than relying on old linked tags; do not remove the old tag until its replacement is in place, or measurement breaks. Session definitions differ between the two models, so counts will not match one to one: verify in the documentation before promising a client a direct comparison. After each update re-check default channel groupings, source groups and hostname filters, since new defaults can reclassify traffic (4.8); keep a change log (2.7).

**Moves.**
- List what must survive (reports, audiences, conversions), export it before the cut-off and store it outside the platform.
- Run the old and new side by side for a period; annotate the switch date.

**Evidence.** platform-statement (sunset behaviour, model change: dated, re-check).

**Trade-off.** Running both costs effort and gives a comparison base.

**Does not hold when.** The old data has no use for decisions; then record the decision to let it go.

Regulated topic (retention and deletion of exported user-level data, Italy/EU, snapshot 2026-12-04): verify the current text (5.5).

## Handoffs
- Consent theory: chapter 5. Tags and server container: chapter 3. Ad-platform signals: chapter 6. Attribution: chapter 7.
- Legal assessment of a setup: a qualified professional (data protection).
