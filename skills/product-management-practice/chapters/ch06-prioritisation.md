# Chapter 6: Prioritisation

## Purpose
Prioritising means deciding what not to do, not calculating a score. Direction should depend on business results, not on the perceived value of features. This chapter gives a procedure and the main tools, each with its limits. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 6.1 A procedure with a filter
- **Principle**: A procedure needs fixed goals, a filter, a score, a check of dependencies and capacity, and a clear statement of what is out.
- **How it works**: 1) Fix the goals for the period. 2) Filter with two questions: does the item serve a job the customer wants done, and does it move business goals or OKRs? Items that fail either go to the backlog. 3) Score the survivors. 4) Check dependencies and capacity. 5) Communicate what is out and why.
- **Moves**: When adding an item, state what it delays.
- **Evidence**: general (procedure); practitioner (the filter, one testimony, a hypothesis to test, not a rule).
- **Trade-off**: A filter removes noise but can hide an unconventional bet; keep a small experiment budget (ch02, 2.4).
- **Does not hold when**: Goals are not fixed; scoring then only encodes opinion.

## 6.2 MoSCoW
- **Principle**: MoSCoW sorts items into Must, Should, Could and Won't-this-time to set a release boundary. It does not say by itself which category an item belongs to.
- **How it works**: Must: the release would be useless without it. Should: valuable but can slip. Could: pleasant, low impact, first to cut. Won't: limits scope expansion for this release. Agree goals and criteria with stakeholders before categorising.
- **Moves**: Write "won't" in plain words, since it can mean "not now" or "never". Use it to cut releases on the story map (ch03) and pair it with a ranking method inside each category.
- **Evidence**: general / practitioner.
- **Trade-off**: There is no objective way to assign categories, so bias is a risk; it does not rank within a category and can favour new features over technical work.
- **Does not hold when**: Stakeholders will not agree criteria first.

## 6.3 RICE
- **Principle**: Rank by reach, impact, confidence and effort, after the team agrees what each scale value means: Reach × Impact × Confidence ÷ Effort. Cheap work affecting many users can rank high.
- **How it works**: Reach as people affected in a period; impact on a fixed scale (for example from 3 down to 0.25, or massive to minimal); confidence as a percentage (100, 80 or 50); effort in person-months with a minimum. A project with smaller reach can win when much cheaper.
- **Moves**: Check dependencies that force an order; a feature some customers need can justify a lower-scoring item first. Write down the assumptions behind each score and revisit them. Add a strategy-alignment check; with many items start from reach and impact alone.
- **Evidence**: practitioner. Scales are conventions; confidence and effort are rough estimates.
- **Trade-off**: Scores make trade-offs discussable but do not decide them; reach weighs heavily so a low-traffic page scores low.
- **Does not hold when**: Estimates are absent or invented, which gives false precision. Other frameworks use fewer factors and are more subjective.

## 6.4 ICE
- **Principle**: Score impact, confidence and ease from 1 to 10 and multiply; it suits fast experiments more than a whole roadmap.
- **How it works**: Ratings are subjective and ease favours quick wins, so a low-impact easy item can outrank a high-impact one.
- **Moves**: Use it to rank small experiments and check the result against strategy.
- **Evidence**: practitioner.
- **Trade-off**: Fast but only as good as its inputs.
- **Does not hold when**: Used as a verdict on the whole roadmap.

## 6.5 Satisfaction versus investment
- **Principle**: Classify features by the satisfaction they produce relative to investment: basic (expected, dissatisfy if missing), performance (satisfaction proportional to investment), excitement (disproportionate delight). Indifferent features and irritants stay out.
- **How it works**: Test the classification internally, then validate with users through surveys.
- **Moves**: Use it to see what users value; use MoSCoW to decide what enters a release.
- **Evidence**: practitioner.
- **Trade-off**: Categories drift (today's excitement becomes tomorrow's basic).
- **Does not hold when**: How categories change over time is not covered by the sources checked.

## 6.6 Choosing the tool for the question
- **Principle**: Different tools answer different questions: a category scheme for what goes in each release, a score for the order within each category, a satisfaction view for where to invest.
- **Moves**: MoSCoW to cut releases, RICE-style scoring inside, the satisfaction view to inform choices, and always the filter first.
- **Evidence**: general.
- **Trade-off**: More tools means more estimation work.
- **Does not hold when**: A handful of items; just decide and write the reason.
