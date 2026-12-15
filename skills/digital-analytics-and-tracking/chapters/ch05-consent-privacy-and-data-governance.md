# Chapter 5: Consent, Privacy and Data Governance

## Purpose
How consent state, personal data and access rules interact with measurement. Regulated topic: this is dated theory for Italy and the EU, snapshot 2026-12-04. It is not legal advice; each section ends with "verify the current text".

## 5.1 Consent state and the tag chain

**Principle.** The consent state must reach the tags automatically, and tags must not fire before the user chooses; the signal tells tags what they may store or read, but does not itself store the choice.

**How it works.** Consent signalling sets a default state before any measurement (optionally per region) and sends an update when the user chooses, including when they revoke. The site must store the choice and reapply it on later pages. With a banner that loads asynchronously, allow a short wait for the update before tags fire. In a "basic" mode tags are blocked until consent; in an "advanced" mode they load and send cookieless pings. For European users, user-data and personalisation signals are included; a conflicting legacy personalisation parameter can switch personalisation off. Certified consent platforms update automatically; custom banners must implement the mode themselves. The order of loading matters: defaults before tags.

**Moves.**
- Test in a clean browser: reject everything and read which cookies and requests still fire.
- Check that consent is set before any tag loads, updates pass on choice, and the choice is remembered.
- A consent setup is proven only by testing it.

**Evidence.** platform-statement (modes, defaults, update signals); parameter names and modes are platform specifics and change.

**Trade-off.** Modelling and cookieless pings recover some signal, at the cost of complexity; some consent frameworks cannot support them.

**Does not hold when.** The site serves no EU audience; other rules apply.

Verify the current text (data protection and e-privacy rules, national guidance).

## 5.2 A drop after a banner is often a real loss

**Principle.** A fall in observable users after a consent banner is usually a real loss of observable users, not a bug, and it can be checked.

**How it works.** Compare server logs with analytics for the same days. Better wording can raise acceptance, but any gain is a trade-off with data completeness and must not rely on dark patterns.

**Moves.**
- Compare the same days in logs and analytics before assuming a technical fault.
- Present clear choices of equal weight and a plain explanation of the benefit.

**Evidence.** practitioner (one forum testimony and one consent-vendor opinion with a commercial interest; not neutral).

**Risk and safe alternative.** Hiding or pre-selecting refusal to raise acceptance: use equal choices.

Verify the current text.

## 5.3 Server-side tagging is not a consent bypass

**Principle.** Server-side tagging does not remove the need for consent, and server-side models cannot read the browser's consent API, so consent must be enforced inside the container.

**How it works.** Pass the consent state with each event and filter it on the server before forwarding; check that events stop after a refusal. The server is a place to decide what is forwarded to each vendor, which makes what leaves the site more controllable, not lawful by itself.

**Evidence.** platform-statement; practitioner.

**Does not hold when.** Never: using the server only to get around blockers or refusals breaks the user's choice and the data-protection rules.

Verify the current text.

## 5.4 Personal data in tracking

**Principle.** Field contents, customer identifiers and referral records are personal data; hashing is not anonymisation and does not replace consent or a lawful basis.

**How it works.** Hashed first-party customer data (details in chapter 6) helps match conversions when cookies are limited; it needs a documented lawful basis. Form tracking sends step names, not typed content. A referral programme that logs who invited whom processes personal data and needs a legal basis and a privacy notice.

**Moves.**
- Send only fields that improve matching; normalise before hashing following the platform's rules.
- Keep consent and the lawful basis documented next to the tracking spec.
- Single-use, expiring referral codes reduce both abuse and data volume.

**Evidence.** platform-statement (matching); general.

**Risk and safe alternative.** Treating hashing as anonymisation: keep consent and a lawful basis.

Verify the current text.

## 5.5 Retention and access hygiene

**Principle.** Retention of user-level data, and who can see or change it, are governance decisions.

**How it works.** Retention periods set what history exists (chapter 2) and are data-protection relevant. Access is granted at the minimum level a task needs: roles at property level rather than account level where possible, because a higher account-level role applies to every property and overrides the lower one. Restricting revenue or cost metrics is not a security boundary, because an administrator can remove the restriction.

**Moves.**
- Give each user the lowest role that covers the task (viewing versus changing conversion settings); editor rights only to people whose skills are proven.
- Keep at least two administrators so the account stays recoverable.
- Remove former collaborators and suppliers; block temporarily by setting access to none instead of deleting.
- Test identity or counting settings on a separate property before touching a client's.

**Evidence.** platform-statement (role model); practitioner (access advice, not a legal text).

**Risk and safe alternative.** Account-wide administration where property-level access would do: scope the role.

Verify the current text.

## 5.6 Passing consent to ad tags instead of blocking them

**Principle.** The user's consent state is signalled to the ad platform's tags before they fire, so the tags adapt to what was allowed; blocking them until the user interacts stops the platform from checking consent and loses data.

**How it works.** Two signals matter in the documentation described here: consent to send user data for advertising, and consent to personalisation, which when refused turns personalisation signals off. Platform documents require collecting consent and sharing the signals under the EU user-consent policy; a consent platform certified by the vendor updates automatically, while a custom banner needs the version 2 signalling. The platform diagnostics show the consent status. Recovery of conversions under refusal is partial and depends on consent; the sources checked cover only these two signals, so read the technical documentation for the rest.

**Moves.**
- Load the tags with consent defaults, then update on choice (5.1); check the status in the platform's diagnostics.
- Test a refusal in a clean browser and confirm what still fires.

**Evidence.** platform-statement (dated snapshot 2026-12-04).

**Risk and safe alternative.** Blocking all tags until interaction loses data: load with defaults and let tags adapt.

**Does not hold when.** The audience is outside the EU/EEA; other rules apply.

Verify the current text (data protection and e-privacy, Italy/EU).

## 5.7 Hashed customer data, sensitive pages and call or creator data

**Principle.** Hashing is a technical transformation, not a legal basis; some pages must carry no ad tag at all.

**How it works.** Matching first-party data (an email address) to ad interactions can recover conversions that cookies no longer capture: hash with a one-way function on your side (the platform names SHA-256) and send only the hashed form, to be matched against signed-in accounts that interacted with the ad; for offline leads upload the same hashed data later with the click identifier; with server-side tagging data can also be encrypted in transit. Personal data still needs notice and, where required, consent under EU rules. A conversion tag records clicks and form submissions and must not run on pages that collect sensitive data (health, financial or medical-appointment pages); keep only one copy installed. Tools that hold creator or customer data raise their own questions of where it is stored and who can access it.

**Moves.**
- Send only the fields needed; collect consent first; never send raw personal data to a third party.
- Agree the list of tagged pages with a privacy adviser; keep tags off sensitive pages.
- For creator or influencer programmes, check where creator and customer data is stored and who has access.

**Evidence.** platform-statement (hashing, matching, tag placement guidance; dated).

**Risk and safe alternative.** Raw, unhashed identifiers: hash, minimise, consent first. A tag on sensitive pages: leave it off.

Verify the current text (GDPR and national guidance, Italy/EU, 2026-12-04).

## 5.8 Proving a consent setup: load order and a network test

**Principle.** A consent setup is proven by observing what fires before any click, after a refusal and after an acceptance; the responsibility for consent stays with the site owner, whatever tool is used.

**How it works.** The order of loading matters: the default-consent state is set before the tags and before the consent tool's configuration, then the consent tool, then the tags; with a tag manager, the platform recommends a certified consent platform. Consent choices are not stored automatically by the signalling layer: the site must restore the visitor's choice on each page. A cached page can load scripts earlier than expected, so the test is repeated with caching on. Users who refuse are not measured (or only modelled, 5.1), so numbers after a banner are lower for a real reason (5.2). Events from a server or offline sources go through the platform's server-side collection interface and carry the consent state (5.3). Pixels and advertising tags are activated only after consent where consent is required; a tracking setup is ready when purchase events carry value and currency and consent is handled before any tag fires.

**Moves.**
- Open the site in a private window with the network panel visible and record the requests made before any interaction; repeat after rejecting and after accepting; repeat with page caching on.
- For a landing page, test both the consent-accepted and the consent-refused path, and check the key event in preview and in real time (4.6).
- Run a test order with each platform's event view open and confirm what was sent under each choice.

**Evidence.** platform-statement (loading order, default state, restoring the choice: describes one tag system, verify its current documentation); practitioner (the network test, one comment: practical, not a standard).

**Risk and safe alternative.** Assuming the banner works because it displays: test the requests.

**Does not hold when.** The audience is outside the EU/EEA; other rules apply.

Verify the current text (data protection and e-privacy rules, national guidance, Italy/EU, 2026-12-04).

## 5.9 Order of loading and the accept-all and reject-all preview test

**Principle.** A consent management platform (the tool that shows the banner and records the choice) is checked in the tag manager preview with an accept-all and a reject-all run. The load order, the risk of trusting a visible banner and the network test are in 5.8; the clean-browser test is in 5.1.

**Moves.**
- Test accept-all and reject-all in the tag manager preview; with reject, no marketing tag should fire.
- Some consent tools block the preview until the user accepts: allow for it and repeat the reject path in a clean browser (5.1).
- Record which request fired first on each path.

**Evidence.** platform-statement (dated snapshot 2026-12-04; tool behaviour changes).

Regulated topic (data protection and e-privacy, Italy/EU, snapshot 2026-12-04). Dated theory, not legal advice: verify the current text.

## Handoffs
- Tags and server container: chapter 3. Ad-platform matching: chapter 6.
- Legal assessment of a specific setup: a qualified professional (data protection).
