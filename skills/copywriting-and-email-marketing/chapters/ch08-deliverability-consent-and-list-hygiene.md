# Chapter 8: Deliverability, Consent and List Hygiene

## Purpose
Why mail lands in the inbox or not, and what the sender controls: authentication, complaint rates, separation of streams, consent and list cleaning. Requirements come from mailbox providers and data-protection law and change; every figure here is dated orientation, snapshot 2026-12-04, Italy/EU context. Verify the current text before relying on any of it. This is not legal advice.

## 8.1 Authenticate the domain first
**Principle.** Mail sent from a domain must be authenticated, with SPF and DKIM records, or it risks landing in spam or being rejected; bulk senders also need DMARC.
**How it works.** Authentication proves the message really comes from the domain it claims. Providers check it before reputation and content.
**Moves.**
- Publish the SPF and DKIM records the sending service gives you; add a DMARC record with policy "none" first so you can read reports without blocking anything; then send a test to a major webmail address and check that the headers show SPF and DKIM passing.
- For bulk senders, align the From domain, support TLS and valid reverse DNS, and offer one-click unsubscribe; check that the tool signs your domain and adds the unsubscribe header automatically.
- Send a website's form notifications through authenticated SMTP rather than the default PHP mail function, which is often unauthenticated and a common reason notifications never arrive; test the form with a real message and check the spam folder.
**Evidence.** platform-statement. One major mailbox provider's guidelines set these requirements, including DMARC for senders above 5,000 messages a day to its users, with rules cited from February 2024; thresholds may change.
**Trade-off.** Authentication takes setup time and protects every later send.
**Does not hold when.** You send a few personal messages from a normal mailbox.
**Risk.** Sending bulk mail without authentication lands it in spam; the safe alternative is authentication first, then a small test send.

## 8.2 Complaints, reputation and volume
**Principle.** A send is irreversible, so it needs human confirmation. Mailbox providers set sender thresholds, and the main one is the spam-complaint rate.
**How it works.** Providers state that bulk senders should keep the spam-complaint rate below 0.3%, with about 0.1% as the recommended target. Authentication is necessary but not sufficient: reputation comes from engagement and complaints.
**Moves.**
- Watch reputation in the provider's postmaster tools; monitor complaint rates; make the unsubscribe link visible.
- A sender with no history should not jump to a sudden volume peak; a large, abrupt increase can lead to limits or loss of reputation. Raise volume gradually.
- Clean the list, avoid bought lists, and treat list hygiene as a deliverability issue as well as a cost issue.
- Choose an email tool by its delivery requirements before its features.
**Evidence.** platform-statement; thresholds as stated by a mailbox provider on 2026-12-04, to re-check.
**Trade-off.** Strict hygiene shrinks the list and raises inbox placement for the rest.
**Does not hold when.** You send under the bulk thresholds; authentication and consent still apply.

## 8.3 Consent and the first email
**Principle.** An email list should contain only people who gave explicit consent, and the first automatic email should deliver what the sign-up form promised.
**How it works.** Explicit consent protects the person and the sender's reputation; delivering the promised content immediately confirms the choice.
**Moves.**
- Put an explicit consent checkbox and a privacy link on the form; send a welcome email immediately with the promised gift or content; consider double opt-in, which confirms the address and gives a stronger record of consent; authenticate the sending domain before the first campaign.
- Include in the footer a clear unsubscribe link, the postal address and a permission reminder.
**Evidence.** general. Consent recording and data-protection requirements are regulated: dated theory, Italy/EU, snapshot 2026-12-04; verify the current text. Vendor-specific features were not verified.
**Trade-off.** Double opt-in loses some sign-ups and gives cleaner data and records.
**Does not hold when.** The recipient is a customer whose transactional messages follow a different legal basis; verify with a qualified professional.

## 8.4 Separate transactional from promotional streams
**Principle.** Transactional and promotional emails should travel as separate streams, for example through a separate sender address or sending subdomain.
**How it works.** Mailbox providers ask senders not to mix content types in one message and to use consistent sender addresses per category, so a reputation problem with newsletters does not hurt order emails.
**Moves.** Send receipts from one sender address and newsletters from another; never place promotions inside receipts; keep light, relevant cross-selling inside the action's own context (see 6.7).
**Evidence.** platform-statement. Provider requirements change; check before setup.
**Trade-off.** Two streams mean two reputations to maintain.
**Does not hold when.** Volume is too low for either stream to have a meaningful reputation.
**Risk.** Putting promotions inside a transactional message can break sender rules and expose order emails to the newsletter's reputation.

## 8.5 Preference centres, inactivity and suppression
**Principle.** A preference centre gives a middle option between staying subscribed and unsubscribing. Inactivity is defined by the sending frequency, and silent contacts are suppressed rather than deleted.
**How it works.**
- Topic choice, frequency (for example weekly or monthly) and a pause turn cancellation into a choice.
- An inactive contact depends on cadence: a daily sender needs a longer window than a weekly one, and the count of consecutive sends with no click is more reliable than elapsed time. Simple signals: few opens, no recent purchase, several campaigns in a row ignored.
- Long-silent subscribers get a short final sequence asking whether they still want the messages (7.5); contacts who do not respond are suspended, not deleted at once, and suspended contacts do not return to regular sends. Suppression lets you recognise them if they return and avoids re-adding them by mistake.
- When several sequences run in parallel, the total number of messages a contact receives matters more than the frequency of any single sequence; track complaints and unsubscribes across the whole programme.
**Moves.** Score with clicks and purchases rather than opens, because mail privacy features make opens unreliable; check which flows a contact could match at the same time and decide in advance which one wins.
**Evidence.** platform-statement and practitioner.
**Trade-off.** Suppression keeps reputation clean and shrinks reach.
**Does not hold when.** A contact asks to be erased: data-protection requests are handled separately and verified against the current rules.

## 8.6 Inactivity windows and re-engagement sequences
**Principle.** Inactive contacts can be found with simple signals (few opens, no recent purchase, several campaigns ignored), and the window must follow the send frequency. A re-engagement offer is a test of interest, not a discount sale.
**How it works.** Guidance from vendors gives orientation only: one platform suggests about three to six months of inactivity for weekly senders and one to two months for daily senders; another vendor guide gives roughly 30 to 45, 60 to 90 and 90 to 180 days for daily, weekly and monthly senders. Count consecutive unclicked sends alongside elapsed time.
**Moves.**
- Choose the window from your own cadence and check it against your own open and click data.
- Send two or three emails at least a week apart: a reminder of value that acknowledges the silence, an incentive or useful resource, then a clear last-chance message; offer a way to update preferences and make unsubscribing easy.
- Contacts who never respond are moved off normal campaigns: suspend them with a grace period (one vendor suggests one to two weeks), keep the status on the contact and exclude them from regular sends; raise volume gradually when old contacts are reactivated.
- Have each preference-centre choice write a field or tag, and let automations use it; ask subscribers from time to time whether they still want the mail.
**Evidence.** platform-statement and vendor-benchmark. Sources disagree on the exact windows, as above; the guidance sets no removal threshold, so decide it from your own data.
**Trade-off.** A short window protects reputation and may drop slow but real readers.
**Does not hold when.** The relationship is a rare, yearly purchase; long silences are normal.
**Risk.** Deleting quiet contacts loses the record that they must not be emailed; suppress instead. Mailbox providers advise not to send to people who did not ask for mail.

## 8.7 Pre-send technical check and warming up
**Principle.** Before scheduling, send a test to yourself, open it on phone and desktop and click every link. Authentication is necessary but not sufficient; engagement and a gradual ramp carry the rest.
**How it works.** A wrong tracking parameter spoils the analysis and a missing unsubscribe option harms delivery. A sender with no history that jumps to a peak risks limits or loss of reputation.
**Moves.**
- Check that the tool inserts a visible unsubscribe link and the one-click unsubscribe headers providers require, and that the sender is clearly identified.
- Check addresses with a verification service before a large send, as one practitioner suggests, and remove or suppress contacts who do not engage; do not buy lists.
- Warm up in the weeks before a large send: start with a small engaged group, grow volume steadily, send useful content to the most active people; keep complaints under the provider's stated target and away from its limit.
- Read opens with caution, because some mailbox privacy features inflate them; use clicks as the main signal. That point comes from practitioner observation, not an official source.
**Evidence.** platform-statement for provider requirements (snapshot 2026-12-04; one provider's rules apply from February 2024 to senders of more than 5,000 messages a day; its guidance gives no deadline for processing unsubscribes while another asks for two days) and practitioner for the rest.
**Trade-off.** Warming takes weeks and protects every later send.
**Does not hold when.** You send below the bulk thresholds; the test, consent and unsubscribe steps still apply.
**Risk.** Waking a cold list for the first time on a peak day, or buying a list (spam complaints and reputation damage); warm gradually and collect consent. Regulated and changing: dated theory, Italy/EU, snapshot 2026-12-04; verify the current text.

## Checklist
1. SPF and DKIM before the first send; DMARC at "none" first.
2. Complaint rate under the provider's stated limit; volume ramped gradually.
3. Explicit consent; first email delivers the promise.
4. Transactional and promotional streams separate.
5. Inactive contacts suppressed after a short final sequence.
6. Verify current provider and legal text.
