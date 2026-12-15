# Chapter 21: Reading Funnels — Steps, Chains & Measurement

How to read a funnel as a measurement model: where people are lost, how funnels chain and network, what to analyse before designing one, and how stage and channel metrics, codes and visibility are judged. Chapter 11 assigns roles to channels and chapter 16 covers funnel economics; page and ad execution is in `conversion-and-paid-growth`, tracking set-up in the analytics skills.

## 21.1 A funnel is a model, not how people behave
**Principle**: a funnel is a simplified map of steps toward a goal (awareness, interest, desire, action), not a literal sequence of how people decide. People move back and forth, enter and leave at any stage, and compare options outside your site.
**How it works**: use the model to organise work and to measure passage from one step to the next; read paths and cohorts alongside the linear view to see actual behaviour. B2B funnels usually have more stages, and one message per stage is a simplification. Match each channel to the stage it serves and decide which channel to judge at which stage, rather than judging every channel by the final sale: video and broad content serve awareness, retargeting and email push toward action.
**Moves**: define entry and exit criteria for each stage and one owner for the handover from marketing to sales; measure revenue rather than clicks; cover several stages with different messages (cold audiences get introductory content, people who engaged get answers to their doubts, people close to buying get a clear offer).
**Evidence**: general; no open source fixes a single budget split across stages, so the division is a planning aid. An agency guide offers an indicative split by stage to adjust on the first 30 days of data (practitioner); peak periods raise ad costs.
**Trade-off**: the simple model hides loops and repeat visits.
**Does not hold when**: the purchase is a single-step impulse.

## 21.2 Read one step at a time
**Principle**: a funnel is a sequence of steps with one action per step and each step loses people; performance is understood by reading the steps one at a time, not by judging the page as a whole.
**How it works**: map every step from first contact to the goal, measure the share lost between consecutive steps and work first on the step with the largest loss. Compare each step's rate with the previous step's, not with the overall average. A change is judged by whether conversion improves at that step. Say what is not known until it is measured. Cold traffic is measured by cost per useful visit, warm by cost per lead (lead magnet or retargeting), hot by cost per appointment or customer (demo, consultation or quote); do not focus only on the bottom, because prospects who know you little still compare options.
**Moves**: check the quality of tracking for purchases (value, currency and a transaction identifier) before trusting any rate; work from the step with the largest loss, not from the page you like least.
**Evidence**: general; works only if steps are tracked consistently.
**Trade-off**: step rates on small volumes are noisy.
**Does not hold when**: traffic is too low to read any step; use a qualitative test.

## 21.3 Chains and networks of funnels
**Principle**: a chain of funnels, where the exit of one is the entry of the next (lead magnet, entry product, main product, referral), is measured link by link. A business with several products runs a network of funnels, not one pipe.
**How it works**: measure each link separately with consistent event and variable names, and fix the weakest link before lengthening the chain. A long chain should be split into separate analyses; limits on steps in an analytics view are tool rules and change. For several products, each needs its own entry point and each entry leads to natural next steps: pick the entry product that is easiest to buy, map the next product reachable from each step, measure the entry step by cost per first order and later steps by return rate.
**Moves**: keep data consistent across links; write the next step for every product.
**Evidence**: platform-statement for the limits of analysis views (re-check the current documentation); the network example is illustrative and untested.
**Trade-off**: more links mean more places to lose people (ch16.1).
**Does not hold when**: there is one product and one step.

## 21.4 Analyse the business before designing the funnel
**Principle**: analysing a business before building a funnel is a repeatable grid, not a one-off judgement. It starts from the offer and the customer (who buys, why, after which doubts) and reads the real path from data, not from assumptions.
**How it works**: the grid covers the offer and the customer, the real path with loss points, the friction, what happens after the first purchase (cross-sell, free-shipping thresholds, returns) and the list with its automations. A quick diagnosis follows an order: the offer (who buys, why, at what margin), the channel numbers (traffic, conversion, average order value, acquisition cost), the purchase path and reputation, then one or two priorities. Separate product, offer and traffic problems before changing creatives. Ask for the last 90 days of data and compare with the same period of the previous year.
**Moves**: for each area write one hypothesis, one metric and one priority; close with a page of three priorities, each with a testable hypothesis and the sample it needs; where a fact is missing write "not known" and collect it before acting. Produce the priority list with impact, effort and risk, each tied to a metric.
**Evidence**: general; no figures are implied.
**Trade-off**: analysis delays action.
**Does not hold when**: the business is new and has no data; then design a minimum funnel (ch16.6).

## 21.5 One KPI per stage and per channel
**Principle**: each funnel stage has its own KPI, and each channel its own cost, role and measure; judge each on its own.
**How it works**: new visitors serve awareness, newsletter or content sign-ups consideration, trial or purchase sign-ups conversion; check that each level's KPI feeds the one below. Judge organic search on sessions and conversions over time, paid advertising on acquisition cost, email on opens and conversions per send (opens are unreliable; prefer clicks and conversions). Campaigns need planning for every stage of the buying path because last-click attribution undervalues the upper stages: problem-led material for cold audiences, demonstrations and testimonials for the middle, the offer with proof for ready buyers. Connecting marketing actions to results lets budget move toward what works: compare what the customer declares with what the site records (arrivals per campaign, pages viewed, form completions).
**Moves**: tag paid and email links with one convention.
**Evidence**: vendor-benchmark for the example KPIs; general for the rest; typical pairings, not benchmarks.
**Trade-off**: more KPIs mean more reporting.
**Does not hold when**: a stage is not used (no middle in an impulse buy).
**Risk**: untagged or mis-tagged traffic lands in generic groups (direct, unassigned) and distorts the comparison. Safe alternative: one tagging convention for every paid and email link.

## 21.6 Used codes are not caused sales
**Principle**: orders that used a code are not the same as orders the code caused. Promotion and coupon reports show activity per code, not the effect of the promotion.
**How it works**: a code shown to every visitor may be used by buyers who would have purchased anyway. Separate attribution (who used the code) from incrementality (who would not have bought without it) using a comparison period or group. Before calling a code effective compare overall sales in promotion and non-promotion periods, or segment the results by region.
**Moves**: design the comparison before the promotion; compare with the same period last year when the calendar matters (ch13.5).
**Evidence**: platform-statement for the report guidance (legacy reports; check the current documentation); the distinction is conceptual.
**Trade-off**: control groups cost volume.
**Does not hold when**: the promotion reaches everyone and there is no baseline; say the effect is unmeasured.

## 21.7 Funnel versus flywheel, and the channel map
**Principle**: a funnel is linear and stops at the sale; a flywheel is circular, with satisfied customers becoming promoters who bring in new business. A channel map orders the ways a customer can arrive.
**How it works**: use the funnel to diagnose single processes and the flywheel (attract, engage, delight) to plan the post-purchase stage. The flywheel is a conceptual model from a vendor, a framework and not a measured result. Build the channel map with columns for discovery (search, social, referral, marketplace, offline), conversion (site, email, chat) and loyalty (email, community); record for each channel its cost, the time it takes and how much you control it (paid versus organic).
**Moves**: do not quote referral conversion figures from secondary sources.
**Evidence**: platform-statement for the flywheel; general for the map.
**Trade-off**: a circular picture hides the sales cost.
**Does not hold when**: there is no post-purchase relationship.

## 21.8 Visibility, memory and the controlled test
**Principle**: define what visibility means before buying it (people reached in a territory, video views, sign-ups); optimising for engagement buys the cheapest attention, which often comes with little intent. Advertising works on two layers: building memory (broad reach, emotional recognisable message) and capturing demand (intent, offer, call to action), each measured differently.
**How it works**: choose the metric and a precise geographic or interest audience, keep one idea per ad, and control frequency. Prepare retargeting of the people who engaged for when there is an offer to make (an email list, a group, an event). Plan an upstream brand layer whose audience is later retargeted by the capture layer and compare cost per conversion with and without the upstream layer in a controlled test.
**Moves**: do not read views as a sales result; keep the controlled test small.
**Evidence**: practitioner; the experiment is a single practitioner's proposal, not proof, and no figures were verified.
**Trade-off**: tests need time and budget.
**Does not hold when**: demand is already captured and the brand known (ch11.1).

## Connects To
- **Ch10**: objective chain. **Ch11**: roles and angles per stage. **Ch14.5**: budget split brand versus activation. **Ch16**: funnel economics and retention.
- `conversion-and-paid-growth` for pages, ads and attribution detail; `customer-research-and-journey` for the path read from customers.
