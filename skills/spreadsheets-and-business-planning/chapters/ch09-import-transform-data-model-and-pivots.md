# Chapter 9: Importing, Transforming, Relating Data, Pivots and Advanced Lookups

## Purpose
Chapters 1 and 2 set the rules for a clean table and for formulas. This chapter covers what happens before and around them: bringing files in without damage, cleaning with steps that can be repeated, relating tables, summarising with pivots and shared filters, and the lookup and array techniques that build on chapter 2. Features named here are generic; menu names, limits and availability depend on the application and its version, so verify in the receiver's version. Evidence labels: platform-statement, practitioner, general.

## 9.1 Source tables and refresh
- **Principle**: A pivot, a filter or a lookup expects one header row, unique non-empty column labels, one data type per column, one record per row, and no blank rows, blank columns or merged cells. The structure of the data matters more than any single formula.
- **How it works**: A pivot summary does not update by itself when its source changes, so its numbers can be stale. A pivot built on a plain range misses new rows; a table object includes added rows on refresh.
- **Moves**: Keep the source as a table from the start and use that table as the source for pivots and dropdown lists. Make "refresh all" a required step before reading or sending a summary, especially when several pivots share one source.
- **Evidence**: platform-statement. Table and pivot behaviour depends on the application and version.
- **Trade-off**: A strict table is less pretty than a hand-made layout; the report sheet carries the layout.
- **Does not hold when**: The source is a one-off sheet nobody will extend.
- **Risk**: Sending a summary without refreshing shares outdated totals. Safe alternative: refresh, then cross-check against an independent sum (9.6).

## 9.2 Importing delimited text files
- **Principle**: Import a delimited text file through an import step where you set the delimiter, the encoding and the type detection yourself, instead of opening the file directly. Direct opening is a common cause of wrong columns, misread dates and lost leading zeros.
- **How it works**: Encoding is not reliably guessed. Type detection may sample only the first rows (the platform states 200 rows for spreadsheet, CSV and text sources), the whole file, or nothing, so rows outside the sample can keep a wrong type. Date and decimal reading depends on the regional settings of the machine: a day-first date read month-first fails for any day above 12, and the same file can read differently on another computer.
- **Moves**: Choose delimiter (comma, semicolon, tab, custom) and encoding explicitly. Set the type of every date, number and text column after promoting headers and check the preview. When dates or numbers come out wrong, convert the column using the correct locale rather than retyping; a day above 12 in the wrong position shows a swap. Check a few known rows after loading. Fix types at the source: a date filter built on misread dates shows wrong periods.
- **Evidence**: platform-statement; detection rules and defaults change by version.
- **Trade-off**: More steps than double-clicking the file; the steps are what make the next import safe.
- **Does not hold when**: The file is small, one-off and visibly correct after a manual check.
- **Risk**: Retyping dates cell by cell hides the error, which returns at the next import. Safe alternative: set locale or type once in the import step.

## 9.3 Recorded steps instead of hand cleaning
- **Principle**: Import and clean with recorded, ordered steps that run against the source; the source file is not changed, and refreshing reruns the steps. One cleaning pipeline serves every new export with the same structure. Manual cleaning in the sheet cannot be repeated.
- **How it works**: Connect the source, transform, combine sources if needed, load the result into a sheet or data model. Steps break when a new file changes structure (for example a renamed column).
- **Moves**: Typical order: remove unused columns, trim text, fix types, remove blank rows and duplicates, rename columns. Review the applied steps to find where a value changes. For monthly exports with the same columns, build once and refresh each month; files with identical columns are stacked (appended). Do the split of a combined field (several pieces of information in one cell) in the step, on the delimiter, so it repeats at each refresh. Group-and-summarise operations (sum, average, median, minimum, maximum, count) can run inside the import step so the summary is recalculated on every refresh; some operations (percentile, distinct count) may exist only in some versions.
- **Evidence**: platform-statement; menu names and availability depend on version.
- **Trade-off**: Recorded steps are opaque to people who only open the result; document the order on the guide sheet.
- **Does not hold when**: The data is typed by hand once and never refreshed.

## 9.4 Append, merge and the check that protects totals
- **Principle**: Append stacks rows from tables with the same columns; merge adds columns from a related table matched on a shared key. A merge can silently change totals when the key is duplicated or dirty.
- **Moves**: To enrich orders with customer details, merge on the customer code and expand only the columns needed. Record the row count and the total of the amount column before and after; if either changes, look for duplicate keys or stray spaces in the key. A left outer join keeps every row of the main table even without a match, the safer default when sales must not disappear. Check other join types before relying on them.
- **Evidence**: platform-statement for append and merge; general for the before-and-after control.
- **Trade-off**: Two extra numbers to record each time.
- **Does not hold when**: The merge is a lookup of a label that does not feed any total.

## 9.5 Dirty text, duplicates and blank rows
- **Principle**: Double spaces, irregular case and invisible characters break lookups, pivots, unique lists and duplicate detection. Identify the exact invisible character before choosing a fix.
- **How it works**: Basic trimming removes only ordinary spaces; non-breaking spaces from web text and non-printing characters survive it. A cell holding only a space is not blank. Removing duplicates is permanent and depends on which columns are compared.
- **Moves**: Trim, remove non-printing characters, replace the non-breaking space explicitly and unify case, ideally in the import step. Compare distinct counts and lengths before and after cleaning, then paste values only on a copy. Before removing duplicates, decide the key, copy the original to another sheet, highlight duplicates first and compare row counts after. Delete blank rows using a key column that is always filled, with a count before and after; for recurring files use a repeatable step.
- **Evidence**: platform-statement for the function behaviour; practitioner for the replacement advice.
- **Trade-off**: Extra checks cost minutes; an unnormalised key splits one category into several.
- **Does not hold when**: The column is free comments nobody counts.
- **Risk**: Removing duplicates on a column that is not a true key deletes distinct records. Safe alternative: test on a copy and compare counts.

## 9.6 Text into numbers, parts and lists
- **Principle**: A number stored as text is not summed or sorted correctly; text extraction returns text even when the result looks numeric; a dedicated join with a delimiter is safer than a chain of concatenations.
- **How it works**: Convert with a value function or by adding zero, then check the result; a cell that already holds a real date makes a date-conversion fail. For variable-length text, find the separator position and extract around it. To test whether a cell contains a piece of text, wrap a search in a test (found position becomes TRUE, error becomes FALSE); an empty search term matches every row. Dates are built from year, month and day with four-digit years; out-of-range values roll over into the next month or year. A join with a delimiter argument and a skip-empty option writes the delimiter once.
- **Moves**: After extraction check a few rows by hand. Use case-insensitive search unless case matters. Test whether the search cell is empty first. Trim a cell that holds only a space before joining.
- **Evidence**: platform-statement; conversion depends on language and regional settings; some split and join functions exist only in recent versions, and join output length is limited.
- **Trade-off**: Older constructions work everywhere and read worse.
- **Does not hold when**: The field is already typed correctly at import.

## 9.7 Relating tables: data model and star layout
- **Principle**: Relating tables in a data model avoids repeating data and writing lookup formulas, but the key columns must meet strict requirements. Organise analysis tables as a star: a central fact table of transactions (keys and numeric measures such as quantity and amount) surrounded by dimension tables (customers, products, regions, dates) holding descriptive fields.
- **How it works**: Each relationship links one column per table. The lookup column must hold unique values (repeated blanks count as duplicates), each row needs a unique identifier, and the data types must be compatible. As stated by the platform: many-to-many relationships and composite keys are not supported (build one unique key column instead), self-joins and cycles are excluded, and only one relationship between two tables can be active. A summary can then combine fields from different dimensions without any lookup formula.
- **Moves**: Check key uniqueness before relating. Keep column types in a data preparation tool (cleaning and loading) distinct from data types stored inside cells (objects with fields). Measure formulas in the data model language are a separate step.
- **Evidence**: platform-statement for the relationship limits (re-check each version); general for the star layout.
- **Trade-off**: More structure to maintain than one flat sheet.
- **Does not hold when**: One flat table answers every question.

## 9.8 Pivots, dashboard blocks and shared filters
- **Principle**: A dashboard is a set of blocks, each answering one question: usually a headline total, a trend over time, a ranking and a breakdown by category. Each block is its own pivot with its own chart, all on the same source.
- **How it works**: Shared filters (slicers, timelines) drive several pivots only when those pivots use the same source; otherwise numbers disagree across the page. Filters work best on fields with few distinct values (region, channel, category); a date filter needs real dates and offers fixed levels (year, quarter, month, day).
- **Moves**: Write the three or four questions first; each becomes one table or chart, and anything answering no question is left out. Build and check each block against a known figure, then arrange; most important figure top left. Use two or three filters on low-cardinality fields, grouped and styled alike. Connect each filter to every pivot it should control, change one filter and check that every number moves; a fixed number belongs to a disconnected pivot or another source. Choose chart type from the question: change over time, line; comparison across categories, bars sorted by value; composition, stacked bars; avoid pies with many categories (see chapter 4).
- **Evidence**: platform-statement for filter connection and date filters; general for the layout rules.
- **Trade-off**: Interactivity adds ways to break; a static table is safer for a one-off report.
- **Does not hold when**: Audience views a fixed PDF.

## 9.9 Verify, send, print
- **Principle**: Check numbers against an independent calculation before sending, not only by looking.
- **Moves**: Refresh all data. Look for blank or error values in every summary. Cross-check totals with a separate conditional sum over the source. Send a read-only PDF for reading and the editable file only to whoever must update it. For paper or projection fix the print area, orientation, fit to one page and leave helper sheets out; check the print preview and keep conditional colours few. Check whether slicers and pivot charts work in the recipient's version.
- **Evidence**: general; setting names differ by version.
- **Trade-off**: Two files to keep consistent.
- **Does not hold when**: The report is for one person on the same machine.

## 9.10 Lookups beyond the basic one
- **Principle**: Chapter 2 gave the rules for the classic lookup. Beyond it: request exact match explicitly; take values left of the key with a position lookup plus an index; build a two-way lookup from two matches; or use a modern lookup with separate search and return ranges.
- **How it works**: The default approximate match assumes sorted data. A position lookup returns a row number, and an index returns the value at that position in any column. A two-way lookup returns the value at a row label and column label, with each match written and checked separately before combining. A modern lookup takes search range and return range as separate arguments, so the return can be on either side; exact match is its default, binary search needs sorted data, and a not-found value is an argument rather than a wrapper.
- **Moves**: Exact match for codes and IDs; anchor the table; trim both sides; remember numbers stored as text do not match numbers. Test the position lookup alone and confirm it returns a number. If a match errors, check stray spaces and text-versus-number first. Use the nested form when maintainers read it easily, and the index-plus-match form when you need to debug. Top-N: use the k-th largest function with a position lookup per rank, and test ties, since the lookup returns the first match. Return a visible marker for not-found and count the markers, so a missing key is noticed.
- **Evidence**: platform-statement; function availability depends on version.
- **Trade-off**: Modern lookups read better and break in older versions; older patterns work everywhere.
- **Does not hold when**: Every recipient is known to use a current version.
- **Risk**: A blank fallback makes a broken lookup look like a valid empty result. Safe alternative: a visible marker, and a count of markers.

## 9.11 Conditional sums with time windows and summary grids
- **Principle**: Conditional sums and counts combine all criteria with AND; the sum range comes first and every criteria range matches its size. A summary grid whose headers serve as criteria, filled by one formula copied with mixed references, is easier to audit than many separate formulas.
- **Moves**: For a time window use a lower and an upper date criterion, each built with a date function. For OR, use an array of alternatives inside a wrapping sum. Wildcards work only on text; a criterion pointing to an empty cell is treated as zero. Absolute references on the criteria axis, relative on headers; check the grand total against the source. A pivot gives the same totals without formulas but needs a refresh. Consolidating sheets works only when layouts match (by position when order and labels match, by category when labels match in different order); check labels exactly, since a trailing space creates a new category; for monthly files use a repeatable import.
- **Evidence**: platform-statement for criteria behaviour; general for the grid.
- **Trade-off**: One copied formula hides a local override; scan for it.
- **Does not hold when**: Pivot is accepted by the receiver.

## 9.12 Dynamic arrays, names and custom functions
- **Principle**: Dynamic-array formulas spill results into neighbouring cells and update when the source changes. They cannot sit inside a table, and a blocked spill range returns an error.
- **How it works**: Nested functions read from the inside out (filter, then unique, then sort). A unique-values function does not resize its source and treats text and numbers as different, ignores letter case and shows empty cells as zero. A sort function creates a new result and never sorts the source in place. Naming intermediate results inside a formula calculates each once and shortens long formulas; names start with a letter, have no spaces or punctuation and cannot look like a cell address. A custom function can be defined in the workbook with named parameters and reused; a recursive one needs a stop condition because some conditional functions evaluate all arguments.
- **Moves**: Keep the spill area empty and outside the table, referring to it. Give a table or dynamic range as source so new rows are included; filter blanks out; convert values to one type. To debug, return one named value instead of the whole formula. Test a custom function right after defining it. Dropdown lists: use a table or a helper range of unique values as validation source, and a named range per group for dependent lists (underscores, no spaces); only the strictest error style blocks outside entries. Prefer the simplest formula that works; a formula the next person cannot follow tends to be replaced.
- **Evidence**: platform-statement for behaviour; practitioner for the simplicity advice. Available only in recent versions; the web version may differ.
- **Trade-off**: Compact formulas against portability and readability.
- **Does not hold when**: Recipients use older versions: use index-plus-match and tables instead.
- **Risk**: A function written in a cell without being called returns an error. Call it or name it first.

## 9.13 Test data and linked data types
- **Principle**: Random-number functions recalculate on every change; linked data types pull fields from an external service, so values change over time.
- **Moves**: Paste generated test data as fixed values before building pivots, and never deliver it as real records. For a reproducible report convert linked fields into fixed values and record the extraction date. A custom data type is worth building only when a catalogue is shared by several users; for one user a lookup table is simpler and more portable.
- **Evidence**: general; availability and feature details differ by installation and language and were not verified here.
- **Trade-off**: Frozen values go stale; the date records when.
- **Does not hold when**: A live feed is the point of the file.
- **Risk**: A file delivered with live linked fields can change its numbers without notice. Safe alternative: freeze before delivery.

## Practical checklist
1. Table source, one header row, refresh before reading.
2. Import with explicit delimiter, encoding, locale and types.
3. Clean in recorded steps; keep the original untouched.
4. Count rows and totals before and after a merge or a dedupe.
5. Normalise keys, including non-breaking spaces.
6. Pivots and filters on the same source; test that every number moves.
7. Exact match, visible not-found marker.
8. List the functions used and check the receiver's version.

## Common mistakes
- Opening a delimited file directly and trusting the columns.
- Sending a pivot summary without refreshing.
- Removing duplicates on a column that is not the key.
- Merging on a dirty key and not rechecking the total.
- Dynamic formulas in a file for an older version.
