# Chapter 11: Prompting for Specific Outputs: Analysis, Plans, Copy, Research and Data

## Purpose
Chapter 2 covers the general craft of a prompt. This chapter applies it to the outputs people ask for most in everyday non-coding work: a competitor read, a content calendar, a positioning draft, a risk list, copy, a research brief, a spreadsheet formula, an analysis of exported data. The common thread is the same each time: the model works on the material you supply, in a fixed output shape, and the human keeps the decision and the checking. Evidence labels: **primary-source**, **platform-statement**, **vendor-benchmark**, **practitioner**, **general**. Prompt frameworks with acronyms exist in many versions; the structures below are teaching proposals, not standards, and must be tested on real cases.

## 11.1 One reusable skeleton, filled in each time
- **Principle**: Most recurring requests fit one skeleton: role, context, task, input data in separated blocks, constraints, output format, and examples when the format matters. Keeping the skeleton as a template with empty fields makes prompts comparable and quick to write.
- **How it works**: The role sets tone and focus. The context says who the output is for and what decision it supports. The task is one precise action. Input data sits in labelled blocks (headings or tags) so the model does not confuse data with instructions. The output format is named (a table with named columns, fixed fields, a word limit). A request that the model state its assumptions and ask clarifying questions before answering makes gaps in the context visible before it fills them with guesses.
- **Moves**: Variants seen in practice: context, role, task, format, audience for an AI feature inside a product; role, project context, objectives and thresholds, output format and an assumptions step for risk work; role, one-line positioning, pillars with their ratio, frequency, constraints and a table for a content calendar. Pick one, write it down as a template, and test it on past cases. Generalist models need explicit instructions; reasoning-oriented models often do better with a high-level goal and fewer steps, so re-test a template when the model changes. Ask for a fixed shape per item (for example theme, promise, proof, call to action) rather than an open question, and check each row has what the decision needs (a call to action, an owner).
- **Evidence**: platform-statement (structure and delimiting); general (the named part lists are proposals; several frameworks exist with the same acronyms and different expansions).
- **Trade-off**: A rigid template speeds up routine work but can force a shape on a request that needed a different one.
- **Does not hold when**: The request is exploratory and you want the model to propose the structure; then say so and ask for options.

## 11.2 Real material beats the model's memory
- **Principle**: Analysis, research and content plans are only as specific as the material supplied. A vague request returns a generic list; real customer questions, real reviews, real competitor text and real data return specific ideas.
- **How it works**: The model has no access to your market, your customers or your competitors' spend and results unless you paste them. What it recalls from training may be imprecise and is not a source.
- **Moves**: For market work, state who you are and what you sell, the market and country, the segment, the decision to be made, the collected sources (reviews, comments, data tables) and the output format. For a content plan, include the most frequent customer questions, the best-performing pieces of the period, the topics competitors do not cover, and the frequency and mix as explicit constraints; paste real comments and ask which themes recur. For a competitor read, paste public descriptions, captions, ads and reviews, and ask for a fixed table (promise, proof, tone, gap). Never ask for a market size without attaching sources: figures requested without sources are often invented and are hypotheses, not data.
- **Evidence**: primary-source and practitioner (supplied context drives quality); general (invented unsourced figures).
- **Trade-off**: Collecting material takes time that a generic prompt skips; the output is better and checkable against what you supplied.
- **Does not hold when**: The task is genuinely generic (a formatting or rewording job).

## 11.3 The model drafts options; the person decides
- **Principle**: Use the model to generate options and variations, and to read large amounts of collected text, not to choose the strategy. Positioning, direction and risk acceptance commit the person for a long time.
- **How it works**: A model cannot see competitors' budgets or results, so any strategy it attributes to a competitor is a hypothesis. Models also tend to agree with the framing they receive: they rate almost any idea as good, list many needs without ranking them, and can flatten a two-option choice into a false even split.
- **Moves**: Ask for three to five different drafts, each with its main risk; discuss them with the team and test the phrases with real people (which one they remember or find convincing). Ask explicitly for weaknesses and counter-arguments, for a ranked list of priorities, and state the options in neutral terms. Try several roles (strategist, junior writer, dissatisfied client) and compare; a critical role exposes weak ideas that an encouraging one hides, and asking explicitly for ideas that differ and forbidding the obvious ones raises variety, although that is a reasonable hypothesis, not a demonstrated result. Label every conclusion about competitors as an assumption and verify it with a controlled test. Remove anything infeasible or off-tone from a generated calendar; check every date, name, figure, award and certification the model produced, because they can be invented.
- **Evidence**: primary-source (tendency to agree with framing); practitioner (role comparison, calendar and positioning use, the false even split from one testimony); general.
- **Risk**: Taking a model's competitor strategy or invented credentials as fact. Safe alternative: treat them as hypotheses, verify each against the source, and keep the choice with a person.
- **Trade-off**: Drafting speed against the review effort.
- **Does not hold when**: The task is a mechanical variation (rewording to length) with no strategic content.

## 11.4 Risk lists and the pre-mortem
- **Principle**: A model is a useful partner for generating risk lists by category, rewriting each risk as cause, event and effect, and proposing alternative responses, while accountability stays with the person who decides.
- **How it works**: A pre-mortem asks the team to assume the project has already failed and list the causes by category, then work backward. The output surfaces threats that ordinary planning misses, but it can also surface threats that will not happen.
- **Moves**: Example request: assume that in six months the project has failed and list the causes by category; turn each cause into a risk with a trigger and an owner. Give the model the project context, the objectives and the thresholds, and ask for a table with the same columns as the risk register, plus a statement of assumptions. Check every suggested risk against the real context before it enters the register; a person filters the results.
- **Evidence**: general (the sequence is a teaching proposal; test it on past project cases).
- **Trade-off**: Breadth of ideas against plausible but irrelevant entries.
- **Does not hold when**: The context is too thin to say what a failure would mean.

## 11.5 Copy prompts
- **Principle**: Copy improves when the prompt carries the audience and its awareness level, real material, examples of the tone wanted and unwanted, and explicit constraints, and when angles are chosen before text is written.
- **How it works**: The sequence that works in practice: goal and audience; real material (customer phrases, product facts, objections); tone examples to use and to avoid; constraints (length, forbidden words, claims not allowed); then a request for several distinct angles before the finished text. Iterate with specific feedback, one change at a time (ch02).
- **Moves**: Use three to five varied, delimited examples; if they all look alike the model copies them, so vary openings and structure on purpose. Prefer positive instructions ("flowing prose paragraphs") to prohibitions. Put long reference documents above the question, with one labelled block per document (ch02). Run the draft-review-revise loop in separate calls against a short grid (clarity, promise, tone) and cap the rounds at two or three (ch05).
- **Evidence**: general (structure); platform-statement (examples, tags, documents first).
- **Trade-off**: A longer prompt and a collected material set against fewer rewrites.
- **Does not hold when**: A quick variant of an existing line is all that is needed.
- **Handoff**: Brand voice, publishing pipelines and synthetic media: `ai-assisted-content-and-automation`.

## 11.6 Reading data and exports
- **Principle**: A model can read tables and comments and group them by theme, but the numbers come from the spreadsheet or from code, and its method, charts and totals must be checked against the source.
- **How it works**: Tools reading exported files may skip rows, summarise too much, fill missing column definitions with plausible guesses, choose a wrong method or chart, and give different answers to the same question. Large, formula-heavy files may be analysed only in part, and scanned PDFs can give inexact values.
- **Moves**: Export the data, ask the model to group comments by theme or compare categories, then count and average in the sheet yourself. Check the model's classification against a manual sample of around twenty items; if they do not match, do not use the classification. Recalculate at least three key numbers directly from the original data before any decision, repeat important questions, and declare a small sample as small. When asking for a spreadsheet formula, give the column names, three or four example rows, the expected result on those rows, the software version and the interface language; then test the formula on a sample against a manual or code calculation, and re-test when the model changes.
- **Evidence**: platform-statement (partial analysis, method errors); general (sample checks); the sample size of about twenty is an orientation figure.
- **Risk**: Acting on a model's conclusion without recalculating. Safe alternative: recalculate at least three figures from the source first.
- **Trade-off**: Extra checking time against decisions on wrong numbers.
- **Does not hold when**: The calculation is trivial and visible in the output you can read.

## 11.7 Research prompts and cited answers
- **Principle**: A research tool that returns a cited report makes claims checkable; it does not make them correct. Citations can be missing, wrong or misstated.
- **How it works**: Without a retrieval tool a model knows only what it learned in training. With one, summaries can still misstate the page they cite, and agents have been observed preferring low-quality, search-optimised pages over authoritative sources.
- **Moves**: Give the tool the named competitors, the markets and the specific questions (prices, offers, messages, reviews, weaknesses), and ask for competing hypotheses with a confidence level per claim, primary sources preferred, and the date and origin of each figure. Open the cited source behind each main claim and keep a log: claim, source, date, verified yes or no; discard what cannot be found. Use answer tools for objections, sector maps and first reading, and read the numbered citations before using any fact in a persona or plan.
- **Evidence**: platform-statement and practitioner (citations must be opened; no error rate is published and user reports are anecdotal).
- **Risk**: Using an AI summary as a source. Safe alternative: open the cited page and check the figure there (ch09).
- **Trade-off**: A slower first pass against facts you can stand behind.
- **Does not hold when**: The output is private brainstorming that will not be relied upon.

## 11.8 What data you may paste
- **Principle**: Share with an external AI service only information you are authorised to share. Design, drafting and formula questions can almost always be asked with invented rows of the same shape as the real data.
- **How it works**: Client contracts and data-protection rules (Italy/EU, snapshot 2026-12-04) can restrict what may be sent to an external tool, and the tool's own data policy decides what happens to it afterwards. The decision is not the model's and not the prompt writer's alone.
- **Moves**: Replace real names, records and figures with fabricated examples, keep the real file on your own machine, anonymise client details unless the tool and the contract allow them, store only aggregated descriptions of end customers in context files, and upload to a knowledge area only material you have the right to use. During design work use fictional records and connect real data only after testing. Check the data policy and plan terms of the tool; the company-level rules belong to `ai-adoption-in-organizations`.
- **Evidence**: general (principle); regulated topic, dated snapshot: verify the current text of the applicable rules and the client agreement; this is not legal advice.
- **Risk**: Pasting real client rows or personal data into an unauthorised tool. Safe alternative: fabricated rows with the same structure.
- **Trade-off**: Anonymising takes time; the gain is a smaller leak surface.
- **Does not hold when**: The tool and agreement explicitly cover the data; confirm that in writing rather than assuming it.

## 11.9 One question, one hypothesis, a link per point
- **Principle**: Competitor research with a model works best as a narrow question with a hypothesis to test, where every point carries a link you can open.
- **How it works**: A broad request ("analyse my competitors") returns a generic list. A single question (what does each competitor emphasise on its home page?) with a stated hypothesis gives something to confirm or reject. Section 11.2 covers the fixed table and 11.7 the claim-source log; this adds the narrowness and the link rule.
- **Moves**: Ask one concrete question per run. Require a link or source for every point and open the links yourself before drawing a conclusion. Treat what comes back as input to your own judgement.
- **Evidence**: practitioner (one account; a method to try, not a proven rule).
- **Risk**: Scraping competitor sites can get accounts blocked. Safe alternative: official interfaces where they exist, or text you paste yourself (11.2).
- **Trade-off**: Several narrow runs against one broad one that is cheaper and vaguer.
- **Does not hold when**: Exploratory brainstorming that will not be relied on.

## Practical checklist
1. Skeleton filled: role, context, task, data blocks, constraints, format, examples.
2. Real material supplied; sources attached for any figure.
3. Options and risks requested; the decision stays with a person.
4. Numbers computed outside the model; three recalculated from the source.
5. Citations opened; a claim-source-date log kept.
6. No confidential data in an unauthorised tool; fabricated rows instead.

## Common mistakes
- Asking for market size, benchmarks or competitor strategy with no sources attached.
- Accepting a classification or summary without a manual sample.
- Letting an encouraging role validate a weak idea.
- Pasting real customer records "just to try".

## When NOT to apply
- Trivial one-line requests.
- Brainstorming that will not be relied on as fact.
