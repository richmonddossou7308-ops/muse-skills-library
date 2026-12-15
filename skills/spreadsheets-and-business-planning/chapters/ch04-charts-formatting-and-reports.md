# Chapter 4: Charts, Formatting and Reports

## Purpose
How to turn a verified table into a report a reader can use in half a minute and that survives printing, copying and re-saving. Evidence labels: primary-source, platform-statement, general.

## 4.1 Building the summary
- **Principle**: A summary is built in steps, and every number traces back to source rows.
- **How it works**: Check the movements, derive a period column, build a summary with values, rows, columns and an aggregation, fill empty cells with zero in the summary only, add totals, then shares and budget gaps.
- **Moves**: Add a control that sums the summary against the raw rows and shows the difference. Write the output to a new file.
- **Evidence**: primary-source for the structure; general for the control. An example structure, not a tax or regulated recommendation.
- **Trade-off**: A control cell adds clutter; a silent mismatch costs more.
- **Does not hold when**: The summary is a sketch no one will quote.

## 4.2 Chart type follows the message
- **Principle**: Start from the sentence the chart must communicate. Columns compare categories, lines show trends over regular intervals, pie charts show parts of one whole.
- **How it works**: Stacked columns show the total well but make individual series hard to compare; 100 percent stacked show each series' share; side-by-side columns compare one series across categories. A line chart's axis type decides whether gaps are shown: a true date axis shows uneven or missing dates, a category axis suits evenly spaced periods; markers only with few points. A bubble chart adds a third numeric value as size, but readers compare areas less accurately than lengths.
- **Moves**: Choose from the question the reader asks, not from what looks good. To compare series of very different scale, divide each by its first value and multiply by 100 so all start at 100; state the base date. Many 3D variants are a perspective effect with no real depth axis and distort bar size: use 2D, and reserve surface charts for real three-variable data.
- **Evidence**: platform-statement for chart behaviour; general for the readability points.
- **Trade-off**: Rebasing hides absolute levels.
- **Does not hold when**: Chart options differ in the version or library you use; check after each build.

## 4.3 When a pie is acceptable
- **Principle**: A pie works only for one series of parts of a single whole, with no negative values, almost no zeros and at most about seven categories.
- **Moves**: Otherwise use bars. Sort slices in descending order and label with percentages. Group small slices into "other" and show their breakdown in a second chart. Where ranking matters, use bars.
- **Evidence**: platform-statement.
- **Trade-off**: Familiar shape against accuracy of comparison.
- **Does not hold when**: There are two series or parts that do not sum to a whole.

## 4.4 Chart placement and labels
- **Principle**: A chart sits beside the table it summarises, with a title that states the conclusion, labelled axes with units and an explicit period.
- **Moves**: Keep the summary table in the same sheet so readers can check values. Keep the chart an editable object, not a picture.
- **Evidence**: general.
- **Trade-off**: Takes sheet space.
- **Does not hold when**: The chart goes into a deck; then the table moves to an appendix.

## 4.5 Styles, colour and conditional rules
- **Principle**: A readable report uses few consistent styles: one accent colour, clear headers, right-aligned numbers, uniform number formats; text stays readable on its background and survives black-and-white printing.
- **How it works**: In a formatting library, style objects are shared and cannot be edited once assigned; a change means assigning a new object. Row or column style settings do not reach existing cells; a merged cell takes formatting from its top-left cell. A plain six-digit colour can receive an unexpected alpha prefix, so write full ARGB. Conditional rules evaluate top to bottom; a true rule overrides manual formatting; cells whose formula returns an error are not formatted; rules cannot reference other workbooks. A library does not check whether a rule makes sense.
- **Moves**: Define named styles once and reuse. Test contrast and a greyscale print. List rules in priority order, wrap error-prone formulas, verify each rule on known values in the rendered file. Keep at most three colours and write a legend in a visible cell.
- **Evidence**: primary-source for library behaviour (snapshot 2026-12-04; re-check after updates); platform-statement for conditional rules; general for the palette limit.
- **Trade-off**: Fewer colours mean less encoding.
- **Does not hold when**: The client follows its own accessibility standard that sets different contrast rules.

## 4.6 Templates and what gets lost
- **Principle**: A template with structure, styles and formulas separates design from data filling. Images and charts are lost or unavailable in some operations: read-only loading, copying a sheet, re-saving under the same name. Copying a sheet inside a workbook duplicates values, links, comments and formatting but not images or charts; copying between workbooks is not supported by the same function. Comments lose formatting when a file is loaded and rewritten.
- **Moves**: Build the template by hand in the application with headers, styles, charts and print area; load it in code, fill data cells, save under a new name. Build chart- or image-heavy templates in code. Add the logo last on each sheet, moderate in size, transparent if the sheet is coloured. Re-add objects to every copied sheet and check each visually. Put essential information (a source, a key assumption) in a visible labelled cell, never only in a comment.
- **Evidence**: primary-source.
- **Trade-off**: Hand-built templates are quick to design but fragile to re-save.
- **Does not hold when**: The tool or library version supports the operation; test.
- **Risk**: Hiding a data source or assumption in a comment readers never open. Safe alternative: a labelled cell.

## 4.7 Workbook layout, protection and print
- **Principle**: A workbook opens on a summary sheet, with detail and service sheets visibly distinct. A protected sheet allows editing only in cells explicitly unlocked. Print settings decide whether a wide table spills.
- **Moves**: Summary first with a strong tab colour, detail neutral, service sheets (parameters, raw data) grey; one zoom level; set the summary active before saving. Unlock input cells, then protect, then test by trying to edit a formula cell. Use landscape for wide tables, a print area without service notes, repeated header rows, page numbers; preview before sending. Put title, three key numbers and an ordered table at the top so the report reads in about thirty seconds; test with someone who did not build it.
- **Evidence**: platform-statement for protection (defaults differ by version); general for layout and the thirty-second test.
- **Trade-off**: Protection blocks accidental edits and also useful ones.
- **Does not hold when**: The file is a working draft for one person.

## 4.8 Data bars, custom rules and number formats
- **Principle**: Data bars, colour scales and icon sets show relative size at a glance; a custom rule is a formula returning TRUE or FALSE for the top-left cell of the range, and a custom number format changes display only.
- **How it works**: Scale rules need the minimum below the maximum and skip error cells. A rule that anchors the column and leaves the row relative highlights a whole row from one cell; combine conditions with AND and OR; alternating shading tests the row number modulo 2. Order matters, and some rules do not apply to pivot value areas. Number formats have sections (positive, negative, zero, text); a comma after a digit placeholder displays thousands while the value stays unchanged.
- **Moves**: One colour family per table; icon thresholds as percentages of the range; test the rule on known values. Keep the real value and label the unit.
- **Evidence**: platform-statement; verify in your application.
- **Trade-off**: Display shortcuts against clarity when copied.
- **Does not hold when**: Pure print layout.
- **Risk**: A display such as "1.5 M" hides the real value when copied elsewhere. Safe alternative: keep the value and label the unit.

## Practical checklist
1. Reconcile the summary to the raw rows.
2. State the conclusion in the chart title; label units and period.
3. Few styles, three colours at most, legend visible.
4. Check rendered rules and the print preview.
5. Re-add logos and charts after copying or re-saving.

## Common mistakes
- Pie with ten slices or negative values.
- 3D bars.
- A conditional rule never tested on real values.
- Key assumption left in a comment.
