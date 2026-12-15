# Chapter 11: Plan First, and Prompting AI App Builders

## Core Idea
Two habits repeat across tools: **agree a written plan before anything is changed**, and **describe screens and rules in the vocabulary of the product** (components, states, roles, limits) rather than as vague wishes. The first applies to any coding agent that touches several files. The second applies most to AI app builders, which generate whole interfaces and small applications from prompts. Both move the cheapest correction to the earliest point.

Facts vs positions: that a plan costs far fewer tokens than a wrong run and that a generated screen has states the prompt did not mention are mechanics. Thresholds ("more than a few files"), skeleton layouts and the ideal stage order are practitioner or single-platform guidance; treat them as starting points and re-test. Mode names, shortcuts and builder features change often and are left out on purpose.

## 1. Plan Before Edit
**Principle.** A short written plan is the cheapest place to catch a wrong direction; a diff across many files is the most expensive.

**How it works.** In a plan mode (the name differs between tools) the agent explores the project and proposes a plan without changing code until the plan is approved. The plan is a reviewable artifact: files to touch, order, risks, open questions. It complements the plan-as-a-file pattern of ch07 section 5 and the design conversation of ch02 section 1: those happen earlier or inside the loop, this one is a gate right before the first edit.

**Moves.**
- Use a plan step when a task spans more than a few files, touches shared structure, or a wrong direction would cost rework. For a one-line fix skip it.
- Ask for the plan **and for questions** before any code; agents rarely ask unprompted (ch01 section 4).
- Read the plan against your spec: does it respect the non-goals and the constraints of ch02 section 2? Edit it, then approve. Reject plans that touch files outside the stated scope.
- Keep the approved plan in a file and tick steps; it becomes the progress document of ch06 section 2 and the handoff material of ch09 section 3.
- Ask narrow questions during the task. A vague request ("improve this project") makes the tool scan everything, which costs tokens and attention; name the file, the function or the behaviour.

**Evidence.** platform-statement (a plan mode that explores without editing until approval is described by platform documentation as most useful on complex tasks); practitioner (the "more than a few files" threshold is unmeasured opinion).

**Trade-off.** An extra round trip and a plan that can look more certain than it is. The saving shows up as fewer wrong runs and less re-reading.

**Does not hold when.** The task is small and reversible, or the plan merely restates the request. A plan the reviewer cannot judge (unfamiliar domain) gives false comfort: add observability and tests (ch02 section 4, ch03).

## 2. Prompting an AI App Builder in Stages
**Principle.** Prompt a builder the way you would brief a small team: product and purpose first, then the screen, then one component at a time.

**How it works.** A builder turns text into a working interface. The more the prompt names (what the product is, who uses it, the one key action of the screen, the layout order from top to bottom), the less the tool fills with defaults. Whole-page prompts hide layout and logic errors inside a large result.

**Moves.**
1. **Plan first.** State the product, the audience, the purpose of the screen and the single key action; map the user path; choose a visual direction in descriptive words. Ask the tool to ask clarifying questions before it writes anything.
2. **Build by components**, not whole pages: hero, feature grid, pricing table, form. Name each element (card, badge, modal, toggle, field, button) instead of writing "a section".
3. **Use real content.** Real headlines and specific button and field labels reveal overflow, wrapping and hierarchy problems that placeholder text hides.
4. **Give style keywords** and the layout order from top to bottom; end with an explicit limit ("change only this section; keep the header and footer").
5. **Look before you build** (ch09 section 5, show before building): a text sketch, then a mockup or preview, then the next component.

**Evidence.** platform-statement (structure taken from a builder's own prompting guidance; no common standard exists).

**Trade-off.** More prompts, each small and checkable; the first result looks less impressive than a one-shot page but is easier to correct.

**Does not hold when.** The result is a throwaway prototype where nobody will maintain the code (ch01 mode 3); then a looser prompt is acceptable. The component list does not replace product design: what to build remains a human decision (ch01 section 1; `ux-ui-expert` for flows and hierarchy).

## 3. Describe the States, Not Only the Screen
**Principle.** A generated screen is incomplete until its empty, loading and error states are described, for signed-in and signed-out visitors.

**How it works.** The default output shows the happy path with data present. Everything else is invented by the tool or missing. Dynamic elements (lists, counters, forms, saved items) each have at least three states plus an access state.

**Moves.**
- Ask the assistant to write **one prompt per screen** and, for every dynamic element, to list the empty, loading and error states and what a signed-in and a signed-out user sees.
- Add failure behaviour that users meet: a rejected form, a lost connection, an item that no longer exists.
- Check each state in the preview by forcing it (no data, slow response, error) rather than assuming it.

**Evidence.** platform-statement (one builder's prompting documentation).

**Trade-off.** Longer prompts and more screens to review; fewer broken-looking moments after release.

**Does not hold when.** The element is static content. The state list does not decide who may see what: access rules belong in the requirements document (section 4) and are enforced by the backend, not by hiding a button (ch06 section 7).

## 4. A Short Requirements Document
**Principle.** A product requirements document states what to build, for whom and under which rules; the prompts then refer to it instead of repeating it.

**How it works.** A one-to-two page skeleton is enough for a first version. It plays the role of the spec in ch02 section 2 for builders that have no repository history yet.

**Moves.** Cover, in this order: overview (what it is and what it is not, with the non-goals of ch04); users and roles; core data (the main entities and how they relate); rules on who sees and changes what; design guidelines; architecture rules; domain terms; external references. Example for a small contact-management tool: what it manages, the roles, the core tables (contacts, companies, deals, notes, tasks), the access rules, the design direction, and a glossary that separates terms such as lead and customer so the tool does not merge them.

**Evidence.** platform-statement (skeleton from one builder's documentation example; no official template is published).

**Trade-off.** Writing time before the first screen; fewer contradictions between screens later.

**Does not hold when.** The document is never updated: a stale requirements file misleads the tool as much as no file. Change it when a decision changes (ch09 section 6 on memory and instruction files).

## 5. Iterate in Small, Bounded Steps
**Principle.** One significant change per prompt, checked in the preview, with the style and direction stored in project instructions so every later prompt stays consistent.

**How it works.** Unbounded changes let the tool rewrite working parts. Stored instructions (style words, spacing rules, naming, non-goals) travel with every prompt, as the instructions file does in ch02 section 2.

**Moves.**
- Say **what to change, where, and what to leave intact**. Avoid "improve this", whole-page prompts and placeholder text.
- Check the preview after each step; before a risky redesign, save or duplicate the working version so you can go back.
- Keep style and direction in the project's instructions rather than repeating them in each prompt.
- **Risk**: an unbounded change that breaks working parts. **Safe alternative**: name the component to change and the parts to keep, and review the result before the next prompt.

**Evidence.** platform-statement (same platform documentation as section 2).

**Trade-off.** Slower than a single big prompt; far easier to find which step introduced a problem (bisect by prompt).

**Does not hold when.** The tool has no preview or version history; then take your own snapshots (ch09 section 3 on separate working copies).

## Common Mistakes
- Approving a plan without reading the file list.
- Whole-page prompts with placeholder text.
- Describing only the happy path of a screen.
- Treating the requirements document as a one-off.
- Letting a prompt change "everything" when one component needs a fix.

## Checklist
- [ ] Multi-file task: plan read, edited and approved before the first edit?
- [ ] Questions requested before code; scope of files stated?
- [ ] Builder prompt names product, audience, key action and layout order?
- [ ] Components built one at a time with real text?
- [ ] Empty, loading and error states and signed-in/signed-out views written down?
- [ ] Requirements document with roles, data, access rules and glossary?
- [ ] Each prompt changes one thing and names what stays untouched?

## Connects To
- ch02 (spec, loop, instructions file), ch04 (non-goals), ch07 section 5 (plan as an artifact), ch09 (sessions, handoff, environment).
- `ux-ui-expert` for flows, hierarchy and microcopy; `workshop-facilitation` to agree the requirements with stakeholders; `ai-prompting-and-agents-practice` for prompting habits outside software work.
