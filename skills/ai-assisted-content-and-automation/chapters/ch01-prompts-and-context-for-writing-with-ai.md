# Chapter 1: Prompts and Context for Writing with AI

## Core Idea
The quality of AI-assisted writing is decided mostly by **what the assistant is given** (context, examples, constraints, sources) and by **how the work is cut into steps**, not by a magic prompt formula. A good brief names the task, the situation, the audience and the limits; a good process approves structure before prose and checks anything countable with an exact tool.

## 1.1 Context beats formula
- **Principle**: A role line alone changes little. What changes the output is information the assistant cannot guess: who the reader is, what the piece is for, what already exists, what must not appear.
- **How it works / sequence**: Task -> context (audience, country or market, goal, what worked before) -> constraints (length, tone, forbidden claims) -> output format -> one closing request ("ask me what you need before you start").
- **Moves**: Keep a short reusable context block per client or project and paste or attach it instead of retyping. Change one word at a time when testing: small wording shifts move the focus of the answer.
- **Evidence**: Practitioner consensus.
- **Trade-off**: Long context costs tokens and can bury the key instruction; put the task first and the constraints last.
- **Does not hold when**: The task is trivial (rename a file, reformat a list); then a one-line request is enough.

## 1.2 Let the assistant ask first
- **Principle**: Inviting clarifying questions before drafting exposes missing information early.
- **How it works**: End the brief with "ask me questions, one at a time, until you can do this well; then proceed." Cap the rounds (for example five questions) so it does not stall.
- **Evidence**: Practitioner consensus for the technique. The popular wording "until you are 95 percent sure" is a ritual: the model has no calibrated confidence, so the number is a nudge, not a measurement (**Contested** as to benefit; harmless).
- **Does not hold when**: You already have a full written brief; extra questions then only add friction.

## 1.3 One task per prompt, structure before prose
- **Principle**: Long pieces generated in one pass get shortened, change style midway or drift. Cut the work: ideas -> pick one -> outline -> approve outline -> one section at a time -> review.
- **Moves**:
  - Ask for a fixed number of items ("exactly five questions"); otherwise the count varies.
  - State a minimum length per section, then count words with an exact tool: models routinely deliver a fraction of the requested length and misjudge their own length.
  - State the audience and tone for each section, not only once at the top.
  - Introduce external sources, links to cite and internal links in the prompt that writes the section; if not declared, the model does not insert them.
- **Evidence**: Practitioner consensus (several independent practitioners report the same drift on long single-pass drafts).
- **Trade-off**: More steps means more review time; the gain is control and consistency.

## 1.4 Show good work instead of adjectives
- **Principle**: "Make it better" is vague; an example of a successful piece of the same kind is concrete.
- **Moves**: Provide two or three approved examples (few-shot) and say what to copy (structure, rhythm) and what to change (topic, facts). Describe the goal and the reason, then the limits; with strong models, long step-by-step scripts often add little.
- **Evidence**: Practitioner. **Contested**: negative examples and "only these answers are valid" phrasing performed worse in at least one reported test; test them on your own samples before adopting.
- **Does not hold when**: The examples are weak or from another voice; they pull the output toward them.

## 1.5 Stop line and go line (agents and long tasks)
- **Position**: Give two boundaries: a **stop line** ("diagnose and report; do not change anything until I approve") and a **go line** ("when you have enough information, give a recommendation instead of asking more"). They keep a capable assistant from both acting too early and never finishing.
- **Evidence**: Position of one practitioner; sensible for any task where a wrong action is costly.

## 1.6 Choose the output format for its consumer
- **Principle**: The format depends on what reads it: bullets or table for people, CSV for spreadsheets, JSON for software, Markdown or HTML for sites.
- **Moves**: If the output feeds code, fix the format, ask for the final answer only, and validate with a parser. In reported tests many "reasoning failures" were parsing failures; asking for intermediate steps inside the parsed field made them worse.
- **Evidence**: Practitioner; **Fact** that a downstream parser fails on unexpected structure.

## 1.7 Use exact tools for exact things
- **Principle**: Models estimate; they do not count. Use a word or character counter for lengths, a spreadsheet or calculator for arithmetic, and a diff or script for comparisons.
- **Moves**: If an item runs over a limit (for example a short description), ask for a percentage reduction and re-count, repeating until it fits. Read any formula the assistant writes and ask it to explain it before using it.
- **Evidence**: Fact (counting and arithmetic are weak points of language models).

## 1.8 Meta-prompts and prompt generators
- **Principle**: Describe the task in two lines and ask the model to write the full prompt (role, essential data, subtasks, output format); then run that prompt in a fresh conversation. Built-in prompt generators work the same way with three fields: task, inputs in tags, expected output.
- **Moves**: Treat the result as a first draft to refine and test on a real input. Use tags (for example example, style, plan, input) to separate parts of a long prompt.
- **Evidence**: Practitioner. Benefit versus hand-written prompts is unmeasured.

## 1.9 The assistant as sparring partner
- **Principle**: Ask for critique, not applause: blind spots, weak assumptions, missing data, counter-arguments.
- **Moves**: Use modifiers such as "red team this", "ask me Socratic questions", "give the 80/20" **inside the single prompt**, not as global preferences that colour every answer. A request for "honest mode" is only a style request; it does not make the model more truthful.
- **Position**: Treat the assistant as a critical interlocutor, not a shortcut: effort spent understanding the material yourself still matters for learning (practitioners disagree on how much; the sparring-partner use sits between the two views).

## 1.10 Language and market
- Write in the language of the target audience or state the output language. Quality drops for less widely used languages, and local markets need a native reader for idiom and legal or cultural fit. Translate with a "translate, reread, correct" loop and test back-translation; technical terms are lost first, and a glossary helps but does not guarantee consistency.

## 1.11 Test prompts like a process, not a hunch
- Run a prompt on many cases, read the failures, change one variable at a time. Differences on three or ten examples are mostly noise; use dozens or more before concluding. Repeat each run, because output varies. See `coding-with-agents` ch08 for evaluation mechanics.

## Common Mistakes
- Accepting the first draft; starting from a blank page every time.
- One huge prompt for a long, multi-part deliverable.
- Trusting the model's own word count or arithmetic.
- Global "style" preferences that distort unrelated answers.
- Believing a prompt shortcut makes answers more honest.
- Comparing two models on one cold test and calling it a verdict.

## Checklist
- [ ] Task, context, audience, constraints, output format written
- [ ] Clarifying questions invited, with a cap
- [ ] Structure approved before sections are written
- [ ] Item counts and minimum lengths stated; lengths counted outside the model
- [ ] Two or three real examples supplied
- [ ] Format fits the consumer (people, spreadsheet, code)
- [ ] Prompt tested on a sample, one change at a time

## Connects To
- ch02 (reusable voice and instructions), ch03 (research and verification), ch04 (pipeline).
- `coding-with-agents` ch07-ch08 for context engineering, token cost and evals; `ai-ml-concepts` for how models work; concept, insight and headline craft -> `creative-director`.
