# Chapter 1: Data Foundations in a Sheet

## Purpose
Most wrong totals are decided before the first formula: a date that is really text, a zero that should be a blank, a label with a trailing space, a total typed into the middle of the data. This chapter sets the rules for a table that formulas, summaries and scripts can trust. Evidence labels: primary-source, platform-statement, practitioner, general. Figures are orientation only.

## 1.1 One clean raw table
- **Principle**: Keep raw data in one plain table and everything else (totals, shares, charts) outside it.
- **How it works**: Formulas, filters, lookups and summaries expect one header row, unique non-empty column names, one record per row, one data type per column, no merged cells and no blank rows. A total typed inside the rows is counted again by the next summary.
- **Moves**: State currency and reporting period in labelled cells above or beside the table. Store full-precision values. Put totals in a separate summary block. Keep the raw table in the same file as the summary so every figure can be followed back.
- **Evidence**: general.
- **Trade-off**: A strict table is less pretty to read; the pretty view belongs in a separate report sheet.
- **Does not hold when**: The file is a one-off layout for printing only and nothing will read it again.

## 1.2 Dates are numbers with a display format
- **Principle**: A spreadsheet stores a date as a serial number; the display format decides whether the same number looks like a date, a time or a duration. A value can look right and be wrong.
- **How it works**: A date typed or imported as text cannot be sorted by date, grouped by month or used in date arithmetic. The file also uses one of two date systems, and the default one treats a year as a leap year for compatibility; dates before the system start are discouraged.
- **Moves**: Check the stored type of each date, not its displayed text. Store real date values and give them one explicit display format. For monthly reports add a derived month column: it is the field summaries group by. Confirm the date system before converting or comparing values from another file.
- **Evidence**: primary-source for the serial-number storage and the two date systems; general for the month column.
- **Trade-off**: An explicit format fixes what readers see, but regional settings may still change how text is read on import (see chapter 9).
- **Does not hold when**: Dates are labels only (a free-text "week of the launch"); then text is acceptable, but nothing may calculate on it.

## 1.3 Blank is not zero
- **Principle**: A blank cell and a zero are different values, and averages treat them differently.
- **How it works**: The documented behaviour of the standard average function is to skip text, logical values and blank cells, to include zeros, and to fail if any value is an error. A zero written for "missing" lowers the mean; a text-stored number is silently skipped.
- **Moves**: Keep missing values empty rather than writing zero. Before reporting an average, count blanks, zeros and text cells, and state how many values were used. If the same average computed in a sheet and in code differs, look first at numbers stored as text and zeros that should be blank. Show the median, minimum and maximum next to the mean, because a single mean hides the shape of the data and is incomplete for financial analysis.
- **Evidence**: platform-statement for the documented average behaviour (one product; check conditional and other averages separately); practitioner for the "usual cause" diagnosis; general for showing the spread.
- **Trade-off**: Empty cells make some formulas return blanks or errors that need handling.
- **Does not hold when**: A zero is a real measurement (zero sales that day); then it must stay in.

## 1.4 Invisible differences in text
- **Principle**: Trailing spaces and letter-case differences make matches fail silently; the count looks wrong with no error message.
- **How it works**: Two labels that look identical are different keys if one has an extra space. Counting, grouping and lookups all depend on exact key text.
- **Moves**: Trim and clean category text before counting. Verify with an independent control such as total rows minus blank rows.
- **Evidence**: platform-statement.
- **Trade-off**: Cleaning changes the source text; do it in a copy or a recorded step, not by hand over the original.
- **Does not hold when**: The text is free comments that nobody counts.

## 1.5 Rounding is presentation
- **Principle**: Round only at the end and only for presentation. Changing a number format changes appearance, not the stored value.
- **How it works**: Rounding inside a calculation compounds. When rounded rows must add up to a rounded total, one value has to give way.
- **Moves**: Keep full precision in every calculation. When a rounded total must equal the sum of rounded rows, pick the rule (which value has priority) and state it in a note.
- **Evidence**: general.
- **Trade-off**: A displayed total can differ by a unit from the sum of displayed rows; the note explains why.
- **Does not hold when**: The client's accounting convention prescribes rounding at a defined step; that convention takes precedence.

## 1.6 Validation protects typing, not scripts
- **Principle**: Data validation restricts what a person types. It is not applied to values a script writes, and existing values are not rechecked.
- **How it works**: A drop-down or range rule is a guard for later manual entry only.
- **Moves**: Enforce the same rules inside the script: expected columns, types and value ranges, before writing. Keep the sheet rules for the people who will edit afterwards.
- **Evidence**: primary-source.
- **Trade-off**: Rules exist in two places and can drift; list them once in the documentation sheet.
- **Does not hold when**: Nobody ever writes to the file from code.
- **Risk**: Relying on sheet validation to catch bad data written by a script. Safe alternative: validate in the script first.

## 1.7 Financial tables carry their context
- **Principle**: A financial table needs real numeric values, a stated unit (for example thousands of euros), a reference year, and a stated source for any external data.
- **How it works**: A number stored as text cannot be summed; a number with no unit or year cannot be compared.
- **Moves**: Put unit and year in the table header. Cite the source of downloaded data on the sheet and check the quality of data from unofficial services before relying on it.
- **Evidence**: general.
- **Trade-off**: More header text; a legend line is cheaper than a wrong comparison.
- **Does not hold when**: The table is a quick private scratch calculation.
- **Verify the current text**: obligations about sources and reuse of company information depend on the provider's terms and on the applicable rules (Italy/EU, snapshot 2026-12-04).

## 1.8 Converting text to numbers and building dates
- **Principle**: A number stored as text is not summed or sorted correctly, and a date stored as text cannot be sorted or used in date arithmetic. Convert, then check the result.
- **How it works**: Convert numbers with a value function or by adding zero; convert text dates with a date-conversion function and then apply a date format. If the cell already holds a real date, the conversion returns an error. Build dates from year, month and day with four-digit years; out-of-range values roll over into the next month or year, and a month-add function shifts by months. Conversion depends on language and regional settings, and the day/month order must match the source (see chapter 9 for imports).
- **Moves**: Convert in a new column, compare sums before and after, then replace. Test a few known rows.
- **Evidence**: platform-statement.
- **Trade-off**: An extra column during the cleaning step.
- **Does not hold when**: The data are typed correctly at import.

## Practical checklist
1. One header row, one record per row, no totals inside the data.
2. Currency, period, unit and year stated.
3. Real dates, real numbers; check the stored type.
4. Blanks stay blank; report how many values an average used.
5. Trim and clean text keys before counting.
6. Round at the end, state the rounding rule.

## Common mistakes
- Typing "0" for missing data, then averaging.
- Trusting a count that has silent text mismatches.
- Formatting a number to look rounded and then summing it.
- Assuming sheet validation covers script output.
