# Chapter 4: Content Pipelines with Human Approval

## Core Idea
A content pipeline is a sequence of small steps with named states, where the model does the narrow steps (ideas, drafts, formatting, first-pass checks) and **a person approves before anything leaves your control**. The person's judgment is the bottleneck by design: cadence is set by review capacity, not by what the tools can produce.

## 4.1 The stages
- **Principle**: Signals -> ideas -> duplicate check -> draft with written editorial rules -> checks -> **human approval** -> publish as draft or scheduled -> verify on the real platform -> measure -> reuse.
- **How it works**: Signals are your own raw material (calls, meetings, interviews, search-console gaps, questions from customers), not only competitors' posts. A six-phase view is common: ideas, draft, edit, publish, reuse, analyse; the assistant speeds the narrow steps and the creator steers.
- **Evidence**: Practitioner consensus.
- **Trade-off**: Each stage adds delay; skip a stage only with a stated reason.

## 4.2 Drafting by section and adding real value
- Draft section by section from the approved outline (ch01). Then add what a model cannot: your experience and examples, authoritative external sources, internal links chosen from your sitemap, real images, a short FAQ, a meta description.
- **Position**: A hybrid (a subject expert plus AI for structure and formatting) beat both AI-only and human-only in one practitioner's informal test; treat as indicative, not scientific.
- Quality and usefulness, not the origin of the text, are what search engines say they evaluate; thin or spam content is penalised. Check current platform guidance at its source rather than repeating slogans such as "AI content is never penalised" (**Contested** as stated).

## 4.3 Approval gates
- **Principle**: Whatever goes out in your name or a client's name goes out as a **reviewed draft**.
- **Patterns**:
  - Review table: each row has the draft, the media link and a status (in progress, ready, approved, published). The automation publishes only rows marked approved, one at a time, and flips the status afterwards.
  - Client-side approval: the client setting a row to "ready" is the approval.
  - Human-in-the-loop step in the flow: a message or email with approve/reject, with the draft attached.
  - Separate the states "ready", "sent" and "published"; a published post is verified on the real platform, not only in the scheduling tool's calendar.
  - For images with text, always use the approval version (typos are frequent); for carousels, approve slide by slide.
- **Evidence**: Practitioner consensus. Demonstrations that publish instantly are shown for speed; for third parties' accounts, review and approval prevail.
- **Does not hold when**: The content is your own, reversible and low stakes; then review can be lighter, never absent for brand or client accounts.

## 4.4 Pre-publication checks
- **Principle**: Write the checks as a list per format and run the deterministic ones by script first, then model-based judgment, then a person.
- **Examples of rules**: banned words and punctuation, character limits, hashtag count, safe zones for text in vertical formats, required media, links resolve, numbers have sources.
- **Rubric grading**: A grader scores a draft against a written rubric and the writer revises until a threshold is passed, then a person reads. Any threshold quoted in the field is that author's value; **calibrate on your own samples** and keep a human sample check.
- **Evidence**: Practitioner.

## 4.5 Cheap classifiers as gates
- **Principle**: Use a small model to classify at volume (yes/no, multiple choice, score with confidence), and let only what passes reach a larger model or a person. Typical uses: duplicate or "sounds like AI" filter, lead triage, first screening of long recordings in chunks.
- **How to make it trustworthy**: Write the criteria first; validate the classifier on past decisions you made; measure the agreement rate; look at a sample from both ends of the ranking; measure the success rate of each gate; keep the person for ambiguous cases.
- **Does not hold when**: Money, refunds, blocks, or messages to customers hang on the output. A classifier is a filter, not the sole decider.
- **Evidence**: Practitioner. Claims such as "it does not hallucinate" are **Unverified**; run your own sample.

## 4.6 Reuse, not duplication
- One base piece (a long article, a recorded talk, an interview) becomes several formats; each platform gets a version adapted to its format, not an identical copy, which performs worse. Reuse after some months is often the most valuable step.
- Take **structure, format and hook type** from successful pieces and fill with your own material; do not copy wording or use another author's material without the right to.
- Get **one** channel working before adding more; produce by hand first, then automate (practitioners disagree on automating early; for client work the manual-first order, with approval, prevails).
- Funnels based on a keyword comment, an automatic message and a useful guide: deliver the guide, move contacts into a list you own; see ch08 for the platform-rule risk of automated messages.

## 4.7 Serial and local pages
- **Risk**: Many near-identical pages that differ only by place name are thin content; verify every population or attraction fact before publishing. Fully automatic generation without real research is **Contested** and sits near spam rules; do not sell it as guaranteed. Safer: fewer pages, each with local substance (real details, photos, inputs from the client).

## 4.8 Measurement and upkeep
- Read social analytics after a day or two, not minutes. For articles, plan reads by cohort (for example 2, 4 and 8 weeks), remembering that indexing is often the slowest step. Read A/B results with absolute numbers and enough sample, one change at a time; "CTR tripled" without counts means nothing.
- Declining pieces: update, merge or remove only after approval; never delete pages in bulk on a model's say-so.
- Lengths such as "at least 1,500 words" conflict with "quality over length"; use the length the question needs.

## 4.9 Cadence
- Review is the bottleneck, then indexing or reach. Start at a pace your reviewers can sustain; raising volume before quality is stable only multiplies edits. Figures such as "20 pieces a week" are one operator's claim.

## Common Mistakes
- Raw model output published without facts, sources or examples.
- Cadence set by tool capacity, not review capacity.
- Approval step skipped "because the draft looked fine".
- Verifying only in the scheduling tool, not on the live platform.
- Identical copies posted everywhere.
- Mass-generated near-duplicate local pages.

## Checklist
- [ ] Stages and states named; approval is a gate, not a courtesy
- [ ] Outline approved; sections drafted separately
- [ ] Deterministic checks scripted; rubric thresholds calibrated on your samples
- [ ] Classifier gates validated against past human decisions
- [ ] Published item verified on the real platform
- [ ] Reuse versions adapted per platform
- [ ] Metrics read at sensible intervals with absolute numbers

## Connects To
- ch02 (voice, rules in code), ch03 (research), ch05 (automating the steps), ch08 (platform and spam risks).
- `social-algorithm` for what each platform rewards and for hooks, retention and funnels; `geo-ai-visibility` for being cited by answer engines; `marketing-mba` for offer and funnel logic; `ux-ui-expert` for the site the content lands on; `coding-with-agents` ch08 for gates and evals.
