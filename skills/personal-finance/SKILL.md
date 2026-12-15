---
name: personal-finance
description: "Turns income, spending and goals into a monthly budget and savings plan delivered as an Excel workbook with formula-driven budget, variance and goal sheets. Use when asked for a budget workbook, savings plan spreadsheet, or \"how many months until I reach my goal\". Not for investment advice, business accounting, or a budget with no spreadsheet deliverable (use personal-budget-planner)."
---

# Personal Finance Workbook

Source: adapted from genspark-ai/genoffice `personal-finance` (skills.sh), text-only recovery, no scripts.

## When to use / When NOT to use
Use when the deliverable is a workbook the user will keep updating: monthly budget, actuals, variance and savings goals.
Not for investment advice. This builds a bookkeeping and planning tool, nothing more.

## Workflow
1. **Gather what is missing, ask once:** after-tax monthly income and its stability (fixed, variable, multiple sources); one to three months of spending detail or category estimates; debts (balance, rate, minimum); existing savings and emergency fund; goals (amount, deadline, priority); household members and shared-expense arrangements; currency.
2. **Check-up before building.** Compute and state: fixed-spend share, variable-spend share, current savings rate, months of emergency-fund cover, debt payments as a share of income. One sentence of verdict plus one of reasoning per item, eight lines maximum. Compute how many months each goal takes at the current savings rate.
3. **Build the workbook** with the spreadsheet tools available. Title it "<Year> Personal Monthly Budget and Savings Plan".
   - Sheet `Budget`: columns Category (income / fixed spend / variable spend / savings and debt), Item, Budgeted, Actual, Variance, Notes. Variance is a formula; totals are formulas, never typed values.
   - Sheet `Goals`: columns Goal, Target amount, Saved so far, Target date, Monthly saving needed, Cumulative progress, Month reached. Monthly saving needed and month reached are formulas referencing the savings rows on `Budget`.
   - Sheet `README`: inputs, assumptions, how to update Actual each month, and the check-up summary.
   - Keep the four fixed categories; item names use the user's own wording.
   - Amounts show the currency throughout (F CFA amounts with no decimals; other currencies as appropriate).
4. **Recommendations:** after delivering, give three to five, each stating which item to change, by how much, and the effect on the goal date, using figures from the workbook.
5. **Handover:** explain the monthly update in three steps: enter Actual, read Variance, adjust next month's Budgeted.

## Rules
- Every calculated cell is a formula referencing inputs; changing income must flow through totals and goal dates.
- Do not invent spending: estimates are labelled "estimate" in Notes.
- Variable income is budgeted on a conservative month, with the surplus month treated as extra savings or debt payment.
- Shared expenses show the user's share only, with the split rule noted.
- No investment product, return promise or tax claim anywhere in the workbook.

## Example check-up lines
- Fixed spend 58% of income: high; rent and loan minimums leave little room to absorb a slow month.
- Emergency cover 0.7 months: fragile; the starter buffer outranks extra debt payments beyond minimums.
- Savings rate 9%: at this rate the equipment goal lands in 14 months, four months after its deadline.

## Validation
- Open or recalculate the workbook: Budget totals equal the sum of items; Variance equals Budgeted minus Actual (sign convention stated).
- Goals sheet monthly amounts, multiplied by months available, reach each target.
- Changing one input changes the dependent totals, proving formulas are live.
- File name, currency and period are stated in the delivery message.

## Practical checklist and prompts
- Protect formula cells when the user is not spreadsheet-confident.
- Add a month column copy procedure in the README sheet.
- Chart savings progress only when the user asks for visuals.
- Keep one workbook per year; start a fresh file each January.
- Example prompt: "Build me an Excel budget and savings plan workbook."
- Example prompt: "How many months until I save 500 000 F CFA?"
- Deliverable: workbook file, check-up summary, recommendations.
- Handover: show how to enter actuals and read variance.
- Archive the delivered file name and period in the message.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
- Add a debt sheet when balances and minimums are material.
- Show goal progress as a percentage beside the month reached.
- Keep actuals entry to one sitting per month to sustain the habit.
- Back up the workbook before structural changes.
- Print or export a one-page summary for household discussion.
- Recompute the check-up after three months of real actuals.
