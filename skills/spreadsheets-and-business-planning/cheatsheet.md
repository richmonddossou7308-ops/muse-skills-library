# Spreadsheets and Business Planning: Cheatsheet

Rules of thumb; examples are illustrative. Definitions and platform behaviour differ: state yours, test on the receiver's version. Accounting and tax rules: verify the current text (Italy/EU, snapshot 2026-12-04).

## Before You Trust a Number
| Check | Action |
|---|---|
| Stored type | Dates are serial numbers, not text; numbers are not text |
| Blanks | Blank is not zero; count blanks, zeros, text before averaging |
| Text keys | Trim and clean before counting or matching |
| Ranges | Criteria and sum range same shape; reconcile with a manual sum |
| Copying | Anchor shared rates; test the copy in two cells |
| Totals | Summary sums back to raw rows; independent count |
| Rounding | Only at the end, presentation only; state the rule |

## Sheet, Code or Model?
| Situation | Choice |
|---|---|
| One sum or average, receiver edits | Formula in the sheet |
| Repeats every period or many files | Script; write to a new file |
| Receiver opens without a spreadsheet application | Values, not formulas |
| Input must be changed and see results | Formulas |
| Arithmetic proposed by a language model | Ask for the method; recompute |
| Job that may run twice | Stable key; append-or-update |

## Chart Choice
| Message | Chart |
|---|---|
| Compare categories | Columns or bars |
| Trend at regular intervals | Line; date axis if dates are uneven |
| Parts of one whole | Pie only up to about seven slices, no negatives; otherwise bars |
| Total and parts | Stacked; shares: 100 percent stacked |
| Very different scales | Rebase each series to 100 at a common start |
| Three numeric values | Bubble, sparingly |

## Budget Sequence
Revenue from drivers (sessions x conversion x order value, net of discounts and returns) -> variable costs -> fixed costs -> seasonal index -> scenarios (best, real, worst) -> approved budget -> monthly forecast revision -> variance (actual minus planned; check the sign) -> classify: timing, permanent, budget error.

## Formulas
| Quantity | Formula |
|---|---|
| Break-even units | fixed costs / (price - variable cost per unit) |
| Break-even revenue | fixed costs / contribution margin ratio |
| Gross margin | (revenue - cost of goods sold) / revenue |
| Contribution margin | (net revenue - variable costs) / net revenue |
| Customer lifetime | 1 / monthly churn |
| Simple LTV | monthly revenue per customer x gross margin / monthly churn |
| Delivery margin | (billed rate - hourly cost) / billed rate |
| Weighted pipeline | sum of deal value x stage probability (own history) |
| Annual cost of repetitive work | minutes x runs per month x 12 x loaded hourly cost / 60 |
| Stock turnover | cost of goods sold / average inventory |
| Sell-through | units sold / (units sold + units left) |

## Reference Thresholds (one source, subscription software, orientation only)
LTV-to-CAC above 3 with gross margin at least 80 percent; payback under 12 months, up to about 20 for enterprise land-and-expand. Not targets.

## Import, Clean, Summarise (ch09)
| Situation | Rule |
|---|---|
| Delimited file | Import with explicit delimiter, encoding, locale, column types; never just double-click |
| Monthly exports, same columns | Recorded steps, refresh each month; append stacks, merge adds columns |
| After a merge | Row count and amount total unchanged; left join keeps main rows |
| Text keys will not match | Non-breaking space and non-printing characters; compare distinct counts |
| Remove duplicates | Decide the key, work on a copy, compare counts |
| Pivot | Table source; refresh before reading; shared filters need the same source |
| Lookup left of key | Position lookup plus index, or modern lookup; exact match; visible not-found marker |
| Newer functions | List them; check the receiver's version; older equivalent for mixed versions |
| Generated or linked data | Paste as values and record the date before delivery |

## Business Plan and Liquidity (ch10; dated theory, verify the current text)
| Item | Rule |
|---|---|
| Plan | Core questions first, numbers second, summary last |
| Horizon | About five years, first year monthly or quarterly |
| Costs | One-time versus recurring; quarterly and annual bills to monthly; contingency; acquisition cost included |
| Range | Prudent and optimistic from the same formulas; trend as sanity check |
| Cash | Dated receipts and payments; eight weeks direct; rolling 13 weeks with alarm level and actions |
| Current ratio | Current assets / current liabilities |
| Quick ratio | Same without stock and prepaid items |
| Earned value | CV = EV - AC; CPI = EV / AC; SPI = EV / PV; EAC = BAC / CPI if trend continues |
| Balance identity | Assets - (liabilities + equity) must be zero; stop the report if not |
Ratios below or above 1 are not verdicts: read them with cash timing and sector.

## Runway, Raise and Valuation Range (ch11; dated theory, verify the current text)
| Item | Rule |
|---|---|
| Runway | Cash / net burn; assumptions on one input sheet; keep a no-new-money version |
| Raise size | People x monthly cost x months, plus other costs; several amounts; gate on unit metrics |
| Share ceded | Investment / post-money; check, not target (instruments: business-law-basics-italy ch13) |
| No revenue | Scorecard or factor method, capped factors; at least two methods, show a range |
| With revenue | Discounted cash flow, multiples, cost to duplicate, book value, weighted scenarios; each has a blind spot |
| Fund fit | Stage, sector, size, value added, references from funded founders |
| Revenue-based financing | Effective cost with all fees versus a loan; test in weak-sales case; not to cover losses |

## Hand-over Checklist
1. Opens on a summary: title, three key numbers, ordered table.
2. Few styles, at most three colours, legend visible.
3. Conditional rules tested in the rendered file.
4. Print area, orientation, repeated headers, page numbers.
5. Logos and charts re-added after copy or re-save.
6. Source, unit, year and currency stated.
7. Tested on the oldest version the receiver uses.
