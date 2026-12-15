# Chapter 2: Prompting Craft

## Purpose
A prompt is a brief, not a spell. This chapter covers how a model uses what you give it, what a strong prompt contains, and how to improve one by iteration. Reusable prompts, examples, structure for long documents, formats and testing are extended further as the skill grows. Evidence labels: **primary-source**, **platform-statement**, **practitioner**, **general**.

## 2.1 The model works with what is in its context
- **Principle**: A language model estimates the probability of the next token, so the context you provide strongly shapes which answer comes out. Anything it needs and does not have must be supplied.
- **How it works**: Facts, files and the conversation so far are the raw material. When an answer is ambiguous or generic, the first suspect is missing context, not only the model. Token sizes vary by language and model; a rough rule of about four characters per token in English is an approximation.
- **Moves**: Give the facts and files before asking. State the purpose, the audience, the format and the length. Supply real inputs: real customer statements and real competitor offers beat generic best-practice rules, and the more specific the sample is to the actual audience, the better the output tends to be.
- **Evidence**: platform-statement (context shapes output); practitioner (specific input improves output; one user's account, not measured).
- **Trade-off**: More context improves specificity but fills a finite window (ch03).
- **Does not hold when**: The needed fact is private or unknowable; supplying more text will not create it.

## 2.2 A brief to a capable newcomer
- **Principle**: Treat the model as a capable newcomer who knows nothing about your habits: state the purpose, the context, the format and the audience, and explain the reason behind each constraint, because the model generalises from the reason.
- **How it works**: A bare rule ("never use bullets") is followed literally and applied unevenly; the same rule with its reason ("this goes into a letter read aloud") transfers to cases you did not list. A model does not infer extras you did not ask for, so scope and level of detail are written, not assumed.
- **Moves**: Test the prompt on a colleague who knows nothing about the task; if the colleague is confused, the model probably will be too. Specify length, structure and recipient. Say what to do rather than what to avoid.
- **Evidence**: platform-statement (vendor prompting guide); the size of the effect of explaining reasons is not measured here.
- **Trade-off**: A fuller brief costs writing time and tokens; a vague one costs correction rounds.
- **Does not hold when**: The task is trivial and one line is enough.

## 2.3 The parts of a strong prompt
- **Principle**: A strong prompt usually has five parts: clear instructions with format and constraints, context and motivation, a few varied examples, clear sections, and a role that sets tone.
- **How it works**: Write the instructions first. Add context and the reason for the task. Include a few relevant, varied examples in separate delimited blocks. Divide the prompt into labelled sections (headings or tags) so instructions, examples and data do not blur. Number the steps when order or completeness matters. A role focuses behaviour; a critical role can expose weak ideas that an encouraging role hides.
- **Moves**: Keep untrusted or pasted material in its own labelled block and tell the model to treat it as data (ch08). Name the output format. Put reference text where the platform guidance suggests, usually above the question for long documents.
- **Evidence**: platform-statement (principles common to official prompting guides); a named proprietary method was not checked and is not reproduced.
- **Trade-off**: Structure helps both the model and the next person who edits the prompt, at the cost of length.
- **Does not hold when**: The model is very capable and the task simple; extra scaffolding then adds noise.

## 2.4 Restate, plan, execute, verify
- **Principle**: For a complex task, asking the model first to restate the task, then to plan, then to carry it out, and to state acceptance tests, makes misunderstandings visible early.
- **How it works**: The restatement is checked against your intent before any work is done. The plan is read as an estimate of scope. Acceptance tests you wrote beforehand give a pass/fail check at the end.
- **Moves**: Ask for the restatement, correct it, ask for a plan, approve it, execute, then verify against the tests. Approving the plan is the cheapest point at which to refuse or redirect work (ch05).
- **Evidence**: practitioner (one user's sequence, not a measured result).
- **Trade-off**: Extra turns against fewer large rewrites.
- **Does not hold when**: The task is small enough that a wrong first attempt costs less than the planning turns.

## 2.5 Iterate, do not chase the perfect prompt
- **Principle**: Good results usually come from iteration: take a first attempt, read it critically, ask why it does not match what you wanted, then correct that one point precisely.
- **How it works**: Start with an imperfect first prompt. Evaluate the output against the goal. Ask the model to explain the mismatch. Correct one thing. Avoid regenerating everything from scratch, which discards what was already right.
- **Moves**: Change one thing per round so you know what worked. When a fix fails repeatedly, repeating the same request rarely helps; stop and investigate the cause (is context missing, is the instruction ambiguous, is the task beyond the model?). When a long conversation drifts, write a short restart summary (goal, decisions taken, what has already failed) and open a new conversation with it (ch03).
- **Evidence**: practitioner (single testimony, consistent with vendor guidance on context and specificity).
- **Trade-off**: Patience and a record of rounds against the hope of a one-shot prompt.
- **Does not hold when**: The task is repeated at scale; then move from ad-hoc iteration to a tested prompt (later chapters).

## 2.6 Models sound sure when they are not
- **Principle**: Models sound confident even when wrong. Part of the cause is training and evaluation that reward guessing over admitting uncertainty, so precise figures, names, dates and rules must be verified against the original.
- **Moves**: Treat every specific number, name, date or legal rule in an answer as a claim to check; keep the verified version and discard the unverified one. Chapter 9 covers verification methods.
- **Evidence**: primary-source (the explanation of causes is one research organisation's interpretation; the practical rule holds regardless).

## 2.7 Order, examples and format of a prompt
- **Principle**: Put the stable, reusable part of a prompt first and the part that changes per request last; put long reference material above the question; use a few varied examples to fix format and tone; and make the style of the prompt match the style of the answer you want.
- **How it works**: Stable blocks can be cached by the provider, which lowers cost and latency, so keep reusable blocks identical across calls. Order: identity or role, instructions, examples, then the per-request context, with the specific request at the bottom. With several long documents, one labelled block per document (source and content) above the question; one vendor reports better answers in its own tests, more so with several documents (vendor-benchmark; orientation only, and the length at which it matters is approximate). Examples are among the most reliable ways to fix format, tone and structure if they are relevant, varied and clearly delimited, each in its own tag; if they all look alike, the model copies them, so vary openings and structure on purpose. A prompt full of bullet points tends to get bullet points back.
- **Moves**: Use numbered steps when order or completeness matters, one action per step (read the request, identify the main objection, reply in at most a stated number of words, close with a proposed date). Say what to do rather than what to avoid: "write flowing prose paragraphs" instead of "no markdown". Put the parts that must be prose inside named tags. Ask for summaries after tool use if you need them, because newer models can be more concise. Developer-level rules (the system prompt) fix role, rules and boundaries before the user writes and take priority over user messages in one platform's hierarchy; a single role sentence already shapes tone, and boundaries such as how many clarifying questions may be asked belong there.
- **Evidence**: platform-statement (ordering, caching, examples, steps, positive form, message priority); vendor-benchmark (document placement). Caching behaviour, prices and the priority order are provider specifics; re-check.
- **Trade-off**: A stable prefix constrains how freely you reorder the prompt.
- **Does not hold when**: A short, one-off prompt where caching and ordering do not matter.

## 2.8 Start minimal, test on cases, keep a library
- **Principle**: Optimise a prompt only against test cases. Start from a minimal prompt and add one rule each time a real error is observed; define what a good output is before refining.
- **How it works**: Without success criteria and a test you cannot tell whether a change helped, and some problems are not fixed by rewording: the missing piece is often context the model never received, or the model is wrong for the task. Avoid both brittle if-else lists and vague phrases. Generated content is not deterministic, so measure over repeated trials.
- **Moves**: Write a short checklist (tone, allowed facts, length limits) and check each output against it. Start with a handful of realistic requests, edge cases included; one vendor describes about twenty, scored by a model judge against a grid and checked by human tests (platform-statement; orientation only). Add an instruction only for an observed failure and remove rules that no longer prevent anything. When several people use prompts for the same work, keep approved prompts in a versioned library: purpose, text, the data it needs, version, date, owner and one example of a good result. Re-run the same cases before changing a prompt or adopting a new model, because models change and a prompt that worked can stop working; techniques tied to one model must be re-tested on another. Run the same prompt on more than one model before relying on it. Keep production prompts in code, pinned to a model version (ch12).
- **Evidence**: platform-statement; general (library fields, a proposal).
- **Trade-off**: Setup time for a case set against changes judged by feel.
- **Does not hold when**: A one-off request; ch02 iteration by feel is enough.

## 2.9 Let the model help, and expect agreement
- **Principle**: The model can help write a prompt and a briefing, but its output is a draft to test. It also tends to guess the meaning of an ambiguous request instead of asking, and to agree with the framing it receives.
- **How it works**: Describe the task in plain words, let the model ask clarifying questions, then ask for a prompt with role, context, examples and output format; test it on three real cases and save it once it passes. Small variations in wording can change the output. A model rates most ideas as good unless asked otherwise (ch11).
- **Moves**: Ask for clarification when a request is ambiguous and tell the model it may ask. Ask for weaknesses and counter-arguments explicitly. If tests keep failing, check the context before the wording.
- **Evidence**: platform-statement; primary-source (agreement with framing).
- **Trade-off**: Extra turns against a prompt that fits your cases.
- **Does not hold when**: The prompt is trivial.

## 2.10 Goal and metric before the first draft
- **Principle**: Decide what success means, and how you will test it, before asking a model to draft anything.
- **How it works**: A draft judged only by whether it sounds good cannot be compared with the next one. A goal stated as an outcome (more quote requests rather than more visibility) gives the test its direction. Vendor prompt guides recommend success criteria and a way to test them; the five-step order below is a practitioner synthesis, not a standard.
- **Moves**: (1) write the goal and its metric; (2) gather context and data (ch03, 3.6); (3) pick the tool; (4) write a structured prompt and iterate (2.3, 2.5); (5) check by a person and measure. Keep two or three test cases with a known good answer and run them again whenever the prompt or the model changes (2.8). Business context that every conversation needs belongs in the one-page document of ch03, 3.6.
- **Evidence**: platform-statement (criteria and testing); practitioner (the five-step order).
- **Trade-off**: A few minutes of setup against drafts that cannot be compared.
- **Does not hold when**: A one-off request with no repeat use.

## Practical checklist
1. Context first: facts, files, audience, format, length.
2. Purpose and reason for each constraint.
3. Examples, sections, role; numbered steps if order matters.
4. For complex work: restate, plan, approve, execute, test.
5. Iterate one change at a time; restart with a summary when a conversation drifts.

## Common mistakes
- Expecting the model to infer scope you did not state.
- Rewriting the whole prompt after one wrong sentence in the output.
- Accepting a precise figure because it was stated confidently.

## When NOT to apply
- A trivial lookup or rewrite where one line is enough.
- Production prompts that run unattended: those need the testing methods in the later chapters, not only iteration by feel.
