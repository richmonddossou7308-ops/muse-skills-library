# Chapter 47: Design-File Layout Logic and Prototype Behaviour

## Purpose
A design file is a model of the built interface, so it should resize, grow and change state the way the code will. This chapter states tool-independent principles for containers, layout rules, components and prototypes; where a feature name differs between tools the principle still holds. Foundations and tokens are in ch46; handoff hygiene is in ch40; prototype fidelity is in ch30.

## 47.1 Containers with rules, groups for collecting
**Principle.** Use containers that have their own size and layout rules for screens and for any box that must behave intelligently; use plain groups only to collect objects.
**How it works.** A layout container sets direction, wrapping, padding and gap, and its children follow (a flexbox-style model). A group has no layout role.
**Moves.**
- Make each screen a sized container and nest the content in containers with layout rules.
- A child set to fill its parent requires that parent to have a defined size on that axis; a parent that sizes itself to its children cannot also give them fill on that axis.
- Use constraints for elements outside the flow (a button anchored to a corner) and layout rules for elements inside containers that grow or shrink.
- Place overlay elements such as badges outside the normal flow so they do not move their siblings.
**Evidence.** platform-statement (container behaviour); principle holds across tools that offer both kinds of container.
**Trade-off.** Layout rules take longer to set up than dragging objects, and pay back when content changes.
**Does not hold when.** A static illustration or one-off composition is not meant to adapt.

## 47.2 A layout is robust only if it survives change
**Principle.** Test a layout by changing it, not by looking at it.
**Moves.**
- Resize it, add very long content, and remove elements; fix what breaks.
- Build responsive layouts from the smallest block upward, let it grow with fill, check by resizing, and draw a separate variant only where the structure really changes.
- Reusable components should be built from layout rules and style references so they adapt to content and theme changes.
**Evidence.** practitioner.
**Trade-off.** Testing with extreme content shows ugly cases the brief did not mention.
**Does not hold when.** Content is fixed by contract and cannot vary.

## 47.3 Components, instances and variants
**Principle.** A main component defines the structure; instances inherit its updates while keeping their own local changes. A copy that looks like a component but does not update is a detached copy, not an instance.
**How it works.** Variants and component properties replace a separate component for each combination of state and size. Variables hold single raw values; styles group several values (a text style, an effect); the two do different jobs and are often combined. Name tokens by role, not by colour (ch46).
**Moves.**
- Put one state-and-size family into one component with properties.
- Avoid detaching instances; if a local change keeps recurring, add a property to the main component.
- Keep interaction logic at component level through connected variants, so behaviour is consistent in every instance and screens are not duplicated.
**Evidence.** platform-statement (propagation mechanics are tool-specific).
**Trade-off.** Changes to a main component propagate everywhere; edit with care (ch46.6).
**Does not hold when.** The tool lacks these features or the plan limits shared libraries; check current terms.

## 47.4 Prototypes show paths, not behaviour
**Principle.** A prototype shows the path through screens, not the real behaviour of components. An interactive link is defined by a trigger, an action and a transition, and it points to a top-level screen.
**How it works.** Automatic transitions between two screens match layers by name, position and hierarchy, so renaming layers breaks the match.
**Moves.**
- Name layers consistently when relying on automatic transitions.
- Test the prototype with realistic tasks, observed, with people who did not design it; a qualitative study of one user group usually needs about five participants (ch08).
- Write down what each component does, since the prototype alone will not say it.
**Evidence.** platform-statement (links and transitions); practitioner (task-based test, five participants as a heuristic).
**Trade-off.** Detailed prototypes cost time; match fidelity to the test (ch30).
**Does not hold when.** The question is about behaviour the prototype cannot simulate; test the build instead.

## Checklist
- [ ] Screens are sized containers; groups only collect.
- [ ] Fill used only under a parent with a defined size.
- [ ] Layout tested by resizing, long content and removal.
- [ ] One component with properties; no detached copies.
- [ ] Prototype tested on real tasks by people outside the team.

## Connects To
ch17 (consistency, auto layout), ch30 (prototyping), ch33 (matrix), ch40 (handoff), ch46 (tokens, versioning).
