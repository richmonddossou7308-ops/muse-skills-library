# Chapter 5: Account Ownership, Objectives, Optimisation Events and Structure

## Purpose
What to set before the first campaign: who owns what, which result the platform is told to find, and how campaigns, groups and ads are laid out. Interface names change; the logic does not.

## 5.1 Ownership and access are two layers
- **Principle:** Who controls the business assets is decided apart from who runs campaigns on them. Assets should belong to the client: ad accounts and data sources created inside the client's portfolio keep their history, audiences and conversion setup with the client. An account created under the agency's own portfolio can leave with the agency.
- **How it works:** Share selected assets with the agency as partner access; grant each person the least access they need (a business-level role plus task-level permissions); dataset permissions can be split (analyse, upload, advertise, edit). Set the basics correctly from the start: real business data, currency and time zone, a second administrator so access is never lost.
- **Moves:** Connect pages through the portfolio rather than from the page. When an engagement ends, revoke the partner link first, then individual users. Audit people, partners, accounts and datasets each quarter. Check whether the client's two-factor authentication could silently block the agency.
- **Evidence:** platform-statement (layers and permissions), practitioner (agency guidance; reports of agencies keeping accounts or cutting data).
- **Trade-off:** Client ownership shifts setup effort to the client and the agency depends on the client's cooperation.
- **Does not hold when:** The relationship is a short pilot with no history to protect; still document who owns what.
- **Risk:** Making everyone an administrator, or granting page access from the page. Use least privilege and manage access from the portfolio.

## 5.2 The optimisation event decides who is found
- **Principle:** The platform learns to find people like those who already took the action you optimise for, so optimise for the event closest to the outcome you need. The conversion event is the campaign's real goal: if the default includes cheap actions (adding to cart, starting a form), the campaign finds those.
- **How it works:** Traffic campaigns find people who click, not people who buy. A shallow event (landing-page view) is cheap but can deliver people who never reach the outcome (form, purchase). An app-install campaign that measures only installs finds cheap installs of little value. Lead campaigns collect contacts for long-decision services, and their results depend on the return signal: if the platform is not told which leads became customers, it optimises form fills.
- **Moves:** Keep the sale or the qualified lead as the primary conversion; judge by new customers in the CRM, not only platform reports. Compare the cost of a shallow event with the cost of the real outcome before scaling. When purchases are too rare for learning, optimise for a more frequent event higher in the funnel (adding to cart) and return to purchase when volume allows, checking that it still correlates with sales. When the goal is traffic, optimise for landing-page views rather than raw link clicks. Awareness is for showing a brand to a wide audience and is measured by reach and frequency, not orders; it does not fit a small budget that must sell now. Set conversion tracking before spending (ch10).
- **Evidence:** platform-statement for the mechanism; practitioner for examples. Objective labels and options change.
- **Trade-off:** A deeper event gives better quality but slower learning.
- **Does not hold when:** The explicit goal is to build an audience; declare it and measure the cost of quality interactions, not raw counts.
- **Risk:** Optimising for clicks, traffic or free sign-ups teaches the system to find people who do not buy. Optimise for the purchase event and judge cost per purchase.

## 5.3 Three levels, set in order
- **Principle:** Ad accounts separate the campaign (objective, sometimes budget), the ad set or ad group (audience, placements, schedule, optimisation, bidding) and the ad (creative, destination), so each can change without rebuilding the others. Professional-network platforms add the account level (billing, roles, tracking).
- **How it works:** The objective defines the result you pay for and decides which formats, bidding options and optimisation targets exist. Build in order: objective, budget location, ad group, then the ad. Choose where results are collected and the optimisation event at ad-group level, since that is what the system chases. Attach creative and destination last.
- **Moves:** Keep one objective per campaign. Do not mix cold audiences with retargeting in one group. Before launch, check that objective, format, audience and tracking agree with each other. Check audience size before building the group, since some platforms refuse to save too small an audience.
- **Evidence:** platform-statement.
- **Trade-off:** More levels mean more places to configure incorrectly.
- **Does not hold when:** An automated campaign type merges levels (ch08).

## 5.4 Budget type and bidding control
- **Principle:** The budget type follows the length of the campaign and the value of a result. A daily budget sets an average daily spend; a lifetime budget covers the whole run. Bidding options trade control against spend: automatic maximum delivery lets the platform spend freely, a cost cap sets a ceiling on cost per result, manual bidding gives most control.
- **Moves:** Default automated bidding is lowest cost without a cap; add a cap only once you know the acceptable cost. See ch02.7 and ch08 for budget and bidding strategy.
- **Evidence:** platform-statement.
- **Trade-off:** Caps protect cost and can reduce delivery.
- **Does not hold when:** Volume is below the platform minimum, where a cap starves delivery.

## 5.5 Simple structures that work
- **Principle:** A first structure is one sales campaign optimised for the deepest event that has enough volume, one broad ad group, and a few clearly different creatives. A simple e-commerce structure has three layers: a sales campaign for new buyers, a retargeting layer on traffic already acquired, and a catalogue feeding dynamic ads. A small store can run one prospecting campaign with different creative concepts, one retargeting campaign and a separate test campaign.
- **How it works:** A test campaign keeps new ideas apart from the campaign that scales winners; each test group carries one concept and a fixed budget. Add a dedicated retargeting campaign only when you need to control spend on warm audiences. A simple B2C search account separates brand search, purchase-intent search, product-feed campaigns and retargeting (see ch07). Offers with different economics need different campaigns.
- **Moves:** Load three to five creatives that differ in concept; size the budget on expected cost per result; scale only as data arrives. Avoid traffic or engagement campaigns run only to warm up the tracking pixel. Defer retargeting until traffic is sufficient.
- **Evidence:** general, practitioner, vendor-benchmark for share-of-budget views (see ch02.5).
- **Trade-off:** Simplicity gives learning speed and loses fine control.
- **Does not hold when:** Multiple markets, margins or products require segmentation (ch04.3).
- **Sources disagree:** Retargeting share of budget varies by source (ch02.5); treat as opinion.

## 5.6 Placements and formats
- **Principle:** Whether a placement works is judged by the quality of leads it brings, measured in your own data, not by general opinion. Choose the format from the message and from what you sell: catalogue formats for product ranges, creator or customer content for social proof, lead-generation formats for services; a photo suits one clear offer, video suits sound and movement, carousels several products or a multi-step story, full-screen vertical suits story-style placements and square or 4:5 suits feeds.
- **Moves:** Test placements one at a time and compare downstream outcomes in the CRM; exclude a placement only after measuring it. The same concept needs different formats for different placements; in short vertical full-screen formats, the interface covers part of the frame, so keep text and logos out of that zone. A quick promotion of an existing post offers limited optimisation goals, while a full campaign lets you choose the objective; boost only content that has already worked.
- **Evidence:** platform-statement, practitioner.
- **Trade-off:** Manual placement control reduces the auction's options.
- **Does not hold when:** The brand-safety concern is already documented in your own data.
- **Sources disagree:** Practitioner threads conflict on whether mail-based and short-video placements help; the answer depends on the business.
- **Risk:** Third-party placement networks extend reach beyond the platform; a platform may state that impressions and clicks there are not accredited by third parties; check before relying on them.

## 5.7 New account and inherited account
- **Principle:** On a new account, confirm that the purchase event fires before spending; broken tracking is a common cause of zero sales. Without a pixel or history the platform has no data about your customers. Do not delete an inherited account's history before auditing, because deletion discards learning data and the proof of ads that work.
- **Moves:** New: test events with a test order; start with a few very different creatives and leave them alone for several days; expect time to first sales to vary a lot. Inherited: secure access to pages, pixels, catalogues and accounts; verify that events work; export about ninety days of data by campaign, group and ad (spend, cost per result, ROAS, frequency); then list what not to touch, what to merge (fragmented groups below the volume threshold) and what to test. Record missing data as "not available", not as an assumption. Imported campaigns from another account save rebuilding but still need review.
- **Evidence:** general, practitioner (timing reports contradict each other; treat as experiences).
- **Trade-off:** An audit delays action.
- **Does not hold when:** The account has been compromised or violates policy; secure it first.

## 5.8 Structure follows the business model
- **Principle:** Campaign type should follow the business model, chosen before the budget. High-volume catalogue businesses suit simple automated sales campaigns; high-margin products need stronger creative and longer retargeting windows; service businesses with a sales team need lead campaigns linked to the CRM and enough lead volume. This is a proposal, not a fact.
- **How it works:** The objective defines the result you pay for and the formats, bidding options and optimisation targets available; ask what must happen after the ad (know us: awareness; read: consideration; leave a contact: lead). Before using a qualified lead as the optimisation event, check that the stage collects enough leads: one platform document cites at least 200 a month for that option. Budget and bidding strategy are set per campaign, so offers with different economics need different campaigns; separate brand from non-brand and products with very different margins, use one readable naming convention and keep the campaign count low enough for each to accumulate conversions.
- **Moves:** Declare special categories (such as housing, employment or credit), which carry targeting restrictions. Choose the budget level by purpose (ch04.4). When duplicating an ad, remember the copy is a new post without the original's reactions, comments and shares; keep them by duplicating with the option to show existing engagement or by reusing the existing post by its ID. A shared post is one object: editing its text or link changes it everywhere, so create a new ad to change copy. A duplicated ad set is new and enters learning. Before launch, check that objective, format, audience, tracking and UTM parameters agree and preview on mobile and desktop, since creatives may not be editable after the ad set is completed.
- **Evidence:** platform-statement (objective, lead minimum, special categories), practitioner (duplication, from tool-vendor guides; verify in the interface), general (business-model proposal).
- **Trade-off:** More campaigns give clean economics and thinner data.
- **Does not hold when:** The account is too small to feed more than one campaign (ch04.3).
- **Sources disagree:** When to switch from a plain lead to a qualified-lead event: platform guidance cites 200 leads a month, one practitioner view 20-30 qualified leads a week, another about 50 per ad set a week; neither practitioner figure is a platform number. Whether to start on purchase or add-to-cart: one view says purchase from the start, another says a higher event gives a cleaner learning state but worse buyers; check cost per purchase either way.
- **Risk:** Choosing a traffic objective for a lead campaign and then blaming lead quality. Match the objective to the action needed.

## 5.9 Audience minimum, placements by data and lead forms
- **Principle:** A paid audience must reach a minimum size before a campaign runs, so very narrow targeting may never start. A professional-network guide states an ad set needs at least 300 member accounts and recommends much larger audiences for results (platform-statement, snapshot 2026-12-04; re-check). Each extra criterion narrows further.
- **How it works:** Start placements on automatic: a wider set lets the auction find cheaper impressions and move spend to where conversions happen; the platform advises choosing six or more when selecting manually. Read the breakdown by placement after a learning period and exclude one only when its data is clearly poor (for example unqualified clicks from a third-party network). Where data are thin, run a test that isolates the placement. Practitioner opinions on which placements waste budget conflict; the account decides. Availability depends on objective and format.
- **Moves:** Check the audience estimate before building; if below the minimum, widen by adding titles in the same category. Lead campaigns: short form with number or email verification, connect it to a CRM and feed back which leads converted. App-install campaigns: define the first meaningful use as the tracked event rather than the install alone, and avoid frequent changes while learning. Put objective at campaign level, audience and placement at ad-set level, creative at ad level, and change one level at a time.
- **Evidence:** platform-statement, practitioner (placement opinions).
- **Trade-off:** Automatic placement widens reach and may spend on a surface poor for the brand.
- **Does not hold when:** A brand-safety problem is already documented in your own data.
- **Risk:** Excluding placements on instinct, or restricting them inside a fully automated campaign, can limit delivery. Decide from data after a learning period.

## Checklist
1. Assets owned by the client; least-privilege roles; second administrator.
2. Primary conversion = the sale or qualified lead.
3. Objective -> group -> ad built in order; one objective per campaign.
4. Audience size and tracking checked before launch.
5. Inherited history exported and audited before changes.
