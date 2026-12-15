# Chapter 18: Reading Data by Question: Analysis Types, Segments and Counting Limits

## Purpose
How to choose the type of analysis that matches a question, how to cut a number into parts until the cause shows, and which counting limits apply before any of it. Honest-reading basics are in chapter 1, platform exploration reports in 2.6, the diagnostic order for a drop in 7.6. This chapter adds the choice of analysis, segmentation logic and the limits of what is counted (snapshot 2026-12-04).

## 18.1 Choose the analysis by the question

**Principle.** The question decides the analysis: how a number changes over time, where people drop off, what they do before buying, how groups differ.

**How it works.** A trend answers "how does it change over time?"; a funnel answers "where do I lose people?"; a path answers "what do they do before buying?"; segments or cohorts answer "what differs between groups?". The common four-way classification of analytics is descriptive (what happened), diagnostic (why), predictive and prescriptive; descriptive and diagnostic cover most small-business work, and whether a tool's predictive features are reliable was not verified. A descriptive view shows that a problem exists; segmentation shows where.

**Moves.**
- Write the question first, name the analysis type, then open the matching report (13.7).
- Compare only comparable periods: this period with the previous one, or the same period of the previous year; do not set a week with a major promotion beside a normal week without saying so (1.2, 14.5).
- Treat a chart as an association: before acting on a suggested cause, check sample size and how the data was collected, then test the cause with a deliberate experiment or a further check.

**Evidence.** general (analysis types, statistical caution); vendor-benchmark (the classification is drawn from vendor guides).

**Trade-off.** Matching the type to the question limits browsing and speeds the answer.

**Does not hold when.** Data is new and no question exists; do a short exploration and label findings as hypotheses (1.1).

## 18.2 Cut a drop into parts

**Principle.** When a number drops, split it into parts until the cause becomes visible.

**How it works.** First ask whether visits fell or the conversion rate fell. Then break the change down by channel, device and other relevant attributes. If the drop sits in one device and one campaign, that path is looked at first. The method works only where the data is complete; check tracking and consent changes before blaming the audience (7.6, 5.2).

**Moves.**
- Revenue = sessions x conversion rate x order value (14.2): find the lever that moved, then the segment.
- Narrow step by step; stop when a group explains the change.
- Write each hypothesis and test it (1.5).

**Evidence.** general.

**Does not hold when.** The drop coincides with a tracking change: reconcile with business records first (2.9).

## 18.3 Averages hide segments

**Principle.** An average can combine very different groups; read rates by device, channel and audience before deciding.

**How it works.** A 2 percent average can combine 4 percent on one device and 0.5 percent on another. Segmentation explains a result by splitting the total into homogeneous groups (location, device, product, purchase value, cart status) and comparing them. More segments mean fewer observations in each, so a single case weighs more; there is no official minimum, a practical floor is a matter of judgement. A segment that "wins" can be chance: decide in advance the few segments that matter and treat the others as hypotheses for a later test (12.8).

**Moves.**
- For win rates, conversion and cycle time, break the figure down by segment before concluding; a healthy total can cover a weak segment.
- Report the size of each segment next to its rate.

**Evidence.** general (illustrative numbers are teaching examples, not measured data).

**Trade-off.** Detailed cuts cost time and risk over-reading small groups.

**Does not hold when.** Volume is too small to split; read counts and cases (1.4).

## 18.4 Cohorts avoid mixing old and new

**Principle.** A cohort follows a group that shares a characteristic and a period, and avoids averages that mix old and new users.

**How it works.** Group users by something such as the month of first purchase, then track each group over later periods. A small change can affect only one cohort: an illustrative case is a slight loading delay that reduced revenue from advanced users without reducing new sign-ups, visible only in a cohort view. Cohort tables, payback and curve shapes are in 11.8 and 11.9.

**Moves.**
- Define the entry criterion and the return criterion before building the table (2.6).
- Compare cohorts at equal ages.

**Evidence.** general (illustrative example).

**Does not hold when.** Cohorts are too small to read.

## 18.5 Time between steps, and steps one at a time

**Principle.** Measure how long people take between key steps of the journey, in addition to how many arrive, so you choose what to build from data rather than anecdote.

**How it works.** Compare the time from step to step across segments and against a reference, then check whether a change shortens it. Step-to-step rates, not only the overall rate, locate the weakest step (14.4): from landing page to service page, form opening and form submission, compare each with the next, then segment by device and channel. If the drop is at a form, test likely causes (too many fields, validation errors, a low-visibility button) with qualitative tools (12.6). Use a targeted survey when a general satisfaction score does not show where resources should go.

**Moves.**
- Add the time gap to the funnel table; read it by segment.
- After any change, recompute both the rate and the time.

**Evidence.** general (practice description; no figures); the funnel numbers in the source are invented for teaching.

**Does not hold when.** The step has no recorded event; first wire it (4.5).

## 18.6 What is counted, and what is not

**Principle.** Analytics numbers are estimates: tagging, bots, deleted cookies, consent choices and browser identity all change what is counted.

**How it works.** The common method is page tagging: a script on each page sends data when it loads or when a user clicks. Server log files miss pages served from the browser cache, one reason tagging became the standard; tagging has limits of its own (bots, rejected cookies, consent). A user is in practice a browser on one device: a phone and a computer count as two users unless a user identifier is sent after login, and clearing cookies or private browsing creates a new identifier. A session ends after a period of inactivity (30 minutes by convention; the setting can change), and sessions and users are different counts, so calculate conversion both ways when needed. Counts from the platform are approximate.

**Moves.**
- Include a regular check that tracking fires, in any monitoring routine (17.5).
- Read visitor and user counts as estimates; check the timeout setting before comparing session counts.
- Confirm that only one tracking source is active; a tag installed twice (a plugin and a tag manager) doubles events (3.1).

**Evidence.** general (encyclopedia-level statements, size of the distortion not quantified); practitioner (duplicate tag as a common cause).

**Risk and safe alternative.** Reading a high direct-traffic figure as brand strength: first check that campaigns and emails carry tags (2.4, 15.1).

**Does not hold when.** Consent and identifier settings differ by property; then check that property. Regulated topic (consent, Italy/EU, snapshot 2026-12-04): verify the current text (chapter 5).

## 18.7 Spread and outliers

**Principle.** An average hides spread; compare groups by median, box height and whisker length, and check an outlier before acting.

**How it works.** A box plot shows the middle half of the data as the box, the variation beyond the quartiles as whiskers, and points beyond the whiskers as outliers. Two quartile methods (inclusive and exclusive) give different results when the number of values is odd; availability of this chart varies by spreadsheet and version, so check.

**Moves.**
- Before acting on an outlier, check whether it is an input error or a major client; then decide.
- Report median and spread for order values and response times (1.4).

**Evidence.** platform-statement (what the chart shows; check current availability).

**Does not hold when.** The sample is too small to define quartiles.

## Handoffs
- Foundations: chapter 1. Funnels, paths, cohorts in the tool: 2.6. Customer-level cohorts and churn: chapter 11.
- Experiments: chapter 12. Statistics: `scientific-thinking`.
