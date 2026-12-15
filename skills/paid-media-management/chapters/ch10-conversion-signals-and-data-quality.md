# Chapter 10: Conversion Signals and Data Quality for Ad Platforms

## Purpose
What the ad platform must be told, correctly, so optimisation aims at the right target. This chapter covers only the ad-platform side; event design, tag management and analytics reconciliation sit in `digital-analytics-and-tracking`. Consent and data-protection statements are dated theory for Italy/EU, snapshot 2026-12-04; verify the current text.

## 10.1 Verify before spending
- **Principle:** Tracking must be verified before spending, so conversions are counted correctly; a campaign optimises toward the signals it is fed. Connect only the ad channels you will actually run, because each integration adds scripts and dependencies.
- **Moves:** Check in the platform's event view that the purchase event arrives, using a test order; confirm the primary conversion; raise spend only when the site converts and tracking works. A pixel records visitor actions and a conversion is an event you choose to count; it should not fire before consent where consent is required.
- **Evidence:** practitioner, general.
- **Does not hold when:** The campaign is deliberately awareness-only (then verify reach metrics).
- **Risk:** Scaling spend on broken measurement. Verify the current text on consent.

## 10.2 One conversion, counted once
- **Principle:** When a browser pixel and a server API send the same conversion, they must share one event ID and event name, otherwise the platform counts it twice. A conversion counted by two tags (a CMS plugin and a manual tag) is also counted twice.
- **How it works:** Generate one deterministic ID per order (for example the order number) in one source and send it from both paths within the platform's deduplication window (about 48 hours in one document; re-check). Keep one conversion tag per action; set each conversion deliberately as primary (used for bidding) or secondary (observation only).
- **Moves:** Use a standard event where one fits; use the purchase event only when the order and payment coincide; use custom events only when no standard event covers the action, carrying value and currency when the action has value; test new events on a test pixel before production. Send only the parameters policy allows and never sensitive visitor data.
- **Evidence:** platform-statement; practitioner (a report of doubled purchases from two integrations).
- **Trade-off:** Server events add resilience and setup work.
- **Does not hold when:** The platform does not support server-side deduplication.
- **Risk:** A wrong primary or secondary setting stops bidding from optimising; a misconfigured custom event can record fake purchases in production data.

## 10.3 First-party data matching
- **Principle:** Hashed first-party customer data (email, name, address, phone) can be matched to platform accounts to recover conversions, but only if present and normalised when the tag fires.
- **Moves:** Normalise before hashing (lowercase, trimmed, phone in international format); capture it on the confirmation step before any redirect removes it; check the match rate in diagnostics (failures come from iframes, redirects, denied consent). Tell the platform whether a purchase came from a new or returning customer so optimisation aims at acquisition; verify the effect with a comparison. Passing lead outcomes from the CRM back to the platform tells it which leads became customers.
- **Evidence:** platform-statement; general.
- **Trade-off:** Better matching increases data-protection duties.
- **Does not hold when:** Consent is denied.
- **Risk:** Hashing does not make data anonymous; a legal basis and consent are required. Verify the current text.

## 10.4 Linking analytics and ad accounts
- **Principle:** Linking an analytics property to an ad account lets key events be imported as conversions and audiences be shared, but the two systems use different dimensions, so their figures rarely match exactly. Compare them as reconciliation, not an identity check.
- **Moves:** Link with the required roles on both sides; decide on automatic click tagging at link time; check audience sharing conditions against consent. A vendor reports more conversions after linking: a correlation, not used here.
- **Evidence:** platform-statement.

## Checklist
1. Test purchase seen in the platform.
2. One tag, one ID, one name per conversion; primary vs secondary set.
3. Normalised, hashed matching data captured before redirects; consent checked.
4. New customer versus returning passed where possible.
