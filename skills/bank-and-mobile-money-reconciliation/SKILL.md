---
name: bank-and-mobile-money-reconciliation
description: "Reconciles bank, Mobile Money (MTN MoMo, Moov Money, Orange Money, Wave) and POS statements against sales and accounting records: staging, matching rules, fees, exceptions and evidence. Use when a wallet or bank balance does not match the books, or for daily/weekly Mobile Money reconciliation in FCFA. Not for payment-API integration or posting policy design (use bookkeeping)."
---

# Bank and Mobile-Money Reconciliation

Source: adapted from peterbamuhigire/chwezi-accounting-doctrine `bank-and-mobile-money-reconciliation` (skillmd.com), text-only recovery, no scripts.

## When to use / When NOT to use
Use when external evidence (bank statement, Mobile Money statement, POS Z-report, card settlement) must be proven against internal records.
Imported evidence does not silently become accounting: it passes through staging, matching, exception handling, posting, review and evidence retention.
Not for building provider API integrations or deciding accounting policy.

## Scope
In: bank statement import (CSV, OFX, PDF with careful extraction), Mobile Money provider statements, POS Z-reports and cash-drawer counts, card acquirer settlements.
Out: direct bank or provider API integration without a verified specification and contract.

## Workflow
1. **Stage.** Import into a staging table or sheet. Capture source, retrieval date, importer and file name. No ledger posting yet. Record opening and closing balances from the statement itself.
2. **Match.** Apply rules in order and surface ambiguous matches for a human decision:
   - Exact: amount, currency, value date within one day, reference token.
   - Reference-led: provider transaction ID or invoice number matches, amount differs only by a known fee.
   - Amount and counterparty within a stated date window.
   - Split or combined settlements matched to a group of sales, with the grouping written down.
3. **Triage exceptions.** Each unmatched line gets one disposition: match manually, split, mark as exception with reason, or create a posting (provider fee, bank charge, unrecorded customer payment, refund).
4. **Post approved items only**, through the normal bookkeeping route, with the statement line as source document.
5. **Review.** A second look at exceptions, old open items and fee totals before the period is closed.
6. **Retain evidence.** Keep the statement file, matching report and exception list together per period.

## Mobile Money specifics
- Treat each wallet (MTN MoMo, Moov Money, Orange Money, Wave) as its own bank-like account; never merge wallets into one balance.
- The provider transaction reference is the primary match key; phone number and name are supporting evidence, not proof alone.
- Provider fees are itemized: post them to a dedicated fees expense account. Sales are recorded gross, fees separately.
- Settlement may be net of fees or net of float top-ups: distinguish sales receipts, transfers between own wallets, cash-in/cash-out and fees before matching.
- Customer-paid sales settled by Mobile Money: sale first to a clearing expectation, provider statement clears it into the wallet account. Un-cleared expectations older than the normal settlement delay are exceptions.
- Daily or weekly rhythm for a seller: export, match, list exceptions while memory is fresh. Monthly reconstruction loses references.

## Cash and POS
- POS Z-report total, cash counted, Mobile Money receipts and card settlements must sum to recorded sales for the day.
- Cash variance is recorded as a variance with investigation status, never absorbed into sales.

## Exception report shape
| Date | Source line | Amount | Reference | Disposition | Owner | Age |
Include totals: matched, unmatched in statement, unmatched in books, fees for the period, and the closing balance proof: statement closing equals book balance plus timing items.

## Rules
- Never edit the source statement; corrections live in the matching layer.
- Mixed currencies are reconciled separately; no silent conversion.
- A difference is reported, not forced. Plugging a balance destroys the evidence.
- Personal transfers through a business wallet are owner draws or contributions, classified as such.

## Validation
- Opening balance plus staged movements equals statement closing balance.
- Every statement line has exactly one disposition.
- Fees total agrees to the fees expense posted for the period.
- Open items carry age and owner; none is older than the agreed limit without escalation.

## Practical checklist and prompts
- Export each wallet separately and label files by provider and period.
- Keep a fee-rate note per provider, verified from statements, to explain small differences.
- Investigate round-amount credits first; they are often transfers, not sales.
- Age every exception: same week, this month, older than a month.
- Escalate old unmatched credits to the owner before closing the month.
- Example prompt: "My MTN balance is 23 500 F CFA below my sales notebook, find why."
- Example prompt: "Reconcile this week of Moov Money receipts against my orders."
- Deliverable: matched total, exception table, fee total, closing proof.
- Handover: list postings proposed and wait for approval before booking them.
- Archive statement, report and exceptions together under the period name.
