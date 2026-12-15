---
name: invoicing
description: "Issuing invoices, quotes and credit notes and running their draft-to-paid lifecycle: required fields, gap-free numbering, due dates, partial payments and polite-to-firm dunning. Use when asked to create a valid bill, fix invoice numbering, or chase overdue payment. Not for recording a paid invoice in the books (use bookkeeping), payment-gateway code, or setting prices."
---

# Invoicing: Cut It, Track It, Get Paid

Source: adapted from ericrisco/rsc-harness `invoicing` (skills.sh), text-only recovery, no scripts.

## When to use / When NOT to use
Use for the billing document and its collection lifecycle.
Not for posting the paid invoice to the ledger, integrating a payment API, deciding the price, or drafting the underlying contract. Route those out.

## Jurisdiction first
Required invoice fields, tax mentions and e-invoicing mandates differ by country. Ask the seller's country and tax status before declaring a document legally valid. For Benin, verify current DGI requirements and whether the seller is registered for TVA; do not copy EU VAT fields or rates as if they applied. When requirements cannot be verified, produce the document with the fields below and label the legal check as pending.

## The three moves
1. **Cut a valid document** with complete, checkable fields.
2. **Run its lifecycle** so who owes what is never lost.
3. **Get it paid** with a dunning rhythm that is polite, then firm, and lawful.

## Fields on every invoice
- Seller name, address, contact, and tax or registration identifier when applicable.
- Buyer name and contact; buyer tax identifier when required.
- Invoice number from a gap-free sequence; issue date; due date or payment terms.
- Line items: description, quantity, unit price, line total.
- Subtotal, discount if any, tax amount and rate only when the seller actually charges it, grand total in figures and currency (F CFA).
- Payment instructions: Mobile Money number and name, bank details, or cash on delivery, exactly as the user confirms.
- Reference to quote or order when one exists.

## Lifecycle states
Draft, Sent, Partially paid, Paid, Overdue, Cancelled, Credited. Rules:
- Numbers are never reused; a cancelled invoice keeps its number and reason.
- Corrections after sending use a credit note plus a new invoice, not silent edits.
- Partial payments reduce the balance; the remainder keeps the original due date unless renegotiated in writing.
- Every state change records date, amount and payment reference (for example Mobile Money transaction ID).

## Quotes and credit notes
- A quote states validity period, what is included, and converts to an invoice without renumbering confusion.
- A credit note references the original invoice number and reason: return, error, discount agreed after issue.

## Dunning rhythm
1. Friendly reminder a few days before or on the due date, with invoice attached and payment details repeated.
2. Firm reminder after the due date: amount, days overdue, requested payment date.
3. Escalation: pause further credit deliveries, propose a payment plan in writing, then formal notice if needed.
Keep tone professional; never threaten unlawful action, public shaming or seizure. Log every reminder sent.

## Receivables review
Weekly: list open invoices by age (current, 1-30, 31-60, 60+ days overdue), total per customer, and next action per line. Concentration risk: flag when one customer is most of what is owed.

## Validation
- Line totals sum to subtotal; tax and grand total recompute exactly.
- Numbering sequence has no gaps or duplicates in the period.
- Open balance per invoice equals total minus recorded payments.
- Payment instructions match the user's confirmed number, character for character.

## Practical checklist and prompts
- Keep a numbering log even when invoices are made in a spreadsheet.
- Attach the signed quote or order confirmation to the invoice record.
- Confirm Mobile Money name and number with the user before first use.
- Send a statement of account when a customer has several open invoices.
- Example prompt: "Make a valid invoice for this order, payment by Mobile Money."
- Example prompt: "This customer is 20 days overdue, draft the reminder."
- Deliverable: invoice document, lifecycle status, next dunning date.
- Handover: legal-field check status for the seller jurisdiction.
- Archive sent invoices and payment proofs together.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
