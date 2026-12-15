# Chapter 2: Formulas, References and Lookups

## Purpose
A formula that returns a plausible number is not a correct formula. This chapter covers the mechanisms that fail silently: reference types, conditional counts and sums, lookups, IF logic, ratios, helper columns and version or language differences. Evidence labels: primary-source, platform-statement, general.

## 2.1 Reference types decide what copying does
- **Principle**: Relative references shift when copied, absolute references stay fixed, mixed references fix one axis only.
- **How it works**: A shared rate or total referenced relatively drifts down a column and returns wrong values with no error.
- **Moves**: Anchor shared totals and rates. Keep constants in their own labelled cells and point formulas to them. Check a copied formula in two different cells before trusting it.
- **Evidence**: platform-statement.
- **Trade-off**: Heavy anchoring makes formulas harder to read; named cells help.
- **Does not hold when**: The formula is used once and never copied.

## 2.2 Conditional counts and sums
- **Principle**: A conditional count ignores blank and text cells, takes one condition (a second counting function handles more), and matches exact text, comparisons or wildcard patterns. In a conditional sum the sum range must have the same shape as the criteria range.
- **How it works**: If the ranges are misaligned the function sums a block of different size and returns a wrong total without an error. Counting functions cannot read a cell's background colour.
- **Moves**: Use exact match for category names and a comparison operator for thresholds. Keep criteria and sum ranges aligned. Check the total against a manual sum of a few rows. To count by colour, add a helper column with a flag derived from a rule you can state, then count the flag; never base the flag on a colour picked by hand.
- **Evidence**: platform-statement. Documented limits (text length, references to closed files) change between versions; test on the real file.
- **Trade-off**: A helper column adds width to the sheet but makes the rule visible.
- **Does not hold when**: The rule is truly one-off and the sample can be counted by eye.
- **Risk**: Misaligned ranges give a wrong total with no error. Align both and check before publishing.

## 2.3 IF logic
- **Principle**: In an IF-style formula a result of zero often means a missing argument, and text results must be quoted.
- **How it works**: A criterion such as "greater than a cell" is built by joining the operator and the cell reference. Nested conditions have no stated limit, but long nests become hard to audit.
- **Moves**: When a conditional shows zero, check every argument and the quoting. Document each threshold in a labelled cell, not inside the formula. Write the formula in the sheet when others must follow it; with many conditions, compute in code and write only result columns.
- **Evidence**: platform-statement for the behaviour; general for the placement of logic.
- **Trade-off**: Visible thresholds cost cells; hidden ones cost trust.
- **Does not hold when**: The receiver has no tool but a viewer; then values, not formulas, are the deliverable (see chapter 3).

## 2.4 The classic vertical lookup
- **Principle**: It needs the key in the first column of the table, returns only the first match, and needs sorted data for approximate matching.
- **How it works**: Approximate matching on unsorted data gives wrong results without an error.
- **Moves**: Use exact matching unless approximate is needed and the table is sorted. Place the key leftmost or use a lookup that has no such limit.
- **Evidence**: platform-statement. Newer lookup functions remove some limits but are missing from older versions.
- **Trade-off**: Newer functions read better but reduce compatibility.
- **Does not hold when**: The audience is known to use only current versions.

## 2.5 Shares and changes
- **Principle**: A share of total and a percentage change are simple ratios that need an anchored denominator and a zero check.
- **Moves**: Share = item divided by a fixed total cell. Change = (new minus old) divided by old. Test the denominator before dividing.
- **Evidence**: general.
- **Trade-off**: A zero guard returns a blank or a message instead of a number; say which.
- **Does not hold when**: The base is a negative number; the percentage then has no clean reading.

## 2.6 Language, separators and version prefixes
- **Principle**: A formula stored in a file uses English function names and comma separators, even when the spreadsheet displays localised names. Newer functions need a version prefix when written from code and may be missing from older versions.
- **How it works**: A name error in a generated file usually means a localised name, the wrong separator or a missing prefix.
- **Moves**: Compare the failing formula with the same formula typed by hand. Use the library option that adds the prefix, or add it yourself. Test the file on the oldest version the client uses.
- **Evidence**: primary-source for the storage rule; platform-statement for availability by version (verify against current platform documentation).
- **Trade-off**: Avoiding new functions costs readability.
- **Does not hold when**: The file never leaves one known, current installation.
- **Risk**: Relying on a newer lookup for a client on an old version, who then sees an error. Safe alternative: an older lookup pattern that every version supports.

## 2.7 Flat conditions and ordered thresholds
- **Principle**: With three or more cases a flat multi-condition structure is more readable than nested conditionals. In ordered thresholds the first true test wins, so thresholds run from highest to lowest.
- **How it works**: Without a default, the result is an error when no condition matches. When one value is compared with a list of values, a value-matching structure is clearer. The allowed number of conditions depends on the version.
- **Moves**: Build step by step: simplest test first, check each result, add conditions one at a time. End with an always-true test as the default. If thresholds change often, keep them in a table.
- **Evidence**: platform-statement.
- **Trade-off**: A threshold table adds a lookup.
- **Does not hold when**: Two cases only.

## 2.8 Error wrappers hide problems
- **Principle**: A fallback value hides errors. Use it only where a missing result is expected.
- **How it works**: A catch-all wrapper can also hide a broken reference, name or formula.
- **Moves**: Handle the expected case specifically (a value not found in a lookup, with a visible marker, counted) and let other errors show. Test the formula without the wrapper first.
- **Evidence**: platform-statement.
- **Trade-off**: Visible errors look untidy until fixed.
- **Does not hold when**: A presentation sheet must show a clean cell for a known empty case.
- **Risk**: Wrapping every formula to show 0 or a dash keeps broken references invisible. Safe alternative: handle only the expected case.

## 2.9 Reading an inherited workbook
- **Principle**: A formula that looks wrong may encode a historical reason; read it fully before changing it.
- **Moves**: Show formulas next to results, document key formulas with a formula-text function (it errors on protected sheets and when an external workbook is closed), read nested formulas from the innermost function outward, and name parts of a complex formula. In a large workbook use predictable sheet names, an index sheet with links and defined names for key ranges; references to closed external workbooks fail and some online versions do not support them. Declare the minimum required version on a note sheet, and for mixed versions prefer older constructions and run the compatibility check. See chapter 9 for advanced lookups.
- **Evidence**: platform-statement; general for the index sheet.
- **Trade-off**: Documentation time.
- **Does not hold when**: You wrote the file yesterday and nobody else opens it.

## Practical checklist
1. Anchor shared rates; test a copy in two cells.
2. Align criteria and sum ranges; reconcile with a manual sum.
3. Exact match by default.
4. Zero guard on every division.
5. Thresholds in labelled cells.
6. Test on the oldest version the receiver uses.

## Common mistakes
- Counting by colour.
- Approximate lookup on unsorted data.
- A result of zero read as "no data" when an argument is missing.
- Percent change with the wrong base.
