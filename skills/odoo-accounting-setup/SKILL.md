---
name: odoo-accounting-setup
description: "Configures Odoo Accounting correctly from scratch: chart of accounts, journals, tax rules, fiscal positions, payment terms, bank and Mobile Money reconciliation workflow. Use when setting up or fixing Odoo accounting for a small business. Not for general bookkeeping theory (use bookkeeping) or tax advice for a specific jurisdiction."
---

# Odoo Accounting Setup

Source: adapted from sickn33/agentic-awesome-skills `odoo-accounting-setup`, text-only recovery, no scripts.

## When to use / When NOT to use
Use when a business owner or functional consultant must set up Odoo Accounting so daily entries, taxes and reconciliation work from day one.
Not for deciding tax law: rates, registration and filing duties are verified in the company's jurisdiction first. In OHADA space, align the chart with SYSCOHADA classes and confirm codes with a local accountant rather than accepting a default localization blindly.

## Setup order
1. **Company basics:** legal name, country, currency (XOF for Benin), fiscal year, tax identification when registered.
2. **Chart of accounts:** install the localization that matches the jurisdiction; then trim to accounts the business will actually use. Keep bank, each Mobile Money wallet, cash, receivables, payables, sales, purchases, fees and owner draw accounts distinct.
3. **Journals:** sales, purchases, bank, cash, and one journal per Mobile Money wallet. A wallet is a bank-like journal, not a cash journal, so statement import and reconciliation behave correctly.
4. **Taxes:** create only taxes the business actually charges or recovers, with correct rates and accounts, verified locally. A non-registered seller does not charge TVA on invoices.
5. **Fiscal positions:** only when sales or purchases genuinely get different tax treatment, for example export or a specific exempt customer type.
6. **Payment terms:** define the terms actually offered, for example immediate, 7 days, 30 days, with due-date computation tested on a sample invoice.
7. **Products and categories:** income and expense accounts per category, so invoices and bills post correctly without manual fixes.
8. **Bank and wallet reconciliation:** import statement lines, set matching rules on reference and amount, and test with one real week before going live.

## Payment term example
Net 30 with a 2 percent early-payment discount is two lines: discount portion due in 10 days, balance due in 30 days. Test that a sample invoice shows both due dates and that the discount posts to a discount account, not to revenue reduction by editing the invoice.

## Controls to switch on
- Lock dates after each monthly close; corrections go through new entries.
- Restrict who can validate payments and who can edit journals.
- Require a reference on payments: Mobile Money transaction ID or bank reference.
- Review unreconciled items weekly; old items are investigated, not written off silently.

## Migration from spreadsheets
1. Freeze a cut-over date; close the spreadsheet period and count cash and wallet balances.
2. Enter opening balances as one balanced entry with the count evidence attached.
3. Import open customer invoices and supplier bills individually, so aging is real.
4. Run Odoo and the old sheet in parallel for one week; compare sales, receipts and balances daily.
5. Stop the parallel run only when variances are explained.

## Common setup mistakes
- One mixed journal for cash and Mobile Money, making reconciliation impossible.
- Default foreign chart of accounts kept while filing under SYSCOHADA.
- Tax created because the template had it, though the business is not registered.
- Owner draws posted as expenses, inflating costs and hiding profit.
- Payment terms defined but never tested, so due dates surprise customers.

## Validation
- A test sale, purchase, wallet receipt and fee post to the intended accounts.
- Trial balance balances; bank and wallet journals reconcile to statements.
- Invoice PDF shows correct company, tax and payment details.
- Opening balances agree to counted cash and provider balances at cut-over.

## Practical checklist and prompts
- Test in a demo database before touching live company data.
- Document every account and journal created, with its purpose.
- Train the daily user on invoice, bill, payment and reconciliation only.
- Review unreconciled journal items weekly after go-live.
- Example prompt: "Set up Odoo accounting for my shop with MTN and Moov wallets."
- Example prompt: "Our Odoo bank reconciliation is stuck, fix the setup."
- Deliverable: configuration checklist with test evidence.
- Handover: lock-date policy and user rights agreed with the owner.
- Archive opening balance evidence and configuration notes.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
