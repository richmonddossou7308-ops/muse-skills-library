# Chapter 3: Research First, Then Draft; Verifying Sources

## Core Idea
Input quality matters more than the prompt. Do real research (questions, intent, sources, your own data) **before** asking for prose, read the extracted material, and treat every figure, date, quote and link in the output as unverified until opened at the primary source. The dangerous errors are fluent and small.

## 3.1 One piece, one question
- **Principle**: Start from a real reader question and the intent behind it, not from a generic keyword. If the results page for a query is full of products, a product page serves it better than an article.
- **How it works / sequence**: Collect questions (suggestion and "people also ask" style lists, forums, support emails, your own search-console queries) -> deduplicate -> choose the country, because questions differ by market -> group into pillars and clusters -> one piece per question.
- **Moves**: Start from historical data you own: export search queries and pages for a few months, merge duplicate query rows, and ask the assistant to propose pieces from what already earns impressions. Verify keyword volumes in a dedicated SEO tool; the assistant's own "search volume" is not data.
- **Evidence**: Practitioner consensus.
- **Does not hold when**: You write purely for relationship or personal expression; then keyword intent is not the point.

## 3.2 Research, then outline, then draft
- **Sequence**: research with sources -> read the extracted text -> outline approved by a person -> draft by section -> add internal links from your own sitemap and a few authoritative external sources -> review.
- **Moves**:
  - Extract only the article text from a page first (a cheap step), then generate from it.
  - With several source types active (articles, documents, recordings converted to text, search), you can switch one off to compare what changes; give instructions per source.
  - Read the extracted text before generating: poor source material gives a poor piece.
  - Content from experience (an expert interview or voice note, converted to text, then structured and written by section) beats content assembled from nothing.
- **Evidence**: Practitioner.

## 3.3 How hallucinations look
- **Fact**: Models produce plausible text; they mix true and false statements in the same confident tone. The most invented items are small details: exact dates, days, numbers, quotes, names, citations and links. Knowledge stops at a training date, so "latest" claims need a search.
- **Moves**: Give the assistant the text of a listing or page instead of a link; do not trust generated links; check that a web search actually ran (look for the consulted-sites indicator) and open the sources it links.

## 3.4 A verification routine that works
1. Ask for citations and reasoning, and ask for web search where recent facts matter.
2. Open each cited source and find the **specific** detail (the number, the date, the sentence). A source that exists but does not say it is the common failure.
3. Cross-check important claims on a second and third tool. **Contested**: "two of three agree" is a heuristic, not proof: models can confirm each other's error, so agreement is a reason to check a primary source, not to skip it.
4. Never put a figure or date in a deliverable that exists only in an assistant's answer.
5. For summaries and extractions, recompute the numbers: extraction patterns have produced percentages absent from the source.
6. A fact-check procedure can be a skill: read the text line by line, find primary sources, return a verdict per claim (confirmed / unverified / wrong) with a citation. A person still decides.
- **Evidence**: Practitioner consensus for steps 1-2, 4-6.

## 3.5 Reading studies, statistics and claims
- Re-read the original before using a headline figure (studies about AI and learning, energy or environmental figures, labour-market numbers). Figures on consumption change fast: date them. Correlation is not cause in data-based content.
- For health, longevity or treatment claims: separate **claimed / under investigation / demonstrated**, require expert review, and do not publish advice. This skill gives no medical, legal, tax or financial advice.
- For sensitive topics (health, money, law), publish only after review by a qualified person.

## 3.6 Research with synthetic data and chats
- **Position**: Synthetic respondents or a chat analysis can prepare questions and hypotheses; they cannot replace talking to real people about wants and aspirations. Do not present a chat's analysis as market research.
- **Moves**: Use the assistant to find anomalies in panels (bots, duplicate sign-ups) and to cluster open answers, with an analyst validating; process large tables in chunks (for example a hundred rows and twenty fields at a time); treat model scores as the model's choices, not data. Check formulas by hand.

## 3.7 Comparing prompts and models on your own cases
- Build a small test set from your real work, change one thing at a time, repeat runs, and read the failures. A language-model judge that gives a numeric score is not deterministic: calibrate it against human-scored examples; identical scores for everything signal a bug. A comparison on a handful of puzzles does not say which model is better for your tasks. Details in `coding-with-agents` ch08 and `ai-adoption-in-organizations` ch07.

## 3.8 Do not rewrite a competitor
- Rewriting someone else's article with a tool and publishing it nearly unchanged risks copied or thin content. Minimum: new data, own examples, own structure; better: do not start from their text at all.

## Common Mistakes
- Pasting every collected question without deduplicating.
- Letting the model supply keyword data or "facts" from memory.
- Not reading what the extraction tool actually extracted.
- Treating cited links as verified.
- Publishing health, finance or legal content without expert review.
- Treating agreement between assistants as verification.

## Checklist
- [ ] Question, intent and country chosen; keywords checked in an SEO tool
- [ ] Sources gathered and extracted text read
- [ ] Outline approved before drafting
- [ ] Every figure, date, quote and link opened at the primary source
- [ ] Recent facts checked with search and a date stamp
- [ ] Sensitive topics reviewed by an expert
- [ ] No competitor text reused

## Connects To
- ch01 (briefs), ch04 (approval gates), ch08 (claims and numbers).
- `scientific-thinking` for judging evidence; `geo-ai-visibility` and `marketing-mba` for search and answer-engine visibility and market logic; `llm-wiki` for building a reusable research base; `coding-with-agents` ch08 for evals.
