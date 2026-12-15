# Chapter 4: JavaScript for the Page and Language Essentials

## Purpose
JavaScript adds behaviour to a page and, with a server runtime, can run outside the browser too. This chapter covers the parts that decide whether small scripts work: where the code runs, loading order, events, types and equality, scope, control flow and form handling. Evidence labels: primary-source, platform-statement, practitioner, general.

## 4.1 One language, different environments

- **Principle**: The language is shared between runtimes, but the available functions are not: a browser provides page objects, while a server runtime provides file-system and network functions. One skill set covers front end, back end and tooling.
- **How it works**: Languages reach the web in two different ways: by compiling to JavaScript, or through WebAssembly, which is a separate target. A server runtime built on a non-blocking event loop runs JavaScript on one thread and hands waiting work (network, database, disk) to the operating system, so one process can serve many requests.
- **Moves**: Learn the standard runtime first; alternative runtimes reuse most of its code, so trying them later is cheap. For production choose a long-term-support release line; current lines are for testing new features. Install a runtime from the project's official download or a version manager, not from unvetted scripts. Programming skill grows by running each example yourself, not by reading it; finishing a small project and filling the gaps that block you is faster than reviewing fundamentals alone.
- **Evidence**: platform-statement; general. Release lines and defaults change; verify against current documentation.
- **Trade-off**: A single language reduces context switching; the shared name hides real differences in available functions.
- **Does not hold when**: A project already committed to another back-end language.

## 4.2 Loading a script and reaching the page

- **Principle**: Code runs from top to bottom, so selecting an element before it exists returns nothing or throws an error. Load scripts so the elements they use already exist.
- **Moves**: Put a classic script just before the closing body tag, or in the head with `defer`, which waits until the HTML is read. A module script in the head runs after the HTML is read. `async` suits scripts that do not depend on the HTML. Use an external file with `src` to reuse the code across pages. When a script line does nothing, open the browser console and check the file name, the `src` path and whether the script runs before or after the element it selects. Modules opened directly from the file system can fail with a cross-origin error; use a small local server.
- **Evidence**: platform-statement.
- **Trade-off**: `defer` keeps order between scripts; `async` does not.
- **Does not hold when**: Inline scripts that must run before first paint; keep them tiny.

## 4.3 Events

- **Principle**: Attach event handlers from the script with `addEventListener`, not with inline attributes; pass the function itself, not the value returned by calling it.
- **How it works**: `addEventListener` can attach several handlers to the same event and remove them later with `removeEventListener` using the same function reference. Inline attributes such as `onclick` mix HTML and JavaScript and are repeated on every element. `button.onclick = sayThanks()` assigns the result of the call, usually `undefined`.
- **Moves**: Write `button.addEventListener("click", sayThanks)` with no parentheses after the function name.
- **Risk**: Some servers and content-security rules block inline event attributes; the script-file approach avoids that.
- **Evidence**: platform-statement.
- **Trade-off**: A little more code than an attribute.
- **Does not hold when**: Never in new code.

## 4.4 Values, types and conversion

- **Principle**: A value in quotes is a string even when it contains only digits; text from a form field, a URL or an API must be converted explicitly before arithmetic, and the conversion can fail.
- **How it works**: JavaScript has one common numeric type, a 64-bit floating-point number; integers are exact only up to the safe integer limit, and BigInt is needed beyond it. `NaN` is not equal to anything, not even itself, so an equality check cannot detect it. Strings cannot be changed in place; string methods return new strings, and `length` counts UTF-16 code units rather than visible characters. `toFixed` returns a string. Text typed by users often carries stray spaces and case differences that make equal values look different.
- **Moves**: Check type with `typeof` when a value comes from text. Validate interactive input in order: convert text to a number, reject `NaN`, check the allowed range, then compare with the target value. Trim and normalise case before comparing. Use strict equality (`===`), which does not convert types. `Math.random` is not cryptographically secure, so it must not produce tokens or passwords.
- **Evidence**: platform-statement; primary-source.
- **Trade-off**: Explicit conversion is verbose; implicit conversion hides bugs.
- **Does not hold when**: Money amounts: use integers of the smallest unit or a decimal library, not floating-point (ch05).

## 4.5 Truthiness, nullish values and logical operators

- **Principle**: Only a short list of values is falsy (`false`, `0`, empty string, `null`, `undefined`, `NaN`); every other value is truthy, including empty arrays. `||` replaces every falsy value, while `??` replaces only `null` and `undefined`.
- **How it works**: `null` means a value was deliberately left empty, `undefined` means no value was given; reading a property on either throws. `&&` and `||` stop as soon as the result is decided, so a guard placed first protects the expression that follows. Each side of `||` or `&&` must be a complete test.
- **Moves**: Write `x === 5 || x === 7 || x === 10`, not `x === 5 || 7 || 10`, which is always true because 7 is truthy. Read nested data with optional chaining and supply defaults with `??`, so a missing link does not throw. When 0 or an empty string is valid input, compare explicitly instead of `if (value)`. When a condition has more than two or three parts, move it into a named function.
- **Evidence**: platform-statement; primary-source.
- **Trade-off**: Short forms are compact and easy to misread.
- **Does not hold when**: Never; the rule is about correctness.

## 4.6 Arrays and objects: references and copies

- **Principle**: Assigning an array or object to another variable creates a second name for the same value, and spread, `slice` and `Array.from` copy only one level deep. Two objects are equal only if they are the same reference, and `const` fixes the binding, not the contents.
- **Moves**: Iterate array values with `for...of` or array methods, not `for...in`, which iterates property names (including inherited and added ones). Choose the method by intent: `find`, `some` and `every` stop early, while `forEach` cannot be interrupted. Bracket access whose property name comes from outside input can reach properties the program never meant to expose; check the name against an allowed list.
- **Evidence**: primary-source; platform-statement.
- **Trade-off**: Deep copies cost time and memory; do them only where independent copies matter.
- **Does not hold when**: Never skip the allowed-list check on outside input.

## 4.7 Functions and scope

- **Principle**: Give a function a name that describes one action and call it from several places instead of repeating code. Declare names with `const` by default, `let` only when the value is reassigned, and avoid `var`.
- **How it works**: Functions can be declared, assigned to a name or written as arrows; only declarations can be called before their line. An inner function keeps access to the variables of its enclosing function after the outer function has returned (closure). `var` is scoped to the function, module or script, not the block, and its declaration is hoisted with the value `undefined`; `let` and `const` exist from the start of their block but cannot be read until their declaration runs (an earlier read throws). A `let` loop variable gets a fresh binding on each iteration, so closures created in the loop keep their own value. Arrow functions with a single expression return it implicitly; parameters can have defaults. A `const` object's properties can still change.
- **Moves**: Use descriptive names and one purpose per variable. Check how a function was defined before calling it from an earlier line.
- **Evidence**: platform-statement; primary-source.
- **Trade-off**: Closures are powerful and make state harder to trace.
- **Does not hold when**: Very old browsers that need `var`.

## 4.8 Control flow

- **Principle**: Branches are tested in order and only the first true branch runs, so condition order decides the result.
- **Moves**: Put the most specific condition first in an `else if` chain. Use `switch` to compare one value with many discrete constants (without `break`, execution falls through; mark intentional fall-through); use `if` for ranges and a lookup object for a large set of mappings. `while` checks its condition before each pass, so its body may never run; `do...while` runs at least once. `break` ends the innermost loop or switch, `continue` skips to the next iteration, and `while(true)` must contain a reachable `break`. An error thrown inside `try` passes control to `catch`, and `finally` always runs, which makes it the place for cleanup.
- **Evidence**: primary-source.
- **Trade-off**: Long chains are readable until they are not; refactor into functions or lookups.
- **Does not hold when**: Never.

## 4.9 Forms, validation and where to check

- **Principle**: Validate received form data on the server, because checks made only in the browser can be bypassed. Browser-side checks improve feedback and do not protect the data.
- **Moves**: Check every value on the server regardless of what the page already validated. Choose POST for sensitive or large data and remember that only controls with a `name` are sent (ch02). Escape any user-supplied value before placing it in HTML (ch07).
- **Evidence**: platform-statement; general.
- **Trade-off**: Duplicated rules in two places; keep the server version authoritative.
- **Does not hold when**: Never rely on the browser check alone.

## 4.10 Scroll and motion

- **Principle**: The scroll position can be a fractional number and, on some browsers, negative during a bounce effect. Respect the user's reduced-motion preference when you animate scrolling.
- **Moves**: Round with `Math.round` if you need an integer; compare with a threshold (show a button after a set distance) rather than an exact value. Use smooth scrolling by default and switch to instant when the reduced-motion media query matches. The CSS `scroll-behavior` property applies to navigation and programmatic scrolling, not to scrolling the user does, and does not propagate when set on `body`. Check media-query syntax in current documentation.
- **Evidence**: platform-statement; general. Browser behaviour varies; test on the browsers you target.
- **Trade-off**: Extra branch for preference handling.
- **Does not hold when**: No animation involved.

## 4.11 Asynchronous code and the single thread

- **Principle**: JavaScript runs on one main thread, so wrapping slow synchronous code in a promise does not make it non-blocking; the computation still runs on the main thread. Start the long operation and handle its result when it completes; for heavy computation use separate workers.
- **How it works**: Promise steps can be chained so dependent operations read in a line, and an error propagates to the nearest `catch`; `async`/`await` with `try`/`catch` does the same. `Promise.all` rejects as soon as one promise rejects, while `Promise.allSettled` waits for every outcome; the other promises keep running after one has failed. In the Node.js event loop, phases run in a fixed order: inside an I/O callback a `setImmediate` callback runs before a zero-delay timer, and recursive `process.nextTick` calls can starve I/O; from the main module the order of a timer and `setImmediate` is not deterministic.
- **Moves**: Run in sequence only the steps that depend on each other. Return every promise created inside a `then` handler, or the next step starts too early and receives `undefined`. Use `Promise.all` for steps that must all succeed and `allSettled` when partial failure matters. Use `for...of` when a loop body needs `await` or `break`. Prefer `setImmediate` over `process.nextTick` in most cases and reason by phase order, not intuition. Keep long synchronous work out of the main path: it delays every other request.
- **Evidence**: platform-statement. Worker availability depends on the runtime.
- **Trade-off**: Parallel steps are faster and harder to reason about on failure.
- **Does not hold when**: A one-off script where blocking is harmless.

## 4.12 Modules, versions and the type of project

- **Principle**: Each module has its own scope and runs in strict mode; only exported names are visible outside it, and imported bindings are read-only. A runtime decides how to read a file as a module from its extension, then from the type field of the nearest package configuration, and only then from the source; declare the format explicitly in new projects.
- **Moves**: Use named exports for several values and one default export for one main value; use the dynamic `import` function, which returns a promise, when loading depends on a condition. Set the module type in the project configuration. In ES modules relative imports need the full file extension, and the old globals are replaced by `import.meta` values. Version ranges and lockfiles are covered in ch07 (7.13): commit the lockfile and install from it in automation. Treat the language standard and the reference documentation as living: features arrive through staged proposals and browsers can ship them before the specification is published, so reread the documentation when a feature is new.
- **Evidence**: platform-statement. Interoperability rules between module systems change between runtime versions.
- **Trade-off**: Explicit configuration is a few lines more; implicit detection fails in surprising places.
- **Does not hold when**: A single inline script on one page.

## 4.13 Typed JavaScript

- **Principle**: A static type checker reports misuse of values (wrong call, misspelled property, impossible comparison) before the program runs, instead of at runtime in front of a user. A typed superset of JavaScript removes its types at build time, so every valid JavaScript program is also valid in it, and types do not change runtime behaviour.
- **How it works**: Strictness flags decide how much the checker enforces; strict mode enables the stricter checks as a group, including a warning when a type is inferred as `any` and a check that stops `null` and `undefined` from being used as ordinary values. Generic type parameters keep the relationship between an input type and an output type where a catch-all type loses it. A value typed as a union is narrowed by checks inside each branch (`typeof`, `in`, `instanceof` or a shared literal property).
- **Moves**: Annotate types only where inference is not enough; editors use the same checker for autocompletion and refactoring. Enable strict mode and fix the errors it reports instead of disabling them. Do not use `any` to silence an error: it switches off checking for that value, so give it a real type. Keep tests for logic errors, since types catch misuse and not wrong rules.
- **Evidence**: platform-statement. Flag names and defaults belong to a compiler version; check the current reference.
- **Trade-off**: Setup and learning cost against fewer runtime surprises.
- **Does not hold when**: A small page script where a type step adds more than it saves.

## 4.14 Component-based interfaces

- **Principle**: A UI library builds components; routing, data loading and build tooling are separate decisions, often supplied by a framework built on the library. Declarative interfaces describe what the screen should look like for a given state, and the framework updates the page when the state changes.
- **Moves**: Decide routing, data fetching and build tooling explicitly. For a real project start from a framework and check its current options; for learning, build the basics without one first; for a very small site weigh the added code weight and learning cost against a static site generator. Keep state minimal and render from it; give each list item a stable key such as a database id, not its position. A documented method: split the interface into a component hierarchy, build a static version from inputs only, find the smallest state that cannot be derived, put each piece of state in the closest common parent of the components that use it, then add the reverse flow by passing update functions down.
- **Evidence**: platform-statement (the library's own team has an interest in its ecosystem; re-check at the start of each project).
- **Trade-off**: A framework gives structure and adds weight and dependencies.
- **Does not hold when**: Mostly static content; a static site or a CMS fits better (ch10).

## 4.15 Style of code: functions, state and classes

- **Principle**: Imperative code is a sequence of statements that change state step by step; it is easy to follow and hard to reason about when many variables change. Functions are values: they can be stored, passed as callbacks and returned, and a function that does either of the last two is higher-order. A pure function returns the same result for the same arguments and changes nothing outside itself, which makes it easier to test.
- **Moves**: Describe the steps in plain words before writing code and test each with edge cases such as an empty array or string. Return a new array instead of changing the one received (spread copies are shallow). Chained array methods read as a pipeline but each step creates an intermediate array, so use a plain loop when large data makes that cost matter. Keep side effects such as input and output at the edges. For classes: methods are defined once on the prototype and shared; private fields use a hash prefix; classes are not hoisted; a derived class must call the parent constructor before using `this`, and extends only one parent. Expose a small interface, hide details, and avoid deep inheritance chains by default (a judgement, not a rule).
- **Evidence**: platform-statement (language behaviour); general; practitioner (design judgement).
- **Trade-off**: Styles are tools; combine them where each fits.
- **Does not hold when**: A short script where plain statements are clearest.

## 4.16 Server-side data handling

- **Principle**: For large files read data in chunks with streams instead of loading the whole file into memory. Values from a file or a user reach the database as parameters, never concatenated into the query text (ch07, 7.5).
- **Moves**: Parse rows with a streaming parser and respect back pressure when writing; small files can be read in one operation, and the boundary depends on memory, so measure it on your data. Validate each field first: convert numbers explicitly and store empty values as `null`; insert rows in batches inside a transaction. Close the input interface when an interactive program ends.
- **Risk**: Concatenating imported values into SQL text. Safe alternative: parameterised queries.
- **Evidence**: platform-statement (streams); general. Placeholder syntax depends on the database driver.
- **Trade-off**: Streaming code is more complex than reading a whole file.
- **Does not hold when**: Small files and one-off imports.

## Practical checklist
1. Script loaded after the elements exist; handlers attached with `addEventListener`.
2. Text converted, trimmed and range-checked before use.
3. `const` by default, strict equality, explicit checks where 0 or empty is valid.
4. Server-side validation for every submitted value.
5. Reduced-motion preference respected.
6. Long work off the main thread; every promise returned or awaited; strict types where a type checker is used.

## Common mistakes
- `||` used for defaults where 0 is valid.
- A handler written with parentheses.
- Adding strings that look like numbers.
- Trusting browser-side validation.
