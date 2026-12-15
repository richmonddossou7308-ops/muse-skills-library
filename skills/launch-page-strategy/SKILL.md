---
name: launch-page-strategy
description: Decide what a launch, landing or product page must say and prove before any design or motion work. Use for a landing page, launch page, waitlist, pricing page copy or conversion brief, including requests about a headline, call to action, objections, proof or "what should the page say". Establish the audience, offer, traffic context and credible evidence, then deliver a story brief for cinematic-scroll. Use for new pages or message revisions, without prescribing a visual style or inventing business facts.
metadata:
  version: 3.1.0
---

# Launch Page Strategy

Source: MustBeSimo/web-design-studio (MIT), text-only recovery. Linked
references (page shapes, story brief template, waitlist example) not copied.

Decide what the visitor needs to understand, believe and do. This skill
produces the story brief that directs the page. Strategy first, then design,
then motion. Do not begin a layout or animation merely to discover what to say.

## Direct handoff for a settled offer

When the brief supplies one audience, one offer, the approved CTA and
destination, and a simple proof list, finish here. Missing price/testimonial/
registration policy belongs in the editorial gaps.

1. Write a decision note: audience and arrival context, offer, evidence, open
   questions, primary action, indexing recommendation with reason.
2. Compose visitor copy from the supplied offer and proof, keeping factual
   scope. A link to a file does not establish whether it is free, its fields,
   or what happens after clicking. Put the approved link on its own line.
   Keep undocumented terms in the decision note (no refund policy supplied →
   copy neither promises refunds nor declares purchases final). Preserve
   explicit exclusions.
3. Deliver visitor text separately as `page-copy.md` (in chat: heading
   `## page-copy.md` + fenced Markdown block). Builder preserves each heading
   whole, same visible text/casing/punctuation, exact link labels/destinations.
   Compare each material promise, denial and disclaimer to the original brief.
   If a clause's only source is missing information, delete it.

For positioning choices or complex proof sequences, continue below.

## When this fires

- A launch, landing, product or waitlist page needs a clear argument.
- Improve a headline, call to action or pricing page copy.
- Competing actions, unanswered objections or weak proof.
- "What should the page say" before how it should look.

A visual repair with settled copy does not need a new strategy brief.

## Establish the inputs

Read the brief, existing page, supplied copy and proof. Identify one audience,
one offer, one primary action. Competing equal-weight actions above the fold
are a defect: choose the intended next step, explain where secondary
navigation belongs without removing necessary access or legal information.

Ask only for missing information, in one batch: intended action, traffic
source, offer details, evidence that would change the message. Continue with
stated reversible assumptions; never turn an assumption into a customer fact
or promise. Separate known facts, proposed wording and unresolved inputs;
leave material missing facts explicitly unresolved.

## Preserve truth and identity

Never invent claims, numbers, customer names, logos, testimonials, guarantees
or prices. Use only proof whose source and permission are established. Keep
supplied copy verbatim unless rewriting is requested. The brand decides
voice, casing and visual system; this skill sets no font, colour, spacing or
motion values. Use a verified number/timeframe/named outcome instead of a
vague benefit when evidence supports it; without a supported metric, describe
the observable task or result plainly.

## Build the argument

### Match the arrival promise
Record traffic source and what the visitor already believes. The promise they
clicked must be the promise they find on arrival; flag mismatches rather than
compensating with stronger unsupported copy.

### Choose the action and offer
Offer in one sentence, action as verb plus outcome. Clarify what happens
after the click and any supplied commitment, eligibility or cost. A pricing
page may compare options with one primary decision clear; do not invent plan
features or terms.

### Put proof beside its claim
Pair each factual claim with its demonstration, source, specification, result
or approved quotation in the same reading beat. Name evidence gaps and remove
unsupported claims from publishable copy.

### Answer objections in order
Top three objections, or mark unknown rather than fabricating. Each gets a
section answering it with available evidence, ordered by visitor questions
(understanding, believing, deciding). Do not bury a decisive condition in an FAQ.

### State the actual risk reversal
Use a trial, cancellation term or guarantee only when documented, preserving
conditions. For a free/open-source tool: licence, cost, what installing
changes, data it sends, how to remove it.

## Choose the page shape

Familiar audience, one offer/destination → single-action shape. Otherwise
select proof-first, education-first, single-action or comparison with a
visitor-tied reason. Keep only sections that advance the decision. Set an
observable acceptance check; an outline is not evidence conversion will improve.

## Decide search intent

Per URL: noindex for time-bound/ad-only, index for evergreen organic with
title, description and plain-language FAQ from supported answers. Record
decision and reason; hiding a link does not establish exclusion from indexing.

## Output and handoff

- **One offer, one action, simple proof:** short decision note (audience,
  arrival promise, offer, action; proof, unresolved objections/terms, indexing
  decision). Complete even without price or testimonial.
- **Multiple offers/actions or complex proof:** full story brief template.

Hand builders a separate `page-copy.md` with only visitor-facing text in
reading order and Markdown links to approved destinations; link the primary
action only when approved. Instructions, rationale, assumptions and
unresolved facts stay in `story-brief.md`. Instruct verbatim rendering; check
the rendered page for added/altered claims. Before release, compare each
sentence with inputs; delete payment/registration/delivery terms lacking
exact source wording. A URL supports a destination, not what happens after.

Read the brief as the builder: approved CTA destination, each proof asset,
publishable vs unresolved copy distinguishable from brief + assets alone?
Repair ambiguity. Return brief location, chosen page shape, unresolved facts.
The brief goes to `cinematic-scroll` if installed and implementation is
requested; it does not authorise publication, invented proof, or a claim of
improved conversion.
