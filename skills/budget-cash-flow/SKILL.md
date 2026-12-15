---
name: budget-cash-flow
description: "SME budget versus actual by category and period with variance, percentage used, linked expenses and a monthly cash in/out view. Use when a small business asks whether it is on budget, where cash went, or wants a simple monthly budget tracker. Not for household budgets (use personal-budget-planner), payroll calculation or tax filing."
---

# Budget and Cash Flow for an SME

Source: adapted from sickn33/agentic-awesome-skills `budget-cash-flow`, text-only recovery, no scripts.

## When to use / When NOT to use
Use for a business budget that will actually be reviewed monthly: budget against actual by category and month, plus cash in and out.
Not for personal budgeting, payroll, tax or legal advice. Templates start empty; real figures come only from the user's records.

## Design principles
- Build the smallest useful setup for the business in front of you; default output is a short recommendation, artifacts only when asked.
- Categories mirror how money is really spent: stock or ingredients, packaging, transport, rent, wages, utilities, phone/data, marketing, fees, owner draws shown separately.
- One field list drives every artifact (sheet, CSV or database) so outputs cannot drift apart.

## Fields
Period; category; line type (income, expense, owner draw, transfer); budget amount; actual amount; variance; percentage used; linked expense references; owner; status; notes.
Variance and percentage used are formulas: variance = budget - actual for expenses, actual - budget for income, with the sign convention stated once and kept.

## Workflow
1. **Set the budget once per year** from last year's actuals and known changes, monthly amounts where seasonality matters (festive season, school terms, harvest).
2. **Record actuals monthly** from the day book, wallet statements and receipts; transfers between own accounts are not income or expense.
3. **Review variance monthly:** largest overruns and shortfalls first, each with a cause: price, volume, timing or one-off.
4. **Cash view:** opening cash and wallet balances, cash in, cash out, closing balances, and the lowest expected balance before the next big inflow.
5. **Revise the forecast, not history:** when reality changes, update remaining months and record why; past actuals never change.

## Reading the numbers
- Percentage used above 100 on an expense line before month-end is an early warning, not yet a failure.
- Income variance split into price and volume tells whether to raise prices, sell more, or both.
- Owner draws above profit mean the business is funding the household from stock or credit; flag it plainly.
- A profitable month can still run out of cash when customers pay late and suppliers demand cash: the cash view exists to catch exactly that.

## Example review lines
- Ingredients: budget 300 000 F CFA, actual 342 000, 114 percent used; cause: flour price rise, not volume.
- Sales: budget 800 000, actual 760 000; volume held, average basket fell.
- Cash: closing wallet plus cash 96 000; rent 120 000 due in five days; collect two overdue invoices or delay a stock purchase.

## Deliverables when asked
Monthly budget-versus-actual table; cash in/out summary; variance commentary with three corrective actions; updated forecast for the remaining months.

## Validation
- Actual totals agree to day-book or statement totals for the month.
- Variance and percentage formulas recompute; no typed totals.
- Closing cash equals opening plus in minus out, and matches counted cash plus wallet balances.

## Practical checklist and prompts
- Review budget versus actual on a fixed day each month.
- Separate one-off spending from recurring lines before judging a category.
- Forecast the next eight weeks of cash when a large payment approaches.
- Keep owner draws visible; hiding them makes every budget look wrong.
- Example prompt: "Are we on budget this month and where did cash go?"
- Example prompt: "Build a monthly budget tracker for my bakery."
- Deliverable: variance table, cash summary, three corrective actions.
- Handover: confirm next month budget changes and who records actuals.
- Archive each month review with its commentary.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
- Compare forecast cash with actual cash each month and learn the error.
- Keep a minimum cash cushion target for rent and wages.
- Flag categories over budget two months running for a price or volume decision.
- Show owner draws beside profit in every review.
- Update seasonal assumptions before festive or school periods.
- Archive the review with decisions taken.
