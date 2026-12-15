# Digital Analytics and Tracking: Cheatsheet

Platform limits, defaults and score scales are dated snapshots (2026-12-04): re-check. Business records override platform figures.

## Before Reading Any Number
| Check | Action |
|---|---|
| Decision | What would change if the number moved? |
| Denominator | Users or sessions? Delivered or sent? Enrolled or started? |
| Comparison | Previous period, same period last year, segment |
| Missing vs zero | Show "not available", never 0 |
| Estimate | Write "about"; sampled or threshold-hidden data is approximate |
| Recent days | Last day or two may still change |

## Order of Work for a New Tracking Setup
Question and KPIs -> event and parameter plan -> one container, data layer first -> tags with one purpose -> preview -> publish with note -> live check from a second device -> test order or test lead -> reconcile with business records -> log the change.

## Audit Order
Key events -> consent -> data layer -> deduplication -> reconciliation with business records. Work backwards from what the platform shows: did the tag fire, did the data layer hold the data, was consent granted.

## When Two Numbers Disagree
1. Same period, time zone, currency, filter, surface?
2. Same attribution model and window?
3. Duplicate sends (reload, two senders, browser plus server without shared ID)?
4. Consent or blockers removing events?
5. Processing delay or sampling?
6. Stable gap = structural; fluctuating gap tied to a page, device or release = implementation.

## Formulas (arithmetic only)
| Item | Formula |
|---|---|
| Conversion rate | conversions / users (or sessions); state which |
| Activation rate | users completing key action / new users, per cohort, with time window |
| Churn | customers lost / customers at start of period |
| Lifetime (simple) | 1 / churn rate (assumes constant churn) |
| Subscription LTV | monthly revenue x gross margin / monthly churn |
| Referral CAC | total programme cost / customers acquired via referral |
| NPS | share 9-10 minus share 0-6 |
| Group ratio | sum numerators / sum denominators, never mean of row ratios |

## Tagging Rules
| Rule | Why |
|---|---|
| One container, one sender per event | Duplicates double data |
| Push to the data layer, never assign | Assignment drops earlier events |
| Anchor every regular expression | Unanchored matches anywhere |
| Unique transaction ID per order | Dedup of reloads and double paths |
| Same event name and ID on browser and server | Platform dedup |
| Send step names, not form contents | Personal data |
| Currency with every value | Values without currency are ambiguous |
| Tag only external campaign links | Internal tags overwrite attribution |

## Channel Hygiene
Source, medium, campaign on every external link; one lowercase style; shared sheet of approved values; open the link as a user would and check the real-time source and medium.

## Credit vs Cause
Platform attribution describes credited conversions. A holdout (campaign off in some areas) tests cause. Declare the judging method before launch.

## Reports
Objective -> few indicators with comparison -> what happened and why (hypotheses labelled) -> next actions -> risks -> limits stated. Numbers from the source, commentary from the assistant, a person checks the key figures.

## Regulated Items (Italy/EU, verify the current text)
Consent default before tags, updates on choice, remembered choice; server-side does not remove consent; hashing is not anonymisation; retention and access are governance decisions.

## Attribution and Paid Measurement
| Check | Rule |
|---|---|
| Model and window | Same model and same window before comparing; log any change; windows overlap, never add them |
| View-through | Read apart from click-based; check with click-only or a holdout |
| Recent days | Under-reported by lag; trend on periods closed at least a week |
| Blended ratio (MER) | Total revenue / total marketing spend; fix scope (gross or net, media only or all costs) |
| Channel ROAS vs MER | Channel ROAS for campaign decisions, MER for the trend; the gap is information |
| Retargeting, brand search | Best platform ROAS, often least incremental: test with a holdout or pause |
| Prospecting | Judge on cost per new customer against customer value, not last-click ROAS |
| Reference source | One per decision: platform for in-channel, CRM or store for budget, experiment for cause |
| Primary conversion | Only real business results; intermediate steps secondary; one primary per outcome |
| Dedup | Same name and same event ID on both paths, within the platform window (re-check) |
| Redirects | Check the click identifier survives; imports can lag up to a day |
| Click-to-visit | Landing-page views / link clicks, against your own history |
| Drop diagnosis | Data, then channel, then funnel phase, then page and offer; one change at a time |
| Break-even ROAS | 1 / contribution margin; target with profit kept = 1 / (margin - profit kept) |
| Cohorts | Equal periods, months since first purchase; payback month = curve crosses acquisition cost |

## Social and Creator Measurement
- Pick one reach, one interaction, one outcome metric; declare the engagement formula and keep it.
- Video: watch time and completion, then source, then shares and comments; retention curve shows the first strong drop.
- Falling click-through while impressions grow may mean new audience, not a worse thumbnail.
- Creators: unique link plus landing page before launch; codes are one signal; several horizons (short and long); define return and investment before ROI.
- Dashboard: five to eight indicators tied to objectives, plus what will be done differently.

## Store, Email, Event and Test Rules
| Item | Rule |
|---|---|
| Revenue | sessions x conversion rate x average order value; trace a drop to one lever |
| Average order value | gross sales minus discounts, divided by orders; read beside the median; state tax and shipping basis |
| Acquisition cost | total sales and marketing cost / new customers; say whether all spend or ads only |
| Landing page signal | one signal (thank-you page or submission event), fires once, test failed and refused-consent paths |
| Purchase event | transaction ID, value, currency, items; refund points to the same ID; test order before launch |
| One pixel source | app or hand-added, never both; check theme and active pixels |
| Funnel | one step, one event; fix the step where the rate collapses; counts show where, not why |
| Promotion | compare with a normal period, new versus returning, margin after costs, weeks after; uplift is an estimate |
| Email tests | clicks or revenue per recipient, not opens; control group excluded from sends |
| UTM | source, medium, campaign always; content per link; lowercase; approved sheet |
| A/B test | fix minimum effect, sample size (n about 16 p(1-p) / delta squared per group) and duration first; no peeking |
| Heatmap | one question per page; split by device; finding is a hypothesis |
| Event | indicators, sources, owners before the event; survey scheduled in advance; return = (revenue - cost) / cost |
| PR | outcomes over clippings; fixed competitor set; referral traffic first; no equivalent advertising value as headline |
| Brand | separate indicators, same question and sample each wave; exposed versus unexposed is association |
| Attention | noticed, linked, remembered: three measures; unverified "neuro" claims need method, sample, control |
| Report | question first, business impact first, conclusion in the chart title, one decision at the end |
| Search index | relative 0 to 100: shape, not volume |

## Regulated Items, Consent Testing (Italy/EU, verify the current text)
Test consent by network requests before click, after refusal and after acceptance, with caching on, and test accept-all and reject-all in the tag manager preview; load order: default state, consent solution, then tags (see also the consent default line in the privacy section above); a shared customer identifier is personal data. Pass consent to ad tags with defaults and updates instead of blocking them; hashing is not a legal basis; no ad tag on sensitive pages; creator and customer data location and access.

## KPI, CRM, Product and Test Rules
| Item | Rule |
|---|---|
| KPI test | goal, influenceable, reliable data, leading or lagging; no decision change = vanity |
| North star | one per product, tied to customer value, three to five inputs, reviewed with the strategy |
| Leading indicator | always paired with a quality measure; target on a count invites gaming |
| Monitoring vs analysis | five or six indicators checked at a fixed rhythm; thresholds open a question-driven analysis |
| Every number | question, threshold, action, owner; else it leaves the report |
| Analysis type | trend over time, funnel for loss, path for before-buying, segments or cohorts for groups |
| Drop | visits or rate first, then channel and device; averages hide segments |
| Stage indicators | one volume, one conversion, one speed; rates from a deal table with sample size |
| Channel cost | cost per customer not per lead, full cost incl. founder time; same stage vocabulary |
| Retention | same period as churn, new customers excluded; "active" defined in writing |
| CRM report | five to seven numbers, one owner each, live fields, one weekly send |
| Campaign effect | treated minus random control; base is all recipients reached |
| Lifetime value | net profit or margin, state the horizon; back-check predicted groups after months |
| Fit survey | returning users only, threshold fuzzy, repeat on a new cohort |
| Smoke test | thresholds first; read ad, page, offer; sign-up is not purchase |
| Churn rule | back-test on last year, named owner for the weekly list |
| Trigger order | consent init, init, page view, DOM ready, window loaded; payload check beyond preview |
| Store push | one action per hit, same spelling, currency always, one ecommerce model, reconcile 5 to 10 orders |
| Test hygiene | planned split vs actual split, 302 for URL tests, pre-chosen segments |

## Regulated Items, CRM and Survey Data (Italy/EU, verify the current text)
CRM and survey data are personal data (legal basis, notice, retention); outcomes sent back to ad platforms need consent and hashing is not a legal basis.

## Final Additions: Signals, Models, Data Strategy and Platform Change
| Item | Rule |
|---|---|
| Cart event | Fire on the confirmed change; quantity is the amount changed, only the items involved |
| Checkout step | Payment and shipping method are options of the step; refund is its own event with the same transaction ID |
| Value rule | Decide whether shipping and tax are in value; same rule for every event; check units and currency on a test order |
| Lead path | Named event per step, one key event per objective with a value; no catch-all trigger |
| Offline event | Linked by an identifier sent from the server; additional to website tracking |
| Automated bidding | Optimises the signal it gets: verify the value event before spend, one to two conversion cycles after a value change |
| Imported conversions | Credited to the click date: recent days look poor until the delay is measured |
| Low volume | Judge in blocks of a few days against break-even; watch CTR of the best ad as an early warning |
| Attribution families | Single-source, fractional, algorithmic; Shapley shares credit, does not measure cause |
| Mix model | Adstock plus saturation, calibrated by experiments; weak on new products; roles: attribution daily, experiment causal, model strategic |
| Untracked share | (own sales - tracked sales) / own sales, rough, assumes similar buyers |
| Platform retirement | Export before cut-off, rebuild goals as key events, keep old tag until the new one works |
| Search analysis | Split brand, find low-CTR pages and middling positions, cross with indexing, report cause as hypothesis |
| Competing pages | Two pages for one query: confirm before merging |
| Video review | Weekly top by watch time, follower gain, shares; compare hits with similar misses; one variable |
| Email and SMS frequency | Clicks and unsubscribes per recipient; SMS opens are vanity |
| Audience figures | Write source, metric and period; never compare across platforms |
| Data strategy | Decision first; owner per discipline; name the analysis type; count comparisons; one plan row per initiative |
| Assistant on exports | Test on a reported period; ask permission before uploading client data |

## Late Additions: Parameters, Checkout, Forms, Models, LTV
| Item | Rule |
|---|---|
| Ad traffic by click parameter | Anchor the pattern; "contains" and exact behave differently; test a URL in preview; check which value is kept when automatic and manual tagging both run |
| Checkout step numbers | Fix before tracking, include optional and guest steps; history is not recalculated when they change |
| Platform form vs landing page | Instant form: conversion stays in the platform; landing page: send conversion events; optimise by where it is recorded |
| Mix model inputs | Sales series, spend per channel, promotions, price, distribution, external factors; adstock and saturation curve per channel |
| Generalising lift | Randomised tests on sampled tactics train a lift model; check it on new tests before use |
| LTV curve | By first source or launch week; stable identifier needed, cleared cookies inflate users |
| Consent order (verify the current text) | Merged into "Regulated Items, Consent Testing" above |

## Regulated Items, Cookies and Server-Side (Italy/EU, verify the current text)
A user in reports is a browser-and-device label; browser policy and device permissions change, so no plan rests on one mechanism; server-side forwarding still checks consent at every step; hashed identifiers only with a lawful basis; exports of user-level data follow retention rules; external data for targeting is constrained.
