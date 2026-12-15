# Chapter 5: Scripting for Marketers: Python, Data and Reports

## Purpose
A small script saves hours on repeated work (cleaning exports, summing orders, building a report), and an unchecked script produces confident wrong numbers. This chapter gives the language concepts that cause most mistakes, the environment habits that keep a script reproducible, and the checks that make a report trustworthy. Python is used as the example language. Evidence labels: primary-source, platform-statement, practitioner, general.

## 5.1 A reproducible environment

- **Principle**: The interpreter that runs your code, installs your packages and creates the project environment must be the same one; give each project its own virtual environment because two projects may need different versions of one library.
- **How it works**: Mixed interpreters are a common source of confusion (a package installed for one interpreter is missing for another). A project environment is a folder of installed libraries tied to one interpreter.
- **Moves**: Check the version with the exact command you will use; create the environment inside the project folder with the standard module; select it explicitly in the editor; activate it before running or installing. Record exact versions in a dependency file and keep it under version control; rebuild by installing from that file. Do not copy an environment between machines and keep it out of version control. If a path-override variable is set, clear it before relying on the environment. Choose layout on purpose: a flat layout is simpler, a layout with a source folder is safer for packages you distribute; personal scripts need little more than a code folder, a tests folder, a readme and the dependency file.
- **Evidence**: primary-source. Activation commands differ between shells and operating systems; re-check current releases before installing.
- **Trade-off**: Setup effort pays back at the second machine or the second project.
- **Does not hold when**: A one-off throwaway calculation in an interactive session.

## 5.2 Syntax, names and reading errors

- **Principle**: Indentation defines blocks; names are case-sensitive; an error message is information.
- **Moves**: Use four spaces per level and never mix tabs and spaces; end `if`, `for` and `def` lines with a colon. Keywords cannot be variable names (add a trailing underscore); avoid naming variables after built-in functions, which hides them. Read a traceback from its last line upward, change one thing at a time, keep a copy of each version that works. To learn a concept, break it on purpose and read the error. Syntax errors are caught before a script runs; exceptions appear during execution even when the syntax is correct. To understand a wrong result, pause at a chosen line (breakpoint, conditional breakpoint, or a logpoint that prints without stopping) and read the variables instead of adding prints everywhere.
- **Evidence**: primary-source; general. Debugger controls vary by editor; the concepts apply across them.
- **Trade-off**: Debugger set-up costs a few minutes; prints are faster for tiny scripts.
- **Does not hold when**: Naming and line-length conventions are style, not language rules; a team's own conventions win.

## 5.3 Numbers: division, precedence, floats and money

- **Principle**: Binary floating-point numbers cannot represent many decimal amounts exactly, so comparisons and sums of money can drift; money needs decimal arithmetic.
- **How it works**: `/` always returns a float, `//` the integer quotient (rounding toward minus infinity) and `%` the remainder. The power operator binds more tightly than unary minus (`-3**2` is `-9`); parentheses remove doubt. Built-in rounding goes to the nearest even value at exact halves and works on binary floats, so results can differ from spreadsheet rounding.
- **Moves**: Compare floats with a tolerance function, not `==`. For accounting values build decimals from strings, calculate with decimals, and round explicitly with a fixed number of places at the end. Compare a few boundary values (exact halves) between the spreadsheet and the script before the report, and document the rounding rule you use. Floats are fine for rates and teaching examples.
- **Evidence**: primary-source. Teaching example, not financial or tax advice: rounding and tax rules are regulated; snapshot 2026-12-04, Italy/EU; verify the current text.
- **Trade-off**: Decimal code is more verbose.
- **Does not hold when**: Statistical work where tiny float error is irrelevant.

## 5.4 Text and conversion

- **Principle**: Text from input, a file or an API must be converted explicitly before any calculation, and the conversion can fail.
- **Moves**: `input()` always returns text; wrap it in `int()` or `float()`. `int()` truncates toward zero, `round()` rounds with halves sent to the even neighbour. Catch the specific error for failed conversion. Strip spaces and replace a decimal comma before converting. Some APIs return numbers as text; convert before summing. Strings are immutable (build a new one; a slice excludes its end index; negative indexes count from the right); clean text with strip, lower, split, replace; join many pieces with `join`. An f-string places expressions inside text with a format specification after a colon (for example a rate shown as a percentage); `f"{x=}"` prints name and value while debugging; if the braces print unchanged, the prefix is missing.
- **Evidence**: primary-source.
- **Trade-off**: Defensive conversion adds lines; it removes silent errors.
- **Does not hold when**: Never skip conversion of external text.

## 5.5 Choosing a collection

- **Principle**: Choose the collection by the question you ask of the data: order and repetition (list), uniqueness and membership (set), a fixed group such as a coordinate or colour (tuple), lookup by name (dictionary).
- **How it works**: Strings, tuples and ranges are immutable; lists, dictionaries and sets are mutable. A dictionary maps unique, hashable keys to values; reading a missing key raises an error unless you give a default. Assignment gives a second name to the same object and does not copy a mutable one, so a change shows under every name. Methods that change a list in place return `None` (`lista = lista.sort()` stores nothing); repeating a mutable object inside a list repeats the same reference.
- **Moves**: Use `get` with a default for optional fields; count with `totals[k] = totals.get(k, 0) + value`; iterate with `items()`. For independent copies use a slice or `copy`; build a list of independent lists with a comprehension, not by repetition. Use `enumerate` for index and value, `zip` for two sequences, `sorted` (a copy, with a key and reverse option) for ordering records by one field. Keep comprehensions simple enough to read at a glance and switch to a loop when they span several lines or have side effects. Use a lambda only as a one-expression key; longer logic deserves a named function. Never change a collection while iterating over it: iterate over a copy or build a new one.
- **Evidence**: primary-source; practitioner (the readability limits of comprehensions).
- **Trade-off**: A dictionary of records is flexible and unchecked; a class adds structure at some cost.
- **Does not hold when**: Very large data, where a table library is the better tool (5.8).

## 5.6 Truth, comparison and flow

- **Principle**: `None`, `False`, numeric zero and empty collections are false; use an explicit check when zero or empty is a valid value. `and` and `or` return one of their operands and stop as soon as the result is known.
- **Moves**: Compare with `None` using `is None`, never `==`. A fallback like `name = typed or "Client"` works only when a valid value can never be empty or zero. `==` compares values, `is` identity; ordering objects of incompatible types raises an error; strings order by code point, so uppercase sorts before lowercase. Order thresholds from highest to lowest in `if/elif` (the first true branch runs) and test that each branch can be reached. Use `for` to walk a known sequence and `while` only when the stop condition changes inside the loop; a `while` must reach a state where its condition becomes false. `break` leaves the innermost loop, `continue` skips a pass, and a loop `else` runs only when no `break` happened (comment it, readers misread it). Read a large file with `for line in file` to keep memory low.
- **Evidence**: primary-source.
- **Trade-off**: Explicit checks are longer than truthiness shortcuts.
- **Does not hold when**: A value can never legitimately be zero or empty.

## 5.7 Functions, defaults, modules, errors

- **Principle**: Put a calculation you repeat into a named function with clear parameters and a short description, so it is written and checked once. A mutable default value or class attribute is created once and shared by every call or instance.
- **Moves**: `return` sends a value back; a function without it gives `None`; print only for inspection. Use `None` as the default and create the list inside the function. Group data with the functions that operate on it in a class only when data and behaviour belong together; a dictionary or tuple may be enough. Modules are files loaded with `import`; code under the main guard runs only when the file is executed directly; avoid wildcard imports. Handle the errors you expect and can fix, name the exact exception types, keep the `try` block as small as possible, use `else` for the no-failure path, `finally` or a context manager for cleanup, and log and re-raise what you cannot handle.
- **Risk**: Catching everything and ignoring it silently hides bugs. Safe alternative: catch the known error; log and re-raise the unknown ones.
- **Evidence**: primary-source.
- **Trade-off**: Small functions mean more names; they make checks possible.
- **Does not hold when**: A ten-line script run once.

## 5.8 Files, spreadsheets and tables

- **Principle**: Choose a library by the job: cell-level libraries handle cells, styles and charts in the file; table libraries handle data and calculations. Saving to an existing filename overwrites it silently, and re-saving can drop content the library does not read (such as shapes).
- **How it works**: Some libraries only create files and cannot read or modify them. Read-only modes use less memory but cannot access charts or images. A file's extension must match its content, and macro-enabled workbooks need an explicit keep-macros option when edited by code. A date-time can be stored as an ISO string or a serial number, and the workbook's date system changes the meaning of the number; spreadsheet date types cannot store a time zone and precision is limited to milliseconds. A header row mismatch with the chart setting turns the first value into a series name. Group-by operations can silently drop rows whose key is missing, so a chart can look normal while hiding missing data. A left join that keeps unmatched rows reveals missing codes instead of hiding them; duplicate keys in the lookup table multiply rows.
- **Moves**: Write every output to a new, dated or versioned name and compare it with the original before replacing anything. Convert dates to the intended local time before writing. Compare row counts before and after each group operation; check missing keys before plotting; open the output and check the first value of each series; use horizontal bars for long category labels.
- **Risk**: Overwriting a client's original file with script output. Safe alternative: a new dated filename and a manual check.
- **Evidence**: primary-source; practitioner (group-by dropping rows).
- **Trade-off**: Versioned outputs accumulate files.
- **Does not hold when**: Library behaviour and defaults change by version; verify on your own data.

## 5.9 Checking a script and a report pipeline

- **Principle**: Check a calculation script against inputs whose correct answer you already know; a report pipeline checks its inputs and outputs and stops without writing a file if a check fails.
- **Moves**: Use a test pair with a known result (for example a gross of 122 at a rate of 0.22 giving a net of 100) and add up three test invoices by hand. On input check that expected columns exist, types are correct, required fields are not empty and amounts are plausible. On output check that the total equals the sum of rows and an external reference total. Before refactoring working code, save the outputs for representative inputs and rerun after each change; any difference means behaviour changed.
- **Evidence**: general. The check proves arithmetic only, not that the rate or the tax rule is correct; verify those separately.
- **Trade-off**: Checks add code; they replace silent wrong totals with a clear stop.
- **Does not hold when**: The saved inputs miss a case; the check protects only what it covers.

## 5.10 Notebooks and where files live

- **Principle**: A hosted notebook runs on a temporary machine: installed libraries and files can disappear when idle machines are reclaimed or sessions end, and what is typed into its cloud AI features may be read by people.
- **Moves**: Put every installation in a top cell so it can be rerun; keep input and output files on durable storage you control; do not enter sensitive data, personal data or secrets into cloud AI features. For confidential company files run the same code locally in a separate environment.
- **Evidence**: platform-statement. Session limits and sharing rules change; check current documentation. Sending confidential or personal data to an external service can conflict with data-protection rules (snapshot 2026-12-04, Italy/EU; verify the current text).
- **Trade-off**: Hosted notebooks are quick to start and weak on durability and privacy.
- **Does not hold when**: Public sample data only.

## 5.11 Protection of files is not confidentiality

- **Principle**: Sheet protection guards against accidental edits and is not a confidentiality mechanism: a password on a protected sheet does not encrypt the data and can be removed by free tools.
- **Moves**: Use sheet protection only to prevent accidental changes to formulas. For confidential data use file encryption and controlled access.
- **Risk**: Sending a password-protected spreadsheet with confidential data or proprietary formulas as if it were secure.
- **Evidence**: primary-source (the vendor states sheet protection is not designed as a security feature and a lost password cannot be recovered). Confidentiality duties under data-protection rules: snapshot 2026-12-04, Italy/EU; verify the current text.
- **Trade-off**: Encryption needs key handling.
- **Does not hold when**: Never use protection as a security control.

## Practical checklist
1. One interpreter, one environment per project, versions recorded.
2. Convert and clean text before arithmetic; money in decimals.
3. Output to a new file; compare with the original.
4. Known-answer test and input/output checks; stop on failure.

## Common mistakes
- Summing text amounts.
- Storing `None` from `sort`.
- Mutable defaults.
- A chart that hides rows with a missing key.
