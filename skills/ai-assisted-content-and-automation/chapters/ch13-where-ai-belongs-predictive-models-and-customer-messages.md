# Chapter 13: Where AI Belongs: Screening, Predictive Models and Customer Messages

## Core Idea
Before automating a decision, ask whether AI is the right tool at all. A deterministic rule, a predictive model or a person may fit better than a text generator. Where generated text reaches a customer, the offer, price and promise come from a rules catalogue, not from the model, and limits are enforced in code. Customer-data parts are Italy/EU theory, snapshot 2026-12-04: **verify the current text** on consent, notices and retention, and ask a professional.

## 13.1 Three screening questions
- **Principle**: Do not use AI where a wrong answer costs too much and nobody checks it, where a simple deterministic rule does the job more cheaply and repeatably, or where the same answer is required every time (model outputs can vary).
- **Moves**: Before automating a decision ask: what does an error cost, is a fixed rule enough, must the answer be identical each time. If any answer is yes, keep a person or a deterministic step in charge. The division of labour: AI produces first drafts, summaries, classifications and alternatives; a person decides, checks figures and sources, and rereads before sending.
- **Evidence**: general; practical screening questions, not a formal assessment.
- **Does not hold when**: The answer may vary, errors are cheap and reviewed; then a model is fine.

## 13.2 End-to-end for one ordinary task
- **Sequence**: define the result and its reader -> give the material -> ask for a first result in the required format -> check names, dates and figures against originals -> correct with precise instructions rather than regenerating -> a person decides before anything is sent -> keep the final prompt that worked as a template. Ask the model to flag every sentence that states a fact not present in your data, and check those first. Deep research tools can invent facts, misjudge source authority and rarely signal uncertainty (vendor's own description): give a clear question with scope, period, source language and output format, ask to separate facts, estimates and opinions, open the decisive sources yourself, and check every figure at its original page before it reaches a client.
- **Personalising an assistant** works on three layers: standing instructions (reader and style), reference documents (a few examples of the style), connections to your apps only when the task needs them. A shared workspace organised by client or topic, short brief-style instructions, **few good sources rather than many mediocre ones**, and a request to list what it has understood surfaces misunderstandings early; upload only material you have the right to use.
- **Evidence**: platform-statement (layers, limits of research tools); general.

## 13.3 AI on lead and customer lists
- **Principle**: Useful for mechanical work: turning a profile into filters, normalising exported fields, flagging duplicates, drafting personalisation fields. Every fact that ends up in a message must be checked.
- **Moves**: Ask the model to show its formulas or matching logic and verify a sample by hand; treat each generated personalisation line as a claim to confirm. One wrong fact in the first line damages credibility.
- **Evidence**: general.

## 13.4 Predictive versus generative
- **Principle**: **Predictive** AI estimates probabilities or values from structured data (who is likely to stop buying and when, what a customer is worth). **Generative** AI creates new content. In a CRM they combine: the predictive score selects audience and timing, the generative part drafts the wording, a person checks it. A predictive model supplements clean data and consent; it does not replace them.
- **Lifecycle** (platform-statement, an MLOps description, with decision and control steps added as general practice): write the decision the model should improve and the control you will measure against; data audit (structure, quality, coverage, consent, enough history); preparation (cleaning, splitting into training, validation and test sets, a flat customer table with time windows that does not use information from the future); training; evaluation on held-out data and a **baseline** it must beat; an A/B test; gradual release; monitoring.
- **After launch**: retrain when requested, on a schedule, when new data arrives, when performance worsens or input data changes; log the trigger. Seasons and strong promotions can change behaviour. Begin with **one model and one action** (for example repurchase probability); a model without a linked decision is one more report.
- **Caveat**: Accuracy depends on data quality and hypotheses; finding a pattern does not mean knowing how to act. That data preparation is the usual bottleneck is one practitioner testimony.
- **Evidence**: general / platform-statement.

## 13.5 Customer messages: offers come from rules, not the model
- **Principle**: Generative models can state wrong things with confidence and reproduce biases of their training data. No offer, price or promise written by a model is sent without a check.
- **Moves**: Take offers from a **fixed catalogue of rules**; a person checks the wording; test generated messages in A/B tests against a control.
- **Risk**: A model that invents a discount or a promise creates a commitment the business cannot honour. Safe alternative: offers only from the rules catalogue, a person approves the text.
- **Agentic CRM**: where an agent chooses segment, content, channel and timing and sends by itself, introduce autonomy gradually (low-risk actions first, human approval for anything touching money, consent or reputation, a log of every decision). **Enforce the limits in code, not only in the prompt**: limits written only in a prompt can be bypassed. Freeze the content of an action at the moment of approval, record who approved and when, let pending requests expire. The definition of agentic CRM is in common use and not from one source; the approval controls are one practitioner's method.
- **Evidence**: general; practitioner (controls).

## 13.6 Recommendations and the cold start
- **Three families**: collaborative filtering (behaviour of similar users, ignores product content); content-based (product features; works with product data, poorly with little user data); hybrid (combines both, often outperforms pure methods). Choose by the data you actually have: rich purchase history favours collaborative, rich product data favours content-based, mixed data a hybrid.
- **New user with no history**: fall back to popular or curated items (global or by region) and context such as arrival channel or device; ask two or three useful preference questions (too many at sign-up can make users leave; test the number in your case); learn from first behaviour. **Every personalised experience needs a non-personalised exit.**
- **Evidence**: general (summaries of reference articles).

## Common Mistakes
- Using a text model where a fixed rule would do.
- Letting the model name a discount or a deadline.
- Limits written only in the prompt.
- A predictive model with no decision attached and no baseline.
- Personalised experience with no way out of it.

## Checklist
- [ ] Error cost, fixed-rule alternative and need for identical answers considered
- [ ] Offers and prices come from a rules catalogue; wording approved by a person
- [ ] Autonomy limits enforced in code; approvals and decisions logged
- [ ] Predictive model: decision, control, baseline, held-out evaluation, monitoring
- [ ] Consent and notices verified for customer data

## Connects To
- ch04 (classifier gates), ch05 (autonomy ladder), ch07 (data classes), ch08 (reading claims), ch11 (message windows).
- `lead-generation-and-crm` for lead flows and CRM; `ai-adoption-in-organizations` for company rollout and tool comparison; `ai-ml-concepts` for how models work; `behavior-and-decision-science` for bias in decisions.
