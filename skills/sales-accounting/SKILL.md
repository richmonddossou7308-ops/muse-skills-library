---
name: sales-accounting
description: "Sales register and receivables control for a small business: customer, invoice, gross amount, discount, tax only when charged, net receivable, credit terms, payments and balance, with aging. Use when setting up sales tracking or answering who owes what. Not for issuing the invoice document (use invoicing), collections law, or tax filing."
---

# Sales Accounting

Source: adapted from sickn33/agentic-awesome-skills `sales-accounting`, text-only recovery, no scripts. Adapted to remove foreign withholding assumptions: tax fields apply only when the seller's jurisdiction and registration require them.

## When to use / When NOT to use
Use to design or run the sales register behind the invoices: what was sold, to whom, on what terms, what has been paid and what remains.
Not for creating the invoice itself, chasing debtors beyond a factual aging list, or computing taxes owed.

## One row, one invoice line
Each register row is one invoice carrying one line item, or one row per line with the invoice total counted once. State the convention before building anything; mixing both double-counts receivables. For a pack or basket sale, one row per order with a description is usually enough.

## Fields
Date; customer; invoice or order reference; description; gross amount; discount; tax amount and rate only when actually charged; net receivable; credit terms and due date; amount paid; payment date and method; payment reference (Mobile Money transaction ID); balance; status (open, partially paid, paid, overdue, cancelled, credited).

## Conditional reality
- Not every sale is on credit: cash and immediate Mobile Money sales close the same day and never enter receivables aging.
- Not every invoice carries tax: only a registered seller charges it, at the verified local rate.
- Discounts agreed before issue reduce the receivable; discounts agreed after issue are credit notes.
- Advances are liabilities until delivery, then they settle the receivable.

## Workflow
1. Record the sale when the invoice or order is confirmed, with terms and due date.
2. Record each payment against its invoice reference; partial payments keep the balance open.
3. Weekly aging: current, 1-30, 31-60 and 60+ days overdue, totals per customer.
4. Reconcile register receipts to wallet and bank credits for the period; unmatched credits are investigated, not added as sales.
5. Month-end: total sales, total receipts, closing receivables; opening receivables plus credit sales minus receipts equals closing receivables.

## Controls
- Invoice references are unique and sequential; gaps are explained.
- Credit limit per customer when credit is offered; new credit stops when the limit or overdue age is breached, by owner decision.
- Write-offs need owner approval and a reason; the row stays visible with status written off.
- Customer contact and payment promises are logged with dates.

## Example aging lines
- Customer A: two invoices, 45 000 F CFA, oldest 12 days overdue, promised Friday.
- Customer B: 120 000 F CFA, 47 days overdue, no payment since delivery; escalate before new credit.
- Cash and wallet sales this week: 512 000 F CFA, fully matched to provider credits minus 4 100 F CFA fees recorded separately.

## Validation
- Sum of balances equals receivables control total.
- Receipts in the register equal matched bank and wallet credits for the period.
- No paid invoice still shows a balance; no cancelled invoice shows receipts.

## Practical checklist and prompts
- Confirm customer phone or contact on every credit sale.
- Send a balance reminder before the due date, not only after.
- Review concentration: one customer owing most of the total is a risk.
- Match receipts to references daily during busy periods.
- Example prompt: "Who owes me money and how old is each debt?"
- Example prompt: "Set up a sales and receivables register for my shop."
- Deliverable: aging table, receipts proof, next actions.
- Handover: credit limits and stop-credit decisions for the owner.
- Archive register exports by month with payment proofs.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
- Send customer statements monthly when credit is regular.
- Record promised payment dates and follow up on them.
- Separate cash sales totals from credit sales in every report.
- Review discounts given and who approved them.
- Archive delivery proofs with invoice references.
- Reconcile receivables before month-end closing.
