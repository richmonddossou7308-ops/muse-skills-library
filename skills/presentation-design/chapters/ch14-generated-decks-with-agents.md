# Chapter 14: Generated Decks with an Agent: Sources, Data and Checks

## Purpose
Chapter 11 covers AI tools at the edges of the design process. This chapter covers a different case: an agent (or script) that builds a recurring, data-bearing deck such as a progress report, a monthly report or a client update. The risk there is not ugly layout but wrong or unsupported content, and brand drift from one run to the next. The rules below make the deck reproducible and checkable. Evidence labels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**.

## 14.1 Brand rules live in stable files
- **Principle**: If brand rules are retyped into each request they drift; if they are stored once as files, every generated deck applies the same rules.
- **How it works**: the rules are separated by topic so each can be corrected on its own, and the generator reads them before it builds anything.
- **Moves**: keep separate files for (1) colours with exact codes, fonts, logo use and margins; (2) the tone of voice with examples; (3) the standard structure of each deck type. Validate the setup with two or three test slides: a person marks what is wrong, and every correction is written into the rule files so it never has to be repeated.
- **Evidence**: general.
- **Trade-off**: the first setup takes a few rounds of corrections; afterwards each deck starts from a validated base.
- **Does not hold when**: the client's brand changes or a deck type is new; then the files are revised first and the test slides rerun.

## 14.2 Generate in stages from an approved brief
- **Principle**: Approve the story before the content and the content before the visuals; each approval is cheap to change, a finished deck is not.
- **How it works**: the brief covers the problem, the audience, the solution, the proof with its source, the offer and the desired action. The agent returns an outline first; a person corrects it slide by slide. Only then is the design applied.
- **Moves**: (1) write the brief with the data in it or in a file; (2) ask for the outline as a text file and correct the story there; (3) approve slide content in short sessions, one slide at a time; (4) apply the design constraints last. Make each title state the conclusion and replace long lists with a diagram or one figure. For a process deck, list steps, roles, inputs, outputs, timings and risks on a page first, then give one slide per phase or one flow diagram plus a summary slide, and ask the agent to report where the process is ambiguous, since ambiguities appear only once they must be written down. Confirm the sequence of steps with a person before laying out any slide.
- **Evidence**: general for the staging and message rules; practitioner for the outline-first method (reports from practice, not measured).
- **Trade-off**: more human checkpoints than a one-shot request; fewer rebuilds.
- **Does not hold when**: the deck is a throwaway internal draft; then a single pass is acceptable. Generated output is a fast draft: final graphics for a client still need professional review.

## 14.3 Every claim needs a source sentence
- **Principle**: A deck built from a transcript, notes or reports can turn an opinion into a fact. A claim without a traceable source is marked, not stated.
- **How it works**: for each important claim the agent records the proposed value, its status (confirmed, conditional or unknown) and the exact sentence it came from, with its position (for example the time in a recording).
- **Moves**: show the source sentence next to the claim in the review file, not on the slide. A claim with no source is marked "to confirm". A conditional statement ("if the supplier answers, two weeks") never becomes a confirmed date. A slide saying "two weeks delay" must be traceable to the sentence that supports it.
- **Evidence**: practitioner (community testimony consistent with the rule; not measured).
- **Trade-off**: the review file is longer than the deck.
- **Does not hold when**: the content is the author's own opinion, labelled as such.

## 14.4 Figures come from a data file, not from the model
- **Principle**: A language model writes text well and calculates unreliably, so figures must not originate in it.
- **How it works**: progress percentages, budgets, counts and dates sit in a structured file (a table or a simple data format) that the layout reads. The agent writes titles and commentary around the figures and does not compute or invent them.
- **Moves**: a person checks each figure on the slide against the file. When the data changes, the file changes and the deck is rebuilt. Hypothetical figures in a demo deck are marked as placeholders (see the workflow in SKILL.md).
- **Evidence**: general.
- **Trade-off**: a small setup cost for the data file.
- **Does not hold when**: the figure is a one-off stated by the presenter and cited with its source.

## 14.5 Rebuild from the source; hand-edit only at the end
- **Principle**: During revision rounds, the story, the content and the structure live in one text file, so there is a single version of the truth.
- **How it works**: feedback changes the source file and the deck is regenerated. Manual edits to the final file are made only shortly before delivery, when no more rounds are expected.
- **Moves**: keep the story, content and structure in a text or YAML-style file; regenerate after every round; record any final manual edit so it is not lost at the next rebuild. Work in separate passes (story, then content, then design) and never send a deck to a client without a final human check of numbers, alignment and polish against the brief.
- **Evidence**: practitioner (community testimony; the hint came from an automatically produced summary, so treat it as indicative).
- **Trade-off**: hand-polishing mid-process is lost at the next rebuild.
- **Does not hold when**: only one round is expected; then editing the file directly is faster.

## 14.6 Each deck type defines what "verified" means
- **Principle**: An agent checks its work better when it is told how success is verified, and the answer differs by deck type.
- **How it works**: for each type, write what counts as checked: required structure, figures and where they come from, required sources, tone.
- **Moves**: to turn a progress deck into a monthly report, change only the structure file and rerun the same checks; the process stays the same. Giving the agent a way to verify its own output is a standard recommendation in assistant best-practice guidance.
- **Evidence**: platform-statement (one assistant's best-practice guide).
- **Trade-off**: the checks must be written once per deck type.
- **Does not hold when**: the deck type has no stable structure; then the human check carries the weight.

## 14.7 Automatic checks for form, a person for content and tone
- **Principle**: Measurable things are checked by the machine; judgment is checked by a person.
- **How it works**: the agent verifies fonts, colours, text overflowing its boxes and the number of slides. A person, usually the presenter, checks the content, and whether the wording sounds natural and not generic.
- **Moves**: run the automatic checks after each build and list failures; do the human pass last, with the source file open beside the deck.
- **Evidence**: general.
- **Trade-off**: the automatic pass cannot judge whether a title is the right takeaway.
- **Does not hold when**: nothing measurable is specified; then write the measurable rules first.

## 14.8 Deliver with a date and a version
- **Principle**: The client must know exactly which file they received, and sending stays a human decision.
- **How it works**: the file name carries date and version; the cover message is short; the deck is checked once more against the source before it leaves.
- **Moves**: send only after a person has approved the message, or leave it as a draft for approval. Keep the editable original (see chapter 15).
- **Evidence**: general.
- **Trade-off**: none beyond the extra minute.
- **Does not hold when**: the deck is for internal use only and a shared link always shows the latest version; then say so on the cover.

## Quick checklist
- [ ] Brand rules in files; two or three test slides approved and corrections stored.
- [ ] Brief approved, outline approved, then visuals.
- [ ] Each important claim has a source sentence or is marked "to confirm".
- [ ] Every figure traces to the data file.
- [ ] Revisions go through the source file; manual edits last.
- [ ] A written definition of "verified" for this deck type.
- [ ] Machine checks for form, person checks for content and tone.
- [ ] Dated, versioned file; send only after approval.
