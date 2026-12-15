---
name: day-book
description: "Daily cash and Mobile Money day book for a small seller: opening balance, sales, receipts, payments, owner draws, closing count and variance, closed every day. Use when a shop or bakery needs a simple daily record that ties cash, wallet and sales together. Not for monthly statements (use bookkeeping) or inventory management."
---

# Day Book

Source: adapted from sickn33/agentic-awesome-skills accounting modules (`day-book`), text-only recovery, no scripts.

## When to use / When NOT to use
Use for the daily discipline that makes later bookkeeping possible: one page or sheet per day, closed the same evening.
Not for financial statements, tax computation or stock control, though its totals feed all three.

## Why a day book
Small sellers lose money in the gap between sales, cash and wallet receipts. Closing daily, while memory and references are fresh, turns that gap into a short exception list instead of a month-end mystery.

## Fields per day
- Date, opening cash, opening Mobile Money balance per wallet.
- Sales by channel: cash sales, Mobile Money sales, credit sales, with order references.
- Receipts: customer payments on earlier credit, other income, owner contributions.
- Payments: stock, transport, packaging, wages, rent share, provider fees, other, each with receipt or reference.
- Owner draws, recorded separately from business payments.
- Transfers between cash, bank and wallets, recorded as transfers, not income or expense.
- Closing cash counted, closing wallet balance from the provider, expected balances, variance and explanation.

## Closing identity
Expected cash = opening cash + cash sales + cash receipts - cash payments - cash owner draws - cash deposited or transferred out.
Expected wallet = opening wallet + Mobile Money sales and receipts - wallet payments - fees - withdrawals.
Counted cash and provider balance must equal expected, or the variance is written with a reason and an owner.

## Daily workflow
1. Open with yesterday's closing balances; never retype them from memory.
2. Record during the day or from order messages and provider history in the evening; every Mobile Money line keeps its transaction reference.
3. Separate credit sales from receipts: a sale on credit is not cash, and its later payment is not a second sale.
4. Count cash physically; read wallet balance from the provider, not from the sheet.
5. Compute variances, investigate same-day causes: wrong change, unrecorded fee, personal payment from the till, forgotten receipt.
6. Sign off the day; corrections after closing are new dated entries, never edits to a closed day.

## Weekly roll-up
Sum seven day books into: total sales by channel, total payments by category, owner draws, fees, and open credit sales. This roll-up is the input to `bookkeeping` postings and `budget-cash-flow` review.

## Rules
- Business and personal money stay separate; personal use of till cash is an owner draw entry.
- Provider fees are a payment category, never netted against sales.
- A missing receipt is flagged, not invented.
- Keep day books and provider exports together by month for the accountant.

## Example day
Opening cash 20 000 F CFA; cash sales 64 000; Mobile Money sales 38 500 with fees 385; payments: ingredients 30 000 cash, transport 4 000 cash; owner draw 10 000 cash. Expected cash 40 000; counted 39 500; variance 500 explained as change error, recorded. Wallet expected rises by 38 115 net of fees.

## Validation
- Closing balances become tomorrow's opening balances unchanged.
- Sales total equals cash plus wallet plus credit channels.
- Every variance has a reason or an open investigation note.

## Practical checklist and prompts
- Photograph or export wallet history nightly when the provider allows it.
- Write credit sales with customer name and promised payment date.
- Count cash with denominations when variance repeats.
- Review the week roll-up every Sunday or Monday morning.
- Example prompt: "Close today's day book from my orders and wallet history."
- Example prompt: "Cash is short again, help me find the pattern."
- Deliverable: closed day page with variance explanation.
- Handover: closing balances carried forward and open credit listed.
- Archive day books by month with provider exports.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
