# Chapter 21: Data Strategy, Quality and Operating Models

## Purpose
How to decide which data to collect and where to keep it, so that analysis rests on defined needs and checked quality. The chapter covers decision-first strategy, the disciplines inside a data plan, analysis types, quality threats, architecture stages, operating models and a measurement plan. Frameworks and terms differ between sources and change; this is general theory (snapshot 2026-12-04). Event wiring is in chapters 3 and 4; reporting habits in chapter 13.

## 21.1 Start from the decision, then the data

**Principle.** A data strategy begins with the business decision the data must support, and only then defines which data to collect and where to unify it.

**How it works.** Data is valuable mainly because it turns an opinion debate into a testable question about what should change and by how much. Fix the metric that counts before acting, collect what measures it, and accept that the result may contradict the first intuition. Map where customer data lives (email, web analytics, store), decide which events matter for the decision and unify them into one customer profile; customer relationship systems and data warehouses were not designed for a persistent profile, which is why silos appear. A chain that works in order: consent and first-party data, one customer profile, clear events in analytics, models for prediction or segmentation, attribution, and where needed a modelling check calibrated by experiments (7.9); the last link is the most fragile. Performance claims often quoted for data-driven companies are not verifiable and are not used here.

**Moves.**
- Write the decision first; list the data it needs and where each item lives.
- Unify only the events the decision uses.

**Evidence.** general.

**Trade-off.** Narrow collection answers fewer questions later and costs less to keep correct.

**Does not hold when.** The work is exploratory and no decision exists yet; label it (13.5).

## 21.2 Four disciplines, each with an owner

**Principle.** Data strategy combines distinct disciplines and is not a synonym for any one of them.

**How it works.** Data management records, catalogues and stores data across its lifecycle (collection, storage, sharing, use, long-term archiving, deletion); its foundations (catalogue, shared vocabulary, metadata, master and reference data) must be solid before advanced analytics or AI can rely on the data. Data governance says who decides and who is accountable (19.1). Data architecture says how data flows between systems. Data quality means accuracy, completeness, consistency and fitness for use. The definitions come from a vendor guide and differ in other frameworks; industry frameworks are references, not legal requirements.

**Moves.**
- For each discipline name an owner and one concrete activity; no discipline stands for the whole plan.
- Assess the foundations first: is data catalogued, defined consistently, held in master records?

**Evidence.** platform-statement (vendor definitions: other frameworks differ).

**Does not hold when.** The organisation is one person with one tool; the four reduce to a written field list and a habit of checking.

Regulated topic (retention, deletion and archiving are data-protection relevant, Italy/EU, snapshot 2026-12-04): verify the current text (chapter 5).

## 21.3 Analysis types and data quality

**Principle.** Name the analysis type before starting so that claims match the method, and treat data quality as the ceiling of analysis quality.

**How it works.** Descriptive analysis summarises with statistics and visuals; exploratory looks for patterns without a prior hypothesis; confirmatory tests hypotheses defined beforehand; predictive uses statistical models to forecast or classify (18.1 chooses the type by the question). The work is iterative and starts from requirements, not tools: what stakeholders need to know, then collect, process, clean, analyse, communicate. Poor input gives poor output and poor training data gives weak models. Common threats are entry errors, missing data, outliers, many tests that inflate false positives and confusing opinion with fact. More data does not automatically create value: big-data descriptions add veracity to volume, variety and velocity because large sets often carry a growing share of inaccuracy, and without investment in accuracy, costs and risks can exceed value.

**Moves.**
- Clean and check (duplicates, errors, out-of-range values) before analysing; separate observed facts from interpretation in reports.
- State hypotheses before testing and account for the number of comparisons made.
- Measure whether added data actually improves decisions before scaling collection.

**Evidence.** general.

**Risk and safe alternative.** Running many tests and reporting only the one that looks significant: write hypotheses first and count the comparisons.

**Does not hold when.** Never as an excuse to delay a decision that a simple count already settles.

## 21.4 Architecture, operating models and pipeline operations

**Principle.** Architecture is designed from business entities to technology, the operating model is chosen from size and maturity, and pipelines are run like a production line.

**How it works.** Data architecture is designed in three stages: conceptual (business entities), logical (how they relate), physical (implementation for a specific technology); choices are constrained by requirements such as performance and transaction reliability, existing technology, cost, company policy and law. Organisations choose a data operating model: centralised (consistent but potentially slow), decentralised (agile but prone to silos) or balanced (central governance with team flexibility). A decentralised approach called data mesh gives ownership to domain teams and rests on four principles: domain ownership, data as a product, a self-service platform and federated computational governance; reported difficulties (from secondary summaries) are federated governance and domain responsibilities. DataOps applies process thinking, automation and agile methods from software engineering to data pipelines: statistical process control, automated ingestion and preparation, independence from specific tools, collaboration across data roles. No architecture is right in absolute terms.

**Moves.**
- Start from entities and relationships before choosing a database; list the constraints explicitly, then choose.
- Pick the operating model from size, maturity and objectives; before moving toward data mesh make sure governance and domain responsibilities are understood.
- Treat data flows like a production line: automated tests, monitoring with alerts when values drift, measured times to fix problems (17.5).

**Evidence.** general (reference models); platform-statement (data mesh principles from a general reference); no performance figures are given.

**Trade-off.** Central control gives consistency and slows teams; independence speeds teams and breeds silos.

**Does not hold when.** A single small team owns all data; the stages shrink to a documented field list.

## 21.5 Data applications and the measurement plan

**Principle.** A data application (report, dashboard, recommendation) exists for a user and a decision, and a measurement plan turns each initiative into one checkable row.

**How it works.** For each application name the need it serves, the user who will open it and the decision it supports; choose tools after that step, not before; "data product" is a general term. A measurement plan has one row per initiative: objective, metric, data source, the hypothesis to test and the decision threshold, all agreed before launch (a generic template: thresholds depend on the business). Search volume and social mentions are proxies of demand, not demand: compare a proxy with a ground-truth series (sales, sign-ups, customer data) before using it to estimate a market, recheck the model whenever product, channel or search behaviour changes, and keep the candidate term list small and justified, since with many terms spurious correlations become likely (10.10, 10.13). Aggregated external data (panels, syndicated sales, market data) complements first-party data and is used for market-level analysis, such as mix modelling, rather than for individual targeting; third-party audiences are increasingly restricted.

**Moves.**
- Write the plan row before launch; review after the period against the threshold.
- Check each proxy against ground truth.
- Check the legal basis of every external dataset.

**Evidence.** general.

**Does not hold when.** The activity is a one-off with no repeat; a short note of the decision is enough.

Regulated topic (external data used for targeting in Italy/EU is constrained by data-protection rules, snapshot 2026-12-04): verify the current text (chapter 5).

## Handoffs
- Governance in practice: 19.1; reporting: chapter 13; KPI design: chapter 17; consent: chapter 5.
- Pipelines and warehouses as code: `coding-with-agents`, `software-engineering-practice`; statistics: `scientific-thinking`.
