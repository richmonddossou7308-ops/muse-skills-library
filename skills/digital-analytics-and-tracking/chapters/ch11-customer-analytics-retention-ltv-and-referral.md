# Chapter 11: Customer Analytics: Activation, Churn, LTV, Segments and Referral

## Purpose
How to measure what happens after acquisition: activation, retention, churn, lifetime value, segmentation, satisfaction, referral and messaging funnels. Formulas are simplified models and example numbers are arithmetic only. Personal-data handling: chapter 5.

## 11.1 Activation and time to value

**Principle.** Activation rate is the share of new users who reach real value in the product; time to value is the gap between signup and that first value.

**How it works.** Activation rate = users completing the key action divided by new users, tracked per signup cohort, with a time window (without one it cannot be compared). Raising activation from 20 to 30 percent adds as many activated users as a 50 percent rise in signups (30 / 20 = 1.5), usually at lower cost. If users counted as activated retain about like those who are not, the definition is wrong; compare retained and churned users and look for an early action only retained users take. Shorter time to value is associated with better retention by vendor and industry claims, not by controlled results. A completion rate depends on its denominator (enrolled or started): choose, declare and measure by cohort, and pair it with where users drop off.

**Moves.**
- Track activation next to free-to-paid conversion, expansion revenue, net churn and average revenue per user.
- Verify the activation point for each product.

**Evidence.** vendor-benchmark (the 20 to 30 percent range is a vendor average, not a target); general (arithmetic); practitioner.

**Does not hold when.** The product has no clear first value moment; define one before measuring.

## 11.2 Churn, cohorts and what timing says

**Principle.** Churn is the share of customers lost in a period; in a fast-growing base the aggregate rate understates the pattern, so cohorts are needed.

**How it works.** Churn = customers lost / customers at the start (50 lost of 500 is 10 percent). Rotational churn (cancel and resubscribe to get promotions) inflates the count and is separated. Timing points to cause: early exits suggest onboarding or activation, late exits suggest value is not perceived, exits at renewal often point to price; if most leavers completed only two or three actions, treat it as an activation problem. "Not the right time" in exit surveys can hide missed value. Failed payments cause churn users did not choose: measure it apart from product-driven churn, and retry temporary failures within a limited window (platform schedules differ; check yours). With only a few months of data, measure lifetime value at 12 and 24 months by cohort instead of projecting from a churn formula.

**Moves.**
- Split churn by time since signup and by cohort.
- Classify decline types first; retry only temporary failures.

**Evidence.** general (definitions); practitioner (timing patterns, one thread); platform-statement (retry schedule is platform-specific, snapshot 2026-12-04).

**Risk and safe alternative.** Retrying final declines (for example a card reported stolen) wastes attempts and irritates: retry temporary failures only.

**Does not hold when.** Contracts fix the term; churn happens at renewal, not continuously.

## 11.3 Lifetime value

**Principle.** LTV is the net profit a customer brings over the whole relationship, a present value of future cash flows; it looks forward, and uses margin, not revenue.

**How it works.** Subscriptions: average monthly revenue times gross margin, divided by monthly churn (illustration: 100 x 25% / 5% = 500). E-commerce: average order value times purchases per year times years of customer life, times margin. In a simple model expected lifetime is the inverse of churn (25 percent annual churn implies about four years), so segment value is margin times frequency times lifetime, assuming churn stays constant. Using revenue can inflate LTV many times over. LTV is the ceiling of what to pay to acquire a customer.

**Moves.**
- Sort customers by margin, take the top tenth to a fifth, describe what they share (categories, discount use, channel, time to second order), then compute that segment's churn, lifetime and LTV.
- Use margin-based LTV when computing cohort value.

**Evidence.** general.

**Trade-off.** Predictive LTV is more useful and harder; historic LTV is easy and backward-looking.

**Does not hold when.** Churn is not constant or history is short; use cohort values at fixed horizons (11.2).

## 11.4 RFM, segments and early behaviours

**Principle.** RFM describes customers by recency, frequency and monetary value without specialised software; one north-star metric says what to optimise, RFM says where customers are, and predictive LTV says how much each segment is worth.

**How it works.** Score each dimension (for example 1 to 10 or bands such as within 90 days, 91 to 365 days, over 365). Five bands per dimension give 125 segments, ranked and merged when similar. Validate top segments on a different dataset because they can be chance. To find behaviours that separate high from low LTV customers, compare groups and look for early actions; cohorts can be defined by time, behaviour or product version. A behaviour shared by high-value customers may be motivation, not cause: test before investing. Users who adopt an integration are often more committed already, so retention cannot be credited to the integration without comparing within the same signup cohort or testing. A metric tree places the north star at the top and its inputs below, so a move at the top can be read down to the input that changed.

**Moves.**
- Set bands per business; track actionable metrics tied to repeatable actions (sign-ups, checkouts) rather than vanity metrics.
- Treat discoveries as hypotheses; test with a controlled experiment.

**Evidence.** general; practitioner (metric tree).

**Does not hold when.** The customer base is small; segments become anecdotes.

## 11.5 Referral programme measurement

**Principle.** Without solid tracking you cannot know who referred whom, assign rewards or measure the programme.

**How it works.** Attribution options are unique codes, personal links, campaign parameters and cookies, each with limits: codes work where a link cannot be clicked; cookies expire, fail across devices and can be blocked, so they are a complement. For each referral record who invited whom and when, the code or link, the invitee's actions, conversion status and reward. Log invitation sent, opened, sign-up, qualifying purchase; link to the customer profile; keep one source of truth; reconcile sign-ups against rewards at intervals; watch abuse signals (many sign-ups from one device or address). Referral CAC = total programme cost (rewards, software, staff, communication) / customers acquired through referral; compare with LTV: a ratio at or below one loses money, and stronger ratios are read with payback time; count only incremental customers. Example: reward 20 plus management 5 gives CAC 25; LTV 100 gives 4 to 1. Each symptom has a lever: low sharing (placement, motivation), low friend conversion (offer, landing page, fit), high reward cost (narrow incentives and segments). Add a required origin field when a contact is created so any source is recorded, and compare over months.

**Moves.**
- Monitor the flow step by step in the first weeks, find the bottleneck, change one thing at a time, ideally with a control group; set continue, change or stop thresholds in advance.
- Check referred customers with cohorts: do they stay as long as others?

**Evidence.** general (CAC and LTV arithmetic); vendor-benchmark (attribution windows are one vendor's indication and should match the sales cycle); practitioner (vendor guidance, no numeric thresholds).

**Risk and safe alternative.** Reusable public codes drain budget on coupon sites: single-use codes with expiry. Raising the reward on instinct can hide a broken path: test placement, segment, offer and landing page first. Regulated topic (data protection, Italy/EU, snapshot 2026-12-04): processing needs a legal basis and a privacy notice; verify the current text.

**Does not hold when.** Volume is too low for reliable rates; read counts and cases.

## 11.6 Satisfaction scores

**Principle.** The net promoter score is the share of promoters (9 to 10) minus the share of detractors (0 to 6); passives (7 to 8) count in the total but not in the score. A single overall number hides where the problem is.

**Moves.** Compute the score per unit, product, segment or area and read the breakdown before acting on the headline.

**Evidence.** primary-source (method as published by a consultancy, snapshot 2026-12-04).

## 11.7 Messaging and outreach funnels

**Principle.** An acquisition funnel is read stage by stage (contacts, delivered, replies, positive replies, meetings set, meetings held, opportunities), each with its own diagnosis.

**Moves.** See chapter 1 (1.2, 1.5, 1.6) for denominators, diagnosis patterns and outcome KPIs; compare with your own history and change one thing at a time.

**Evidence.** general.

## 11.8 Cohort tables, payback and value per first product

**Principle.** Cohorts are compared over equal periods, otherwise older groups look more valuable only because they had more time to buy; value per first product can differ from what sells most.

**How it works.** Group customers by first-purchase date; build a table with cohorts in rows and months since first purchase in columns, showing cumulative margin per customer; the month when the curve crosses acquisition cost is the payback month; newer cohorts below older ones at the same month signal that audience, offer or product changed. Per product, take customers whose first order contained it and measure cumulative revenue and margin; base LTV is average order value times purchases per year times years, multiplied by gross margin, then compared with acquisition cost on margin, not revenue; frequency and loyalty can count more than order value. Platform guidance says projections need about 24 months of data and are estimates; with a few months, duration is a forecast to re-check each quarter. The subscription payback formula fits subscriptions better; for e-commerce the cohort table is more faithful. For memberships, churn (share of members leaving in a period) is often the key measure, since acquiring members adds little lasting income if they leave at renewal; set your own baseline, because no public reference values were found.

**Moves.**
- Record the source of each new customer or member (for example the video or campaign that brought them) and review monthly.
- Compare periods after each change to benefits or offers.

**Evidence.** platform-statement (cohort projections, estimates); general.

**Does not hold when.** Customers buy rarely and cohorts stay tiny; read cases.

## 11.9 Retention by cohort and the shape of the curve

**Principle.** Read retention through cohorts (groups by acquisition month), because averages mix customer generations; the shape of the curve matters more than one point.

**How it works.** Group customers by acquisition month and track how many are still active after 1, 3 and 6 months. A curve that falls and then flattens shows a loyal core; a curve that keeps falling means the product is not creating a habit. Comparing a later cohort with an earlier one shows whether a change helped; short periods can mislead, so wait for more months. An activation rate without a time window cannot be compared: define the window (for example activation within 14 days) and track activation time, retention at 7 and 30 days, onboarding completion and early support tickets; a low value usually points to one obstacle, found by inspecting the first days of the flow. Benchmarks vary by product: compare with your own earlier cohorts.

**Moves.**
- Build one table of cohorts by months since acquisition; compare equal periods (11.8).
- Inspect the first days of the flow where a metric is low.

**Evidence.** general.

**Does not hold when.** Cohorts are too small to draw a curve.

## 11.10 Voluntary and involuntary churn, save rate and win-back

**Principle.** Voluntary churn (the customer chooses to leave) and involuntary churn (for example failed payments) need different responses and are reported separately.

**How it works.** Measure churn by cohort and by reason. If involuntary churn rises, look at billing first; if voluntary churn rises, look at product and price. Measure the share of customers flagged at risk, the save rate (share of those who asked to cancel and stayed after an intervention) and the time between the warning signal and the first action; the sources give no reference values, so use your own baseline. For failed payments, retry on a schedule but stop when the bank issues a definitive refusal; platform default schedules change and are not reproduced here (11.2). Judge win-back by the retention of reactivated customers compared with new customers from the same period, since a customer who returns on a discount may leave again; track reactivation rate, revenue recovered, and time and cost per reactivation. On old lists watch complaint and bounce rates: a few complaints in a cold segment can harm the sender's reputation.

**Moves.**
- State which churn definition the report uses.
- Compare reactivated customers with new ones from the same period.

**Evidence.** platform-statement (the payments approach); general. Forum figures on reactivation rates are unverified and not used; lifetime-value figures depend on model and horizon.

**Does not hold when.** The product has fixed terms: churn happens at renewal (11.2).

## 11.11 Acquisition cost beside lifetime value, and the shared identifier

**Principle.** Acquisition cost and lifetime value are read together: spending is worth it only if the customers it brings are worth more than they cost.

**How it works.** Divide marketing and sales spending by new customers acquired to get acquisition cost, estimate the future profit of a customer to get lifetime value (11.3). A ratio at or below one loses money on each customer; a widely quoted multiple above one is a convention, not a law, and depends on margin, retention and the horizon used. Linking acquisition cost to individual customers is hard when marketing data and customer-relationship data sit in separate systems: without a shared customer identifier, lifetime-value and cost-per-acquisition figures are approximate.

**Moves.**
- Declare which figures are estimates and document the source of each data set.
- Reconcile marketing and CRM records on a common key before using a figure for a decision.

**Evidence.** general; practitioner (one testimony on calculating customer value).

**Does not hold when.** There is one system holding both cost and customer records.

Data protection: a shared customer identifier is personal data, so a legal basis and a notice are needed (chapter 5; Italy/EU, snapshot 2026-12-04): verify the current text.

## 11.12 First questions on an order export

**Principle.** Four simple questions on an order export reveal the first patterns: how long customers take to buy again, how many buy only once, how much the top 20 percent of customers weigh in revenue, and which products come before a second purchase. A pattern is not a cause.

**How it works.** A spreadsheet is enough. Turn each pattern into an action and a measurable question, validate it on separate data, and test the action with a group that receives it and a control group that does not.

**Moves.**
- Answer the four questions per period and keep the results beside the definitions (14.1).
- Incentivise a random group and keep a control group before crediting any action.

**Evidence.** general.

**Risk and safe alternative.** Assuming an early second purchase creates loyalty when motivated customers simply buy sooner: test with a random group and a control.

**Does not hold when.** The order history is too short for repeat behaviour to appear.

## 11.13 RFM variants and measuring CRM campaigns

**Principle.** RFM scores come from ranking customers on each measure and splitting them into groups; campaigns are judged on all recipients reached, per segment, against a control group.

**How it works.** Sort by recency, split into five equal groups and give the most recent group 5; repeat for frequency and monetary value; combine the three scores. Frequency is often skewed toward one-time buyers, so quintiles may not separate it: use manual thresholds (one, two, three, four or more). Customers near a boundary can move segment; keep the chosen variant fixed over time or comparisons fail. A campaign's conversion rate is purchases divided by all recipients reached, not by delivered or opened messages, so channels with different delivery and open behaviour can be compared. The added effect of an action is the response of the treated group minus the response of a randomly chosen control group: if 10 percent of the treated group responds and 6 percent of the control does, the uplift is 4 points, not 10. Monitor in order: health (deliveries, unsubscribes, complaints), behaviour (clicks, purchases), then the incremental result against the control. Overall figures can rise only because the customer mix changed, so read them per segment. Last-click attribution can misjudge a channel because customers are often not ready to buy when the message arrives.

**Moves.**
- Compare channels on conversions, revenue per recipient, cost and opt-outs, with a control group where possible; change one variable at a time.
- Keep three fixed CRM reports: RFM segments and their movements, the performance of each automated flow, and campaign revenue against control.
- Split CRM KPIs into value measures (revenue per active customer, customer value over time, share of revenue from CRM) and behaviour measures (repurchase rate, time between purchases, retention, churn), per segment; a KPI with no linked decision is decoration.

**Evidence.** general; platform-statement (recipient base for conversion).

**Trade-off.** A genuine control group forgoes some sends; without one the effect cannot be separated from the fact that the best customers opt in.

**Does not hold when.** Volume is low: differences between two versions can be noise (12.4).

## 11.14 Model-based lifetime value, propensity and the cold start

**Principle.** In a shop with no contracts, leaving is not observed, only the stop in buying; probabilistic models estimate whether a customer is still active, and every lifetime-value estimate has known limits.

**How it works.** Models of the buy-till-you-die family use only customer identifier, transaction date and amount, and output a probability that a customer is still active, not a certainty; assumptions must be checked against your data and the history must be long enough. Lifetime value is the present value of expected net profit over the rest of the relationship: estimate spend per order and expected future purchases separately, discounted, then combine and compare with each customer's historical value. Use net profit or at least gross margin, never plain revenue, which can inflate value many times; state the horizon (reference models often use about three to seven years) beside the figure. Limits: many models overweight high-value customers who are already saturated and neglect mid-value ones who could grow; no method is independently verified; new customers have too little history. A propensity score is the probability of buying within a set horizon (for example 30 days); the name and method depend on the tool, and it can set contact intensity (no discount for the most likely buyers, an incentive for medium, few messages for low) as a suggested use, not a tested rule. New customers and new products suffer a cold-start problem: start with simple rules such as best sellers or complementary items, and limit recommendations so that bought or returned products are not suggested again. Offline accuracy often correlates poorly with live results, so the final measure in CRM is incremental revenue against a control group.

**Moves.**
- Split new customers into groups by predicted value and check after six to twelve months whether the ordering held; if not, the model does not differentiate customers (the period is a method suggestion).
- Place recommendations in post-purchase and reorder messages.

**Evidence.** primary-source (a published academic method for the activity model and the combined estimate; other models give other results); general (limits, back-check).

**Does not hold when.** The customer base or history is too small to fit a model; use cohort values at fixed horizons (11.8).

## 11.15 Satisfaction scores and fixed-period retention

**Principle.** A satisfaction score is read with its response count; retention is computed over the same period as churn.

**How it works.** Customer satisfaction measures one specific interaction, usually on a Likert scale, and is reported as positive answers (for example 4 or 5 on five points) divided by all answers. Record the number of responses beside the score: small samples are unreliable and electronic survey response rates are often low. The net promoter score (11.6) asks one 0 to 10 question; read the free-text answers, because critics debate whether the score predicts growth, it gives little detail on problems and it ignores passives. Retention and churn use the same period (19.4).

**Moves.**
- Print response counts next to every satisfaction figure.
- Read open answers before acting on the score.

**Evidence.** general (the satisfaction formula is common practice, not checked against a vendor page); primary-source (net promoter method).

**Does not hold when.** Fewer than a few dozen answers exist; read individual answers.

Data protection: survey and CRM data are personal data; verify the current text (chapter 5; Italy/EU, snapshot 2026-12-04).

## 11.16 A small retention set and an effort score

**Principle.** Retention is tracked with a small set of metrics compared across cohorts, and experience is read with three different measures, each for what it covers.

**How it works.** Repeat-customer rate is customers with more than one purchase divided by unique customers; read it with purchase frequency, average order value and customer value over time, compared across cohorts (18.4). Common levers (a complementary offer about a week after the first purchase, easy reordering, an account offer after the first order) are hypotheses to test, and benchmarks vary by industry: compare your own cohorts. For experience, satisfaction is asked after one interaction (11.15), the loyalty score (11.6) covers the overall relationship, and an effort score covers key tasks; a secondary summary reports that reducing effort predicted loyalty better than raising satisfaction. Sources disagree on which of these predicts behaviour best (11.15 records the critics of the loyalty score): read the effort finding as a trend, not a rule. A sales flow is judged by customer-level results: when email and store data are connected per customer, compare the flows that look best in each tool with actual repeat orders, because a flow can show strong tool metrics and no repurchase (one practitioner testimony, not a controlled study).

**Moves.**
- Report repeat-customer rate, frequency, order value and customer value per cohort.
- Use each experience score for its scope; print response counts (11.15).
- Check flows against repeat orders at customer level.

**Evidence.** general (definitions); platform-statement (retention metric set); practitioner (flow check). The effort finding is secondary.

**Does not hold when.** Cohorts are too small or too young for repeat behaviour to show (11.12).

## 11.17 Lifetime-value curve by first source and by launch week

**Principle.** The curve by first source and the weekly cohorts around a launch are built as in 11.8 (cohort tables and payback), 11.9 (retention curve shape) and 11.11 (acquisition cost beside lifetime value, and the shared identifier, with its data-protection note). The one addition here is the identity limit: deleted cookies inflate users.

**How it works.** Without a stable user identifier, cleared cookies make one person appear as several users, which inflates the user count and lowers value per user, so every curve by first source understates value per person.

**Moves.**
- Use a stable identifier where one exists (11.11) and say when it does not.

**Evidence.** practitioner (one analysis; the platform's cohort documentation does not describe lifetime value, so the behaviour is not checked against a primary source; data start dates are dated).

**Does not hold when.** The history is too short or the groups too small to read a curve (11.3).

## Handoffs
- Foundations: chapter 1. Experiments: chapter 12. Data protection: chapter 5.
- Sales-side measurement and cost per customer: chapter 19. Early-stage product measurement: chapter 20.
- Retention tactics and lifecycle: `conversion-and-paid-growth`; pricing: `pricing-and-sales-negotiation`.
