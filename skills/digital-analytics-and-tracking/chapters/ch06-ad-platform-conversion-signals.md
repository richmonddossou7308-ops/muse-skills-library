# Chapter 6: Ad-Platform Conversion Signals

## Purpose
What an ad platform needs to see to optimise toward real outcomes, and how to check the signal: browser and server events, deduplication, matching and offline conversions. Names, windows and score scales are dated snapshots (2026-12-04) of platform documentation; re-check them. Consent and personal-data limits: chapter 5.

## 6.1 Browser plus server, one event

**Principle.** The same conversion reaching a platform from both the browser and a server connection must share one event name and one event identifier, or it is counted twice.

**How it works.** A server-side feed moves sending to an endpoint you control and recovers events the browser misses; the platform deduplicates only when name and identifier match. Double-counted purchases usually come from how identifiers are generated, not from the tool.

**Moves.**
- Generate one identifier per event and send it on both paths.
- Check incoming requests, outgoing tags and delivery logs; use the platform's test tool before trusting numbers (see 3.5).
- Confirm no old code still sends to another property.

**Evidence.** platform-statement (deduplication); practitioner (forum discussion).

**Trade-off.** Two paths recover signal and double the places to break.

**Does not hold when.** Only one path exists; then deduplication is not the issue, but blocked or missing events are.

## 6.2 Match quality

**Principle.** Match quality is checked inside each ad platform, where a score shows how well events are matched to users.

**How it works.** Hashed first-party data (email and similar) can improve matching when cookies are limited, with a lawful basis and not as a substitute for consent. Normalise data before hashing following the platform's rules; send only fields that improve quality; very sparse combinations can be rejected. The score and its recommended level are a platform snapshot and can differ by event type.

**Moves.**
- Read the match score and aim for the level the platform recommends; check it rises after setup and that values agree with business records.
- Include the contact fields and user agent that improve matching.

**Evidence.** platform-statement (score scale and level are a snapshot; the source covers web events only).

**Does not hold when.** The platform cannot receive customer data in your market or without consent.

Verify the current text (regulated: data protection, Italy/EU, 2026-12-04).

## 6.3 Offline sales sent back to the platform

**Principle.** Offline sales can be sent back by linking them to the original click identifier, inside the platform's retention window.

**How it works.** Required fields are the click identifier, the conversion action name and the conversion time; the time cannot precede the click, and duplicates are recognised by that combination. Some uploads are rejected, so uploaded results are checked against the platform's conversion report. The retention window for the click identifier is limited (a platform snapshot gives roughly three months, shorter when user data is matched).

**Moves.**
- Store the click identifier with the lead in the customer system.
- Upload promptly and check rejections.

**Evidence.** platform-statement (fields, windows are dated).

**Trade-off.** Offline feedback teaches the platform about revenue rather than forms, and requires a data pipeline.

**Does not hold when.** The sale happens after the retention window of the identifier.

## 6.4 Event quality over event volume

**Principle.** A pixel full of page views says little about buyers; check the purchase event before changing the campaign objective.

**Moves.**
- Confirm the purchase event fires correctly and carries value before changing anything else.
- Treat business records as the reference and platform figures as estimates; keep an audit row per event (chapter 3).

**Evidence.** practitioner (comments; verify on your own tracking).

## 6.5 Deduplication details and event-health checks

**Principle.** Deduplication works only when the browser event and the server event share the same name and the same identifier and arrive within the platform's window; different events from different paths (add-to-cart from the browser, purchase from the server) do not need it.

**How it works.** Platform documentation as of snapshot 2026-12-04 describes a window of about 48 hours from the first event with that identifier, and one version describes merging of duplicates arriving more than about five minutes apart; without an identifier, matching on name plus customer parameters works only if the browser event arrives first. Offline events are deduplicated only against other offline events. Double-counted purchases usually come from how identifiers are generated: compare the two rows of the same order, and if the identifiers differ a second source is firing the same event on its own. Some practitioners report tracking problems with official store plugins; treat that as a reason to test each setup, not as a fact. Counts that arrive twice make ROAS look higher than it is.

**Moves.**
- After installing, check in the platform's event view that events appear (platform guidance says within about twenty minutes), that event delay is low, that browser-server overlap and deduplication are healthy, and that the match score is at least the recommended level (6 on a 1 to 10 scale in the snapshot; web events only).
- Use the platform's test tool for single events; low key overlap means the keys are not unique or come from only one source.
- Send an event identifier and customer matching parameters with every server-side event, and validate with the test tool before trusting numbers.

**Evidence.** platform-statement (window, thresholds: dated, re-check); practitioner (identifier generation, plugin reports). Sources disagree on the deduplication window and on its details; check the current page before relying on it.

**Trade-off.** Two paths recover missed events and double the places to break.

**Does not hold when.** Only one path exists.

Verify the current text (platform documentation changes).

## 6.6 Primary versus secondary conversions, and logging changes

**Principle.** Automated optimisation follows the event it is fed, so a business result is marked primary and intermediate steps stay secondary; every change to a conversion action breaks comparison and is logged.

**How it works.** Only conversion actions marked primary feed the conversion column used for bidding; secondary actions are counted separately and do not steer. If only a form fill is visible, the platform optimises for form fillers, not buyers; an event that is cheap but low in value (free sign-ups that are abandoned) teaches the system to find more of the same, and adding audiences to a noisy signal usually makes it worse. A cheap intermediate conversion can make cost per result look good while sales do not move. Marking cart, checkout and purchase all primary can confuse bidding (one practitioner observation). An intermediate step is promoted to primary only when business-result volume is too low for the system to learn, and a CRM check should confirm it still leads to sales; when qualified leads are few, send them through the server path but keep the form as the main event and switch when volume is sufficient (practitioner opinion; confirm thresholds). Platform documents cite about 15 conversions in 30 days as a minimum for a value-based target on search campaigns (snapshot, re-check). Conversions must be set up and tested before goal-based bidding is used, and after a structural change automated bidding may show a learning state for up to about 7 days and a strong shift may need one or two conversion cycles (platform statements). New conversion tags can show as inactive until the first conversion is recorded, and changes from an analytics source can take 24 to 48 hours to appear.

**Moves.**
- List candidate actions, ask which is a real business outcome (purchase, qualified lead, call above a minimum length), mark only those primary.
- Fire a test event and check the same outcome is not counted twice (for example by the tag and again by an imported file); if a browser tag and a server connection both record a purchase, keep one as primary.
- Record date and reason for every change to value, counting, window, primary or secondary status or attribution model; do not switch status on the same day as a bidding change.
- Install conversion tracking and verify it before spending.

**Evidence.** platform-statement (primary and secondary, thresholds: dated); practitioner (overcounting and micro-conversion cases); general (change log).

**Trade-off.** One primary result teaches the system what matters and starves it when volume is low.

**Does not hold when.** Volume of the real outcome is too low; then use a nearer step as a temporary primary and say so (above).

## 6.7 Redirects, click identifiers and offline uploads in practice

**Principle.** A lost click identifier looks like a collapse in results while sales stay the same, and offline uploads depend on the identifier, the time and the platform's windows.

**How it works.** Redirects can strip click identifiers; after any site or redirect change check they survive. Conversion imports can take up to a day and do not include earlier data, so compare totals before reading a drop as real. Offline events are uploaded as timestamped events tied to a data source: action source, event name, event time, value and currency for purchases, hashed personal data and an external identifier. Platform guidance as orientation (snapshot 2026-12-04, differs by platform): in one an event may be up to 7 days old and one stale event fails the whole request, uploads should follow within 62 days of the conversion, ideally real-time or daily, and duplicates are matched by order identifier within 7 days with the first kept; in another processing takes 24 to 48 hours and click identifiers must be no older than 90 days. Sources disagree across platforms on these windows (and 6.3 gives about three months): read the page for the platform you use. When a lead closes in the CRM, upload with the same identifier and the real value, then allow processing time before judging.

**Moves.**
- Store the click identifier and hashed contact data with each lead; import closed outcomes regularly and compare with the CRM.
- Test a redirect by clicking a tagged ad URL and checking the identifier at the destination.

**Evidence.** platform-statement (fields, windows; dated).

**Trade-off.** Offline feedback needs a pipeline and personal-data handling.

**Does not hold when.** Sales close after the identifier's retention window.

Verify the current text (personal data and consent, Italy/EU, 2026-12-04).

## 6.8 Conversion value, value rules and new customers

**Principle.** Automated bidding optimises whatever value it is told to count, so send the real order value in the correct currency; the platform does not know margins unless you send them.

**How it works.** A fixed value for every sale teaches the system nothing about which sales matter. Value rules multiply the value by customer type, device or area: decide how much a new customer is worth against an existing one, then let a rule turn that answer into bids; revisit targets when values rise because the scale changes. Margin can stay in a spreadsheet joined to platform data or be sent as the conversion value (profit-based return, POAS, divides gross profit by spend, so its break-even is one, whereas ROAS break-even depends on the business); passing margin changes what the system optimises, so decide once and document it. When the platform cannot tell new from returning customers it estimates; a new-customer parameter on the conversion tag gives more precise data, and a segment showing only existing customers arriving is a reason to reduce spend there. Tax handling in the value must be the same across events. Unit-economics maths (break-even, targets): `paid-media-management`.

**Moves.**
- Send order value, currency and a transaction identifier with each conversion; hash customer data before it leaves the site.
- Recalculate a profit-based target when margin changes (arithmetic: at 35 percent margin a 400 percent revenue target is about 140 percent on profit value; a vendor formula in the source looked inconsistent, so check before use).

**Evidence.** platform-statement (value rules, new-customer parameter; dated release notes); general.

**Does not hold when.** The platform lacks value-based options for the campaign type.

## 6.9 Calls as conversions

**Principle.** Phone calls count as conversions only above a minimum duration you set, so very short or spam calls do not train bidding.

**How it works.** Set the minimum at the length that separates enquiries from misdials; count calls from ads and calls to the site number; import calls that become appointments as offline conversions rather than raw calls (practitioner advice). Dynamic number insertion or third-party call tracking can stop automatic verification of the number.

**Moves.** After any change, click the ad as a test and confirm the call is recorded; for call funnels read cost per call actually held, not per call booked.

**Evidence.** platform-statement (minimum duration; no default given); practitioner (appointment import, call funnels).

## 6.10 One tag source per platform and a pre-launch checklist

**Principle.** Each ad platform gets one source of its pixel, and a conversion action is ready only after a checklist confirms the event, its value and its consent handling.

**How it works.** A pixel from a vetted app updates automatically and is preferred when it meets the need; a second copy added by hand in the theme beside the app double-counts conversions and distorts return on ad spend. Measuring ad-driven sales needs a conversion action and an active tag, each action being primary (used by automated bidding) or secondary (observation only, 6.6); for a store pass a transaction identifier, a variable value and a currency. A browser and a server copy of one event are counted once only with the same name and identifier within the window (6.5). Platform-reported and store-reported purchase counts will not match exactly because of consent, attribution models and reporting delays; the difference is documented over several days, not forced to zero, and conversions can be reported late, so results mature before conclusions are drawn.

**Moves.**
- Before adding a tag, check the theme and the list of active pixels.
- Place a test order with a real payment; check it in each platform's event view, with value and currency; activate tags only after consent where consent is required.
- Compare counts across several days and record the unattributed share.

**Evidence.** platform-statement (conversion actions, deduplication; the setup steps change); general (checklist). Expected differences vary by audience and consent rate: they are a reason to investigate, not a fixed tolerance.

**Does not hold when.** The site is built on a platform whose integration manages the pixel; verify there is still only one source.

Verify the current text on consent (chapter 5).

## 6.11 Automated optimisation runs on the signal it receives

**Principle.** Automated delivery and bidding optimise exactly the events, values and settings they are given, so a wrong or missing signal produces a precisely wrong result, and platform-reported conversions remain the platform's own estimate.

**How it works.** The system learns from the conversion events you send, the campaign settings (audience, budget, duration, creative) and behavioural signals such as past purchases or product-page time; platform documents do not publish how these are weighted. With no purchase event it cannot learn who buys; with a wrong event it optimises toward the wrong goal; with a cheap event (free sign-up, engagement) it finds more people who never buy. Installation order: create the tracking snippet, install it through the site builder's native integration, a tag manager or the page header, verify that it sends data, connect it to the business and ad account, confirm recent activity in the platform's event view, and only then choose the event as optimisation target. A second tracking layer on top of native tracking can duplicate events and slow the site. When the way conversion value is declared changes, allow one or two conversion cycles before switching strategy. A tracker full of page views can look active and say little about buyers; verify the business domain on the ad account where the platform asks for it. Imported or late conversions are credited to the date of the original click, so when the final step comes weeks later the latest days look artificially poor: measure the delay between form and final step and choose as main goal a stage with enough volume. Read results in order: business result first (purchases, cost per purchase, return), then diagnostics: click-through rate and cost per thousand impressions say whether creative and audience fit, landing-page conversion says what happens after the click, and a post-click problem is not fixed by changing the ad.

**Moves.**
- Walk the real path with a test order (view, add to cart, checkout, purchase) and check each event with its parameters before any spend; if purchase is missing, fix it before structure or budget.
- Reconcile platform purchases with orders for the same period; small gaps are normal, large gaps point to a technical or attribution problem.
- Choose the value event (purchase, qualified lead) as target; keep cheap events as secondary (6.6).

**Evidence.** platform-statement (signals in general terms, one to two conversion cycles, event view); practitioner (cheap-event optimisation, import lag, one testimony each); general (reading order, test order).

**Trade-off.** A strict value event starves learning when volume is low (6.6).

**Does not hold when.** The campaign does not use automated optimisation; then the same checks still protect reporting.

Regulated topic: events and customer fields sent to ad platforms follow the consent rules of chapter 5 (Italy/EU, snapshot 2026-12-04); verify the current text.

## Handoffs
- Attribution and incrementality: chapter 7. Metrics and economics of paid media: chapter 8; `paid-media-management`, `conversion-and-paid-growth`.
- Tag wiring: chapter 3.
