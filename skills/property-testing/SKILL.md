---
name: property-testing
description: "Write property tests that find bugs examples miss. Use for property-based/generative tests, Hypothesis, fast-check, proptest, jqwik, FsCheck or QuickCheck, and for parsers, money math, encode/decode, sorting and state machines. Not for single example unit tests or mutation-testing a suite."
---

# Property Testing
A property states a rule for every input, generates hundreds of inputs, and shrinks a failure to the
smallest breaking input. Quality depends on the rule, the generator, and proof the test can fail.
## Workflow
1. Detect stack and existing property library from build files and tests; reuse it. Ask before
  adding a dev dependency; headless, report BLOCKED with the exact command.
2. Run the existing suite once; a red baseline is BLOCKED, not a property failure.
3. Find load-bearing rules in target code, callers, tests and docs. Write each as one sentence: "for
  every balance and amount with 0 < amount <= balance, withdraw returns balance - amount".
4. Record each rule's function and source (doc, test name, or "inferred: confirm").
5. Pick the strongest property kind: roundtrip or independent oracle first, then idempotence,
  invariant, and only then no-crash.
6. For stateful code, use a model-based property: random command sequences against the real object
  and a tiny model.
7. Oracle independence: expected values come from the rule, never from the function under test or
  its helpers.
8. Build constraints into generators (bounded integers, valid ranges); avoid generate-then-discard
  with assume/filter/preconditions.
9. Include named edges: zero, exact limit, empty, unicode, maximum.
10. Freeze each property: show rule plus code, record a hash in the report; later changes are
  reported as diffs with reasons.
11. Hunt with a fixed seed and about 1,000 runs per property, then commit a CI count of 25-100.
12. Read generator statistics to prove inputs reach the interesting region; keep discards under 10%.
13. Prove each passing property can fail by planting one mutant (flip <= to <, drop +1, return input
  unchanged), running only that property, then restoring the file exactly.
14. A still-green mutant means a vacuous property: strengthen it and repeat. A non-compiling mutant
  proves nothing.
15. Pin every shrunk counterexample as a strict expected-to-fail unit test named "suspected bug:
  input gives actual, rule says expected", plus replay data (seed/path/example).
16. Leave the property red and production code untouched; the user decides on fixes.
17. Count escape hatches: new assume/filter/skip markers, health-check suppressions, lowered run
  counts. None ships without explicit approval.
18. Any weakening claim (narrower generator, lower runs, edited frozen property) goes to a fresh
  judge agent, never judged in the author's context.
## Report
- Line 1: "N properties, M suspected bugs", library and runs per property.
- Table: rule, kind, hunt/CI runs, mutant record, result or shrunk counterexample.
- Escape-hatch count and approvals; frozen hashes; files changed.
- Blind spots: inputs generators rarely produce, unwritten rules, code behind I/O, literal
  comparisons no property hit.
## Hard rules
- Production code is read-only except the temporary, reverted mutant.
- A property no mutant breaks is not a test.
- Fixed seed, printed on failure; an unreplayable failure is a rumour.
- Generator ranges come from the rule, not today's code, or the bug is baked into the test.
## Gotchas
- Filters can silently drop 40% of inputs while passing; read statistics.
- Shrinking can move a failure to a different bug; rerun after pinning.
- Do not commit Hypothesis' local database; do commit proptest regression files.
## Success criteria
Every property has runs, statistics, a red-on-mutant record, and either passes or has a pinned
suspected-bug test; escape hatches are zero or approved.

## Source

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/property-testing/SKILL.md
(MIT). Verify tool versions against current upstream docs before running commands.
