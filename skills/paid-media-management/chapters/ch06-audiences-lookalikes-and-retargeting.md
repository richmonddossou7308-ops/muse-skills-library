# Chapter 6: Audiences, Lookalikes, Retargeting and Catalogue Ads

## Purpose
How to choose and build audiences: broad, custom from own data, lookalike, retargeting tiers and catalogue-driven ads. Using customer data for ads is a regulated topic: statements about consent and data protection are dated theory for Italy/EU, snapshot 2026-12-04; verify the current text.

## 6.1 Broad first, signals second
- **Principle:** Delivery works better with large audiences because a bigger pool gives the auction more chances to deliver, observe and optimise. With a limited budget, start with one broad audience and use lookalike or interest audiences as a signal rather than as the main structure.
- **How it works:** Targeting comes in four kinds: broad attributes (demographics, interests, behaviours), custom audiences built from your own data, lookalike audiences built from a source list, and platform-chosen audiences. The most useful audience information is your own data on who actually bought; it beats generic profiles. Insight tools help choose targets without proving them.
- **Moves:** Use automated broad targeting and put the effort into creative; give each group several distinct concepts. Build lookalikes from high-value customers only as a secondary test. Another route is to start closest to the business (remarketing to visitors, lookalikes of customers) and widen after results are clear, one change at a time.
- **Evidence:** platform-statement (broad pool), practitioner (single-account direction).
- **Trade-off:** Broad targeting depends on creative to do the selecting.
- **Does not hold when:** Sensitive categories limit targeting to predefined audiences; check current platform policy. Narrow targeting can also help in some B2B sectors.

## 6.2 Seed quality beats seed size
- **Principle:** A lookalike audience finds users similar to a seed group. Its quality depends more on how coherent the seed is than on its size. A modelled lookalike is only as good as the seed it learns from; a small or device-ID seed produces weak matches.
- **How it works:** A seed built from all buyers mixes discounted and refunded customers into one average profile. Some platforms offer value-based lookalikes, weighting each seed customer by value and requiring a minimum seed size (one platform documents 100 people; re-check).
- **Moves:** Build the seed from the best customers by explicit rules of your own (revenue rank, repeat purchases, refunds), keep it coherent (for example customers with at least three orders), run it on a limited budget and compare acquisition cost and 30-day lifetime value against a generic audience. Refresh the seed regularly; widen only if retention holds. Judging only by return on the first purchase can hide customers who come back later. Plan the segment and its lifetime value first, exclude existing customers from acquisition campaigns, send different messages to at-risk customers, and pass customer value when the tool allows it.
- **Evidence:** platform-statement (value-based minimum), general, practitioner (thresholds are single-source hypotheses and are not given here).
- **Trade-off:** A tight seed lowers reach.
- **Does not hold when:** Seeds are too small to meet a platform minimum.
- **Risk:** Lookalike tools have raised privacy and discrimination concerns; check platform policy and the legal text before targeting on sensitive characteristics. Verify the current text.

## 6.3 Own-data audiences and the effective audience
- **Principle:** Custom audiences come from your own data: interactions, site visitors, page and product views, cart and checkout actions, and customer lists matched to profiles. Your own customer and visitor lists are the strongest audience signal.
- **How it works:** A list can look large and still reach almost no one: the effective audience is what remains after matching and location filters. Segments in analytics are retroactive views of a period, while audiences update membership over time, so counts differ; audiences only add users from creation and need time to fill. Membership duration should match the purchase cycle.
- **Moves:** Verify the tracking pixel and events fire; build audiences by level with different windows, exclude lower levels from higher ones, and name each with its source and days. Check the maximum retention window in your own account. After a mobile privacy change reduced tracking, rely more on platform engagement sources, longer windows and owned data, and retarget all site visitors rather than specific pages. For B2B build from customer lists and site visitors first, then similar audiences, then job-role or sector targeting; on professional networks audience selection uses declared profile data (company, sector, size, function, seniority); target decision-maker and influencer roles first, then add sector and size, since each filter narrows reach and raises cost. Broad audiences with role-specific creative let the right people self-select. Audience expansion suits top-of-funnel goals and may not combine with modelled audiences.
- **Evidence:** platform-statement, vendor-benchmark (tiering guide).
- **Trade-off:** More filters, more relevance, less reach.
- **Does not hold when:** The list is too small to reach the platform minimum; widen it.
- **Sources disagree:** Developer documentation lists website-audience retention of 1 to 180 days, while a platform FAQ mentions 365; verify in the account.
- **Risk:** Sharing behaviour-based audiences or customer segments with an ad platform without a valid consent basis. Confirm consent conditions first; verify the current text.

## 6.4 Retargeting in tiers
- **Principle:** Retargeting works in tiers by depth of engagement (interacted with social content, site visitors, viewers of content, cart or checkout), with exclusions so each segment's contribution can be seen. It picks up existing interest, so the message must move one step forward.
- **How it works:** Use one ad set per retargeting segment, excluding lower-funnel audiences and recent buyers; avoid two campaigns targeting the same people, since they bid against each other. Retargeting creative answers the specific reason a person did not buy (price, shipping and returns, trust, a belief, product detail), not a generic abandoned-cart message. Show low-funnel audiences a dynamic catalogue; use informational video for people not yet at the product.
- **Moves:** Monitor frequency per segment and cap it per stage; size retargeting by the traffic prospecting supplies; start each segment moderate and adjust by purchases and frequency. Audience windows differ by source (one guide suggests long windows for visitors, others 7 to 10 days for fast categories): treat as preference and test. Validate objection mapping with holdouts or tests.
- **Evidence:** vendor-benchmark, practitioner.
- **Trade-off:** Fine tiers give legibility and demand traffic volume.
- **Does not hold when:** Traffic is too low to fill tiers; use one retargeting audience.
- **Risk:** Bottom-funnel return partly captures buyers who would have bought anyway (ch01, ch03.5); check total revenue.

## 6.5 Catalogue and dynamic ads
- **Principle:** Dynamic catalogue ads are generated from a product catalogue: the advertiser chooses which products show and to whom, the platform assembles each ad. Quality depends on the feed. They show a product the person already looked at but do not explain why to buy, so pair them with proof-based creative.
- **How it works:** Product IDs in the events must match the catalogue feed, or the catalogue will not fill. Group a catalogue by category or margin and promote each set separately; use a template showing price and offer and clean product images; keep a single catalogue with complete data. Audiences include viewers and cart adders and exclude buyers, each event with its own window (shortest for carts).
- **Moves:** Check ID matching before launch. Add video or static ads carrying social proof or a demonstration; compare both on downstream steps, not clicks. Prepare product data before adding catalogue campaigns.
- **Evidence:** platform-statement (structure), practitioner (pairing).
- **Trade-off:** Feed maintenance is ongoing work.
- **Does not hold when:** The business has no stable product catalogue.

## 6.6 Segment families, observation and expansion
- **Principle:** Audience segments fall into a few families (interests, in-market, detailed demographics, own data) and work differently in search and display; which families fit which campaign type is documented by platforms and changes. Start in observation mode to see how each segment performs before narrowing bids or targeting.
- **How it works:** Platform documentation states audience data refreshes weekly and search data arrives with a delay of one to two weeks; sensitive categories are not used for personalisation (snapshot 2026-12-04). Build visitor and customer lists and use them for exclusions, such as keeping recent buyers out of acquisition bidding. Do not raise a bid for a segment with no real correlation with conversions. Audience expansion shows ads to accounts with similar attributes, suits top-of-funnel goals, may be on by default and cannot combine with modelled audiences; reports include both groups, so compare cost per qualified lead. Wider audiences and repeated creative both lose quality over time: renew copy and offer before cost climbs.
- **Moves:** Design remarketing by deciding who is reached, with which message and for how long: abandoned carts, product visitors, customers for upsell. Move the message one step forward (a video viewer gets the resource, an abandoned form gets a reminder or testimonial, a pricing visitor a demo offer). Split by recency (30 versus 90 days) and exclude converters. Seed modelled audiences with qualified leads or buyers from the CRM, not every visitor. If an audience is below the platform minimum, combine segments, widen the source or use role-based targeting.
- **Evidence:** platform-statement, general.
- **Trade-off:** Observation delays narrowing.
- **Does not hold when:** The platform does not offer observation for the campaign type.
- **Risk:** A customer list shared without a consent basis (see 6.3; verify the current text).

## 6.7 Funnel-stage messages and retargeting windows
- **Principle:** Ads work in layers: cold audiences see content that explains the problem, people who engaged form a warm audience, and only the warm audience sees the offer. Creative matches the stage: problem-focused video or user content at the top, proof and comparison in the middle, catalogue and offer at the bottom.
- **How it works:** Middle-of-funnel ads answer usual objections (price, shipping and returns, quality): a first-purchase incentive, free shipping and easy returns, reviews and material detail; people who never reached the product page get informational video or an FAQ. Bottom-of-funnel audiences (cart, checkout) show the viewed products and cost less per purchase. Dated platform-guide windows, to treat as starting points: about 14 days for site content and about 90 days for social engagement; about 7 days for cart and checkout intent; video viewers by share watched (25, 50, 75 percent), site visitors at 30, 60 and 180 days, cart abandoners at 7, 30 and 60 days. Other sources give different windows (see 6.4).
- **Moves:** Judge each stage on its own metric: cost per new qualified visitor at the top, cost per add-to-cart and return visits in the middle, cost per purchase at the bottom. Read metrics per traffic source, not the average, and check traffic quality before blaming the page: a healthy click rate on broad audiences can bring curious people rather than buyers. Show social proof to cold audiences; give cart abandoners a reason to return only if the offer fits margin. Compare total and attributed revenue, exclude recent buyers, cap frequency, keep catalogue stock and prices in sync with the site and remove sold-out products. Server-side events alongside the pixel are described as lowering cost per result (platform-statement).
- **Evidence:** platform-statement (windows, data hygiene), general, practitioner (creative by stage). A truthful demonstration is preferred over before-and-after claims, which can mislead and break ad policy.
- **Trade-off:** More tiers need more traffic.
- **Does not hold when:** Traffic is too low to fill tiers (6.4).
- **Risk:** Retargeting claims sales that would have come anyway. Safe alternative: total-revenue reference, recent buyers excluded, frequency capped.

## 6.8 Audience size and targeting under signal loss
- **Principle:** Delivery works better with large audiences. A platform states audiences of roughly two to ten million work well and interest targeting is advised only from about two million (dated, re-check); begin with broad targeting by location and age and add interests only when the pool is large.
- **How it works:** Behavioural targeting builds profiles from browsing, search and purchase history through cookies and beacons; alternatives are search and remarketing, interest and geographic social targeting, contextual targeting and socio-demographic targeting. As third-party signals shrink, platforms depend on consented first-party data and server-side events, and results should be read through experiments rather than attributed conversions alone. Automatic expansion of detailed targeting can be switched on or off; check the current default. Customer segments built from purchase behaviour can be uploaded to reach similar people only with the consent that data-protection rules require; measure acquisition cost against a control group.
- **Moves:** Broad for cold prospecting, custom audiences for people already engaged, lookalikes seeded from real customers. A comparison of one broad group with role-naming creative against one targeted by job title or lists, equal budget, judged on cost per qualified lead after enough events, fits B2B tests.
- **Evidence:** platform-statement (sizes), general (taxonomy; older effectiveness studies are dated).
- **Sources disagree:** One commentator says a broad audience with the right objective usually beats stacked interests; another reports broad targeting bringing many non-decision-makers. Results differ by sector and region.
- **Does not hold when:** Sensitive categories restrict targeting; check policy. Consent and data protection are regulated: dated theory for Italy/EU, snapshot 2026-12-04; verify the current text.

## 6.9 Window length follows the purchase cycle
- **Principle:** Tiers, exclusions and stage windows are in 6.4 and 6.7. One addition: the window of each tier follows how long the product takes to decide, so that each segment's results stay separately readable.
- **Moves:** Build the longest windows from social engagement and site visits, medium windows from content views and the shortest from cart or checkout starts. Lengthen the windows for expensive products and shorten them for impulse purchases. Exclude people who moved further down the funnel from every higher segment.
- **Evidence:** vendor-benchmark (a commercial guide; the lengths are orders of magnitude, not platform limits).
- **Does not hold when:** Traffic is too low to fill tiers (6.4).

## Checklist
1. Broad audience tested before narrow structures.
2. Seed coherent, value-ranked, refreshed; consent basis confirmed.
3. Tiers with exclusions; per-segment frequency watched.
4. Retargeting message answers the specific objection.
5. Feed IDs match event IDs.
