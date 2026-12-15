# Chapter 4: AI-Assisted Analysis of Customer Material

## Purpose
How to use an assistant to organise and code customer material without letting it invent findings. The same evidence rules of ch01 apply; this chapter adds what is specific to machine help and to thematic coding in general.

## 4.1 What an assistant is for
**Principle.** An assistant is useful for desk research, summarising large amounts of data, a first coding pass, generating hypotheses to verify and preparing real interviews. It does not replace research with real people. A model cannot know your business, so missing data is invented or replaced by a generic answer.
**How it works.** A sound sequence starts from the decision, gathers sources, has the model group and cite them, and ends with a manual check. Research tools that read many sources are shortcuts to sources, not sources themselves.
**Moves.**
- Label every AI output with its origin; check any money-committing decision against real people or verifiable data.
- Ask the assistant to synthesise your own material, not to invent: tag each document with its source, state the question, and give an explicit "not found" option so gaps stay visible.
- Ask for problems, objections and recurring words, with a source for each point; the result can be a one-page market card and a target card (people, tasks, difficulties, benefits, the words they use).
- Test any tool's accuracy on your own sample before trusting promised speed or accuracy.
**Evidence.** platform-statement (tagging and source metadata); vendor-benchmark for speed claims (not verified); general.
**Trade-off.** Speed against the need to verify.
**Does not hold when.** The material is confidential or personal and cannot be sent to the tool (see 4.5).

## 4.2 Themes must link back to quotes
**Principle.** Models not anchored to the source data can invent themes and quotes. Every theme must trace to literal statements in the original file; a quote that does not appear in the source shows the assistant invented it.
**How it works.** Ask for a classification by theme with counts and verbatim quotes; checking the quotes tests the whole pipeline.
**Moves.**
- For each theme request: number of items, three quotes with their source (interview number or file), and counter-examples.
- Check a sample of quotes, or every quote that will be published, against the original text before use. Automated summaries can misquote.
- Require links from each theme back to the original statements; reject themes without them.
**Evidence.** platform-statement (ask for evidence rather than a claim that all is done); the quote-checking step is a general proposal.
**Trade-off.** Verification removes some of the time saved.
**Does not hold when.** You are using the assistant only for wording variants, not findings.

## 4.3 Thematic analysis in short
**Principle.** Thematic analysis turns qualitative data into recurring themes through coding: a short label on each segment of text, grouped into themes, with contradictions kept visible.
**How it works.** Read everything before coding, group codes into themes, pause, and keep only themes supported by the data, present in many cases, and confirmed by a second analyst working separately.
**Moves.**
- Collect everything first; avoid stopping at memorable quotes, summarising without interpreting, and ignoring data that contradicts expectations.
- Use an assistant for the first coding pass and for grouping codes into themes; keep verification with a person: every theme needs verbatim quotes and counts, not generalisation from a few cases.
- When the material comes from many interviews, analyse each interview on its own, merge the results, count in how many interviews each theme appears, and list contradictions and sample limits (an orchestrator-and-workers pattern). With few interviews the counts are indicative only.
**Evidence.** primary-source (method from a usability research body); general for the interview-merge pattern.
**Trade-off.** Independent confirmation doubles the work.
**Does not hold when.** Items are very few; read them directly.

## 4.4 Hypotheses stay hypotheses
**Principle.** AI-generated personas, segments, journey stages and emotions look plausible but are hypotheses until checked against interviews or sales data.
**Moves.**
- Draft a journey map or empathy map with the assistant from evidence you already have, then validate with real customer interviews; label any proposed emotion or friction lacking evidence as an assumption.
- Simulated objections (the model plays the client) help a presenter prepare; they are not the client's opinion, and simulated answers can be fluent and confidently wrong. Verify with the real person.
- Never use the assistant to produce findings without a research source.
**Evidence.** primary-source for the empathy-map rule; practitioner for simulated objections.
**Trade-off.** Fast drafts against false confidence.
**Does not hold when.** The draft is used only as an interview guide.
**Risk.** Presenting unvalidated AI-generated emotions or personas as customer facts. Safe alternative: label them as assumptions and plan the research that confirms or rejects each point.

## 4.5 Personal data and sources (regulated)
**Principle.** Comments, messages and transcripts are personal data. Fabricated quotes and identifiable customer data sent to a tool are the two main risks.
**Moves.** Anonymise comments, direct messages and transcripts before upload; verify every quote against the original; record which sources could not be read and why; do not collect around anti-bot controls (use official exports within their terms).
**Evidence.** general; practitioner.
**Trade-off.** Anonymisation removes context.
**Does not hold when.** Material is already public aggregate data.
**Note.** Dated theory for Italy/EU, snapshot 2026-12-04: data-protection rules depend on the law and on the tools used; verify the current text.

## 4.6 Sequence, labels and limits
**Principle.** A sound assistant-supported sequence is: define the decision question; collect the sources; ask for themes with quotes taken from the material; ask the model to mark anything not found in the sources; spot-check a sample against the originals. Every output carries one of three labels: real evidence, hypothesis, or summary of data you supplied.
**Moves.**
- For each theme ask for frequency, intensity, three verbatim quotes, and a separate column for interpretations; check that each quote appears in the source. For problems use four columns: symptom, cause, current alternative, obstacle (see ch05, 5.6).
- Assistants describe what people say more reliably than they explain why it works; treat their explanations as hypotheses and ask for what would refute each.
- Ask for candidate segments from your profile and qualitative data, then compare them on four questions: is the problem strong, can you reach them, can they pay, is there urgency. A model-generated segment is a hypothesis until interviews or sales data confirm it.
- Research tools that read many sources are shortcuts to sources: open each cited source and check the figure in it; ask for a citation per conclusion. Features change; verify what a tool does on the day.
- AI-written analyses can contain wrong dates and figures; check numbers and dates before anything reaches a client.
- Synthetic or simulated users are useful for desk research and for preparing real interviews; presenting them as real user research is the risk (label them).
**Evidence.** primary-source (one UX research article on synthetic users, snapshot 2026-12-04); practitioner.
**Trade-off.** Labelling and checking slow delivery.
**Does not hold when.** The task is wording only (see 4.2).

## Checklist
1. Did every theme come with counts and quotes you verified?
2. Was a "not found" option given?
3. Are AI outputs labelled with origin?
4. Is personal data anonymised before upload?
5. Are unverified personas, emotions and stages labelled as hypotheses?
