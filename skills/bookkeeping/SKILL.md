---
name: bookkeeping
description: "Small-business double-entry bookkeeping and ledger hygiene: chart of accounts, posting transactions to the right account and side, clearing uncategorized bank or Mobile Money lines, cash vs accrual, and proving the ledger ties to the bank. Use when books must be audit-ready or a ledger will not reconcile. Not for interpreting runway or P&L cadence (use finance-ops) or issuing invoices (use invoicing)."
---

# Bookkeeping: Ledger Hygiene

Source: adapted from ericrisco/rsc-harness `bookkeeping` (skills.sh), text-only recovery, no scripts.

## When to use / When NOT to use
Use when a small business needs trustworthy books: record what happened, classify it to the right account and side, reconcile to reality so nothing is invented and nothing is lost.
Not for interpreting the numbers, forecasting, setting prices, or sending invoices. Route those out explicitly.

## The loop: Record, Classify, Reconcile
1. **Record** the raw event from a source document: receipt, invoice, Mobile Money statement line, bank line.
2. **Classify** it to an account and a side using the rules below.
3. **Reconcile**: prove the ledger matches bank, wallet and cash balances for the period.

## Rule 1: Every entry balances
Total debits equal total credits, always. The accounting equation holds after every posting:
Assets = Liabilities + Equity. An entry that does not balance is not posted; the difference is investigated, never plugged.

## Rule 2: Normal balances
| Account type | Normal balance | Increases with | Decreases with |
| --- | --- | --- | --- |
| Asset (cash, wallet, receivables, equipment) | Debit | Debit | Credit |
| Expense (rent, ingredients, wages, fees) | Debit | Debit | Credit |
| Liability (payables, loans, customer advances) | Credit | Credit | Debit |
| Equity (owner capital, retained earnings) | Credit | Credit | Debit |
| Revenue (sales, service income) | Credit | Credit | Debit |

## Rule 3: Small, stable chart of accounts
Keep roughly 20-30 accounts for a small business across assets, liabilities, equity, revenue and expenses. Add an account only when a recurring transaction has no honest home. In OHADA/SYSCOHADA contexts, map to the official classes instead of inventing a parallel numbering, and say when a code must be verified in the official plan.

## Classification procedure
For each uncategorized line, ask in order:
1. Is it a transfer between own accounts (bank to Mobile Money, wallet to cash)? Then it nets to zero on profit; record both sides, no revenue or expense.
2. Is it settling a debt or a receivable? Then it clears a balance-sheet account; the revenue or expense was recorded earlier.
3. Is it an owner contribution or draw? Equity, never revenue or expense.
4. Is it a customer advance? Liability until the goods or service are delivered.
5. Otherwise, revenue or expense, with provider fees shown separately from gross receipts.

## Cash versus accrual
State the basis in use. Cash: record when money moves, simpler for a small seller. Accrual: record when earned or owed, needed when credit sales and supplier terms matter. Do not mix bases within a period without labelling the adjustment.

## Tricky transactions
- Mobile Money sale: debit wallet for the net received, debit fees expense, credit sales for the gross.
- Stock bought on credit: debit inventory or purchases, credit supplier payable; payment later clears the payable.
- Personal expense paid from the business wallet: debit owner draw, credit wallet.
- Refund to a customer: reverse the original sale entry, do not book it as a generic expense.
- Loan received: debit bank or wallet, credit loan liability; repayments split principal and interest.

## Reconciliation close-out
- Every bank and wallet line is matched, explained as timing, or listed as an open item with age and owner.
- Ledger cash, wallet and bank balances equal statement balances after timing items.
- Uncategorized and suspense balances are zero or explicitly carried with a reason.
- Period totals: revenue, expenses and owner draws are stated separately.

## Validation
- Debits equal credits per entry and for the period.
- No revenue account contains a loan, transfer or owner contribution.
- Open items list is complete; nothing was forced to balance.

## Practical checklist and prompts
- Keep source documents in period folders named by entry reference.
- Review suspense and uncategorized balances every week, not at year-end.
- Lock each closed month; corrections are new entries with explanations.
- State the basis, cash or accrual, on every report produced.
- Example prompt: "Post this week of wallet receipts, fees and supplier payments."
- Example prompt: "My ledger cash does not match the till, where do I look?"
- Deliverable: posted entries table, reconciliation proof, open items.
- Handover: name accounts added and why, so the chart stays stable.
- Archive entries with their source documents for audit.
