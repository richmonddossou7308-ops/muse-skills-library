# Chapter 3: Calls to Action, Forms, Trust and Testing

## Core Idea
A call to action (CTA) converts when the **value looks high, the risk looks low, it is easy to find, and it fits how ready the visitor is**. Proof lowers risk. Forms add friction and must earn every field. Tests prove what works, but only when changes are large enough and traffic is sufficient; small sites lean on user observation.

## 3.1 Why a CTA fails
- **Principle**: Four causes explain most weak CTAs.
- **How it works**: (1) low perceived value ("contact us", "subscribe to the newsletter" with no reason); (2) high perceived risk (unclear what happens after the click, a commitment too early); (3) buried position (footer, below the fold, absent on most pages); (4) disconnected from the sales process (leads arrive and nobody answers fast, or nobody qualifies them).
- **Moves**: Make the offer concrete (what they get, how long it takes, what it costs or that it is free); reduce risk (no obligation, cancel anytime, a guarantee you can honour); show the CTA on every page and repeat it down long pages; show progress when the step has several parts; say what happens after the click. Phone number and opening hours in the header help service businesses.
- **Evidence**: Practitioner consensus.
- **Does not hold when**: The visitor is not ready; a harder CTA reduces results (3.2).

## 3.2 Two levels of CTA
- **Principle**: Offer one ask for people ready to act and a softer one for the rest.
- **Moves**: Ready: quote, demo, booking, purchase. Not ready: guide, checklist, calculator, free trial, comparison. Match to the stage the content serves: someone reading a "how does it work" article is in curiosity, not intention. For every ready buyer there are several undecided ones, so the soft path usually deserves as much design as the hard one. Link the soft path to follow-up ([ch05](ch05-funnels-lead-magnets-and-email.md)).
- **Evidence**: Practitioner consensus.
- **Trade-off**: Two CTAs can dilute attention; keep one primary and one visibly secondary.

## 3.3 Forms
- **Principle**: Every field costs completions. Ask only what you will use, and say why.
- **Moves**: In long journeys show one question at a time with a progress bar; make personal data optional where possible; explain why a phone number is needed. Put name and email early, phone last, in interactive tools. Use pop-ups sparingly: a time delay of several seconds with an email or phone ask is the mildest variant; aggressive, identical pop-ups for all visitors, and exit pop-ups on mobile, hurt. A long form can filter out low-quality leads **only** when the offer is costly to produce and you want the filter; otherwise it just loses leads.
- **Evidence**: Practitioner consensus; the "filter" use is **Position**.
- **Does not hold when**: Regulation requires specific fields or consents; follow the rules for your market.

## 3.4 Trust and proof
- **Principle**: A stranger needs reasons to believe you.
- **Moves**:
  - Put proof near the CTA and high on the page: ratings with their number, customer statements with a name and context, recognised partners, certifications you hold, press you earned.
  - A very high but not perfect average with a visible count reads as more believable than a flawless score; show the number of reviews.
  - Ask for reviews automatically after use (time the request after delivery or after the first result; for services, a gentle request on a schedule).
  - With no reviews yet, an honest verdict from the owner is better than inventing any.
  - Third-party sources outweigh your own claims.
- **Evidence**: Practitioner consensus for placement and timing; the exact time windows are **Position**.
- **Hand-off**: `ux-ui-expert` ch37 covers perceived quality and trust levers in depth.
- **Does not hold when**: The reviews would be solicited in exchange for payment or hidden filtering of negatives; see [ch08](ch08-mistakes-risky-practices-and-limits.md).

## 3.5 Designing a test
- **Principle**: Test large, meaningful changes one at a time; small tweaks need huge traffic.
- **How it works / sequence**:
  1. Pick the page with the biggest loss in the funnel ([ch01](ch01-diagnosing-a-site-that-does-not-convert.md)).
  2. Gather quantitative and qualitative evidence for a hypothesis (surveys, chat, recordings).
  3. Change one thing (headline, offer, layout of the CTA block), split traffic evenly into two versions, run for full weekly cycles, decide a stop rule before starting.
  4. Record hypothesis, dates, versions and result; keep a log.
- **Moves**: A common orientation is 95% to 99% statistical significance. Small sites may never reach it: decide with larger changes, longer windows, and qualitative checks, and do not leave a test running for months waiting. Avoid several simultaneous tests on overlapping pages. Too many experiments bring diminishing returns; keep the pipeline short.
- **Evidence**: Practitioner consensus for method; the significance level is **Contested** for small sites.
- **Trade-off**: Fast, cheap experiments learn more than rare perfect ones; but a test that takes more than a day or two to build is probably too big for a quick-win round.
- **Does not hold when**: Traffic is below what the test needs; use user tests and before/after comparisons with caution (see `scientific-thinking`).

## 3.6 Testing with real people
- **How it works**: Recruit three to five people close to the target; give a task ("find the price of X and request a quote"); watch silently; note hesitations and wrong clicks; ask what they think the site offers. Include at least one person with low technical confidence.
- **Moves**: Test on a real phone, not only a resized window. Fix the top problem, retest.
- **Evidence**: Practitioner consensus.
- **Hand-off**: `ux-ui-expert` ch27 (recruiting and running sessions) and ch08.

## 3.7 Reviews and the doubts they answer
- **Principle**: Reviews answer a buyer's doubt before the sales conversation starts, and the effect is larger when the perceived risk of buying is high.
- **Moves**: Read your own and competitors' reviews to find the doubts (price doubts ask whether it is worth it; reliability doubts ask whether it arrives on time) and write pages and messages that answer them. Reply to negative reviews too: it shows someone is listening. A very high average can look less credible than a slightly lower one, so a perfect score is not the goal; keep reviews authentic and negative ones visible with a reply.
- **Evidence**: primary-source for the effect and the rating band; the study concerns online retail products, so use it as an indication for services.
- **Sources disagree:** the primary study places the highest purchase likelihood between about 4.0 and 4.7 stars, while a secondary summary reports a narrower band of 4.2 to 4.5. Treat the band as rough.

## 3.8 Incentives, scarcity and trust signals must be real
- **Principle**: An incentive works when it reduces an anxiety or adds a real benefit; a scarcity message works only if the limit is real. Trust signals (reviews, order counts, guarantees, shipping) must be real, dated and sourced.
- **Moves**: Name the anxiety the offer removes (cost, risk, effort) before adding a bonus. If a limit is stated, make it true and checkable. Read counts from the real data source, show date and origin, keep the source for audit. Scripts that write to the page can flicker and break after a theme change: check after each update.
- **Evidence**: general.
- **Risk**: Simulated counters and fake "recent purchase" messages. *Safe alternative*: real data or none. **Regulated topic** (consumer protection, Italy/EU, snapshot 2026-12-04): rules on unfair commercial practices prohibit misleading information and aggressive techniques; the details on fake reviews and urgency messages were not checked here; verify the current text.

## 3.9 Exit-intent pop-ups
- **Principle**: Exit-intent detection depends on the device. On desktop it watches the pointer moving toward browser controls; on mobile it relies on fast upward scrolling, inactivity or the back button, which are noisier signals.
- **Moves**: Show it on high-intent pages (cart, checkout, pricing) and only after obvious usability problems are fixed. Give the close button the same visual weight as the offer, keep touch targets at least 44 by 44 pixels, allow one per session, test with the keyboard, and measure views and closes with events. Mobile is usable only under these rules, with a noisier trigger and a test against a no-pop-up control: the blanket warning against exit pop-ups on mobile in 3.3 applies to aggressive, identical, hard-to-close versions, not to ones that follow these rules.
- **Evidence**: practitioner; vendor figures are not reproduced.
- **Does not hold when**: The pop-up collects an email without valid consent; consent is a regulated topic (data protection, Italy/EU, snapshot 2026-12-04): verify the current text.
- **Hand-off**: Experiment design for any of these is in [ch10](ch10-experiment-design-and-statistics.md).

## 3.10 Button cues, labels and layout laws
- **Principle**: An element looks clickable only when it shows the familiar cues of a button, so non-clickable elements must not borrow them; a call to action works with one clear button, a short specific label and the same label for the same action everywhere.
- **Moves**:
  - Keep at least one cue (a rectangular shape, preferably with rounded corners, perhaps a thin border) even in flat design; use a colour that stands apart from the rest of the palette and keeps the contrast the button text needs.
  - Label: two to four words with a verb that states what happens; avoid unclear wordplay and a bare "OK". Place it where the eye ends naturally (usually bottom or right), with white space around it and enough size to be the second point of entry after the title. In a single post or banner use one button: several equal options compete and none wins.
  - Two usability laws serve as layout checks, not guarantees: more choices slow decisions, and targets that are larger and closer are faster to reach. Reduce competing choices and give the main action a large, near target. The laws are summaries from a UX compendium: verify them against the original research before relying on them.
  - Recall check: run the five-second test of 2.2, asking what they remember; if it is not the intended message, the hierarchy is not working however attractive it looks ([ch02](ch02-offer-clarity-and-landing-page-structure.md) 2.2).
- **Evidence**: practitioner for cues, label and placement (interface practice; test with the real audience); general for the laws; the five-second check is a small-sample practical test, not statistics. In static graphics a button is only a simulation of an action.
- **Risk**: Giving button styling to a title or decorative element, or link styling to plain body text, makes users try to click it. *Safe alternative*: reserve button and link styling for real actions and links, and create emphasis through size or weight.

## Common Mistakes
- "Contact us" or "learn more" as the only action.
- A CTA only in the footer.
- Asking for a phone number and company size before any value.
- Many colours and competing buttons.
- Testing a button colour with little traffic.
- Reading a test result at the first spike.
- Fake or filtered social proof.

## Checklist
- [ ] Primary and secondary CTA defined per page
- [ ] Offer concrete, risk reduced, next step stated
- [ ] CTA visible without scrolling and repeated on long pages
- [ ] Form fields justified; optional where possible
- [ ] Proof next to the CTA, with real numbers
- [ ] Hypothesis, stop rule and log before each test
- [ ] At least one real-person test on mobile

## Connects To
- [ch02](ch02-offer-clarity-and-landing-page-structure.md), [ch04](ch04-persuasive-copy.md), [ch05](ch05-funnels-lead-magnets-and-email.md).
- `ux-ui-expert` ch09 (experiment design), ch27, ch37, ch42; `scientific-thinking` for evidence and small samples.
