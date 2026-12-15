# Chapter 15: Email, Automation and Content Measurement

## Purpose
How to measure email, automations and content (articles, newsletters, posts, video) so that results reach analytics with a source, and so that the numbers are read at the right level. Parameter basics are in 2.4 and 2.10; this chapter adds the email and content cases. Mail-client behaviour, parameter rules and tool names change (snapshot 2026-12-04). Where tracking cookies or analytics are involved, consent rules apply (chapter 5): verify the current text.

## 15.1 Tagged links for email and content

**Principle.** Parameters added to a link tell analytics where the visit came from; without them reports show "(not set)" and the traffic cannot be tied to a message, a button or a format.

**How it works.** Always set source, medium and campaign; content separates links inside one message (two buttons, header versus footer link); term is for paid keywords. Values are case-sensitive, so two spellings of the same word become two rows. Parameters follow the question mark and are separated with an ampersand. Give each content type or post type its own label, so contacts per label can be compared over the same period. Tracking parameters bring the source in; key events (an important action such as a sign-up, a purchase or a contact request) record what happened afterwards: filter the traffic report by the email medium and campaign to see which message brings actions, not only visits. Email-platform metrics (opens, clicks) and site analytics (sessions) measure different things and do not match.

**Moves.**
- Agree allowed source, medium and campaign names before launch; lowercase everywhere; one sheet of approved values.
- Tag every link in a message and in each step of an automation, so results can be split by automation.
- Use the email platform for delivery and the site analytics for on-site actions.
- Check the parameter rules for the analytics version in use: help articles are written for older versions.

**Evidence.** platform-statement (parameter definitions and case sensitivity, from one analytics platform's documentation); general.

**Trade-off.** A strict naming sheet slows ad-hoc sends and keeps reports readable months later.

**Does not hold when.** The channel strips parameters (in-app browsers, redirects); verify with a real click (2.4).

## 15.2 Open rates after mail privacy features

**Principle.** Privacy features in some mail clients load tracking pixels even when the person does not open the message, so open rates are inflated and a subject line that "wins" on opens must be read with caution.

**How it works.** The size of the distortion depends on each client's settings and changes over time. Judge email tests on clicks, better still on revenue per recipient, and on conversions for automations; use deliveries, clicks, conversions, goal exits, unsubscribes and complaints as the report set, with more weight on clicks and conversions than on opens. Copy variants are tested by sending each to a random subgroup and then sending the winner to the rest of the list: choose the metric before the test, because a small subgroup can show a difference that is only noise (12.4).

**Moves.**
- A/B test on click rate or revenue per recipient; with small sends treat small differences as possible noise.
- Re-send to people who did not click, not to people who did not open.
- Declare the winning metric before sending.

**Evidence.** platform-statement (a vendor states that privacy features can affect the accuracy of opens); practitioner (one testimony agrees); general (the split-and-send logic). Benchmark values from the sources are dated and not used.

**Does not hold when.** Never as a reason to ignore deliverability: complaints and bounces stay worth watching (11.10).

## 15.3 Automation goals and control groups

**Principle.** Define the conversion goal before launch, use the same definition in the email tool and in web analytics, and judge an automation against people who did not receive it.

**How it works.** A goal count shows association: some recipients would have bought without the message, so goal revenue does not prove the email caused it. Many people who abandon a cart would have returned anyway; revenue per recipient against a group excluded from the sends is the fair comparison. One practitioner reports that the apparent advantage of a faster cadence shrank sharply once a control group was added; read this as a lead, not as a transferable figure. Sending an event from the site to an email tool is done with the tag manager model (3.1): a trigger on the event and a tag that sends the data; preview the container before publishing and mark important actions as key events.

**Moves.**
- Count goal reach per automation in both places and compare them.
- Keep a control group out of the sends and compare revenue per recipient.
- Compare a reactivation or flow result with the same period before it was introduced.

**Evidence.** general; practitioner (the control-group test); platform-statement (tag manager model, from the tool's guide).

**Trade-off.** A control group forgoes some sends to learn whether sending pays.

**Does not hold when.** The list is too small for the two groups to differ measurably; compare with an earlier period and say the result is uncertain.

## 15.4 Content: three levels and a baseline

**Principle.** Measure content at three levels (channel numbers, site traffic attributed with campaign tags, business results from your own systems), add qualitative signals, and close each review with a written decision.

**How it works.** Reach, attention, relationship, conversion and economic result are different levels: choose the two or three metrics that match the goal (traffic and leads for a site, subscribers for a blog, followers for social) and do not read one metric as the result of all five. Channels are compared on the same outcome, not on the raw counts each platform reports, because definitions differ; each channel's own metrics serve diagnosis. Log results per post, since one post often produces most of the qualified traffic. Compare with a baseline from your first months rather than with published averages, which describe other samples. Qualitative signals count: messages received, repeated questions, who cites you. Before reacting to a traffic drop, find which sources fell and whether the change is in the channel, in the content or in search behaviour; survey answers about why are self-reported and remain hypotheses (10.9). Historical surveys report that most organisations struggle to measure content return, so measurement itself is a weak point to plan for.

**Moves.**
- Record each indicator at the start, review monthly, and do not conclude from a single peak or dip.
- Track channel metrics, tagged site traffic, and outcomes (enquiries, sales) side by side.
- End each review with what changes next month and why.

**Evidence.** general; practitioner (baseline from first months).

**Does not hold when.** Volume is too low for monthly comparisons; widen the period.

## 15.5 Frequency, SMS and equal-terms comparison

**Principle.** Frequency and saturation are read on clicks and unsubscribes, not on opens, and campaigns are compared on equal terms.

**How it works.** Email frequency is decided with a test that compares clicks and unsubscribes per recipient, because automated bots can inflate opens; a sustained rise in unsubscribes is the signal to reduce frequency. For SMS, the unsubscribe rate is the saturation signal: track it after every change in volume or segment; a rising rate suggests the list is pushed too hard or segmented badly, so reduce promotional volume before it keeps growing. Open rate is a vanity metric for SMS; read list growth or sign-up rate, click rate, unsubscribe rate, revenue per recipient and return on SMS, and split revenue from automated flows and from one-off campaigns. Vendor thresholds differ and are not kept: set your own baseline from history. Compare results on equal terms: the same offer, consented contacts and completed orders, and look at margin and unsubscribes, not only the revenue shown per message (one practitioner comment, a sensible check).

**Moves.**
- Test frequency on clicks and unsubscribes per recipient.
- Track unsubscribes after each volume or segment change.
- Report SMS revenue per recipient with flows and campaigns apart.

**Evidence.** general (frequency test); platform-statement (SMS metric set); vendor-benchmark (thresholds, not used); practitioner (equal terms).

**Does not hold when.** The list is too small for rates to be stable; read counts.

Regulated topic (marketing messages need consent, Italy/EU, snapshot 2026-12-04): verify the current text on consent for email and SMS (chapter 5).

## Handoffs
- Channel hygiene: 2.4, 2.10. Test design: chapter 12. Churn and win-back lists: chapter 11.
- Writing email and content: `copywriting-and-email-marketing`. Consent: chapter 5.
