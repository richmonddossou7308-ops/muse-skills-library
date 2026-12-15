# Chapter 3: Code, AI and Spreadsheets

## Purpose
When to calculate in the sheet, when in code, and what a language model should and should not do with figures. Also how files written by code behave when opened. Evidence labels: primary-source, platform-statement, general.

## 3.1 A language model is not a calculator
- **Principle**: A language model calculates poorly from memory; arithmetic it produces can contain errors. Figures are calculated in a sheet or in code, and the model prepares and explains them.
- **How it works**: Ask the model for the formula or the method, or for the query it used; run it; reconcile the totals against an independent count.
- **Moves**: Export the table and ask for stage rates, a comparison with the previous period, the bottleneck and actions with stated assumptions; then recompute every rate yourself with formulas visible before deciding. Spot-check a sample. Where the product can execute code, ask for it and check the output.
- **Evidence**: general.
- **Trade-off**: Slower than trusting the answer; the check is the point.
- **Does not hold when**: The model's role is interpretation of numbers already verified.

## 3.2 Where the logic lives
- **Principle**: A spreadsheet explores and presents; code repeats and scales a fixed analysis.
- **How it works**: A sheet formula recalculates by itself when an input changes. A script's table operation returns a result that updates only when the code runs again. Treat a script as a repeatable recalculation.
- **Moves**: Keep a one-off calculation in the sheet. Move it to code once it must run every period or over many files. For a single sum or average, built-in formulas are simpler for the receiver; code pays off when steps repeat or combine (grouping, cleaning, merging several sources). A workbook the client must edit is usually better served by formulas.
- **Evidence**: primary-source for the recalculation difference; general for the split.
- **Trade-off**: Code is reproducible but opaque to non-programmers; formulas are visible but fragile when copied.
- **Does not hold when**: Team habits or the receiver's tools dictate otherwise; the split is a common practice, not a rule.

## 3.3 Files written by code
- **Principle**: Protect the original, and know what a code-written file contains.
- **How it works**: Saving a script's output over an existing file cannot be undone. A library that builds cells, styles and charts is a different kind from one that reads tables and calculates. A formula written as text is calculated when the file is opened in a spreadsheet; a value computed in code is fixed and readable anywhere. A file created by code and never opened in a spreadsheet has formulas but no stored results, so some readers show zero or nothing, and reading it back may return the formula text.
- **Moves**: Keep the original untouched; write results to a new file and check them there. Write formulas for inputs the reader must change; write values for a snapshot to read or print. In many reports store data as values and totals as formulas. When you need results from a file, read it once for formulas and once for stored values, and test on your own file.
- **Evidence**: primary-source (as documented at snapshot 2026-12-04; re-check after a library update).
- **Trade-off**: Formulas keep the model live but depend on a recalculation step; values are safe but static.
- **Does not hold when**: The receiver always opens the file in a full spreadsheet application, which recalculates on load.

## 3.4 Writes that can run twice
- **Principle**: A repeatable write must be idempotent: a stable key lets a rerun update the existing row instead of duplicating it.
- **How it works**: A plain append adds a row every time the automation runs. An append-or-update operation looks up the key first.
- **Moves**: Build the key from a stable identifier plus the item type (for example an event identifier and an insight type, or a company domain). Use append-or-update for any list a workflow rebuilds. Count and chart in the sheet, not in the model.
- **Evidence**: general. Check operation names in the current tool version.
- **Trade-off**: A key column must be maintained and unique.
- **Does not hold when**: The log is deliberately append-only (an audit trail).

## 3.5 Code inside a spreadsheet cell
- **Principle**: Code written in a cell runs in a vendor-hosted, isolated container, not on the user's computer, with no general network access and no access to local files or macros. The library list is fixed, and arbitrary packages cannot be added.
- **How it works**: Cells evaluate in a fixed positional order (row by row, column by column, then sheet by sheet in tab order), so a variable must be defined in a cell evaluated earlier. A plain-value result becomes ordinary spreadsheet data usable by formulas, charts and conditional formatting; an object result stays in the code environment for reuse by later code cells. The platform states that cells do not recalculate in mobile apps.
- **Moves**: Plan the data flow first. Data arrives through the sheet or a built-in query tool; downloads and file imports belong in an external script that writes into the workbook. Put setup cells (imports, loading, shared variables) top-left. Read the library list before designing the analysis; if something is missing, split the work. Choose plain values when a non-programmer maintains the next step.
- **Evidence**: platform-statement at snapshot 2026-12-04. Availability, licence tiers and library lists change often; verify the current platform text before promising anything to a client.
- **Trade-off**: Everything in one file, at the price of platform dependence.
- **Does not hold when**: The workbook will be opened in an environment without that feature.
- **Risk**: Designing a workflow that downloads data inside the cell. Safe alternative: an external script or a query tool.

## 3.6 Grouped aggregation and native charts
- **Principle**: Splitting rows by a key, applying one function per group and combining gives the same kind of result as a pivot table, but every step is written down.
- **Moves**: Name the key (such as expense category), the column and the function; group by two keys for a two-level breakdown; check the total against the raw sum. With few rows one large value moves both the total and the mean, so read results with the row count. A chart drawn in code and returned as an image is static; if the recipient must change colours, axes or data, build a native chart. Cloud rendering may support a limited font set by language.
- **Evidence**: general for aggregation; platform-statement for the chart and font note.
- **Trade-off**: Images render anywhere but cannot be edited.
- **Does not hold when**: The analysis cannot be drawn natively; then the image is the honest format.

## 3.7 Repetitive work as arithmetic
- **Principle**: The yearly cost of repetitive work is arithmetic: minutes per run times runs per month times twelve, times the fully loaded hourly cost divided by sixty.
- **Moves**: Take the loaded hourly cost (salary, contributions, overheads) from management accounting, and compare the annual result with the cost of a tool or project.
- **Evidence**: general. Any example numbers are invented.
- **Trade-off**: Time saved is not cash saved unless the time is redeployed.
- **Does not hold when**: The task is rare or varies too much to average.

## 3.8 Three-way match is a control, not a payment decision
- **Principle**: A standard accounts-payable control compares the invoice, the purchase order and the goods receipt. A tool can run the comparison and flag differences; the payment decision stays with people.
- **Moves**: Compare line by line, list each mismatch in price, quantity or item, and send the list to the responsible person. The tool does not change the order or the payment status.
- **Evidence**: general accounting knowledge; not checked against a primary source.
- **Trade-off**: Speed of flagging against the cost of human review.
- **Does not hold when**: Local rules or internal policy prescribe a different control.
- **Verify the current text**: accounting and tax rules (Italy/EU, snapshot 2026-12-04).

## 3.9 Judging a tool by hours saved
- **Principle**: Judge an AI subscription by the hours it saves per month against its cost, using a real task.
- **Moves**: Note the monthly fee, whether an annual plan needs upfront payment, usage limits and the per-use cost if you automate through an interface; compare with hours saved on a real task during a trial. Prices change often: check the official pages and apply the arithmetic of 3.7. The tool matters less than consistency: a notebook, a sheet or an app works if it is kept up to date, so change tool if you stop updating it.
- **Evidence**: general; practitioner for the consistency point.
- **Trade-off**: A trial costs time.
- **Does not hold when**: The work is rare.

## Practical checklist
1. Ask the model for a method, not a result; recompute.
2. Original file untouched; output to a new file.
3. Decide formulas versus values by the receiver.
4. Stable key for anything a job rebuilds.
5. Check platform limits at the time of the project.

## Common mistakes
- Reading a code-written file and expecting calculated values.
- Plain append in a job that reruns.
- A chart image delivered where an editable chart was expected.
