# Chapter 10: Automation Patterns, Segments and the First-Party Data Cycle

## Purpose
Working patterns that extend [ch07](ch07-follow-up-automation-nurturing-and-deliverability.md): how to lay out and test a flow, govern frequency, prepare a sending setup, write segments and RFM, store choices as data, close the loop with first-party data, and run automated contact channels. Messaging and calling rules are dated theory (Italy/EU, snapshot 2026-12-04); verify the current text. Platform tiers and limits change.

## 10.1 Flow layout, first flows and testing
- **Principle**: Every automation has a starting event, a condition and an action; time is another condition. Map it as trigger, wait, check, action.
- **How it works**: Example shape (timings illustrative): a welcome message with the first goal, a two-day wait, an encouragement message if progress is below a threshold, a summary with a reward at day seven for those who reached it. Branches that route by field must be mutually exclusive, since flow branches may run in sequence and two rules can fire on one lead. A purchase moves the buyer out of promotional sequences; a reply stops automated outreach.
- **Moves**: Plan in order: map the journey, organise customer data, define triggers and rules, keep channels consistent, connect the store or CRM, reuse content. Start with three flows (welcome, abandoned cart or reminder, post-purchase) and write trigger, message, goal and metric for each. Test the path with a sample contact; run **shadow mode** for about a week, review the log, then try a small group before switching on for everyone. Check what happens after a threshold is reached: a good score is useless if the next step fails.
- **Risk**: Activating for all users without a shadow run or small test. Safe alternative: shadow mode, then a small group.
- **Evidence**: General and practitioner; vendor statements about automation benefits are product claims.
- **Trade-off**: Testing delays launch by days.
- **Does not hold when**: A task occurs a few times a month; do it by hand. Complex scoring and long nurture sequences cost more than they save below enough volume.

## 10.2 Frequency, inactivity and behaviour-triggered messages
- **Principle**: More messages are not better; too many from one brand produce quick unsubscribes. Engagement messages are triggered by what a contact does or does not do and are defined by their trigger.
- **Moves**: Set a maximum per person per week and per channel, and track unsubscribes against frequency per segment. Define an inactivity window (its length is a choice, not a rule), move contacts who opened nothing for that long to a reduced-frequency or excluded group, and test whether reactivation works before excluding; inactive contacts lower open rates and damage inbox placement. Keep the experience consistent across channels; collect data, segment, then define a trigger per message.
- **Evidence**: Practitioner, consistent with provider guidance on inactive contacts (platform thresholds are dated).
- **Trade-off**: Fewer messages, less reach per week, healthier reputation.
- **Does not hold when**: Messages are transactional and expected.

## 10.3 Sending setup before the first large send
- **Principle**: Before a launch or a large first send, have a place to collect subscribers and a sending setup that reaches inboxes.
- **Moves**: Use a sending domain already in use and warmed (a brand-new domain can be filtered, per user reports); a clear sign-up page; a welcome email that says what the subscriber will receive and when; a place where replies go. Remove useless sign-ups, send tests to yourself and a small group, check links, tags and timing, and watch spam, bounce and unsubscribe rates from the first send. From a new mailbox send a few messages a day, raise slowly and read replies by segment, not only in total. Define segments before choosing the tool that must handle them; prefer fewer tools that exchange data and allow export.
- **Risk**: Sending to unverified or stale lists. Safe alternative: clean first, small send, then widen.
- **Evidence**: Practitioner; limits depend on the provider.
- **Trade-off**: Slow ramp, stable reputation.
- **Does not hold when**: One-to-one hand-written mail at low volume.

## 10.4 Writing segments and using RFM
- **Principle**: A segment is defined by one line with five elements: target behaviour, message, channel, offer and success indicator, plus a control group to see whether the customers would have bought anyway.
- **How it works**: For the best customers avoid discounts that do not change behaviour; for customers who may be drifting plan a reactivation step and a way to learn why they stepped back. **RFM** scores recency, frequency and monetary value each on a scale, combines them into a code and merges sub-segments that are too small (three bands per dimension give 27 segments, five give 125). Check whether "monetary" means total spend or average order before reading the segments.
- **Moves**: Give each segment one action and one measurement against a control (exclusive offers for recent frequent buyers, premium offers for rare high spenders, reactivation for at-risk). Validate segments on a separate dataset: the most valuable-looking ones can be random patterns. Start with two dynamic segments, one welcome flow and one post-purchase flow, and measure revenue per recipient against a control group.
- **Evidence**: General; a vendor reports far higher revenue per recipient for highly segmented campaigns (vendor-benchmark, self-reported, orientation only).
- **Trade-off**: RFM is simple but ignores profitability, reasons for lapsing, product type and demographics, and discriminates little when most customers bought once.
- **Does not hold when**: Purchase data is unclean or purchases are very rare.

## 10.5 Scores, preferences and bot choices as contact data
- **Principle**: Scoring, declared preferences and delays are contact data: store each as a field that drives which sequence a contact enters.
- **Moves**: Give points only to actions that predict purchase; store declared topic, frequency and consent per topic as fields and use them as entry conditions. Treat every choice in a bot (topic, frequency, pause) as a field or tag and link it to events so results can be measured. A bot gets one measurable goal (contacts collected or appointments booked), an immediate first message, one action per message and an easy route to a person. Rule-based bots match keywords to prepared replies; language-model bots are more flexible and can invent answers. Handle collected data under the applicable law (see [ch08](ch08-data-protection-and-consent-basics.md)).
- **Evidence**: General; field and tag features depend on the tool.
- **Trade-off**: Many fields need an owner (see [ch09](ch09-crm-implementation-migration-and-stack-governance.md)).
- **Does not hold when**: Choices are never used by a later message.

## 10.6 The first-party data cycle and incrementality
- **Principle**: First-party data is a cycle, not a project: collect with consent, unify in the CRM, segment, value segments by profit rather than revenue, send segments and values to platforms as audiences and conversions, then measure incrementality, because a well-built list can still reach people who would have bought anyway.
- **Moves**: Use a lift or geographic holdout test to measure incrementality. Verify automatic optimisation with a controlled test, for example a held-back comparison group; optimising on last-click data can reward the wrong channels. Plan the move from third-party to first- and zero-party data and give people a reason to share information. Customer-list audiences lapse unless refreshed: schedule uploads and check list size before relying on them.
- **Evidence**: General; a 2022 vendor survey on third-party data is not used as evidence (vendor-benchmark).
- **Trade-off**: Holdouts forgo some sales during the test.
- **Does not hold when**: Volume is too small for a holdout to show a difference.

## 10.7 Personalisation depth
- **Principle**: In B2C personalisation rests on behaviour and purchases; in B2B on role, company and timing.
- **Moves**: Automate structure, timing and follow-ups; personalise one line that shows you looked at the recipient's situation. Build campaigns around narrow segments, not individuals, and size the research effort to contract value: a short search does not pay back on a small contract.
- **Evidence**: Practitioner (anonymous professional opinions).
- **Trade-off**: Deeper research costs time per contact.
- **Does not hold when**: The offer is weak; personalisation does not rescue it.

## 10.8 Automated contact channels: messaging tiers and callbacks
- **Principle**: Business messaging platforms split use between a low-volume free app and a business interface for higher volume that uses pre-approved templates; free-form replies are allowed only inside the service window opened by the user's last message, and contact requires the person's opt-in.
- **Moves**: Choose the tier by expected volume and allow time for template approval; ask for opt-in per message category and tell people how to unsubscribe. Plan contact capture before any recovery channel: only consenting visitors who left a number or email are reachable, a subset of all who abandoned. Automated callbacks to leads work when limited to leads who asked to be contacted, with recorded consent, at reasonable hours, with a maximum number of attempts and a handover to a person on request; set caps and hours before going live and log each attempt in the CRM. Instant texts need express consent first.
- **Risk**: Blocks and reports can lead to limits on the account. Safe alternative: opted-in contacts only, relevant messages.
- **Evidence**: Platform-statement; tiers, limits and prices change. Legal limits: see ch08 (8.4, 8.7).
- **Trade-off**: Consent steps shrink reach.
- **Does not hold when**: The audience does not use the channel.
- Verify the current text.

## Checklist
1. Flow written as trigger, wait, check, action; branches exclusive; shadow run then small group.
2. Frequency cap and inactivity window set.
3. Sending domain warmed, list cleaned, tests sent.
4. Each segment: five-element line and a control.
5. Choices and scores stored as fields with owners.
6. Incrementality tested before trusting an audience.

## Common mistakes
- Launching automation to everyone on day one.
- Reading RFM segments without validation.
- Using last-click results as proof.
- Calling leads by machine without recorded consent.

## Handoffs
Email copy -> `marketing-mba`. Paid return and attribution -> `conversion-and-paid-growth`. Agent safety -> `coding-with-agents`.
