---
name: annotate-traces-for-review
description: Set up human review and annotation of LLM/agent traces so people (often domain experts) can label outputs, do error analysis, and build a trustworthy golden dataset. Use when the user says "review my LLM outputs", "have an expert label these", "error analysis", "annotate traces", "build a golden dataset", or when automated evals are not enough for a high-stakes or specialized domain. Not for calibrating the automated judge itself (use llm-as-judge) or assembling the dataset structure (use build-eval-dataset).
---

# Annotate and review traces

Source: ContextJet-ai/awesome-llm-observability (skills/annotate-traces-for-review, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- Early-stage or high-stakes/specialized domains (finance, health, legal) where automated metrics can't define "good".
- Automated evals look fine but users complain — failure modes are unknown.
- You need golden labels to calibrate an LLM-as-judge.

## When NOT to use this skill

- Debugging one specific bad run — use `debug-agent-from-traces`.
- Scoring at scale once labels exist — use `llm-as-judge`.
- Collecting thumbs-up/down product feedback alone — that is feedback capture, not expert annotation.

Automated metrics are downstream of one thing: a human deciding what "good" means. For specialized or high-stakes domains, and for early-stage apps, structured human review of real traces is the single highest-ROI activity. It produces the golden labels every other eval depends on, and it surfaces failure modes you did not know to look for. Looking at your data is the highest-ROI thing you can do.

## Set up the review loop

1. **Pull a sample of traces** to review. Stratify (by topic, difficulty, low online-eval score, thumbs-down) so reviewers see the interesting cases, not 100 easy ones.
2. **Give reviewers the full context** the model had: input, retrieved docs, tool results, output. Redact PII first for regulated data.
3. **Use a simple, consistent schema:** pass/fail (or a small rubric score) + a **free-text failure reason** + a category tag. The free-text is where you discover new failure modes; the categories let you count them.
4. **Use the tooling** rather than spreadsheets where possible: annotation queues exist in Langfuse, Phoenix, Opik, LangSmith and let annotations attach to the trace.

## Do error analysis (not just labeling)

The point is not a score, it is understanding. After a review pass:

- **Read the free-text reasons and cluster them** into failure categories (retrieval miss, hallucination, formatting, refusal, tone, ...). Count each.
- **Fix the biggest category first.** A few categories usually explain most failures.
- This is the loop that turns "the app is kind of bad" into "34% of failures are retrieval misses, here is the fix."

## Turn reviews into durable assets

- Reviewed pass/fail labels become your **golden eval dataset** (`build-eval-dataset`) and regression cases (`trace-based-testing`).
- Reviewed labels also **calibrate your LLM-as-judge**: check the automated judge agrees with the humans; fix the rubric until it does. Then the judge can scale what humans validated.

## Verify

- Reviewers see full context and use a consistent schema.
- Failure reasons are clustered into categories with counts, not just an average score.
- Reviewed items feed the eval set and calibrate the automated judge.

## Anti-patterns

- Never looking at your actual data, only at aggregate metrics (you miss the failure modes).
- Reviewing without the retrieved context/tool results (you cannot tell why it failed).
- Pass/fail with no reason text (you get a number, not an insight).
- Labels that never become an eval set or judge calibration (wasted expert time).

## Grounding

"Look at your data" and error analysis are the core of practitioner eval methodology: Hamel Husain, *Your AI Product Needs Evals*; human labels are the ground truth that automated LLM-as-a-judge is calibrated against (Zheng et al. 2023, arXiv:2306.05685).

## Success criteria

- A stratified trace sample reviewed with full context under one schema (verdict + reason + category).
- Failure categories counted and ranked; the biggest category has an owner and a fix.
- Labels land in the golden dataset and in judge calibration, not in a dead spreadsheet.

## Worked example

A medical-information agent needs expert review before launch.

1. Sample 120 traces stratified by topic, difficulty, and low online-eval score — not the 120 easiest.
2. Two clinicians review with full context (input, retrieved guidelines, tool results, output), PII redacted.
3. Schema: pass/fail + free-text reason + category (retrieval miss, unsafe advice, missing disclaimer, tone).
4. Cluster reasons: if 34% are retrieval misses on dosage guidelines, fix retrieval before touching the prompt.
5. Turn the labelled set into the golden dataset; calibrate the LLM-as-judge against clinician labels.
6. Re-review a fresh sample after the fix and confirm the top category shrank.

## Reviewer guidance to write down first

- What "pass" means, with two worked examples per category.
- When to escalate instead of labelling (ambiguous or unsafe content).
- Agreement check: double-label 20% and measure inter-reviewer agreement.
