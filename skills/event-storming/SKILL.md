---
name: event-storming
description: "Run or prepare EventStorming domain-discovery workshops: map domain events on a timeline, add commands, actors, policies and read models, hunt bounded contexts and aggregates, and turn sticky notes into a domain model. Use before drawing service boundaries or writing code in a poorly understood domain."
---

# Event Storming
EventStorming is a collaborative workshop format (Alberto Brandolini) for exploring complex business
domains before modelling. Its purpose is learning: surfacing disagreement and real boundaries, not
producing documentation.
## Choose the format
- Big Picture: broad exploration of a whole business line; bounded contexts start to emerge.
- Process Modelling: one end-to-end process with people, systems and decisions.
- Software Design: detailed command-aggregate-event grammar feeding tactical DDD.
Formats chain: Big Picture finds boundaries, Process Modelling explores a flow, Software Design
models the slice to build.
## Notation (community convention)
- Domain Event (orange): something relevant that happened, past tense: Order Placed, Payment
  Received. Events are the backbone.
- Command (blue): action or intent causing an event.
- Actor (yellow): person or system issuing the command.
- Policy (purple): reactive rule, "whenever X, then Y".
- Read Model (green): information a decision looks at.
- Aggregate (large yellow): cluster of commands and events with one consistency boundary.
- Hotspot (distinct colour): conflict, confusion, unknown; mark and keep moving.
## Workflow
1. Chaotic exploration: everyone adds domain events, no ordering, no debate.
2. Temporal ordering: arrange events left to right; find the business flow and parallel paths.
3. Add commands and actors causing each event.
4. Add policies and read models between events.
5. Identify aggregates by clustering commands/events around one state machine.
6. Discover bounded contexts where language, ownership or models change.
7. Capture hotspots as explicit questions with owners.
## Outputs
Domain event list, command list, aggregate cards with state machines, bounded-context map, context
relationships, ubiquitous-language glossary from words participants actually used, hotspot list.
Translate to design inputs: AsyncAPI schemas from events, aggregate classes, service-boundary
candidates, ADRs for hotspots.
## Facilitation rules
- Domain experts talk, developers ask; one person driving while experts watch invalidates the wall.
- Events in present/future tense or phrased as commands are rewritten on the spot.
- Keep moving past disagreements: hotspot it, do not stall the group.
- Async variant: written timeline for distributed teams, same notation, reviewed in rounds.
## Success criteria
A timeline the domain experts recognise, candidate boundaries with reasons, aggregates with state
machines, and hotspots owned as questions.

## Limits and handoffs
- State explicitly what this pass did not cover, so silence is never read as assurance.
- Hand off findings outside this skill's scope to the owning skill or team with evidence attached.
- Re-run after material changes to code, configuration or scope; stale results expire.
- Keep artefacts (reports, fixtures, baselines) versioned beside the code they describe.
- Record decisions and accepted risks with an owner and a review date.
- Prefer the smallest next step that reduces the largest named risk first.
- Escalate when evidence contradicts the plan instead of forcing the original approach.
- Close the loop by updating documentation that this work proved wrong or incomplete.

## Source

Adapted (text-only recovery, scripts omitted) from jh3ady/claude-plugins
plugins/domain-driven-design/skills/ddd-event-storming/SKILL.md. Verify tool versions against
current upstream docs before running commands.
