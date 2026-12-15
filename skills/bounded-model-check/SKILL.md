---
name: bounded-model-check
description: "Check a small function against every input up to a bound with bounded model checking (Kani for Rust, CBMC/ESBMC for C/C++, CrossHair for Python, JBMC experimental for Java). Use to prove no panic, overflow or out-of-bounds on parsers, decoders and size/offset/money arithmetic. Go/TypeScript: no mature tool, route to property testing."
---

# Bounded Model Check
A bounded model checker asks a solver for any input, up to harness size bounds, that breaks an
assertion, bounds check or overflow check. FAILED gives a concrete input; VERIFIED holds only inside
the bound.
## Routing
| Language | Tool | Pass means |
|---|---|---|
| Rust | Kani | no failing input up to bounds |
| C/C++ | CBMC, ESBMC second opinion | same |
| Python | CrossHair | symbolic execution, no counterexample within time limit |
| Java/Kotlin | JBMC | experimental, partial library models |
| Go, TypeScript, others | none mature | stop and route to property testing |
Ask before installing anything outside the repo. Record the base commit first.
## Workflow
1. Pick at most 3 targets: untrusted-byte parsers/decoders, size/offset/index/money arithmetic,
  unsafe blocks, input-bounded loops. Skip I/O, async, threads, large state.
2. Run existing harnesses as-is; never change their assumptions, bounds or unwind. A vacuous
  existing harness is a finding.
3. Write each rule in plain words with its source; never derive a rule from the implementation, or
  it passes on the bug.
4. Freeze rules before running; headless, mark them "not approved by a human".
5. Every harness input is symbolic; a hardcoded value checks one case.
6. Every bound is a number with a reason comment, e.g. 1 length byte plus 7-byte maximum payload.
  Start slices at N <= 16 and argue why longer inputs take no new path.
7. Set unwind to the largest loop iteration count plus one, including loops inside library calls;
  keep unwinding checks on.
8. Every assumption is either a bound or a precondition citing where production enforces it;
  documented-but-unenforced assumptions become open questions; unstated ones are dropped.
9. Add one cover check per claimed branch/outcome plus "body reached", proving the harness actually
  ran.
10. Run one harness per call through a fail-closed verdict: FAILED, BOUND-TOO-LOW,
  VACUOUS/UNCOVERED, NO-COVER, TIMEOUT, UNKNOWN or VERIFIED.
11. Never report a tool summary line as a pass when covers are unreachable.
12. Prove each VERIFIED assertion can fail with one planted mutant it must catch, naming that
  assertion; restore the file afterwards.
13. Turn each counterexample into a plain unit test asserting the frozen rule, marked
  ignored/expected-fail so the normal suite stays green and the bug reproduces on demand.
14. Audit escape hatches: added assumptions, stubs, lowered bounds, switched-off checks. Any
  weakening after a non-VERIFIED verdict needs a fresh judge and user approval.
## Report
One line per harness: name, verdict, runtime. Then rule, bounds with reasons, assumptions with
enforcement points, covers reached, mutant or counterexample, regression test name, open questions,
and what the check cannot see.
## Hard rules
- Production code is read-only; harnesses and tests are additions. Never fix the bug here.
- No check switched off to obtain a pass.
- A correct function is a valid result; never weaken a rule to manufacture a finding.
## Blind spots
Inputs beyond the bound, uncalled code and stubs, unenforced caller assumptions, concurrency, I/O,
timing, and business rules nobody wrote.
## Success criteria
Each harness has a fail-closed verdict, covers reached, a caught mutant per verified assertion, and
a reproducing test per counterexample.

## Source

Adapted (text-only recovery, scripts omitted) from dmoka/skills skills/bounded-model-check/SKILL.md
(MIT). Verify tool versions against current upstream docs before running commands.
