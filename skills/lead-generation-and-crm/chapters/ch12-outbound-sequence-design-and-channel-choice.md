# Chapter 12: Outbound Sequence Design and Channel Choice

## Purpose
How to choose outbound channels per segment, design a multi-step sequence with exit conditions, classify sequences by channel and trigger, structure a warm call, and review a sequence before it runs. It extends [ch04](ch04-outbound-prospecting.md). Channel legality is dated Italy/EU orientation (snapshot 2026-12-04), not legal advice; each section that touches channels ends with "verify the current text".

## 12.1 Choose channels by decision maker, deal value and regulation
- **Principle**: Choose an outbound channel by where the decision maker is, how much a deal is worth and how regulated the channel is; each channel has its own costs, response rates and legal limits.
- **How it works**: Combine channels in sequence rather than picking one. Add a channel only when someone is responsible for it and its rules are clear. Choose the mix per segment, not for the whole market.
- **Moves**: For each segment write the channel, the owner and the rule that governs it (platform terms, consent, calling hours; see 4.5, 8.4, 8.7).
- **Evidence**: General. Practitioner comments on channel performance conflict with each other; treat them as impressions, not measurements.
- **Trade-off**: More channels reach more people and multiply the rules to follow.
- **Does not hold when**: A segment is reachable on one channel only.
- Verify the current text.

## 12.2 A sequence is planned contacts with exit conditions
- **Principle**: A sequence is a planned set of contacts over time and across channels, and each contact needs explicit exit conditions.
- **How it works**: Define the segment, the goal (one meeting), the number and order of contacts, and the content of each step, which should start from the segment's problem rather than from the product. Set the exit conditions: a contact usually leaves when they reply or book. Decide whether the exit applies only to that person or to the whole company, so that a colleague is not contacted after the manager has already answered.
- **Moves**: Write the exit rule per step before loading anyone. Link it with the rule of 4.7 and 9.3: a reply stops automated outreach and goes to a person; a removal request goes to the exclusion list at once.
- **Evidence**: General. The default exit behaviour differs between tools; check it in the one you use.
- **Trade-off**: Company-level exit avoids repeated contact and can also silence a colleague who would have been interested; choose per segment.
- **Does not hold when**: The list is a handful of people contacted by hand.
- Verify the current text.

## 12.3 Classify a sequence by channel and by trigger
- **Principle**: The channel says which contacts a sequence uses (email only, phone only, or several); the trigger says what starts it.
- **How it works**: Common triggers are a list upload, a buying signal such as a hire or a product launch (see 1.6), an event sign-up, the reactivation of stalled leads (see 9.3) and a referral (see ch05). For each segment ask which event or reason justifies the contact and which channel is lawful and reachable. One practitioner view holds that a phone call after an event sign-up is more relevant than one after a simple download, because downloads are quickly forgotten (anecdotal, not measured).
- **Moves**: Use the classification only if it helps you choose; it is a public-practice grouping, not a standard.
- **Risk**: Starting contact from the date a list was loaded, rather than from a real reason, produces irrelevant calls. Safe alternative: start from the event.
- **Evidence**: Practitioner.
- **Trade-off**: Event-triggered sequences need timely data and are slower to build than a bulk load.
- **Does not hold when**: No dated trigger exists; fall back to a small, hand-checked list with a reason per company (see 4.9).
- Verify the current text.

## 12.4 The warm call
- **Principle**: A warm call works best with a clear structure: say who you are, give the reason tied to the observed signal, ask one question and propose one small next step.
- **How it works**: Open with identity and reason, ask one question about the trigger, then propose a short next step such as a meeting. Judge the approach by contact rate and meeting rate on your own data (see 4.10).
- **Moves**: Prepare the reason from the signal beforehand; if there is no signal, the call is not warm. Log the attempt and the next step in the CRM.
- **Evidence**: General; sales practice, effectiveness varies by sector and offer.
- **Trade-off**: One question and one step keep the call short and can leave interest unexplored.
- **Does not hold when**: The person has not agreed to calls on that number; check consent and calling rules first (see 8.4).
- Verify the current text.

## 12.5 Review a sequence on five points
- **Principle**: Review a sequence on target, relevance, request, timing and channels, and exit conditions before it runs.
- **How it works**: Check whether the segment comes from the ideal profile or is a generic list; whether the message starts from a problem of the role; whether each step makes one small, clear request; whether the delays make sense and the call falls at the right moment; and whether exit conditions are set. For each step, note where a typical prospect could reply and what happens next; if you cannot answer, an exit is missing.
- **Moves**: Run the review on paper, then test on a small sample (see 4.10) and change one thing at a time.
- **Evidence**: General; a checklist from practitioner experience, not a validated scoring method.
- **Trade-off**: A review takes minutes and catches contacts sent to the wrong person.
- **Does not hold when**: There is a single message to a single contact.
- Verify the current text.

## 12.6 One role per channel in a multichannel B2B approach
- **Principle**: Channels play different roles: search captures people who already have a need, a professional network reaches specific roles and companies, retargeting brings back visitors, and useful content with a short form turns attention into leads.
- **How it works**: Assign each channel one role in the funnel, use a short form plus a few targeted qualification questions (see 2.1, 3.2), and report both volume and quality (see 3.1). Credit given to each channel is a modelling choice: attribution models and marketing-mix modelling give different answers, so compare more than one view (see 3.9).
- **Moves**: Extend the per-segment table of 12.1 with a column for the channel's role.
- **Evidence**: General. Seller claims about lead results and about the share of buyers ready to purchase at any moment are not verified; treat them as seller statements.
- **Trade-off**: Clear roles make each channel judgeable and can hide interplay between channels.
- **Does not hold when**: Only one channel is in use, or volume is too small for any split to be readable.
- Verify the current text where consent or platform rules apply.

## Checklist
1. Channel, owner and governing rule per segment.
2. Goal of one meeting; contacts numbered with content and delays.
3. Exit per step: reply, booking, removal; person-level or company-level decided.
4. Trigger is a real event, not the load date.
5. Warm call: identity, reason from the signal, one question, one next step.
6. Five-point review done and a small test planned.

## Common mistakes
- Starting every contact from the date the list was uploaded.
- Contacting a colleague after the decision maker has answered.
- Adding channels nobody owns.
- Calls without a recorded basis to call.

## Handoffs
Offers and proposals for a solo service business -> `client-acquisition-and-service-offers`. Persuasion in the message -> `public-speaking-persuasion`, `marketing-mba`. Consent and opt-out -> [ch08](ch08-data-protection-and-consent-basics.md).
