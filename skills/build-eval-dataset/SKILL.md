---
name: build-eval-dataset
description: Build a good evaluation dataset for an LLM/agent app — representative, layered (smoke/core/regression), with clear success definitions. Use when the user says "make an eval set", "what should I test my LLM on", "I don't have test data for my prompt", "build a golden dataset", or before setting up evals. Not for scoring outputs with a judge (use llm-as-judge) or measuring end-to-end agent completion (use measure-agent-task-success).
---

# Build an eval dataset

Source: ContextJet-ai/awesome-llm-observability (skills/build-eval-dataset, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- Setting up evals and there is no trustworthy test set yet.
- Existing evals pass everything yet production fails (unrepresentative set).
- Turning production failures/traces into permanent regression cases.

## When NOT to use this skill

- Choosing or calibrating the scorer — use `llm-as-judge`.
- Reporting eval results — use `agent-evaluation-reporting`.
- Generic unit-test data for deterministic code — ordinary testing practice.

Evals are only as good as the dataset behind them. A metric run over toy inputs gives you confident, wrong signal. This is how to build a set that actually reflects your app and catches real regressions. A great eval set beats a great metric; garbage-in means your evals lie to you.

## What makes a dataset good

- **Representative** of real usage, not made-up easy cases. The distribution should match production.
- **Covers the hard cases** you already know about: edge cases, ambiguous inputs, adversarial ones, the bug reports.
- **Has a clear success definition** per item: a reference answer, or a rubric a judge can apply consistently.
- **Small enough to iterate, big enough to trust.** Start at 20–50 items; grow toward a few hundred as the app matures. You do not need thousands to start.
- **Versioned** in the repo next to the code it tests.

## Where to get the data (best to worst)

1. **Real production traffic** (best). Pull real inputs from your traces (this is the payoff of having observability). Sample across the distribution, and deliberately include failures you saw.
2. **Beta / internal usage.** Dogfood inputs before you have prod traffic.
3. **Domain experts writing cases.** For regulated/specialized apps, have an expert write inputs + gold answers.
4. **LLM-generated cases** (last resort, use with care). Have a model generate candidate inputs, then a human curates. Never ship purely synthetic gold answers unverified.

## Build it in layers

1. **Smoke set (5–10):** obvious cases that must always pass. Run these on every change.
2. **Core set (20–100):** the representative distribution + known hard cases. Your main gate.
3. **Regression set (grows forever):** every production bug becomes a case here before it is fixed. This is how the app gets more reliable over time.

## Label quality

- For reference answers: have a human write/verify them. If using a rubric, make it concrete enough that two people would grade the same way.
- **Measure inter-annotator agreement** on a sample if multiple people label. Low agreement means the rubric is ambiguous; fix the rubric before trusting the scores.
- Stratify by category (topic, difficulty, language) so you can see *where* the app is weak, not just an average.

## Verify

- Run your current app over the set; the scores should feel right (known-good cases pass, known-bad fail).
- Introduce a deliberate regression; the set should catch it.
- The set lives in the repo and CI runs it.

## Anti-patterns

- Ten cherry-picked easy examples that always pass (feels good, catches nothing).
- Purely synthetic data with unverified gold answers (you evaluate against the model's own mistakes).
- One flat list with no categories (you can't tell which part regressed).
- A frozen set that never grows (real inputs drift; add production cases continuously).

## Grounding

Eval-first practice: Hamel Husain, *Your AI Product Needs Evals*. Multi-metric, stratified evaluation: HELM, Liang et al. (arXiv:2211.09110). Human-alignment of judges: Zheng et al. 2023 (arXiv:2306.05685).

## Success criteria

- Smoke/core/regression layers exist, versioned in-repo, sourced mainly from real traffic with failures included.
- Every item has a reference answer or an unambiguous rubric; inter-annotator agreement checked where multiple labellers exist.
- A deliberately introduced regression is caught by the set in CI.

## Worked example

A claims-triage agent classifies insurance claims and drafts the first response.

1. Pull 200 real production inputs from traces; stratify by claim type, language, and outcome (including the failures).
2. Have two adjusters label a 50-item sample; measure agreement before labelling the rest.
3. Split into smoke (8 must-pass), core (80 representative + hard cases), regression (every past incident).
4. Version the set in the repo next to the prompt it tests; CI runs smoke on every change, core nightly.
5. Introduce a deliberate regression (drop the policy-exclusion instruction) and confirm the core set catches it.
6. Add new production failures monthly so the set tracks real input drift.

## Dataset card to keep with the set

- Source mix (production / beta / expert / synthetic-curated) and date range.
- Category counts and label agreement score.
- Known blind spots: categories with no coverage yet.
