---
name: petty-cash-management
description: "Imprest petty-cash control for a small business: fixed float, named custodian, voucher and supporting document per payment, running balance, replenishment and physical count reconciliation with variance investigation. Use when setting up a cash box register or explaining a cash shortage. Not for payroll, tax filing, or bank/Mobile Money reconciliation."
---

# Petty Cash Management

Source: adapted from sickn33/agentic-awesome-skills `petty-cash-management`, text-only recovery, no scripts.

## When to use / When NOT to use
Use for a cash box or small-cash float in a shop, bakery or office.
Not for payroll calculation, tax filing or legal advice. The register records real movements only when the user provides them; templates start empty.

## The two controls
1. **A fixed limit on the float**, not on each payment: the box holds a set amount, for example 50 000 F CFA, chosen from typical small expenses.
2. **A periodic physical count** reconciled to the register. The identity checked at every count:
Opening Cash + Receipts and Replenishment - Payments = Closing Cash.
The physical count must equal closing cash. Any difference is recorded as a variance, an investigation and a status, never absorbed quietly.
The register without the count is a diary; the count without the register is an argument.

## Register fields
Entry number; date and type (payment, receipt, replenishment, count); payee and purpose; cash in; cash out; running balance; supporting document type and reference; approved by; custodian; limit flag when the float is exceeded; physical count and variance on count rows.
A count row is non-posting: cash in and out stay zero on that row, and replenishment and payments are derived from movement rows.

## Workflow
1. **Set up:** name one custodian, fix the float, agree what petty cash may pay for (small urgent expenses) and what it may never pay for (wages, stock purchases, personal expenses).
2. **Pay:** voucher and supporting document checked and approved before payment; receipt attached after.
3. **Record:** entry made the same day; running balance updated on every entry.
4. **Replenish separately:** when the box runs low, replenishment equals documented payments since the last replenishment, restoring the float. Replenishment is a transfer, not income.
5. **Count:** custodian counts, a second person verifies when possible; count row records physical cash, register balance and variance.
6. **Investigate variance:** missing receipt, wrong change, unrecorded payment, theft suspicion. Record the finding and the corrective entry approved by the owner; repeated variances change the custodian or the float.

## Rules
- One custodian at a time; handover is a signed count.
- No IOUs in the box in place of cash unless the owner explicitly allows and records them as receivables.
- Personal money never mixes with the float.
- Large or recurring expenses leave petty cash and go through normal payment approval.
- Keep receipts in entry-number order for the accountant.

## Example week
Float 50 000 F CFA. Payments: transport 3 000, packaging 8 500, cleaning 2 000, each with receipt. Register balance 36 500. Count finds 36 000. Variance 500 recorded and investigated before replenishment of 13 500 restores the float to 50 000 after the variance entry is approved.

## Validation
- Running balance recomputes from entries.
- Replenishment equals documented payments plus or minus approved variance treatment.
- Count identity holds or the variance is explicitly open with an owner and date.

## Practical checklist and prompts
- Review the register weekly even when amounts are small.
- Replace the custodian only with a signed handover count.
- Lower the float when spending is rare; idle cash invites leakage.
- Keep voucher numbers sequential and account for cancelled vouchers.
- Example prompt: "Set up a petty cash register for our shop."
- Example prompt: "The cash box is short 2 000 F CFA, what do we do?"
- Deliverable: register, float and custodian agreed, count sheet.
- Handover: replenishment rule and count day fixed.
- Archive vouchers and receipts in entry order.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
- Count at the same time each week so variances surface early.
- Keep the float in a locked box with one key holder.
- Record replenishment source: bank, wallet or owner contribution.
- Review what petty cash pays for; recurring items move to normal payments.
- Train a backup custodian with a supervised count.
- Report variance trend monthly to the owner.
