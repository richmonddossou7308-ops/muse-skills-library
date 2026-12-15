---
name: personal-budget-planner
description: "Builds a realistic personal or household monthly budget from income and expenses, choosing 50/30/20, zero-based, envelope or pay-yourself-first, with savings and debt-payoff targets. Use when asked \"make me a budget\", \"where is my money going\", \"save more\" or for a household spending plan in FCFA or any currency. Not for business accounting, tax filing, or personalized investment advice."
---

# Personal Budget Planner

Source: adapted from jayrha/agent-skills `personal-budget-planner` (skills.sh), text-only recovery, no scripts.

## When to use / When NOT to use
Use for everyday budgeting, saving and consumer-debt payoff planning, in plain language with the math shown.
Not for investing specifics, taxes, bankruptcy or complex debt: recommend a qualified professional.
This is financial education, not licensed financial, tax or investment advice. Never guarantee returns or recommend specific securities.

## Inputs to gather first
1. Net take-home income and frequency; note variable or irregular income (sales, Mobile Money receipts).
2. Fixed expenses: rent, utilities, insurance, subscriptions, loan minimums, school fees.
3. Variable expenses: food, transport, eating out, phone/data, family support.
4. Debts: balance, interest rate if known, minimum payment, due date.
5. Goals: emergency fund, a purchase, debt-free date, savings rate.
6. Currency and region (default FCFA/XOF when the user sells in Benin), household size, shared expenses.
Ask once for what is missing; if the user cannot answer, proceed with labelled estimates.

## Workflow
1. **Total the income.** Use net income. For variable income, budget on a conservative figure: the low month or the average of the last three months, stated explicitly.
2. **Categorize expenses** into Needs, Wants and Savings/Debt. Keep the user's own wording for items.
3. **Pick a method that fits:**
   - 50/30/20 for simplicity and stable income.
   - Zero-based for tight cash-flow control: every franc gets a job, income minus allocations equals zero.
   - Envelopes (cash or Mobile Money sub-wallets) for categories that keep overspending.
   - Pay-yourself-first when saving is the priority and spending is already controlled.
4. **Compare to the benchmark.** Show current shares versus the chosen method and name the two or three largest gaps, with amounts.
5. **Build the emergency buffer first.** A starter buffer (for example one month of essentials, adapted to local amounts), then grow toward three to six months of essential expenses, adjusted for income stability and dependents.
6. **Debt strategy.** List debts; compare avalanche (highest rate first, cheapest) and snowball (smallest balance first, fastest wins). Always cover minimums first. Show the monthly amount freed as each debt clears.
7. **Produce the monthly plan** as a table: category, item, planned amount, share of income, note. Totals must reconcile to income.
8. **Give 3-5 adjustments**, each as: change this item by this amount, effect on the goal date or debt-free date.
9. **Weekly check-in:** a ten-minute review comparing planned versus actual, one correction at a time.

## Rules
- Show arithmetic; never present a total that does not add up.
- Separate business money from household money; if they are mixed, flag it and propose a simple split rule.
- Treat tontine/ROSCA contributions as a fixed commitment with a known payout date, not as free savings.
- Do not invent income, rates or prices. Label every assumption.
- Keep language non-judgmental: describe categories, do not blame spending.

## Example output shape
- Income (conservative): 180 000 F CFA. Needs 104 000 (58%), Wants 38 000 (21%), Savings/Debt 38 000 (21%).
- Gap: transport is 22 000 over the envelope; redirecting half funds the starter buffer in two months.
- Next step: move 15 000 F CFA to savings on the day income arrives, before variable spending.

## Validation
- Planned allocations sum to income; percentages sum to 100.
- Emergency-fund cover stated in months of essential expenses.
- Debt plan covers every minimum payment.
- Goal dates computed from the stated monthly saving, not asserted.

## Practical checklist and prompts
- Revisit the budget after any income change, rent change or new debt.
- Keep one small fun category; a budget with none usually breaks.
- Automate the savings transfer for the day income arrives when possible.
- Review subscriptions and phone/data bundles quarterly.
- Example prompt: "Make me a monthly budget in F CFA, income varies."
- Example prompt: "Where is my money going and how do I save for equipment?"
- Deliverable: monthly plan table, method chosen, three adjustments.
- Handover: weekly check-in day and first transfer amount agreed.
- Archive each month plan beside actuals to see progress.
