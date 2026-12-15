# Chapter 7: Follow-up Automation, Nurturing, Segments and Deliverability

## Purpose
Automating what is repetitive in follow-up, keeping the contact base healthy and reachable, and putting guardrails around AI assistants that touch the CRM. Consent and legal basis are in [ch08](ch08-data-protection-and-consent-basics.md).

## 7.1 What to automate
- **Principle**: Automation is a set of if-then rules: an entry point (trigger), conditions to move forward, and an action. Time is just another condition. A campaign is a single send to a list; an automation is a standing rule reacting to one person's behaviour.
- **How it works**: Triggers are an action (sign-up, purchase, click, visit), a date (birthday, renewal) or a threshold (entering a segment, reaching a score). Classic starting flows: welcome, abandoned-cart reminder, reactivation.
- **Moves**: For a small team automate repeated tasks (capturing contacts, updating the CRM, follow-ups, reports); leave complex scoring and long journeys for later. Run a new automation first in **shadow mode**, logging what it would do without acting. Move a buyer out of promotional sequences on purchase. Automation carries rule-based work so people can focus on strategy; the human contact stays human.
- **Risk**: A rule-based automation does exactly what it was programmed to do, and automatic optimisation can amplify distorted metrics such as last-click attribution. Safe alternative: audit the results the rule acts on.
- **Evidence**: Platform-statement and practitioner.
- **Trade-off**: Each automation is a standing liability to maintain.
- **Does not hold when**: The task occurs a few times a month; do it by hand.

## 7.2 Nurturing
- **Principle**: Nurturing is a rising sequence of value: useful content first, then proof (a case or testimonial), then an offer, measured stage by stage. Each message moves the person toward an informed decision rather than adding another email.
- **Moves**: Match messages to where each person is in the journey (for example no account yet versus trial without purchase). After a download, a welcome sequence is required or the contact cools; set a follow-up goal such as a reply or a booked call. In B2C personalisation rests on behaviour and purchases; in B2B on role, company and timing.
- **Evidence**: Practitioner and general.
- **Trade-off**: Frequency raises reach and unsubscribes; governing frequency matters more than adding messages.
- **Does not hold when**: The sales cycle is short and a call closes it.

## 7.3 Segments with one objective
- **Principle**: A segment is a group addressed differently. Every segment needs an objective and a single action: target behaviour, message, channel, offer, success indicator, and a control group to know whether the campaign worked.
- **How it works**: Build segments from your own data (orders, last purchase, categories viewed) as dynamic segments that grow or shrink with conditions, and trigger flows on entry or on an event. A practical list: new visitors, subscribers who never bought, first-time buyers, repeat buyers, high-value customers, dormant customers.
- **Moves**: RFM segments customers by recency, frequency and monetary value; keep last purchase date, number of purchases and total spend in one sheet and rank the segments. A four-group version (loyal, recent, at risk, dormant) is a simplification, not a validated model. Give each segment its own action: exclusive offers for recent frequent buyers, premium offers for rare high spenders, reactivation for lapsed ones. Validate on other data, since segments can be chance.
- **Evidence**: General; one secondary source reports engaged customers generating about 1.7 times average revenue, without comparing retention and acquisition cost (vendor-benchmark, orientation only).
- **Trade-off**: RFM is simple, needs no statistics, but does not measure profitability, does not explain why customers stopped and discriminates little when most buy once.
- **Does not hold when**: Purchase data is unclean or purchases are very rare.

## 7.4 Retention messages
- **Principle**: Retention messages worth automating: a thank-you after purchase, a review request days later, a reminder when something is due, a birthday gesture, a message to dormant customers. Few per customer per month, each with a concrete reason the customer would recognise.
- **Moves**: Choose each trigger by the customer's consent; after a promotion use three follow-ups (thank-you with delivery information, review request after arrival, a second offer that is not the same discount) and compare promotional buyers' return rate with ordinary customers. Customer-list audiences on ad platforms decay unless refreshed; plan the sync cadence.
- **Evidence**: General; timings are an example plan.
- **Trade-off**: More messages bring more revenue and more unsubscribes.
- **Does not hold when**: Purchases are one-off and rare.

## 7.5 Deliverability and list health
- **Principle**: Permission and list quality come before any campaign. An owned list is a channel not dependent on a platform's algorithm, but mailbox providers still decide whether mail reaches the inbox.
- **How it works**: Deliverability depends on sender authentication (SPF, DKIM, DMARC), a low spam-complaint rate, encrypted delivery, one-click unsubscribe at volume, and suppressing contacts who never respond.
- **Moves**: Prefer confirmed (double) opt-in: fewer sign-ups, but the ones who confirm go on to open (practitioner); count confirmed sign-ups as the real number. Identify inactive contacts by objective behaviour (clicks, visits, purchases, not opens alone), run one last re-engagement attempt, then suppress non-responders. A list silent for months looks cold: restart with the most recently lapsed and raise volume in steps. Clean the list and test every email before a large first send. Check that confirmation emails land in the inbox. Provider thresholds and grace periods are dated platform statements; re-check.
- **Risk**: Continuing to mail never-engaged contacts risks spam placement and spam traps. Safe alternative: last attempt, then suppress.
- **Evidence**: Platform-statement and practitioner.
- **Trade-off**: Smaller list, healthier reputation.
- **Does not hold when**: Sending very low volume of one-to-one mail; list hygiene matters less.

## 7.6 Messaging channels
- **Principle**: Business messaging platforms allow free-form replies only inside a service window (about a day) opened by the user's last message; outside it only approved templates, with a clear route to a human. Promotional use needs explicit opt-in. Bookings by message work only if someone answers: decide who checks and at what hours, and publish them.
- **Moves**: Use saved replies, simple labels (new, to confirm, confirmed) and an away message that states reply time. Treat each user choice in a bot as data: a field or tag stores it and decides later messages. Rule-based bots match keywords to prepared replies; language-model bots are more flexible but can invent answers. Recovery needs a captured contact first: visitors who leave without giving an email or number cannot be reached.
- **Evidence**: Platform-statement; policy changes, verify the current text.
- **Trade-off**: Rich channels demand staffing.
- **Does not hold when**: The audience does not use the channel.

## 7.7 AI assistants and the CRM
- **Principle**: Matching an interaction to the right record matters more than filling it in; a summary on the wrong record is worse than an empty field. Adding to a record is low risk; overwriting an existing field (stage, amount, close date) is not.
- **Moves**: Look up the organisation by a stable identifier such as the email domain, discarding generic consumer domains: one match proceeds, none goes to a "missing record" branch, several go to a person. Let the workflow append notes or next steps; propose overwrites with old value, new value and the source sentence, and wait for approval. Fill structured fields only with a quoted sentence from the transcript, leave them empty otherwise, and have a person approve before sync. Creating a record is a write: search again with name variants (with and without www, subdomains) first and store the domain and the source. The assistant drafts follow-ups but does not send them; each figure or date carries its original sentence. Define what each stage means so the model does not guess.
- **Risk**: An agent updating deal stage, amount or date directly. Safe alternative: quote-backed proposals approved by a person.
- **Evidence**: Practitioner and general.
- **Trade-off**: Approval keeps data safe and takes seconds each.
- **Does not hold when**: Fields are purely descriptive notes and a wrong entry costs nothing.

## 7.8 Connecting tools
- **Principle**: Prefer fewer tools that exchange data and allow export; the customer system should be the single source of contacts others read from and write to, because its quality decides how well automations work.
- **Moves**: Connect forms to the email tool with a validated connection, a separate key per form when forms feed different lists, and test with a real submission. Workflows enrol each record once by default; choose re-enrolment explicitly; avoid several automations writing the same field. Judge a tool on triggers, goals, conditions, scores, tags, CRM integration, cost by contacts and export.
- **Evidence**: Platform-statement and general.
- **Trade-off**: Integrations break silently; name an owner.
- **Does not hold when**: A single tool covers the need.

## Checklist
1. Trigger, condition, action written for each automation; shadow run first.
2. One objective and a control per segment.
3. Authentication, confirmed opt-in, suppression of non-responders.
4. AI suggests, person approves, overwrites shown as old/new/source.
5. Messaging policy re-read before launch.

## Common mistakes
- Automating an undefined process.
- Mailing the whole list because it is free.
- Letting two automations write the same field.
- Trusting open rates alone.

## Handoffs
Email copy and sequences -> `marketing-mba`. Paid return -> `conversion-and-paid-growth`. Agent safety in general -> `coding-with-agents`.
