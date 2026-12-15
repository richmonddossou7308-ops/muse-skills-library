---
name: reconcile
description: "Lines up two or more money files (invoices vs payments, bank or Mobile Money export vs sales export, payout report vs orders) in CSV/XLSX and reports exactly what matches and what does not, line by line. Use when asked to compare exports, find missing or duplicate payments, or prove totals agree. Not for posting entries (use bookkeeping) or editing the source files."
---

# Reconcile Money Files

Source: adapted from localoy-ai/localstack `reconcile`, text-only recovery, no scripts.

## When to use / When NOT to use
Use when the person points at files and wants a proven match report.
Not for moving money: this skill never pays, refunds, chases or messages anyone. It reports.

## Hard boundaries
- **Numbers come from the files.** Every amount, date and ID in the output is copied from a named file and row.
- **Source files are read-only.** Never edit, sort in place, re-save or delete the person's files.
- **Ask for what is missing in a single message**, then wait.
- **Computed, not eyeballed.** Totals and matches are computed with a script or spreadsheet formulas whose logic is saved in scratch, so anyone can re-run it.
- **Every output line is traceable** to a file and row.

## What you need first
- The files: paths to each CSV/XLSX and which sheet.
- Which columns carry date, amount, reference or ID, and counterparty, if headers are ambiguous.
- The period covered and the currency of each file.
- The match key the person trusts: reference, invoice number, phone number, or amount plus date.

## Procedure
1. **Inspect.** For each file: row count, column names, date format, number format (decimal comma, currency symbols, negatives in brackets), currency. Write the inspection note and show the columns you will use.
2. **Normalize in scratch.** Parse dates and amounts into a working copy; log every row that could not be parsed, with file and row number. Mixed currencies are never converted: reconcile separately or flag.
3. **Run the three checks:**
   - **Totals:** each file's total for the period and the difference.
   - **Duplicates:** same reference, or same amount-date-counterparty appearing more than once, within and across files.
   - **Missing:** rows in file A with no match in file B, and the reverse, using the agreed match key, then a second pass on amount plus date window for near matches, labelled as probable.
4. **Write the report:** summary counts and totals first, then matched count, then every mismatch line by line with file, row, date, amount and reference.
5. **State limits:** rows that could not be parsed, probable matches needing human confirmation, and any period or currency mismatch between files.

## Matching rules
- Exact reference match outranks amount similarity.
- One-to-many and many-to-one matches (split payments, grouped payouts) are shown as groups with their sums.
- Fees explain a difference only when the fee is itself a line in a file or a stated provider rule; otherwise the difference stays unexplained.
- Refunds and reversals match their original line, not a new sale.

## Example report lines
- Totals: sales export 412 rows, 1 284 500 F CFA; Mobile Money export 398 rows, 1 261 000 F CFA; difference 23 500 F CFA.
- Missing in wallet file: row 87, 2026-12-03, 15 000 F CFA, ref CMD-1042, no matching credit.
- Duplicate: ref TXN-8891 appears twice in the wallet export, rows 201 and 244.

## Validation
- Matched plus unmatched counts equal each file's row count.
- Sum of matched amounts plus unmatched amounts equals each file total.
- Re-running the saved computation reproduces the report exactly.

## Practical checklist and prompts
- Agree the match key before computing anything.
- Report probable matches separately from exact matches.
- Keep the scratch computation so the person can re-run it.
- Name files and rows in every mismatch line.
- Example prompt: "Compare my sales export with my Mobile Money export."
- Example prompt: "Find duplicate or missing payments in these two files."
- Deliverable: totals, duplicates, missing lines, limits.
- Handover: list rows needing human confirmation.
- Archive the report beside copies of the source file names.
- State currency, period and source records at the top of every output.
- Label estimates as estimates and unknowns as questions, never as facts.
- Keep personal and business money visibly separate in every table.
- End with the next action, its owner and its date.
- If a figure cannot be proven from records, say so and name the missing record.
- Review the result with the user before treating it as final.
