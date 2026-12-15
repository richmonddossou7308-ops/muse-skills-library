# Chapter 7: Lifecycle Automation and Segmentation

## Purpose
How to design emails triggered by behaviour: what an automation is, which triggers matter, the standard flows (welcome, abandoned cart, post-purchase, birthday, win-back, sunset) and how to treat different kinds of dormant contacts. Timings are heuristics from vendors and practitioners; calibrate on your own list. Consent and sending rules are in ch08.

## 7.1 An automation is a trigger, a goal and one job per message
**Principle.** An automated email is triggered by a person's action and has one job; the flow is if-then logic, not a newsletter.
**How it works.** Define the goal and the segments first, then map each message to a trigger and a next step. The goal is what removes a person from the sequence once they have done what you wanted. Platform help material lists common types: welcome, abandoned cart, drip, date-based and nurturing; feature names change.
**Moves.**
- One action per message; test variants, starting with the subject line.
- Build from the written plan (trigger, goal, emails, waits, condition) and test with your own contact before activating, checking the order of emails, the waits and the exits.
- Plan the first moment of each relationship: the welcome, with an immediate send (see 6.5).
**Evidence.** platform-statement. Feature names change.
**Trade-off.** Automations scale attention and make mistakes at scale.
**Does not hold when.** The list is small enough to write to by hand.

## 7.2 Personalise by trigger, not by first name
**Principle.** Personalisation is not inserting a first name. Relevance comes from triggers that act on the individual: an action (a visit or a purchase), a date (a renewal), or a threshold (entering a segment or reaching a score).
**How it works.** The trigger tells you what the person has just done or is about to do; the message answers that, so it is relevant even without a name.
**Moves.**
- Plan messages around triggers: an email after a page visit, after a purchase, or near a renewal date.
- Personalise the content and the subject, not the sender's display name: mailbox providers discourage putting the recipient's name or an emoji there.
**Evidence.** platform-statement. The trigger types come from one platform's description.
**Trade-off.** Trigger logic raises relevance and the number of paths to maintain.
**Does not hold when.** The trigger data is unreliable; fix tracking before building flows.

## 7.3 Flows by moment
**Principle.** Each message in a flow has one goal, and flows differ by moment: launch sequence, cart, post-purchase, anniversary.
**How it works.**
- Launch flow: a teaser with early access, an opening message, a mid-period reminder, a final call with a real deadline, then thanks and a complementary offer. One main button per email.
- Abandoned cart: a first reminder a few hours after abandonment, a second after one to two days, then after two or three unanswered messages a broader email with popular products and a free-shipping offer near the end. The four minimum automations are welcome, abandoned cart, post-purchase and reactivation.
- Post-purchase: tell the buyer something relevant about what they bought (product, time since purchase, return reason); write care or usage information; limit automations to two or three well-made ones; measure repurchase against a comparison group.
- Birthday: a small gesture rather than always a discount, one call to action, a clear deadline and at most one reminder for people who did not open; trigger on the day or a few days before.
**Moves.** Personalise by purchase history and cart content; keep timing as a hypothesis to test.
**Evidence.** vendor-benchmark for the cart timing (the source sells this service, so it may be biased); general for the rest.
**Trade-off.** More messages recover more carts and add complaints.
**Does not hold when.** The product is a one-time, high-consideration purchase where cart reminders feel intrusive.

## 7.4 Treat the dormant by what they did
**Principle.** People who open and click without buying are different from people who are truly inactive. Splitting a dormant list between those who have never completed the key action and those who have avoids sending "we miss you" to people who never started.
**How it works.** The message follows the history: someone who never started needs a first step; someone who lapsed needs a reason to return.
**Moves.** Segment dormant contacts by whether they completed the key action; write a different message for each group.
**Evidence.** practitioner; testimonies from individual users.
**Trade-off.** More segments mean more writing.
**Does not hold when.** The list is too small to split.

## 7.5 Win-back and sunset
**Principle.** A win-back sequence has two parts: reactivation, to prompt a new purchase, and a farewell that lets the subscriber decide to stay. A sunset sequence is short.
**How it works.** Alternate four types of message so the same one is not repeated four times: value or what has changed; a real, limited incentive; a question about what has changed for the reader; and a last call asking whether they want to stay. Platform guidance on tone and exits: a personal tone, plain text, the name in the subject or body, a visible unsubscribe and preferences link, and a final email asking whether to stay.
**Moves.**
- Remove contacts from the flow as soon as they open or click, so they stop receiving reminders.
- Keep the final sequence to a few emails, each with a clear question and a visible way to leave.
- Make the final email explicit about the choice to stay or leave.
**Evidence.** practitioner for the four-type framework (the author's proposal, consistent with platform guidance, not a tested standard); platform-statement for tone and exits and for the short sunset, because more mail to uninterested contacts harms delivery. A sequence of ten emails is not supported by a public source here.
**Trade-off.** Longer sequences recover a few more people and hurt reputation with the rest.
**Does not hold when.** The relationship is transactional and rare (a yearly purchase); long gaps are normal and the window must reflect that.
**Risk.** Pushing contacts who never respond; the safe alternative is to stop and suppress them (ch08).

## 7.6 Cadence and routing
**Principle.** Routing, personalisation and exits matter more than any single sequence's timing.
**How it works.** Route people by behaviour: whoever opens the teaser enters the launch sequence, buyers leave the reminder messages, and subject lines state the benefit and deadline.
**Moves.** Test send times and subject lines with A/B tests on the same list, one variable at a time (see 6.4). Before a discount campaign, exclude people who already bought from later emails and check which older flows are still queued, since they may overlap with conflicting messages.
**Evidence.** general.
**Trade-off.** Routing rules protect the customer and add complexity.
**Does not hold when.** A single broadcast to a short list is the whole programme.

## 7.7 An automation system: sending flows, routing flows and micro-automations
**Principle.** Keep communication automations (which send messages) separate from routing automations (which only sort contacts with conditions, tags or lists), because they have different goals. Split a large set into a few main flows plus micro-automations that each do one job, such as setting a tag, updating a field or starting another sequence.
**How it works.** A contact can match several triggers at once, so the rule for which path wins must be decided in advance for each pair of flows. "Routing" is practice-level terminology, not a standard term.
**Moves.**
- Build routing flows whose only job is to read conditions and place each contact in the right sequence; name and document them apart from sending flows, so months later it is clear why a contact received a given email.
- Name each automation with its purpose and trigger; remove flows that only send generic messages to the wrong audience and keep a few targeted ones.
- List the active automations and, for each pair, decide which wins; implement it with an "in path X" tag that other flows check and exclude on. Test with a contact that meets two triggers at once.
- Test every flow with your own contact before activating, including older flows still queued for that contact: the order of emails, the tags, and that reaching the goal removes the person.
**Evidence.** general; no verified structure for any specific tool.
**Trade-off.** More small flows are easier to change and harder to see as a whole; the documentation is the cost of that.
**Does not hold when.** The programme is one welcome flow and a newsletter.

## 7.8 Lifecycle phases and trial emails
**Principle.** A subscription has predictable phases (trial or sign-up, activation, use, renewal, cancellation risk, reactivation), and each needs its own automation with its own trigger and goal. Messages during a trial should move the user toward value, triggered by behaviour, rather than remind them that time is running out.
**How it works.** Write the phases in order, then for each name the trigger (an action, a date or a threshold), the goal and the message's job: help before activation, value and tips during use, a reminder before renewal, a return message after cancellation.
**Moves.**
- The first message after sign-up has one job: get the user to take the first step. Send the user straight to the first useful action rather than a presentation; trigger by behaviour, not calendar; use a real person as sender, a subject that says what to do, one button, and allow a direct reply.
- Trial structure: a welcome with one step to take; a behaviour-based message at each missed milestone or when a feature limit is hit; a mid-trial message showing a result already achieved; a pre-expiry message on what is lost and what staying costs. Skip generic "trial ends in N days" mail.
- A single early reminder about 24 hours after sign-up, sent only to users without the first action, can return more than changing the trial length; measure it against a control group before adding messages.
- Before sending a message that asks for a key action, split contacts by whether they have already done it, and show the second group the result of that action; prefer one well-timed email over long generic sequences.
**Evidence.** general and practitioner (single testimonies, one about a self-service product not yet in production). Timing and wording are heuristics; test against your activation rate.
**Trade-off.** Behaviour triggers need reliable tracking and more paths.
**Does not hold when.** The product has no meaningful first action or phase (a one-off purchase).

## 7.9 Abandoned carts: find the cause, then the sequence
**Principle.** For abandoned carts, first find out why people leave. Several practitioners report that shipping costs shown only at the last step cause abandonment that no email fixes, so fix the cause on the site before writing more reminders.
**How it works.** Platform guides agree on a short sequence; practitioners add that the incentive should come late.
**Moves.**
- Separate the cart signal (added to cart) from the checkout signal (started checkout): two flows, each with two or three messages, with a filter that exits anyone who has already ordered.
- Fire a message only after a checkout stays incomplete for a set delay; no message when the purchase completes, the payment fails, the contact is missing or the products are unavailable. Include a link to complete the order and read the suppression rules to see why some emails do not send.
- First reminder soon after the event, restating the product and the link, no incentive; second a day or two later with reassurance on shipping, returns and guarantees or social proof; a discount only later, only for people who have not bought, and only for higher-value carts; after two or three unanswered messages stop pushing the cart and propose related products. Use at most one SMS (10.2) and change one thing at a time.
**Evidence.** platform-statement (timings and delays from platform guides and defaults; abandoned checkouts are deleted after a set period) and practitioner. Sources disagree on the first send: within the first hour, a few hours, or a delay of more than ten minutes after the address is entered. Treat the delay as a setting to test on your own catalogue.
**Trade-off.** A faster first reminder recovers more and reaches people still deciding.
**Does not hold when.** The purchase is rare and high-consideration (7.3).
**Risk.** An early discount teaches customers to abandon carts on purpose; delay it and keep it for specific cases.

## 7.10 Dates, personal deadlines and engagement scores
**Principle.** Date-based sends are predictable and can be planned as a short sequence around a known date. A personal deadline starts when each contact enters the offer and is credible only if it really ends.
**How it works.** For an annual renewal: a message a few weeks before, one a week before, one on the day, and one after if it did not happen; set the days from the product's usage cycle. A personal deadline: on entry set an "offer active" tag and record the start date; send the offer, a midway reminder and a final notice; at expiry a flow removes the tag and the code stops working; buyers exit earlier.
**Moves.**
- Recurring-date triggers often ignore the year: use them only for yearly events and use an absolute date for one-off deadlines.
- Tools differ on whether a send can happen after the date and how often dates are checked (some once a day, so contacts must enter before the send day); verify each tool.
- Scoring adds points for actions; clicks and purchases are more reliable than opens, because mail privacy features make opens unreliable. Use the score as a trigger (for example to re-engage people whose engagement falls) and set the window to the purchase cycle.
- Scarcity can raise perceived value, but claims about its effect are less well documented than often assumed.
**Evidence.** general and practitioner.
**Trade-off.** Personal deadlines are fairer to the reader and need more build.
**Does not hold when.** The deadline is a fixed date for everyone; use a plain countdown with a real end (6.6).
**Risk.** Repeated discounts train customers to wait for the next offer; keep offers rare and tied to a real deadline (consumer rules on misleading urgency: dated theory, Italy/EU, snapshot 2026-12-04; verify the current text).

## 7.10b A date-triggered flow needs a clean date field
**Principle.** A date-triggered automation can start only if the date is stored in a contact field, so missing or wrongly formatted dates silently prevent sends.
**Moves.** Store each date the automation depends on in a custom date field and normalise every date at entry to one format, such as year-month-day. Before activating, count how many contacts have that field empty, and test with a contact whose date falls tomorrow.
**Evidence.** general; field setup differs by tool and was not verified, the format rule is general.
**Does not hold when.** The trigger is an action (a purchase, a sign-up) and not a stored date.

## 7.11 Groups and tags: lists, tags, fields, segments
**Principle.** Most email tools share the same concepts under different names: triggers, contact state, dynamic groups and results. Each grouping mechanism has a role: lists give a broad first grouping, tags record interests or actions, custom fields hold data, and segments combine conditions into dynamic groups that update when the data changes.
**How it works.** For any tool, answer four questions: where do I define the trigger, where do I record a contact's state, how do I get a dynamic group, and where do I read results. Tags set with conditions "all, any or none" and saved segments can be reused in campaigns and automations. Interfaces and limits change; the current manual is the source of truth.
**Moves.**
- Use tags to record actions such as a click on a key link; save segments and reuse them.
- Write the naming convention and what each grouping is for, and clean up on a schedule: a tag without a written rule becomes meaningless within months.
- Keep few lists for broad groups and tags for purposes you review. One practitioner's summary: lists say who people are, tags say what they do.
**Evidence.** platform-statement (one platform's model) and practitioner. Sources disagree: some keep very few lists and many tags, others warn that tags are easy to add and rarely reviewed and end up contradictory. Neither is a rule.
**Trade-off.** Flexible tags give precision and drift without governance.
**Does not hold when.** The list is small enough to manage by hand.

## 7.12 Total load, nurture fatigue and win-back by reason
**Principle.** When several sequences run in parallel, the total number of messages a contact receives matters more than any single sequence's frequency; complaints and unsubscribes grow with total volume per contact. Win-back messages should respond to why the customer left.
**How it works.** Campaigns and automated flows follow different cadences; no independent study establishes an optimal frequency, and the figures come from tool vendors. Nurture tracks go flat for recognisable reasons: the same call to action repeated for months, purchased low-quality lists, and long paths with no engagement check (causes listed by commenters, not evidence).
**Moves.**
- Set a total frequency limit per contact across all sequences; keep complaints under the provider's stated limit (8.2).
- A starting point to test: one or two targeted campaigns a week plus automated flows; abandoned cart two or three emails within 48 hours; a welcome series with more messages in the first week; post-purchase frequency rising until one or two weeks after delivery; transactional messages immediately.
- Vary the call to action along a nurture path, check engagement at set points, stop or reroute contacts who do not respond, and reactivate older contacts with a few short plain-text emails.
- Win-back by reason: price, offer a cheaper plan; lack of time, offer a pause; low usage, summarise what they obtained and what has changed. About three messages over a few weeks, one-click reactivation, an easy way to stop; aim for a click or a reply rather than a sale, check complaints and bounces and the historical suppression list, start with recent segments in small batches. Measure the reactivation rate and whether users cancel again.
- Before a discount campaign run the full path (sign-up, abandoned cart, purchase) with a test contact, exclude buyers from later emails and send the last call to people who engaged earlier, weighting clicks over opens.
**Evidence.** platform-statement for thresholds and cadence starting points; practitioner for the rest (forum comments, not measured results). Timing and sequence length for win-back are a reasoned suggestion; urgency triggers such as expiring loyalty points are untested hypotheses.
**Trade-off.** A frequency ceiling protects reputation and may forgo a few sales.
**Does not hold when.** One short list gets one broadcast.

## Checklist
1. Goal and exit written for every flow.
2. One job per message; test with your own contact before activating.
3. Cart: first reminder soon, no discount first.
4. Dormant contacts split by key action; sunset is short with a visible exit.
5. Buyers removed from sales mail; queued old flows checked before a campaign.
6. Sending flows and routing flows named apart; a winner decided for every overlapping pair.
7. Cart: find the cause first; cart and checkout signals separate; buyers exit.
8. Frequency limit per contact across all flows; tags with a written rule.
