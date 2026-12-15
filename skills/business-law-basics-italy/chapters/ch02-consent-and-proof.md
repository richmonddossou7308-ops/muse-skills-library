# Chapter 2: Consent and Its Proof

Dated theory for Italy and the EU, snapshot 2026-12-04. General information, not legal advice. Every section ends with the instruction to verify the current text.

## 2.1 What valid consent is

**Principle.** Under the GDPR, consent is a freely given, specific, informed and unambiguous indication of wishes, given by a clear affirmative action.

**How it works.**
- Silence, inactivity and pre-ticked boxes are not consent. Scrolling alone is not valid consent by itself; it can only be one step of a process that produces a clear, recordable choice.
- Free: refusing or withdrawing causes no detriment. Making a service conditional on consent to processing it does not need is a warning sign, assessed in context. Incentives such as a first-order discount for a newsletter signup are not banned in general, but the controller must be able to show consent is still free.
- Specific: one purpose per consent. A single consent covering both marketing and the transfer of data to commercial partners is not granular, because it does not let the person choose each purpose.
- Informed and distinguishable: when the request sits inside other text it is clearly separate, in clear plain language.
- Consent is per channel: subscribing to email does not authorise SMS or messaging apps (chapter 3).

**Moves (common practice).** One unticked box per purpose; optional marketing choice separate from the purchase; show that the purchase works without it.

**Evidence.** primary-source.

**Trade-off.** Granular, separate consents lower opt-in rates compared with bundled wording, but bundled wording is the pattern the text excludes.

**Does not hold when.** Another legal basis (contract, legal obligation) covers the processing; then consent is not the right tool and asking for it can mislead.

Verify the current text before relying on this section.

## 2.2 Wording and form design

**Principle.** The consent request states, in separate short wording, what the person agrees to, who processes the data and how to withdraw.

**How it works.**
- Each checkbox sits next to text naming the controller, what the person will receive and a link to the privacy notice; terms acceptance stays a separate required box.
- A pre-ticked marketing box, or consent bundled into the terms of sale, is not a valid choice.
- Changing the wording or purpose of a consent box after use can make consents already collected invalid. Vendor form guidance suggests adding a new box for the new purpose and keeping the old wording linked to old consents (vendor guidance, not law).
- Collecting optional data points for an automation (for example a birthday) calls for a stated reason for each field and a separate, clear opt-in.
- An illustrative pattern of plain wording: "I want to receive offers and news by email. You can unsubscribe at any time from the link at the bottom of each message." It is an example of style, not compliance wording.
- Recovery and reminder messages may be classed as marketing or as transactional; the classification is decided per message and the two kinds are kept in separate flows.

**Evidence.** primary-source for the content rules; practitioner for the vendor guidance.

**Trade-off.** More boxes mean more friction; one box for several purposes risks invalidity.

**Does not hold when.** The message is purely transactional and tied to a customer action; marketing consent is then not the question, though the classification itself can be contested.

Verify the current text before relying on this section.

## 2.3 Proof, double opt-in and withdrawal

**Principle.** The controller bears the burden of proving consent (GDPR Art. 7(1)). The method is not prescribed; a per-consent record is the usual practice. Withdrawal is as easy as giving consent.

**How it works.**
- A proof record commonly holds: identifier, date and time, the text of the box and of the notice visible at that moment (versioned), the form page, the choices per purpose, and the result of a confirmation step where used. Earlier wording stays linked to consents collected under it.
- Records are kept for the duration of the processing, plus only what legal obligations or defence in court require; proof must not become excessive data collection.
- A confirmation email (double opt-in) is widely used good practice and helps prove the address belongs to the person; the texts reviewed do not require it. For re-engagement, proof stronger than server logs is expected and double opt-in is treated as the minimum safeguard.
- Withdrawal does not make earlier processing unlawful; from that point the person leaves the list. An unsubscribe link in every email and a preferences page serve this; a mandatory login to say stop does not.
- Marketing consent obtained for one channel or one source does not transfer: a data source does not pass its consent on to the buyer.

**Moves (common practice).** Version the consent text, link each record to its version, delete records when the processing ends except where law or defence requires them.

**Evidence.** primary-source (Art. 7); general for double opt-in.

**Trade-off.** Detailed records support defence but increase what is stored; minimal records are lighter and weaker as proof.

**Does not hold when.** Consent is not the legal basis for the processing.

Verify the current text before relying on this section.

## 2.4 Consent at checkout, in lead forms and in tests

**Principle.** At a point of collection several things stay separate: acceptance of the sale terms (needed for the contract), the privacy notice, and each marketing consent.

**How it works.**
- At checkout, data needed to ship and invoice is processed under the contract or a legal obligation, not under consent. A newsletter is a separate, unticked choice and is not a condition for completing the purchase.
- Paper consent follows the same logic: the signed form carries the same notice, and the record is kept.
- A free download offered in exchange for an email can be lawful when the content is not tied to unnecessary consents; newsletter and partner consents are not bundled into it, and each purpose is presented separately. Selling or handing over lists to third parties is a separate processing that needs its own notice and specific consent.
- Collecting email addresses to validate an idea carries the same duties: the person is told who collects the data and why, and where consent is required it is obtained before the form is submitted. Only what the test needs is asked.
- Data collected for a contest is the minimum needed. Consent is the key requirement where data is used for profiling; data needed only to run the contest may not require it. Running the contest, marketing and profiling are separate purposes.
- Non-technical cookies and identifiers used for tests need consent, and consent is not valid if access to the site is denied to those who refuse (chapter 4).
- Consent is kept per channel and per message category, with date and source; a transactional message tied to a customer action differs from a marketing campaign (chapter 3).

**Risk.** One "accept all" box mixing newsletter, sharing with partners and profiling; selling or sharing a list collected for another purpose. Safer alternative: a free offer available without non-essential consents, and a separate specific consent before any transfer.

**Moves (common practice).** Store each consent with timestamp, wording and notice version beside the customer record; pre-sale or validation pages carry the notice link next to the button.

**Evidence.** platform-statement (EU data-protection guidance summary) and primary-source for consent properties; general for the practice.

**Trade-off.** Separate choices lower opt-in rates and make each consent defensible.

**Does not hold when.** The reviewed guidance did not cover proof of consent in general, so the record is practice rather than a quoted rule.

Verify the current text before relying on this section.
