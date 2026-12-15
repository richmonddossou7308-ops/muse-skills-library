# Chapter 8: AI Products, Margins and Defensibility

## Purpose
This chapter applies the earlier tools to products built on AI models: how to validate them, why their margins differ, and where defensibility can and cannot come from. Market figures in the sources are dated; use the structural principles and re-check numbers. Evidence labels: primary-source | platform-statement | vendor-benchmark | practitioner | general.

## 8.1 Validate by working with the first users by hand
- **Principle**: For an AI product, validate with the first users by hand; polite interest is weak evidence. Run a concierge MVP: the workflow is delivered with a model while a person reviews every output before the customer sees it.
- **Moves**: Ask concrete past-behaviour questions (what they use today, whether they have paid to solve it, whether they would move real data in this week, when the problem last cost them). Log what fails; collect edge cases from the pilot, since users enter things the designer did not expect. Test commitment (time, data or payment) before building. Set the success threshold beforehand (ch01).
- **Evidence**: practitioner (community discussions; an indication, not a rule).
- **Risk**: Building an MVP on polite interest. Safe alternative: test commitment before building.

## 8.2 Sell the result, narrow and high-volume
- **Principle**: Start from a workflow the customer pays for in many hours and sell the result rather than access to a model. Narrow, high-volume problems produce fewer edge cases.
- **Moves**: Pick a narrow problem with high volume, describe the result you would sell, decide where a person stays in the loop. Choose a narrow everyday problem rather than imitating a generic assistant (ch06).
- **Evidence**: practitioner (illustrative examples; check volume and edge cases in your pilot).

## 8.3 Variable cost and gross margin
- **Principle**: AI products often have lower gross margins than classic software because model usage and human review are variable costs that grow with each customer. The share of revenue spent on model costs can be large, so margin must be watched alongside growth.
- **Moves**: Map which costs scale with each customer; track cost per customer against what that customer pays. A few heavy users can consume the margin of many normal ones; identify them early. Track the share of revenue spent on model costs and act on a falling margin before scaling. Use the LTV and payback arithmetic of ch05 with real gross margin.
- **Evidence**: vendor-benchmark (figures from analyses around 2023, flagged for re-verification; orientation only).

## 8.4 Is data a moat?
- **Principle**: Data is rarely a reliable defence: data network effects are uncommon, data ages and becomes a commodity, and model architectures are increasingly shared. Classic moats (network effects, intangibles such as brand and patents, cost advantages, switching costs, efficient scale) look thinner in AI products because pre-trained models are widely available.
- **Moves**: Look for defence only where accuracy drives adoption, where the data has a long tail hard to capture, where sources are proprietary, or where customers trust you with sensitive data. Check whether the data is really yours, since much customer data is not. Invest in differentiated technology, vertical specialisation, sales execution and the team.
- **Evidence**: vendor-benchmark (investor analysis written before current models); practitioner (analyses from 2020 to 2023 describe a market that has moved on; hypotheses to re-check).
- **Sources disagree**: how much data defends a product; treat as open.

## 8.5 Practical defensibility
- **Principle**: Practical defensibility comes from switching costs, integration into customers' processes, proprietary data that is hard to obtain, trust and speed of execution.
- **Moves**: Score the product on each criterion before investing time in it. Use the criteria as a judgement framework. For every claimed asset name the lever it moves (ch03).
- **Evidence**: practitioner (framework for judgement, not a measured ranking).
- **Does not hold when**: An easy-to-copy feature is counted as an asset.

## 8.6 Regulated aspects
Data protection, intellectual property in training data and model outputs, and sector rules for AI products in Italy/EU are regulated and moving (snapshot 2026-12-04, not covered by the cards). Verify the current text before building a business on them.
