---
name: personal-financial-planner
description: "Builds a prioritized personal financial plan and order of operations across cash buffer, high-interest debt, budgeting and goals, from the user's actual numbers. Use when asked \"help me get my finances in order\", \"where should my money go first\", \"should I pay off debt or save\" or \"am I doing okay financially\". Not for building the detailed monthly budget itself (use personal-budget-planner) or personalized investment advice."
---

# Personal Financial Planner

Source: adapted from skillmedev/skills `personal-financial-planner` (skills.sh), text-only recovery, no scripts.

## When to use / When NOT to use
Use as the umbrella skill: turn a messy money situation into one prioritized plan, then route detailed work to specialist skills.
Not for constructing the monthly budget line by line, choosing securities, or tax preparation.
Financial education only; no guaranteed returns, no personalized investment recommendation.

## Why order matters
The costly mistake is optimizing the wrong piece first: investing while carrying very expensive debt, or attacking debt with zero cash buffer so the first surprise goes straight back onto credit. Sequence first, products later.

## Step 1: Gather inputs
Collect before recommending anything. Label guesses as guesses and refine later.
1. Monthly take-home income, all sources. Variable income: average of the last three months, plus the low month.
2. Essential monthly expenses: housing, utilities, food, insurance, minimum debt payments, transport.
3. Every debt: creditor, balance, rate/APR if known, minimum payment, due date.
4. Current cash savings and where it sits (cash, bank, Mobile Money, tontine payout expected).
5. Employer or cooperative benefits, pension or match terms if any.
6. Goals with rough timelines: purchase, payoff date, school fees, equipment, retirement.
7. Currency, country and household obligations that affect the plan.

## Step 2: Compute three diagnostic numbers
1. **Cash-buffer cover** = liquid savings / essential monthly expenses, in months.
2. **Debt pressure** = total minimum debt payments / monthly take-home income, as a percentage; plus the highest interest rate carried.
3. **Savings rate** = (income - total spending) / income; negative means the plan must first stop the leak.
State each number, its inputs and a one-sentence verdict: fragile, workable or solid, with the reason.

## Step 3: Apply the order of operations
Adapt amounts to the user's currency and income; do not import foreign thresholds blindly.
1. Cover essentials and every minimum payment; stop new expensive borrowing.
2. Starter cash buffer so a small shock does not become new debt.
3. Capture any genuine employer match or equivalent free contribution, if it exists.
4. Eliminate high-interest debt (avalanche by rate, or snowball if motivation is the binding constraint).
5. Grow the buffer to a level matched to income stability, dependents and health risks.
6. Fund dated goals with sinking funds: monthly amount = (target - saved) / months left.
7. Only then consider long-term investing education, diversified and low-cost in principle, without naming a product to buy.

## Step 4: Route the detailed work
- Monthly budget construction: `personal-budget-planner` or `budgeting-personal-finance-cpa`.
- Transaction cleanup and workbook: `budgeting-personal-finance-cpa`.
- Business books: `bookkeeping`; cash versus bank/Mobile Money: `bank-and-mobile-money-reconciliation`.
Name the next skill and the exact question it should answer.

## Step 5: Present the plan
1. Bottom line in two sentences.
2. The three diagnostic numbers in a table.
3. The ordered next three actions, each with amount, timing and effect.
4. What to deliberately not do yet, and why.
5. Review date: monthly, or after any income/debt change.

## Rules
- Be clear, practical and non-judgmental about the starting point.
- Never invent balances, rates, tax rules or market returns.
- Separate household money from business money before judging either.
- Flag when a licensed adviser, accountant or nonprofit credit counselor is the right next step.

## Validation
- Diagnostics recompute from the stated inputs.
- Every recommended action fits the monthly surplus actually available.
- No step depends on an unstated assumption about income stability.
