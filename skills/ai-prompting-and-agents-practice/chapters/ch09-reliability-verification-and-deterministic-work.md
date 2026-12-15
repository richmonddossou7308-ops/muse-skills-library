# Chapter 9: Reliability, Verification and Deterministic Work

## Purpose
Language models produce plausible text, not retrieved facts. This chapter covers how to lower the rate of false statements, how to check outputs against sources, which work to keep in deterministic tools, and how to design a process in stages so that errors are caught before anything leaves. Failure monitoring and silent failure are extended in later parts of the skill. Evidence labels: **primary-source**, **platform-statement**, **practitioner**, **general**.

## 9.1 Hallucinations are reduced, not eliminated
- **Principle**: Techniques for reducing hallucinations lower the rate of false statements but do not eliminate them.
- **How it works**: Models do not retrieve facts; they generate likely text, with a confident tone. Every specific number, name, date or rule is a claim to check.
- **Moves**: Allow the model to answer "not known". For long documents, extract verbatim quotes first and base the analysis on them. Require a source for every claim and withdraw claims without one. Compare several runs of the same prompt, because inconsistencies flag problems. Limit answers to the supplied documents when accuracy matters. An agent should not make claims about files it has not opened; it reads first, then answers. A subagent or extractor must write "not found" or "unknown" instead of inventing a value.
- **Evidence**: platform-statement (techniques); primary-source (confidence and its causes, ch02).
- **Trade-off**: Constraining the model to the sources makes it more reliable and less able to add context.
- **Does not hold when**: The techniques are applied once and then assumed to cover everything; validate important decisions anyway.

## 9.2 Verify before you share
- **Principle**: Before sharing AI-produced work, verify each figure and date against its primary source, and keep verified facts separate from inferences.
- **Moves**: Check each figure and date at the source; mark in the text what is verified and what is inferred; compare a few entries of any private data with the original; have a second session that has not seen the work review it. Treat the reviewer's findings as leads to check, because a reviewing model can also report defects that do not exist. Market-size figures requested from a model without sources are often invented; deep-research reports with citations are easier to check but not guaranteed correct, and citations can be missing or wrong, so open them.
- **Evidence**: general; platform-statement.
- **Trade-off**: Verification time against the cost of a published error.
- **Does not hold when**: The output is private brainstorming that will not be relied upon.

## 9.3 A review pass compares output with its source
- **Principle**: A review pass compares the output with its source and flags unsupported sentences, missing numbers and wrong names. An automatic review is a first step; a human review follows it.
- **Moves**: Run the review against the transcript or the data, list each issue with its location, and send the list to a person. Treat the automatic review as a filter, not a verdict. Before relying on a summary workflow, test it on a few past cases with known outcomes and count where meaning changed even though the text reads well; fix the rules before using it on live material.
- **Evidence**: platform-statement (pattern from a vendor guide on multi-agent work; not a quality measure); practitioner (the five-case test, one community testimony).
- **Trade-off**: An extra pass adds cost and some false alarms.
- **Does not hold when**: The summary is for private reading and meaning changes are harmless.

## 9.4 Keep calculation in deterministic tools
- **Principle**: Models should summarise and explain, not calculate. Totals, averages and variations come from code or a spreadsheet formula, and the model receives them as ready figures.
- **How it works**: An assistant can write a formula quickly but cannot guarantee it is correct; analysis may choose the wrong method or chart or miss values. Giving the model computed results keeps invented figures out of client reports.
- **Moves**: Compute KPIs and variations with a spreadsheet or script, then ask the model to interpret them. Check any generated formula on cases with known answers. Check model analysis against the source data.
- **Evidence**: practitioner (consistent with general practice); general.
- **Trade-off**: An extra tool in the pipeline against fewer wrong numbers.
- **Does not hold when**: The calculation is trivial and visible in the output you can read.

## 9.5 Design an automated process in stages
- **Principle**: Design a process as stages: input, extraction, verification against another source, output, human confirmation, then loading into the target system.
- **Moves**: For meeting notes: extract decisions, owners and dates; check dates against the calendar; present the list; write to a task manager only after approval. Measure on a few test cases how many actions were missed and how many were invented. Plan an image- or document-producing agent as explicit stages before choosing a tool, deciding for each stage whether it needs human judgement or can be scripted.
- **Evidence**: general.
- **Trade-off**: More stages are slower; each one is a place to catch an error.
- **Does not hold when**: The process is a one-time task.

## 9.6 Use the model on the right side of the line
- **Principle**: Models suit messy input with cheap, checkable errors. They do not suit precise, high-stakes steps unsupervised.
- **Moves**: Use a chat for single questions and an agent for pipelines with sources and checks. Ask for two independent sources for each conclusion and an explicit statement of what could not be verified. When a daily or periodic list comes from an agent, see ch10.
- **Evidence**: general (teaching rule).
- **Trade-off**: Source requirements slow the answer.
- **Does not hold when**: The question has no external source to check against; then say it is unverified.

## 9.7 Checks in code, claim sources and generated code
- **Principle**: Check what code can check before involving a model, send only risky claims to a model-based verifier, and treat everything a model produces, including code, as unreviewed until a person has tested it.
- **How it works**: Language models do not retrieve facts, so output must be checked before publication, titles and image alt text included. Chatbots without a retrieval tool know only what they learned in training and can produce wrong facts or dates, invented citations and studies, confident errors; small wording changes change the output. Sharing words with a citation is not enough, because a changed negation reverses the meaning.
- **Moves**: When output goes into another system, verify in code that expected columns exist and totals add up, then reject or re-run what fails. Use quote extraction first for long sources (9.1) and check the key quotes against the source, since extraction reduces errors without removing them. Ask the agent to name the files it read for each claim. Add a review step before publishing, assigned to a person with the source at hand. Treat code produced by an assistant as your responsibility: review it line by line, test it on a copy or staging, check the browser console, give it the real element HTML, forbid collecting personal data, require handling of a missing element, and test edge cases such as empty values and decimal formats (a price written with a thousands point and a decimal comma). Repeat important questions, because the same question can get different answers. Practitioners disagree on how safe generated snippets are; testing on a copy is the point they agree on.
- **Evidence**: platform-statement (limits of chatbots, publication review); general (code checks); practitioner (generated snippets, verifier use).
- **Risk**: Using references or figures invented by an assistant in client work. Safe alternative: verify each citation and figure against its original source before publishing.
- **Trade-off**: Review time against published errors.
- **Does not hold when**: Private brainstorming not relied upon.
- **Handoff**: Code verification and test practice: `coding-with-agents`.

## Practical checklist
1. Allow "not known"; require sources; extract quotes before analysing long material.
2. Verify figures and dates at the primary source.
3. Review pass against the source, then a person.
4. Calculations in a spreadsheet or code, not in the model.
5. Process in stages with a human confirmation before loading anywhere.
6. Test on known cases before going live.

## Common mistakes
- Believing a technique "fixes" hallucination.
- Trusting a reviewer model's list without checking each item.
- Letting the model compute and then publishing the figures.
- Loading output into a system before a person has seen it.

## When NOT to apply
- Brainstorming and style experiments that will not be relied upon as fact.
