# Chapter 4: Cookies, Tracking and Data Sent to Ad Platforms

Dated theory for Italy and the EU, snapshot 2026-12-04. General information, not legal advice. Every section ends with the instruction to verify the current text.

## 4.1 Classifying cookies

**Principle.** The rule depends on what a cookie or similar tool does. Technical tools need information; non-technical ones need prior consent.

**How it works.**
- A cookie policy lists the cookies and similar tools the site actually sets, classified by type (technical, analytics, profiling). The Italian authority's cookie guidance of 10 June 2021 asks that the classification criteria be stated.
- Technical cookies serve only to carry a communication or to provide a service the user explicitly asked for (cart, session, language preference): notice, no consent. Profiling cookies link recurring behaviour to an identified or identifiable person to build groups and show targeted advertising: prior consent.
- Analytics can be handled like technical cookies only if all conditions hold: no direct identification of the person; IP address masked at least in the last component (IPv4), with analogous procedures for IPv6; aggregated statistics for a single site or app only; and the third-party provider does not combine or pass on the data. If any is missing, the general rule applies: prior consent. The authorities' current positions on specific analytics products were not verified.
- Legitimate interest cannot justify cookies or other tracking tools, according to Italian authority guidance; advertising and profiling go through consent.
- In the EU, non-essential cookies and similar tracking generally need consent before they run. Tracking used for custom audiences is conditional on valid consent before data is collected.

**Moves (common practice).** Scan the site in a clean browser profile with everything refused and record what is set: name, purpose, duration, first or third party, how to disable. Repeat each quarter and whenever a tool is added. Classify each cookie as technical, statistical or profiling.

**Evidence.** primary-source (Italian 2021 guidance, GDPR and e-privacy theory).

**Trade-off.** The analytics exemption keeps data but is narrow and configuration-dependent; assuming a default configuration is exempt is the typical error.

**Does not hold when.** The guidance is superseded; a 2021 text is a snapshot.

Verify the current text before relying on this section.

## 4.2 Banner behaviour

**Principle.** The banner must produce a real choice: nothing non-technical starts before it, and the interface does not steer.

**How it works.**
- Non-technical cookies are not installed before the user chooses. The default is refusal; analytics and marketing scripts stay suspended until explicit consent. A banner that looks compliant over running scripts does not comply.
- Closing the banner without choosing counts as refusal. Accept and reject have equal visibility, size and emphasis. Scrolling is not consent; silence and inactivity are not consent.
- Minimum contents according to the Italian guidance: a warning that closing with the X keeps the defaults (no non-technical tracking); a short notice on technical and profiling cookies; a link to the privacy policy (also in the footer); an accept-all command; a link to granular choices preset to refusal; and a way to change the choice later.
- Cookie wall: making access conditional on consenting is treated as a problem. EU-level guidance gives the example of content blocked until "accept" is clicked and concludes there is no real choice. Sources disagree on the exception: the Italian authority considers a cookie wall generally unlawful unless the user can reach an equivalent content or service without consenting, judged case by case; the EU text as read does not describe that exception.
- Re-showing: after a recorded choice the banner is not shown again unless something relevant changed (for example a new third party), the site cannot tell whether the cookie is present, or at least six months have passed. The six-month rule governs re-showing, not the expiry of consent; EU guidance says the GDPR sets no fixed duration for consent and recommends renewing it at reasonable intervals. Exceptions to the six-month rule exist.

**Moves (common practice).** Block tags at load and start them after a choice; test with network capture and no clicks: no third-party tracking requests should appear.

**Evidence.** primary-source.

**Trade-off.** Equal-weight buttons lower acceptance rates; a bright accept and small grey refusal is the pattern the guidance targets.

**Does not hold when.** Only technical cookies are used; then a notice may be enough.

Verify the current text before relying on this section.

## 4.3 Consent state across tags, servers and platforms

**Principle.** A consent choice governs every destination of the data, not just the browser tags, and the site owner is responsible for collecting it before tags that need it are activated.

**How it works.**
- A consent state travels with every event, is filtered before forwarding (including server-side), and events stop after a refusal. Partial consent filters each destination separately. Hashing is not anonymisation, and a refusal is remembered rather than asked again too soon.
- A consent-management tool is the usual way to collect and store the choice. A consent-signalling mechanism sets defaults before any tag fires and updates them after the choice; the mechanism does not store the choice, so the site owner stores it and reapplies it on later pages, and the order of calls remains the owner's responsibility.
- Platforms for audiences in the European Economic Area depend on consent collected before signals are sent. Blocking all platform tags until interaction can stop the platform from verifying consent and lose data; consent-aware signalling is the alternative to a blanket block. After launch, verify that visits are recorded and the consent state is consistent across tags.
- Event tracking that identifies a person needs a legal basis; event parameters carry no personally identifiable data. Visitor tracking data is personal data, so sending it respects consent and privacy law.
- Session-recording tools capture interactions: they need default masking of sensitive content, a consent signal where the law requires it, and no use on sites aimed at minors.
- Consent must be handled before any personal data is sent to a platform, whatever the technology.

**Moves (common practice).** Test that a refused session sends no marketing events; keep a record of consent choices; keep personal data out of parameters and URLs.

**Evidence.** platform-statement and practitioner for mechanics; primary-source for the legal premise.

**Trade-off.** Strict consent-filtering loses measurement data; looser setups gain data and risk breach.

**Does not hold when.** Data stays outside the consent rules, such as strictly technical processing.

Verify the current text before relying on this section.

## 4.4 Ad targeting and audience uploads

**Principle.** Uploading people's emails to an ad platform for matching, or targeting on sensitive attributes, are data-protection decisions, not only marketing ones.

**How it works.**
- Platform policy bars targeting on sensitive personal data (political opinions, health, union membership, income) and discrimination on age, gender, disability, religion, ethnicity or sexual orientation. Audiences built from role, sector, company and declared professional attributes sit within it, checked against current policy.
- A list upload needs a documented legal basis and consent with the client's privacy adviser involved; data people gave for that purpose is preferred; some regions restrict matching to members who have consented.
- Ad platform policies restrict certain categories (alcohol, dating, medicines, financial services, crypto need authorisation); restricted categories also follow national law. A landing page is expected to match what the ad promises and the displayed domain.

**Evidence.** platform-statement and primary-source.

**Trade-off.** Narrow, role-based targeting reduces risk and reach.

**Does not hold when.** A route needing no personal list is used.

Verify the current text before relying on this section.

## 4.5 Retargeting, default consent state and digital-services ad rules

**Principle.** A retargeting pixel is a cookie-based tool, so it follows the consent mechanism; EU digital-services rules add labelling, dark-pattern and targeting limits for ads.

**How it works.**
- Retargeting stores a cookie in the browser so that ads can reach the same user elsewhere. Under EU ePrivacy rules, as implemented in Italy, cookie use generally needs prior opt-in, so pixels and audience lists are tied to the consent mechanism: the pixel loads after consent and users who refused are excluded from audiences.
- In a tag platform the default consent state is set on every page before any configuration or event, then updated when the visitor interacts with the banner; the site stores the choice because the platform does not. If analytics storage is denied, only measurement without cookies is possible, through URL passthrough. The difference between basic and advanced consent modes was not checked in the source; banner, legal basis and configuration belong to the site owner with a legal adviser.
- EU digital-services rules require ads to be clearly labelled, prohibit dark patterns, and prohibit targeted advertising to minors and based on sensitive data.
- Sending tracking data about visitors respects consent and privacy law; consent is set before tracking fires and the choices are documented. Whatever the technology (tags, server-side events, hashed audience data), consent comes before personal data is sent.
- Advertising rules also require that claims can be documented, that an ad does not imply personal attributes of the viewer (for example asking whether the viewer has a condition), that restricted categories (alcohol, finance, health, politics, crypto) have the required approvals, and that the landing page delivers the promise. Prohibited content includes weapons, drugs, scams and deceptive claims. The platform policy text was not read in full.

**Risk.** Firing measurement tags or loading a pixel before consent. Safer alternative: a default state first, then an update on the visitor's choice, with the pixel behind consent.

**Evidence.** primary-source for the regulation; platform-statement for tag mechanics; general for the ad-review list.

**Trade-off.** Consent-gated pixels shrink audiences and reduce exposure.

**Does not hold when.** Only strictly technical processing takes place.

Verify the current text of the rules and of the platform's policies before relying on this section.
