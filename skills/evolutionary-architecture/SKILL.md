---
name: evolutionary-architecture
description: "Design and maintain architectures that support guided, incremental change. Use for fitness functions, architecture testing, strangler fig migration, and protecting architectural characteristics as systems evolve. Not for greenfield architecture selection alone."
---

# Evolutionary Architecture
An evolutionary architecture supports guided, incremental change as a first principle across
multiple dimensions. Change is inevitable; build mechanisms to guide it safely instead of predicting
the future.
## Three pillars
1. Incremental change: small, reversible steps; each step leaves the system working and deployable.
2. Fitness functions: automated checks protecting architectural characteristics.
3. Appropriate coupling: boundaries chosen so change stays local.
## Fitness functions
Automated tests verifying architectural goals, like unit tests for architecture.
- Atomic: single component, unit-test phase, e.g. no package over 20 classes, domain layer imports
  no infrastructure.
- Holistic: whole system, integration phase, e.g. API p95 under 200 ms.
- Triggered: on commit/PR, e.g. no circular dependencies, migration safety checks.
Implement with the cheapest tool per stack: import-linter, dependency-cruiser, ArchUnit, custom
graph scripts, CI workflows that fail on violation.
## Architecture testing
Map each characteristic ("-ility") to a check and tool: performance to load thresholds, security to
scans of your own code, modularity to dependency rules, deployability to pipeline duration, data
integrity to migration reversibility tests.
Wire fitness checks into CI as a named job so failures read as architecture failures, not generic
test noise.
## Strangler fig migration
1. Put a facade/routing layer in front of the legacy system.
2. Build new functionality beside it; route one slice of traffic or one use case at a time.
3. Keep data synchronisation explicit: dual-write, change-data-capture, or read-through, with a
  named owner.
4. Compare old and new outputs on real traffic before cutting over each slice.
5. Shrink the legacy surface slice by slice until it can be switched off; deleting it is the final
  step, planned from day one.
## Workflow
1. Name the characteristics worth protecting for this system; five is plenty.
2. Write a fitness function per characteristic before the next big change.
3. Plan change as increments, each with its own fitness evidence.
4. Review coupling quarterly: where did change hurt, and which boundary would have contained it?
## Anti-patterns
- Big-bang rewrites justified by architecture purity.
- Fitness functions nobody owns; thresholds loosened silently to pass CI.
- Strangler facades that become permanent translation layers with no deletion plan.
## Success criteria
Change ships in increments, characteristics are protected by automated checks, and legacy surface
measurably shrinks over time.

## Worked example
- Characteristic protected: domain layer stays framework-free.
- Fitness function: import rules fail CI on framework imports in domain.
- Increment: extract one bounded context behind a facade.
- Strangler step: route read traffic to the new module, compare outputs.
- Legacy surface shrinks by one module per release.
- Threshold review quarterly with the architecture owner.

## Source

Adapted (text-only recovery, scripts omitted) from kinhluan/skills
.agent-skills/evolutionary-architecture/SKILL.md. Verify tool versions against current upstream docs
before running commands.
