# Chapter 18: Validating Demand, Fit and Early Traction

## Core Idea
Validating an idea means **reducing uncertainty with evidence before spending time and money**; the aim is to learn quickly where you are wrong, not to prove you were right. Each cycle names the riskiest open question, runs the cheapest experiment that answers it, reads the result against a threshold written beforehand and ends in one decision. The same discipline applies to a new offer, a new channel and a launch. This chapter sits before [ch13](ch13-budget-break-even-and-scaling-paid-spend.md) (paid scaling) and [ch16](ch16-launches-promotions-and-shop-economics.md) (launch arithmetic): it decides whether there is anything worth scaling. Product discovery craft and interview technique belong to `marketing-mba` and `ux-ui-expert`.

## 18.1 Build, measure, learn, and order the risks
- **Principle**: A strategy contains bets, and bets can be tested. Progress is measured by validated learning, not by output. Test the assumption that would sink the plan first.
- **How it works / sequence**: Write each assumption (the customer exists and has the problem, pays, can be reached at a sustainable cost, can be served) and place it on a risk-and-impact grid. Test high-risk, high-impact items first, with experiments that take days rather than months. Typical order of questions: does the problem exist, is there interest, does the process work, does the product work, do the economics hold. Decide in advance what a false result triggers: stop or change direction.
- **Moves**: Test risks from small to large: interviews (does the customer recognise the problem?), a landing page with sign-up (is there interest?), a pre-sale (does anyone pay?), a clickable prototype (is it understood?), a pilot with a few customers. The riskiest question shifts as validation progresses (problem, then payment, then return use, then reach); at each cycle name the current one and design the next experiment for it, not for a question already settled.
- **Evidence**: primary-source for the build-measure-learn loop; general for the risk order (a teaching sequence, not a standard).
- **Trade-off**: The lean method has critics: early support was largely anecdotal and it fits poorly where prototypes are very expensive.
- **Does not hold when**: Testing itself costs more than building a small first version, or a regulated product cannot be shown to the public before approval.

## 18.2 The validation plan and the experiment log
- **Principle**: A plan is a table with one row per hypothesis: experiment, metric, success threshold, duration and decision. The threshold is written before any data is read.
- **Moves**: State in advance which result means proceed, change or stop. Keep one line per experiment: hypothesis, what was done, metric, threshold, result, decision, date. Change one variable per cycle; limit the duration; end with an explicit decision (repeat with a change, proceed, stop). A single success is not conclusive: repeat it with another segment or channel. A very small number of people cannot prove that demand is absent, so decide beforehand how small numbers will be read.
- **Evidence**: general; thresholds are set by the team and are not benchmarks.
- **Does not hold when**: There is no baseline at all; then the first experiment obtains one.

## 18.3 Signals of increasing cost: words, contact, time, money
- **Principle**: Interest is tested through gestures that cost the person more and more: words, then contact details, then time, then money. The more a gesture costs, the more it proves. Separate "I like it" from "I would pay this price".
- **How it works**: Three test levels: a survey records a *declaration*; a landing page measures *behaviour*; a waiting list collects *contacts*. A payment commitment (a pre-order link offered to people you have already observed) is stronger than a sign-up, because the person states they want the offer at that price.
- **Moves**: Pick one action (an email sign-up is a low commitment, a pre-order a high one) and fix the success threshold before launch. Do not count expressions of interest as purchases. Practitioners report that waiting lists convert poorly into sales, so read a list as a clue, not as demand ([ch16](ch16-launches-promotions-and-shop-economics.md) 16.6). A waitlist adds value only when it limits something really scarce (places, beta slots); keep it active, since an idle list cools and invitations may land in spam.
- **Evidence**: general for the ladder; practitioner for payment commitment and waitlist behaviour.
- **Risk**: A fake waitlist with no real limit behind it. *Safe alternative*: open access, or drop the waitlist.

## 18.4 Smoke test or fake door
- **Principle**: A smoke test measures demand through a concrete action on a page for a product that does not exist yet; this is stronger evidence than stated interest.
- **How it works / sequence**: Write a specific hypothesis and choose one call to action (waitlist sign-up, a buy button answered by a "not yet available" message, a pre-order). Fix the threshold before launch, drive cold paid traffic rather than your own followers, check the tracking by clicking through yourself, and do not change the page during the test. Read the result against the threshold, then split the path to locate the weak step: if sign-ups are low the page or promise is weak; if ad click-through is low, fix the ad before the page. A very high bounce rate suggests visitors did not find what the ad promised. **Sources disagree:** one vendor handbook puts the warning level far higher than the practitioner band in [ch01](ch01-diagnosing-a-site-that-does-not-convert.md) 1.3; both are unverified rules of thumb, so compare with your own history. Segment by source and device, and interview people who signed up, especially with small samples.
- **Moves**: Test competing promises before a campaign by sending each one to its own page with its own tagged link and comparing adds to cart or sign-ups by source; with few visitors this is a clue, confirmed by interviews and more data, not a statistical result ([ch10](ch10-experiment-design-and-statistics.md) 10.4).
- **Evidence**: practitioner; vendor-benchmark for any quoted visitor minimums, sign-up ranges and bounce thresholds, which are not reproduced here: set your own.
- **Trade-off**: The test validates interest in the *promise*, not in the product; for B2B, consumer-style waitlists work less well.
- **Risk**: Sign-ups who later find the page was a test may feel misled. *Safe alternative*: tell them afterwards, with a clear message at the moment of the click.
- **Does not hold when**: Tiny samples: percentages move a lot with a few hundred visits; treat them as clues, not verdicts.

## 18.5 Missed threshold: change one factor, then pivot
- **Principle**: A missed threshold does not by itself mean the idea is wrong. Change one factor (segment, message, price, channel or feature), note why, and measure again.
- **Moves**: If people try the product but do not return, look at the product; if they never try it, look at segment, message and channel. Set in advance how many attempts you allow before stopping. A **pivot** is a structural change that tests a new core hypothesis about product, strategy or growth engine; record it with its new test. Persist if the drivers are moving; if an activation metric does not move over two quarters despite several initiatives, question the hypothesis (segment or value proposition) rather than the execution. Changing a button colour does not test whether the problem is right.
- **How to run reviews**: Review input metrics weekly and the strategy quarterly with data; keep a decision log so choices are not debated twice. At the end of each validation phase ask what you learned about customers, price and process, what worked, what changes next (owner, date) and close with exactly one decision: proceed, change one factor, or stop. A review without a decision becomes a chat.
- **Evidence**: general; practitioner for the review rhythm. The number of attempts before a pivot is a judgement.

## 18.6 Narrow the segment instead of discarding the model
- **Principle**: When a broad proposal does not work, find who responds most strongly, describe what they share and rebuild the proposal for that group.
- **Moves**: Choose the first segment from test data, not intuition: in a fit survey (18.7), the users who said they would be very disappointed are the candidate group. Offer a complete solution to one persistent problem in one niche before widening; each group becomes the base to reach the next. Remember the gap between early adopters (who seek novelty) and the early majority (who need guarantees and references): plan for it, since crossing it is usually the hardest step. Change one variable at a time so you know what caused a change; with few users the signal is weak and must be re-tested.
- **Evidence**: general; the adopter-gap model is well known and its size varies by market.

## 18.7 Product-market fit signals
- **Principle**: Fit means a strong market and a product that satisfies it; the market matters more than effort. Fit is a spectrum, not a yes or no state.
- **How it works**: Qualitative signals of absence: unclear value to customers, weak word of mouth, slow growth in use, long sales cycles. Signals of presence: customers buy faster than you can deliver, usage exceeds capacity, cash builds up, sales and support need urgent hiring. A *disappointment survey* asks users how they would feel if they could no longer use the product (very, somewhat, not disappointed); practitioners use a share of "very disappointed" near a threshold they treat as a rule of thumb, with a borderline zone around it. Survey only users who returned and completed the key action, with enough answers to read; a survey reaches only users who stayed, so a result below the threshold is a reason to study the most enthusiastic users, not a verdict.
- **Moves**: Below your threshold, do not push acquisition or spending: study why the most committed users value the product, tighten the message around their strongest use, and track one number weekly (the share of very disappointed users). Hold paid spend until a fit signal appears and use the reserve for interviews and small tests. A channel that brings customers is not yet fit if growth is falling; watch the trend of sustained weekly growth ([ch09](ch09-growth-models-loops-and-metrics.md) 9.11). Scale only a model that already works, and fix churn first: growth spending deepens the cash gap even when execution is strong.
- **Decide scale or pivot from behaviour**: if active users come back and say they would miss the product, improve what they value and widen distribution; if nobody returns after two or three different messages and channels, change the problem. Write the continue threshold before launch.
- **Evidence**: practitioner. Thresholds are heuristics from individual experience.
- **Does not hold when**: The product is bought once or rarely; then repeat-use questions change shape.

## 18.8 Early users and channel experiments
- **Principle**: Early users are usually found through direct, hands-on contact; a short period of on-the-spot help can change early adoption.
- **Moves**: Commit to one very specific profile, go where that profile already gathers, and test willingness to pay with a short paid challenge or pilot at a symbolic price. Limit yourself to one or two channels. Treat every launch activity as an experiment with hypothesis, metric, threshold and duration; fix the end date and threshold before results arrive, and ask how quickly the feedback cycle will show whether a channel works.
- **Channel test card**: hypothesis, maximum budget, duration, primary metric (for example cost per qualified request), control metric (lead quality), review date, and the decision each outcome triggers: scale, retry with a variant, or close. Record what captures attention separately from what converts. A small test cleanly closed beats an open-ended one. If a channel does not grow after the number of cycles you fixed in advance, reduce it rather than adding more channels.
- **Evidence**: practitioner and general; "several cycles" is undefined in the sources, so set the number yourself.

## 18.9 Goals, traction and the guiding number
- **Principle**: Traction is evidence that people want what you build, judged by growth rate rather than raw counts.
- **Moves**: Pick one guiding number reviewed weekly, monthly and quarterly; it forces one priority instead of many partial metrics. Define success before launch with acquisition, activation (the key action done) and retention (the user returns), and avoid vanity metrics. Launch goals can be written as objectives with a few measurable key results tied to outcomes (conversion, revenue), not tasks (publish three posts); scoring conventions differ by guide, so check current guidance. Direct contact with the first users is often the best source of feedback. Read survey correlations as hypotheses: people who use many tactics may simply have more resources.
- **Evidence**: practitioner for the guiding number; platform-statement for the key-result convention.
- **Does not hold when**: Few large clients: see 9.11.

## 18.10 Minimum viable version, manual first, one page one action
- **Principle**: The minimum viable product is the smallest version that teaches the most about customers for the least effort, in order to test the key assumptions. Before building, state what must be true for it to count as validated.
- **Moves**:
  - Choose two or three metrics with thresholds, such as activation (completing the first use), return and willingness to pay; the metrics are common practice and the thresholds depend on the product.
  - Test with manual or no-code versions (a form, a spreadsheet, a messaging thread) before building software, and set a short fixed deadline of a few weeks, cutting features until the scope fits. Estimates are often far off; a fixed deadline forces cuts rather than guaranteeing completion.
  - Before automating a manual process, simplify it and split it into phases (acquisition: how the customer arrives and pays; delivery; support: problems and renewals), each with an owner, a time and a cost. Look for steps no customer notices, duplicated steps and steps that depend on one person; automate only what repeats daily and that you have done by hand often enough to know well.
  - A funnel built on ad-hoc hypotheses is an experiment with numbers declared in advance, not a finished asset: define goal, hypothesis and sample first, start with one channel, one offer, one page and one measure, add automations after the basic path shows a result. With low traffic validate with interviews and pre-sales first, because a test reads slowly. When traffic is scarce, confirm the minimal tracking works (purchase events carrying a transaction identifier, currency and value), activate one automation (for example a short recovery series), run one test with metric, sample and duration fixed in advance, and change one variable at a time.
  - A new offer needs a single page with one action, one traffic channel and a clear promise; if the offer is not understood no traffic fixes it. Define the buyer and the simple promise and measure sign-ups and replies to the first email; if both are low, demand is not validated: fix the offer before buying ads. "Low" is set against your own baseline.
  - Demand needs two independent signals, one of interest (search, conversations, surveys) and one of behaviour (sign-ups, pre-orders, price comparisons); interest is not willingness to pay, and a single number is a hypothesis. For a new product separate interest, intent and purchase, decide the acceptable cost per acquisition and how much evidence the budget can buy, then start with one clear offer, two or three very different messages and a broad audience, assigned at random. Whether to test creatives under low or high budgets is contested: see [ch19](ch19-testing-beyond-the-page-email-outreach-offers-and-prices.md) 19.10.
  - Set the success threshold and test duration of a fake door before launch (a few weeks is a common range), track who clicks, read qualitative answers and segment the results, since clicks mostly measure curiosity. **Sources disagree:** some sources say never take payments for something that does not exist yet (say it is not available and ask for interest through a short survey); the pre-sale and pre-order steps in 18.1 and 18.3 say a payment commitment is the stronger signal. Reconcile by conditions: take money only when the offer is real, deliverable by a stated date and fully refundable, with the terms shown; if it cannot be delivered or refunded, stay with a sign-up or survey.
- **Evidence**: general for the method; practitioner for the fake-door duration. Thresholds are team choices, not benchmarks.
- **Does not hold when**: The product cannot be shown before approval, or a manual version would itself carry risk for customers.

## Common Mistakes
- Building before confirming the problem exists.
- Writing the threshold after seeing the data.
- Counting "interested" as "buying".
- Reading a tiny test as proof that nobody wants it.
- Changing several factors and calling the result learning.
- Spending on acquisition below the fit signal.
- Opening a channel test with no end date and no decision.

## Checklist
- [ ] Assumptions listed and ordered by risk and impact
- [ ] Table: hypothesis, experiment, metric, threshold, duration, decision
- [ ] Signal chosen by cost to the person (words, contact, time, money)
- [ ] Cold traffic and click-through checked on any fake-door page; visitors told afterwards
- [ ] One factor changed per retry; attempts allowed fixed in advance
- [ ] One log line per experiment; one decision per review
- [ ] One guiding number, reviewed weekly

## Connects To
- [ch09](ch09-growth-models-loops-and-metrics.md), [ch10](ch10-experiment-design-and-statistics.md), [ch11](ch11-activation-retention-and-product-led-growth.md), [ch13](ch13-budget-break-even-and-scaling-paid-spend.md), [ch16](ch16-launches-promotions-and-shop-economics.md), [ch19](ch19-testing-beyond-the-page-email-outreach-offers-and-prices.md).
- `marketing-mba` for segmentation and value proposition; `scientific-thinking` for small samples; `ux-ui-expert` for research methods.
