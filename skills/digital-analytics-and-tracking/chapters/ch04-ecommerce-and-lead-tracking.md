# Chapter 4: E-commerce and Lead Tracking

## Purpose
How to record forms and purchases so that each real outcome appears once, with the right value, and can be reconciled with the business system. Event names and required fields belong to the platform and change (snapshot 2026-12-04).

## 4.1 Forms and lead success

**Principle.** Measure a form's success at its confirmation, not at the click on submit; start, submission and success are three events.

**How it works.** Preference order for a success signal: a thank-you page with a unique URL; a data-layer event pushed after a successful submission; the visibility of the confirmation message watched in the page (it can fire again if the message reappears); reading text from the page only as a last resort. The standard submit trigger can miss scripted submissions and must be told to ignore blocked ones; forms in iframes or shadow DOM may be invisible to standard triggers. A form that submits without changing the address has no page to measure, so the success is sent as an event. Browser alert dialogs cannot be detected.

**Moves.**
- Test that a failed submission does not fire the tag, on each form type.
- Send step events with a generic field name or step number, never the field contents.
- Use a data-layer event or a custom listener for scripted submissions.

**Evidence.** platform-statement (triggers); practitioner (preference order).

**Trade-off.** Cleaner events need code changes on the form.

**Does not hold when.** The form is on a third-party page you cannot edit; then measure the return page or the callback.

**Risk and safe alternative.** Field contents such as email or phone are personal data: send step numbers instead. Regulated topic (data protection, Italy/EU, snapshot 2026-12-04): verify the current text.

## 4.2 Purchase integrity

**Principle.** Purchase data is trustworthy only when each order is recorded once, with stable value and currency, and totals match the payment system.

**How it works.** A purchase funnel is read step by step: product list, product view, add to cart, begin checkout, payment info, purchase; send standard ecommerce events in that order, each with an item array containing at least an item identifier or name, and always currency with any value. The purchase carries a unique transaction ID, value, tax, shipping and currency that do not change. A purchase event that fires again on a reload is a duplicate; fix it by firing once per order with a unique transaction ID and check the duplicate count afterwards. Payment on external pages means a customer who pays and closes the tab may never be recorded by the browser.

**Moves.**
- Compare tracked totals with revenue in the payment system, working back from money; if the difference is large, start from the implementation.
- Account for consent choices and browser blocking, which reduce recorded events; data from the last two days can still change.
- Use the funnel drop between steps to find where buyers leave.

**Evidence.** platform-statement (event structure); practitioner (reconciliation on one testimony; "about thirty purchases a month" was an observation, not a rule).

**Trade-off.** Strict one-per-order rules can drop legitimate repeat purchases if the ID is built badly.

**Does not hold when.** The store has no behavioural events at all; collect first, interpret later.

**Risk and safe alternative.** A repeated trigger inflates results: one transaction ID per order lets duplicates be detected.

## 4.3 Reconcile with the store

**Principle.** The store's order system is the source of truth for orders and revenue; analytics and behaviour tools diagnose patterns and locate drop-offs.

**How it works.** Behaviour tools and analytics estimate conversions from data the site sends, so their numbers differ from the backend and should be reconciled, not forced to match.

**Moves.**
- Take revenue and order counts from the backend; compare analytics purchase events with real orders and document the gap.
- Measure the gap on your own orders; do not import an expected gap from elsewhere.

**Evidence.** platform-statement.

**Does not hold when.** Never replace the backend with the browser figure for accounting questions.

## 4.4 Before a sale or a launch: test the path

**Principle.** Before a big sale, verify that tracking and the purchase path work, because silent failures lose both data and orders.

**How it works.** The check covers what reaches the ad pixel (view, add to cart, checkout start, purchase), whether discount-code use is visible in analytics, and whether the path itself works under promotion rules (automatic discounts, shipping and taxes shown before the last step, page speed, unused apps and scripts removed).

**Moves.**
- Place a test order and an abandoned-checkout test; test discount codes and automatic discounts; confirm each key event arrives with the right value.
- Check on the live checkout, not in a preview; steps depend on the setup of each store.

**Evidence.** platform-statement; the steps are practice. Platform counts versus store orders: 7.5.

**Does not hold when.** Never skipped for a high-stakes date.

## 4.5 The standard store event set and a method to implement it

**Principle.** A complete store tracking set covers the whole path with standard events, and is accepted only after a test order and a reconciliation with the store's records.

**How it works.** The set covers product list view, product view, add to cart, cart view, begin checkout, shipping and payment info, purchase, refund, and promotion view and select (promotion fields: 14.5). Purchase needs a unique transaction identifier, value, currency and items (each with an identifier or name), coupon optional; a refund must reference the same transaction identifier. Without transaction identifier or currency, revenue in the analytics tool is wrong. A minimal setup is view item, add to cart, begin checkout and purchase; add session recordings or heatmaps only when traffic is high enough to read them, and note that advertising platforms need their own pixel or server-side feed.

**Moves.**
- Method: define the events, implement them, run a test order, then reconcile analytics orders and revenue with the platform's own records, which remain the source of truth.
- On the test order check: the purchase event appears in real time, its transaction identifier matches the order number, value includes or excludes shipping and tax as intended, and a refund points to the same identifier.
- Keep test orders out of real data; check the UTM tags on emails and ads; confirm the event fires on the confirmation page.
- Reconcile by order identifier, not by session, and document the unattributed share instead of forcing equality; users who refuse cookies are not measured where consent is required (chapter 5).

**Evidence.** platform-statement (event and parameter names change across analytics versions; check the current specification); general (method); practitioner (reconcile by order identifier, no fixed mismatch percentage is established).

**Trade-off.** A full set costs implementation time; a minimal set answers fewer questions.

**Does not hold when.** The store platform pushes a standard structure already; verify it instead of rebuilding it.

Consent and tags: verify the current text (chapter 5).

## 4.6 One conversion signal per landing page

**Principle.** A landing page gets one clearly defined conversion signal, tested before it is trusted: page views and portfolio views are not conversions.

**How it works.** A conversion is counted in analytics by marking an event that is already collected as a key event; it then appears in dedicated reports and can feed ad optimisation. Two signals are common: the view of the thank-you page, matched by its URL (equals, contains or starts with) or the form-submission event. Sources disagree: one position favours the thank-you page, because it only happens after a successful submission and is easy to test; the other favours a submission event, because a page can be reloaded or reached from elsewhere. If the page is used for counting, protect it from indexing and use a URL that is not easy to guess. Pick one signal, not both, and confirm it fires once per real conversion; a form that does not change the address sends an event, and failed submissions are tested so they are not counted (4.1). Define the action in advance (a message, a booked call) and count it separately from views. A conversion rate is conversions divided by visitors in the same period and population; compare pages only when their visitors come with similar intent, since traffic from different sources can differ too much for a direct comparison.

**Moves.**
- Install the tag, check events in preview and in the real-time report, then test the accepted and the refused consent paths (5.8).
- Check the matching rule with a real conversion; a double tag inflates conversions, so make sure it fires once.
- Expect processing delays (reports can take about thirty minutes in the real-time view and longer for imported figures); do not judge a test's conversions at once.

**Evidence.** platform-statement (key events, URL-match rules, delays; names and menus change); practitioner (thank-you page versus event, one thread on a tag-manager setup).

**Risk and safe alternative.** A second tag from an app or a theme counts twice: check the list of active tags before adding one.

**Does not hold when.** The page cannot be edited; measure the return page or the callback (4.1).

## 4.7 Store data layer: one push per action, same spelling everywhere

**Principle.** The tag setup can only be as good as the data layer content it reads, so each store push carries its event name, its own action and consistent product fields, and is checked against back-office orders.

**How it works.** Send ecommerce data from the code, not from the page layout: reading product data from the layout is fragile and rarely complete. Place the ecommerce data code above the container snippet or use a custom event trigger (3.2). Each push carries its action key and an event key, and only push is used, because the container ignores other array methods; one custom trigger per action. Send one action per hit: product detail and add-to-cart are separate pushes. Product fields do not persist between hits, so name, identifier, brand, category and price go on each product hit in the same format, because two spellings of one brand are two values; keep one list of category and brand values so owners can read their own scope. A product list click counts toward a list only when the list name is identical in impression and click; list attribution is per session and can show an unset value. Choose one rule for when an impression is sent (list shown, or item enters the visible area) and use it everywhere. A product click is pushed from the code at the moment of click; a click that opens another page can be lost unless the event is sent before navigation. A variant change without reload is a new product view and needs a new push. Monetary values need a currency every time. The platform limits items per event (up to 200 items per array and up to 27 custom parameters per item, snapshot 2026-12-04, re-check); long lists are split into several pushes with the tag fired after each, and counts compared with the page. If several pushes happen before a tag fires, the tag may read only the last: attach each tag to the trigger of the push that carries its data. A purchase event needs a unique order identifier and plain decimal amounts without currency symbols. Two ecommerce models in the same view double-count; choose one and switch the other off. Naming or mapping errors create data-quality problems that cannot be corrected retroactively: check names on a test order before publishing.

**Moves.**
- Check the data layer content first; if it is correct, tag configuration is simple, and if it is wrong, no configuration repairs it.
- Take five to ten orders from the back office, search them by order identifier in the report and compare amounts including tax and shipping (4.3); missing or duplicated orders mean an implementation problem.
- When totals differ, check first: ad blockers, leaving the confirmation page before the tag fires, redirects from payment gateways, refused consent (forum testimony, size not quantified).
- Inspect the payload, not only that a tag fired (3.6).

**Evidence.** platform-statement (limits, list rule, currency); practitioner (push rules, loss causes, one model per view). A practitioner guide gives a different request size limit that was not verified.

**Trade-off.** A strict store push contract needs developer time and prevents silent mismatches later.

**Does not hold when.** The store platform already pushes a standard structure; verify it rather than rebuild it (4.5). The model described in one source is a legacy analytics version (stopped processing standard properties in 2023, snapshot 2026-12-04); the concepts carry over to the event-based model.

## 4.8 Cart events, checkout detail and where settings live

**Principle.** A cart event describes the change that happened, fires when the cart really changed, and checkout choices are details of a step, not extra steps.

**How it works.** Add-to-cart and remove-from-cart report the quantity changed in that action, not the cart total, and carry only the items involved. The event fires after the update succeeds, not on the click: a click does not confirm the cart changed, and updates that change the cart without a page reload need their own trigger. The payment or shipping method chosen is sent as an option on the checkout-step event. A purchase carries transaction identifier, value, tax, shipping, currency, coupon and items together; a refund is a separate event that references the same transaction identifier and is read apart from sales. Sources disagree on the value field: one reading takes value as the sum of price times quantity of the items, without shipping and taxes, while 4.5 says to decide whether shipping and tax are included; pick one rule, write it down and keep it for every event. Money formats are checked on a test order: wrong units (cents sent as whole currency units) or a missing currency distort return and optimisation. Some ecommerce features and the names of checkout steps are set in the analytics property, not in the code, so settings and code must agree. Each campaign goal maps to one standard event (product view, add to cart, begin checkout, purchase, lead, booking); custom events only where no standard one fits.

**Moves.**
- Fire the cart event on the confirmed state change; send only the changed items and their quantities.
- Send method choices as options of the step; read refunds separately.
- Compare the reported value with the real order total on a test order; confirm the currency code.
- Look at standard reports only after their delay (about a day, platform statement, snapshot 2026-12-04); check the event in the real-time or debug view straight after the test order.
- After each platform update re-check default channel groupings, source groups and hostname filters (2.4): new defaults can reclassify traffic.

**Evidence.** platform-statement (event model, step options, refund, reporting delay: field names and settings change, re-check); general (fire on confirmed change, value format check); practitioner (quantity semantics).

**Trade-off.** Waiting for confirmation adds code on the success path and removes phantom cart events.

**Does not hold when.** The store platform already sends a verified standard structure; verify it instead of rebuilding it (4.5).

## 4.9 Lead steps, one key event per objective, and offline events

**Principle.** Every meaningful step of a lead path is sent as a named event, one key event stands for each objective, and offline outcomes reach the analytics property through an identifier, as an addition to website tracking.

**How it works.** Form opened, form submitted, quote requested and call booked are pushed from the page as named custom events with dynamic values (for example the estimated quote value); a trigger on that exact event name fires the analytics or advertising tag. A trigger that matches every event with a catch-all pattern also catches automatic events: use specific names. A lead counts as a conversion only when it is tracked as one, and leads are judged by downstream quality, not only by the number of submissions. An event is registered in the property before it can be marked as a key event; too many key events inflate counts, so one key event stands for each objective, with a value from the data layer so that optimisation follows value, not count. Consent is handled with the container's native template options, not custom code. An offline event (an event check-in, a sale closed by phone) is not collected by default: it is linked to the online session by an identifier and sent from the server; some event names are reserved by the platform. Before spending, a test order or test lead must show each event once.

**Moves.**
- List the lead steps, one event name each, with the value variable and how it was verified (3.2).
- Mark one key event per objective; keep the others as ordinary events.
- For offline goals define the goal and the identifier first; keep server events additional to website tracking.
- Verify in the debug view and the tag preview before publishing, then in reports after the delay.

**Evidence.** platform-statement (custom events, key events, offline import: names and options change); practitioner (downstream quality, catch-all risk).

**Trade-off.** Value-based optimisation needs a value you trust; a rough estimate is better labelled as such than omitted.

**Does not hold when.** The path has no step to measure (a single click-to-call): measure the call (6.9).

Regulated topic (personal data in offline events, Italy/EU, snapshot 2026-12-04): sending personal data from offline events needs consent or another valid basis; verify the current text (chapter 5).

## 4.10 Fix the checkout step numbering once

**Principle.** Decide the checkout step numbers before tracking starts and never change them, because historical data is not recalculated when the numbering changes.

**How it works.** A funnel report compares steps by their number, so a renumbered step mixes old and new meanings in one series. The decision includes optional steps and guest access: say in advance where each sits, and give each its fixed number. In the older ecommerce model the meaning of each step is set in the analytics settings; in the newer event model the step is identified by the event and its parameters sent from the code, while 4.8 notes that some checkout-step names are set in the analytics property; either way the same rule applies to names and numbers, so settings and code must agree. Payment and shipping method choices are options of a step, not extra steps (4.8), so they never change the numbering.

**Moves.**
- Write the numbered list, including optional steps and guest checkout, before the first tag is built.
- Change the list only by adding a new step at the end or a new event, and log the date (2.7).
- After any checkout redesign, compare the old and the new funnel as two series, not as one.

**Evidence.** general; platform-statement for where the step meaning lives (re-check, models differ).

**Trade-off.** A frozen numbering can describe a redesigned checkout awkwardly; keep a mapping note instead of renumbering.

**Does not hold when.** The property is new and holds no history to protect.

## 4.11 Where the conversion happens: platform form or own page

**Principle.** Landing-page measurement depends on where the conversion occurs: a platform's instant form keeps the conversion inside the platform, while a landing page needs conversion events sent to the platform by other means.

**How it works.** With an instant form the platform sees the submission itself and can optimise on it; the site's analytics sees nothing. With a landing page the platform learns of the conversion only through a tag or a server event (chapter 6), so the optimisation method follows the place where the conversion is recorded.

**Moves.**
- Measure landing-page conversion rate, qualified leads and appointments, not only form submissions (4.9).
- Choose the optimisation setting that matches where the conversion is recorded, then test one real conversion end to end.
- Compare qualified-lead rates between the two routes before preferring either.

**Evidence.** platform-statement (integration details change; check the current documentation before setup).

**Does not hold when.** The path has no form (a call or a booking widget): see 6.9.

## Handoffs
- Tags and data layer: chapter 3. Platform event model: chapter 2. Ad-platform signals: chapter 6.
- Conversion-rate improvement and store UX: `conversion-and-paid-growth`.
