# Chapter 14: Client Drafts, Claim Checks, Monitoring and Clip Review

## Core Idea
Several small jobs share one rule: the model produces a candidate, and a person checks it against a source before anything reaches a client, a customer or the public. This chapter collects the jobs not covered elsewhere: profile and sales copy, objection handling, price monitoring, text extracted from images and automatic clip tools. Where client or personal data is involved the points are Italy/EU theory, snapshot 2026-12-04: **verify the current text** and ask a professional.

## 14.1 Profile and sales copy: claims are checked, data stays out
- **Principle**: Generated profile or bio copy must be checked line by line. The model must not invent results, numbers or stories, and it must not receive confidential client data.
- **How it works**: The prompt carries the audience, the goal, the starting text, the tone and the length, plus an explicit ban on invented numbers and on a list of banned words. Ask for several alternatives, then ask the model to list every claim that needs checking before publication.
- **Moves**: Treat each listed claim as open until a source confirms it. Never publish the first draft. For sales messages, give the model the product sheet and ask it to compare each claim with it, removing any claim without support; write the message sequence with an explicit ban on promises the product does not make.
- **Evidence**: practitioner (profile copy); platform-statement (a model may promise features that do not exist, so the product sheet is the reference).
- **Trade-off**: The self-check reduces unsupported claims but does not remove them; a person still reviews every message before it is sent.
- **Does not hold when**: The copy contains no factual claims (a pure tone exercise); the data-handling rule still applies.
- **Regulated part**: Sharing client data with an external service is a data-protection matter (EU rules, snapshot 2026-12-04); see ch07 on data classes. Verify the current text.
- **Risk**: Publishing the first AI draft or letting it invent results, statistics or stories. Safe alternative: claim list first, source for each, person approves.

## 14.2 Client work: the draft is the model's, the decision is the person's
- **Principle**: In client work the model drafts and prepares; the decision and the sending belong to the person responsible for the relationship.
- **Moves**: Use the model to prepare call summaries from past history, classify incoming requests, draft replies and explain reports. Read and decide each reply yourself. Connect client tools in read-only mode first and widen access only after evidence (ch05 autonomy ladder, ch07 permissions).
- **Evidence**: general working rule.
- **Does not hold when**: Replies are routine, low-stakes and gated by a classifier with a person on the uncertain ones (ch04).

## 14.3 Objections: prepare the frequent ones, hand over the rest
- **Principle**: For an assistant that answers customers by voice or chat, prepare answers for the most frequent objections and hand everything else to a person. For price, timing and competitor comparisons, one sentence plus an offer of a callback from a person is safer than an improvised answer. Complex requests are harder to automate.
- **Moves**: Write the answers to the five most frequent objections in the CRM, and write the handover rule for everything outside them. Set the handover threshold from your own call or chat data.
- **Evidence**: general (based on voice-interface guidance).
- **Trade-off**: A tight handover rule costs staff time; a loose one costs trust. Review a sample of conversations to tune it.
- **Does not hold when**: Requests are narrow and every outcome is reversible; then the handover list can be shorter.

## 14.4 Price and field monitoring: freshness and the right row
- **Principle**: A price monitor is only as good as its freshness and field accuracy. A cached page can show yesterday's price, and a field taken from the wrong row is the most frequent error.
- **How it works**: Disable or check caching when today's price is needed, and record the time of each capture. Space requests out so the target site is not overloaded. Before trusting an alert, compare the extracted field with the page itself.
- **Moves**: Keep the capture time next to each value; compare a sample of alerts with the live page; stop and report if a field is empty or jumps implausibly (ch10 status line).
- **Evidence**: general. Tool defaults change; check them in the current version.
- **Risk**: Heavy or disguised scraping can break a site's terms (ch08). Safe alternative: low request rate, official feeds or exports where they exist.

## 14.5 Text extracted from an image is proofread, not trusted
- **Principle**: Text read from an image by recognition must be proofread character by character; clean, straight, high-contrast images give better results.
- **Moves**: Photograph text straight-on with even light. Check accents, numbers and symbols one by one, and reread every price and number after extraction. If the original text cannot be recovered, rebuild it in a similar font. Results drop with handwriting, stylised fonts and non-Latin alphabets.
- **Evidence**: practitioner.
- **Risk**: Editing the text of someone else's material or of an official document can be improper or unlawful. Safe alternative: edit only material you have rights to, and label a changed document as an adaptation. Verify the current text of copyright and document rules.

## 14.6 Automatic clip tools propose, a person disposes
- **Principle**: Tools that cut clips from a long recording find candidate moments quickly but make cut-point and caption errors, so every clip is reviewed before publication.
- **Moves**: Upload one recording, select five to ten candidate clips, review each for cut points and captions, then publish with a call to action that points to the next step. Treat feature and accuracy claims of such tools as vendor statements and test on your own recordings. Consent and disclosure for people in the recording: ch06.
- **Evidence**: general; vendor claims unverified.

## Common Mistakes
- Publishing the first draft of profile or sales copy.
- Letting the model name features the product does not have.
- Improvised answers to price or competitor questions.
- Trusting a price alert without opening the page.
- Believing extracted numbers without rereading them.
- Publishing auto-cut clips unseen.

## Checklist
- [ ] Prompt carries audience, goal, tone, length, banned words and a ban on invented numbers
- [ ] Claim list produced and each claim matched to a source or product sheet
- [ ] No confidential client data sent to a service without a data-handling check
- [ ] Client tools read-only first; a person decides and sends
- [ ] Top objections written; handover rule defined
- [ ] Monitor records capture time; sample of alerts compared with the live page
- [ ] Extracted text proofread character by character
- [ ] Every auto-cut clip reviewed for cuts and captions

## Connects To
- ch04 (gates), ch05 (autonomy), ch07 (data classes, permissions), ch08 (claims, scraping risk), ch10 (extraction, status line), ch13 (where AI belongs).
- `copywriting-and-email-marketing` for copy craft; `lead-generation-and-crm` for CRM flows; `video-editor` for editing craft.
