---
name: elearning-storyboard
description: Convert an SOP, policy, slide deck or SME notes into a screen-by-screen e-learning storyboard (objectives, on-screen text, non-duplicating narration, specific visuals, interactions/triggers, knowledge checks with per-option feedback, developer and accessibility notes, seat-time, assets, tracking spec) for Storyline/Rise/Captivate/iSpring. Use for e-learning storyboard or SOP-to-module conversion. Not for deciding if e-learning is right.
---

# eLearning Storyboard

## When to use / When NOT to use

- **When to use:** SOP/policy/deck/SME notes must become a self-paced module; first-draft storyboard for SME review; consistent format across designers.
- **When NOT to use:** deciding whether e-learning is the right solution (training-needs-analysis), a single video, or a scenario-only module (branching-scenario-builder, then storyboard the wrapper here).

Turn raw content into a storyboard a developer can build without guessing and an SME can review before build time is spent. One job per screen, interactions make learners think, narration and on-screen text complement each other, accessibility specified per screen. Source: DealNow elearning-storyboard, MIT, text-recovered.

## What you need

1. Source content and SME.
2. Audience and performance objectives (what they must do afterwards).
3. Authoring tool: slide-based (Storyline/Captivate/iSpring: slides, layers, triggers, states) or block-based (Rise: stacked blocks). Rows change accordingly.
4. Seat-time target (typical 10-20 min/module), narration yes/no, translation languages.
5. Delivery: LMS, tracking standard (SCORM 1.2/2004, xAPI, cmi5), completion rule, pass mark.
6. Standards: brand guide, accessibility target (often WCAG 2.1/2.2 AA), mandatory legal wording.

## Process

1. Write performance objectives first and the final assessment proving each. Content serving no objective goes to a resource PDF or is cut.
2. Map content into one-idea chunks, must-know vs nice-to-know. Sequence: context → process/concept → practice → assessment.
3. Choose screen type per chunk: context, concept, step-by-step, demonstration, scenario decision, practice, knowledge check, summary, resources. Interaction only when learner must decide/sort/apply/predict; click-to-reveal hiding text is not an interaction.
4. Write each screen:
   - On-screen text (OST): headings, key terms, labels, short steps. With narration keep to keywords; without, ~50-100 words/screen.
   - Narration: conversational, explains/connects; never reads OST word for word.
   - Visuals: specific ("photo of pallet with broken corner board, close-up"), not "relevant image".
   - Interaction/navigation: learner action, triggers, states, layers, what unlocks Next.
   - Feedback: per option, why right/wrong in 1-2 sentences.
   - Developer notes: variables, timing, animation, master reuse.
   - Accessibility: alt text or decorative, reading/focus order, keyboard access, captions/transcript, colour never the only cue, no drag-and-drop without keyboard alternative.
5. Knowledge checks as application questions: workplace situation + decision, distractors from real mistakes, at least one per objective.
6. Estimate seat time: narration ~140 words/min + OST reading ~200 words/min + 30-90 s per decision. Compare with target and trim.
7. Review cycle: SME storyboard review (cheapest changes), alpha build, beta with real learners, final. Comment log with screen IDs.
8. Specify tracking: completion rule, attempts, what is reported to LMS.

## Output format

```markdown
# Storyboard: module title vX
Audience / Objectives / Tool / Tracking / Completion
Seat-time estimate (narration words, OST words, interactions)
| Screen ID | Title | On-screen text | Narration | Visuals | Interaction/navigation | Feedback | Developer notes | Accessibility |
## Asset list (source and licence)
## Glossary
## Review log (screen ID, reviewer, comment, decision)
```

## Example (excerpt)

Warehouse near-miss SOP, Storyline narrated SCORM 2004 ~12 min: screen 1.2 defines near miss with a fallen-pallet photo and story narration; 1.4 multi-select photo cards "which should you report?" with per-card feedback and checkbox tab order; 1.6 three reporting steps with captioned clips. Seat-time check totals narration + OST + interactions against target and names the screen to trim.

## Edge cases

- Rise-style: block rows instead of slides; narration optional; design for reading first.
- Translation: no text baked into images, ~30% expansion room, avoid idioms, OST+narration same row.
- Mandatory wording: quote exactly in OST, explain in plain narration.
- Software training: watch/try/test simulation modes with exact click path and field values.
- No narration: explanation in OST, shortened, more visuals.

## Common mistakes

- Narration reading the screen aloud.
- Long policy screens with Next button (page-turner).
- Trivia knowledge checks.
- "Correct!/Incorrect" feedback with no explanation.
- Drag-and-drop/hotspot with no keyboard alternative.
- Development before SME storyboard sign-off.
