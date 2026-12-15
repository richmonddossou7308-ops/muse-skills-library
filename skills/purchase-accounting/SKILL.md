---
name: purchase-accounting
description: "Purchase register and payables control for a small business: supplier, bill, goods received, amount, tax only when applicable, due date, payments and balance, with three-way check before paying. Use when setting up supplier tracking or answering what must be paid this week. Not for procurement negotiation, inventory valuation policy, or tax filing."
---

# Purchase Accounting

Source: adapted from sickn33/agentic-awesome-skills `purchase-accounting`, text-only recovery, no scripts. Adapted to remove foreign withholding assumptions: tax fields apply only when the buyer's jurisdiction and registration require them.

## When to use / When NOT to use
Use to design or run the purchase register: what was ordered, received, billed, paid and still owed to suppliers.
Not for choosing suppliers, negotiating prices, or deciding stock valuation; those feed this register but are separate decisions.

## Fields
Date; supplier; order reference; bill or receipt reference; description; quantity and unit price; gross amount; discount; tax amount only when actually charged and recoverable status noted; net payable; delivery date and goods-received check; due date and terms; amount paid; payment date, method and reference; balance; status (ordered, received, billed, partially paid, paid, disputed, cancelled).

## Three-way check before paying
Pay only when three documents agree, or the difference is explained and approved:
1. What was ordered (order message or purchase order).
2. What was received (counted on delivery, quality checked).
3. What was billed (supplier invoice or receipt).
Price or quantity differences are disputed before payment, not after. For market purchases without invoices, the receipt, photo or seller note plus the receiver's count is the evidence set.

## Workflow
1. Record the order when placed, with expected price and delivery date.
2. Record receipt on delivery: quantities counted by someone other than the buyer when possible.
3. Record the bill when received; match to order and receipt.
4. Schedule payments by due date and cash availability; partial payments keep the balance and original due date.
5. Weekly payables review: due this week, overdue, disputed, and largest supplier balances.
6. Month-end: opening payables plus purchases on credit minus payments equals closing payables; agree payments to wallet and bank debits.

## Controls
- One row per bill; duplicate bill references from the same supplier are blocked or flagged.
- Advances to suppliers are assets until goods arrive, not expenses on payment.
- Personal purchases through the business are owner draws, never stock or expenses.
- Transport and delivery costs are recorded with the purchase they belong to, so product cost is honest.
- Supplier price changes are noted with date; margin decisions use current prices, not memory.

## Example review lines
- Flour supplier: bill 180 000 F CFA due Thursday, goods received and counted, pay in full.
- Packaging supplier: billed 62 000, received goods worth 55 000, difference disputed, pay 55 000 only with owner approval and written note.
- Advances outstanding: 40 000 F CFA paid, delivery expected Monday; chase if not received.

## Validation
- Sum of balances equals payables control total.
- Payments in the register equal matched wallet and bank debits for the period.
- No bill is paid twice; no advance remains open after its delivery is recorded.

## Practical checklist and prompts
- Photograph supplier receipts the day goods arrive.
- Note market prices weekly for the three biggest inputs.
- Agree payment days with key suppliers to protect cash flow.
- Flag suppliers who require advances and track delivery promises.
- Example prompt: "What supplier bills must I pay this week?"
- Example prompt: "Set up a purchase register for my bakery ingredients."
- Deliverable: payables aging, due-this-week list, disputes.
- Handover: payments proposed with cash impact stated.
- Archive bills, receipts and delivery notes by supplier.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
