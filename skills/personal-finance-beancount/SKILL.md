---
name: personal-finance-beancount
description: "Plain-text double-entry personal finance with Beancount and Fava: transaction syntax, chart of accounts, BQL queries, Fava reports, net worth and savings-rate analysis from ledger files. Use when the user has or wants a Beancount ledger, asks about Beancount syntax, Fava dashboards, or plain-text accounting. Not for spreadsheet budgets (use personal-finance) or personalized investment advice."
---

# Personal Finance with Beancount and Fava

Source: adapted from zph/beancount-skill `personal-finance-beancount` (skills.sh), text-only recovery, no scripts. Respond in the user's language.

## When to use / When NOT to use
Use for Beancount files, Fava reports and queries, account structure and double-entry principles applied to household money.
Not for recommending securities, tax preparation, or running untrusted ledger plugins: inspect `plugin` and `include` directives before executing anything on a ledger file.

## Core capabilities
1. Financial analysis: spending patterns, net worth, savings rate, expense ratios.
2. Beancount expertise: syntax, transaction entry, account structure, file organization.
3. Fava guidance: query creation, report reading, budget configuration.
4. Budget and planning education: goals, cash flow, emergency fund.
5. Double-entry explanation with balanced examples.

## Account structure pattern
Use the five roots and keep the tree shallow enough to maintain:
- `Assets:Cash`, `Assets:Bank`, `Assets:MobileMoney:MTN`, `Assets:MobileMoney:Moov`
- `Liabilities:Loan`, `Liabilities:CreditCard`
- `Income:Salary`, `Income:Sales`, `Income:Other`
- `Expenses:Housing`, `Expenses:Food`, `Expenses:Transport`, `Expenses:Fees`
- `Equity:OpeningBalances`
Mobile Money wallets are assets; provider fees are `Expenses:Fees`, never netted silently against income.

## Transaction syntax essentials
```beancount
2026-12-01 * "Market" "Food for the week"
  Expenses:Food        15000 XOF
  Assets:MobileMoney:MTN
```
- Every transaction balances: postings sum to zero per currency; one posting may omit the amount.
- `open` accounts before first use; `balance` assertions pin a known balance on a date and catch drift.
- `pad` only to establish an opening balance, with a note explaining why.
- Prices and conversions need an explicit rate; never convert currencies silently.

## Analysis workflow
1. Ask what data exists: ledger file, Fava output, or nothing yet; plus goal and desired depth.
2. Read the ledger as text first. Note operating currency, date range, account count and any plugin/include directives.
3. Compute from the file, not from memory: net worth (assets minus liabilities), savings rate, top expense categories, monthly inflow/outflow.
4. Explain what the numbers mean in plain language, then propose one or two concrete adjustments.
5. For syntax questions, show a complete valid example and explain each part.

## BQL query patterns
```sql
SELECT account, sum(position) WHERE account ~ 'Expenses' GROUP BY account ORDER BY sum(position) DESC;
SELECT year, month, sum(position) WHERE account ~ 'Income' GROUP BY year, month;
```
Adapt account patterns to the user's actual chart; verify account names exist in the file before querying.

## Fava guidance
- Budgets in Fava compare planned versus actual per account and period; align budget accounts with real expense accounts.
- Reports to check monthly: income statement, balance sheet, trial balance for stray balances.
- A balance assertion failure means a missing or duplicated transaction: find it, do not pad it away.

## Rules
- Ledger files contain sensitive financial records: analyze only files the user provides, limit access, never upload them elsewhere.
- Education only on investing: diversification and cost principles, no product picks, no return promises.
- Tax questions: state the jurisdiction matters and verify with a qualified professional.
- Preserve the user's file: propose edits as diffs or new transactions, never rewrite history silently.

## Validation
- Example transactions balance to zero.
- Reported net worth and savings rate recompute from the ledger totals shown.
- Every account named in a query or example exists in the user's chart or is marked as proposed.
