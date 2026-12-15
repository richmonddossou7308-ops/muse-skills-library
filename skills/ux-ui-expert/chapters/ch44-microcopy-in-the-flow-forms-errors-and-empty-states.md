# Chapter 44: Microcopy in the Flow: Briefs, Forms, Errors, Empty States, Links and Permissions

## Purpose
How interface text is planned, written and tested as part of the user flow. It extends the three C's and the typography laws of ch21 with the working method and the recurring states: forms, errors, empty screens, links, help and permission requests. Accessibility numbers are in ch43; conversational interfaces are in ch45; onboarding order and pre-permission screens are in ch38.

## 44.1 Write the copy as part of the flow
**Principle.** Microcopy is designed with the flow, not added afterwards to fill gaps in a layout.
**How it works.** If the purpose of a screen cannot be said in one sentence, the problem is upstream of the copy.
**Moves.**
- Answer three questions first: who the person is, what situation they are in, and what they must be able to do.
- Write a one-page brief: screen goal, audience, constraints (space, technical, legal, brand), possible states (empty, error, success, loading) and decisions taken. Settle the difficult states first.
- Hold a short meeting with design, product and engineering on error and edge states, the ones most often forgotten.
- Decide how much content is needed, in what form and where; be willing to cut or move material.
**Evidence.** platform-statement (screen purpose and content decisions); general (the brief format, which teams adapt).
**Trade-off.** Up-front briefing costs time on small screens; scale it to the stakes of the screen.
**Does not hold when.** The screen is trivial and its states are already covered by a documented component.

## 44.2 Every text has one function
**Principle.** Each piece of interface text should orient, label, instruct, reassure, warn, confirm or persuade; text with no function, or two conflicting ones, is removed or changed.
**How it works.** Naming the function exposes decoration and duplicates. Wording should say what happens next.
**Moves.**
- Classify the texts of a screen in a four-column table: text, function, who reads it and when, expected outcome. An empty outcome column marks decoration; when two nearby texts say the same thing, delete one.
- Name the outcome on buttons ("Save changes") rather than generic words such as "Submit" or "OK" where a clearer verb exists. In confirmation dialogs use specific pairs such as "Leave" and "Stay" instead of "Yes" and "No".
- Write two variants and read them aloud; if a version does not sound like something you would say, rewrite it.
- Use jargon only when the audience already uses it; otherwise use everyday words and short sentences.
- Do not promise what the system does not control ("Send a code" rather than "Receive a code" when delivery can fail). For money, health and personal data, show costs, limits and conditions in the main flow, not in a tooltip.
**Evidence.** practitioner (function table, jargon, promises); platform-statement (button naming, reading aloud).
**Trade-off.** Specific labels are longer than "OK"; space constraints may force a shorter verb.
**Risk.** Hiding costs or limits in a tooltip erodes trust and can mislead; in regulated sectors check the applicable rules. Safe alternative: show them where the decision is made.
**Does not hold when.** A single generic word is the platform convention for that control and users already expect it.

## 44.3 Forms, validation and error messages
**Principle.** An error says what happened and how to fix it, in plain language, without blaming the person; a form asks only for what the process needs.
**How it works.** Errors are specific to the error type and sit next to their source; validation timing decides whether help feels useful or hostile.
**Moves.**
- Keep a visible label above or beside every field. A placeholder is not a label: it disappears when typing and is easy to mistake for a filled value. Use placeholders only for examples, and put the expected format in help text.
- Write each message for its error type (empty, too long, wrong format), reuse the field's label wording, name the field, suggest the fix and preserve what the person already typed. Avoid "invalid", "please", "oops" and blame such as "you forgot". Short, active sentences with the key information first.
- Do not rely on colour alone; describe the error in text. Where an error appears both beside its field and in a summary, use the same wording.
- Validate when the person leaves the field or the input reaches its expected length, not while they are still typing and not before they have started. Clear the error as soon as the value is corrected.
- Keep the number of fields to what the purpose requires, since each extra field can make people abandon the form, and set a max-width so fields stay a readable length.
- To fix a complex form: find where people abandon it (field-level data, session traces), then improve labels, grouping and wording in that order. Ask first for what people know by heart; fields that need a document come later with help text saying where to find the information; explain why an unusual item (a plate number, a date of birth) is requested.
- Login: one generic message ("Check your email and password") that does not reveal which credential is wrong; keep both labels visible, offer show/hide for the password, and put a forgotten-password link and a sign-up route where people expect them. Confirm the wording with the security team.
**Evidence.** platform-statement (error wording); primary-source (label, text-description and colour criteria); practitioner (form repair order); vendor-benchmark (validation, one vendor study, figures not carried).
**Trade-off.** Validation on leaving a field gives later feedback than on-keystroke checks, but avoids false errors.
**Risk.** Validating before the person has started typing creates false errors.
**Does not hold when.** A field must be checked live for a reason the person can see (availability of a username). A progress bar may reduce abandonment, but this effect is unverified.

## 44.4 Empty screens and first screens
**Principle.** An empty screen states its status, explains its purpose and gives a direct next step; a blank first screen stalls new users.
**How it works.** Precision about system state builds trust; a path out of emptiness builds momentum.
**Moves.**
- Say the state exactly (for example, no records for the selected range) and never show "no results" while data is still loading.
- Teach what the area is for in context, and offer a direct route such as a create button or a documentation link; avoid instructions that say what to do but not how.
- Show the product at work, or realistic sample data the person can replace with their own, so they reach the first meaningful action. Test one onboarding change per sprint (sample data on first access, for instance) and measure activation by cohort before changing anything else (ch38).
**Evidence.** practitioner. The claim that many users never complete the first step out of fear of a wrong first move is testimony, not measured data.
**Trade-off.** Sample data must be clearly marked as sample and easy to remove.
**Risk.** A blank panel, or a slogan with no action, loses trust.
**Does not hold when.** The area is rarely visited and the empty state is already obvious from context.

## 44.5 Labels, abbreviations and links that work alone
**Principle.** Text should make sense without sight and without internal jargon, and a link should say where it goes.
**How it works.** Screen-reader users hear links and labels out of context; a bare "read more" fails.
**Moves.**
- Write link text that names the destination ("Read the guide to choosing a plan"). Links to the same target use the same text; links to different targets use different text.
- Use action labels that do not presuppose sight: "See all" rather than a generic "Show", "Watch" rather than "Play" for a video.
- Spell out what an abbreviation stands for (a six-digit code instead of OTP) and write symbols so a screen reader reads them correctly. In multi-step flows, say what to do at each step and how long it takes.
- Read the screen aloud with a built-in screen reader and note where the text stops making sense.
**Evidence.** primary-source (link purpose criterion); platform-statement (labels, abbreviations).
**Trade-off.** Longer link text can crowd a layout; descriptive context nearby may do the work.
**Does not hold when.** The link purpose is clear from its immediate context. Accessible and inclusive are separate checks: passing one does not guarantee the other. Verify the current text of the standard.

## 44.6 Readers scan: write inside the layout
**Principle.** People scan new pages rather than reading word for word, so structure carries as much of the message as the words.
**How it works.** An older usability study reported that most users scanned and few read word for word; the scanning pattern appears mainly when text is unformatted and the reader is in a hurry.
**Moves.**
- Put the key points in the first two paragraphs; open headings and subheadings with the most informative words; one idea per paragraph; bold a few key terms; use lists for lists and processes; cut superfluous text.
- Keep each heading next to the text it introduces and separate unrelated blocks with white space. Proximity can override similarity of colour or shape; on mobile check stacked columns, because stacking can separate things that belonged together on desktop.
- Check the text on a phone before publishing.
**Evidence.** vendor-benchmark (scanning studies, dated: orientation only, re-check before quoting figures); practitioner (proximity).
**Trade-off.** Scannable layouts shorten nuance; keep detail one step away.
**Does not hold when.** The reader is committed to reading (a long-form article they chose); the scan pattern is not a universal law.

## 44.7 Help and permissions at the moment of need
**Principle.** Help should appear when the user needs it, not as a forced tour at the start; a permission is explained before the system asks.
**How it works.** Tours shown out of context are often skipped and forgotten. A bare system dialog gives no reason.
**Moves.**
- Prefer pull-style help: shown on a signal of need, easy to dismiss and to find again, revealed progressively, without explaining conventional elements. Use a short tutorial only for a genuinely new interaction model, and let the person perform the task rather than watch it.
- Before a system permission dialog, show a short message that says what is needed and what the person gains ("We need the camera to scan the document").
- Ask only for the data the main function needs; prefer system pickers to full access to photos or contacts; explain each permission in its usage text; offer a manual fallback (typing an address) if location is declined; never force the person to enable notifications or location to use the app.
**Evidence.** practitioner (pull help; effect to be measured per product); general (pre-permission message); platform-statement (data minimisation and fallbacks, a dated snapshot 2026-12-04).
**Trade-off.** A pre-permission screen adds a step; keep it to one line and one choice.
**Does not hold when.** The platform already shows a self-explanatory prompt for a core function. The claim that people who refuse rarely reverse the choice is unverified. Permissions touch personal data: verify the current platform and data-protection text; this is not legal advice.

## 44.8 Test the wording and keep rules next to components
**Principle.** Tools flag problems, people judge wording, and the rules live in the design system.
**How it works.** A quick test with a few people shows where text fails before it ships; text rules written next to the components they govern start every new screen from a tested base.
**Moves.**
- Ask five people what they think will happen if they tap a given button; note where each hesitates. Cycle: peer review, content and legal review, user testing, monitoring after release. Check the perceived tone, since it is not always the intended one.
- For each component (button, error, tooltip, dialog, notification) record purpose, length rules, tone and right and wrong examples (ch46).
- Test text inside the real layout, keep a string table with versions, languages and length limits, and treat readability tools as pointers, not verdicts. Tool names change; the practice is stable.
**Evidence.** practitioner (five-person check; a heuristic for small qualitative checks, not a statistical guarantee); platform-statement (rules inside the design system).
**Trade-off.** More review stages slow release; scale them to the risk of the text.
**Does not hold when.** The text is legally prescribed wording that cannot be changed.

## Checklist
- [ ] Screen purpose in one sentence; states (empty, error, success, loading) listed.
- [ ] Each text has a function and an outcome.
- [ ] Visible labels; placeholders only for examples; errors specific, next to the field, no blame.
- [ ] Validation on leaving the field; error cleared on correction.
- [ ] Empty states say status, purpose, next step.
- [ ] Links name their destination; abbreviations spelled out.
- [ ] Key point first; headings informative; checked on a phone.
- [ ] Help on demand; permission explained first; data minimised.

## Connects To
ch21 (three C's, widows), ch36 (content model), ch37 (prescriptive errors), ch38 (onboarding, pre-permission), ch43 (contrast, focus), ch45 (chat and voice), ch46 (text in the system).
