# Chapter 55: From Map to Prototype: What Each Artefact Answers, Fidelity and Learning from References

## Purpose
The order and purpose of the planning artefacts (flow, sitemap, wireframe, mock-up, prototype), how to pick fidelity, and how to study reference products without cloning them. Notation is in ch16, sprints and prototype cost in ch30, website build order in ch29, shop reference stores in ch49.7, prototype behaviour in ch47.4.

## 55.1 Each artefact answers a different question
**Principle.** Each design step answers a different question, so mixing them causes confusion.
**How it works.** Flow: which steps does the person take? Wireframe: what is on each screen and with what priority? Mock-up: what does it look like? Prototype: how does it behave? A mock-up is a static high-definition screen; a prototype adds behaviour such as links and transitions. A design-thinking cycle (empathise, define, ideate, prototype, test) can repeat or overlap and puts what people want first, then feasibility and viability; the logic is understand before drawing.
**Moves.**
- Build the flow from one goal: start and end points, intermediate steps written as actions rather than screens, decision branches, and what happens when something goes wrong; then translate each step into a screen or a state.
- Plan exits, undo and error protection in the flow, not at the end: for each step ask how the person goes back and what happens if they choose wrongly (ch16, ch32).
- Keep the questions apart in reviews: do not critique colour on a wireframe.
**Evidence.** general (artefact roles, flow construction); primary-source (exit, undo, error protection as a usability principle).
**Trade-off.** Separating the steps costs hand-offs; skipping them hides which question a comment answers.
**Does not hold when.** A tiny change needs only a sketch.

## 55.2 Sitemap first, style later
**Principle.** Plan pages and navigation before choosing colours, fonts and images, because structure decides what the layout must hold.
**How it works.** A sitemap or functional map lists the content and actions people need, groups them, sets a hierarchy and shows the links between pages before any screen is drawn. No single formal definition exists.
**Moves.**
- List content and user actions, group by affinity, set main sections and subsections, draw links between pages. Check the map: where does each task start and how many steps does it take?
- A personal site typically needs a handful of pages (home, about, services, portfolio, blog, contact); style only after the sitemap is agreed.
- Decide early what stays fixed (grid, spacing, colours, type) and what varies (each page's content); keep the fixed system in one place as shared styles. Deciding style first forces content into a shape chosen in advance.
- Order content blocks by priority before placing them in a wireframe; work in grey until a colleague understands the structure without explanation.
**Evidence.** general; practitioner (sequence).
**Trade-off.** A late style decision delays the first impressive screen.
**Does not hold when.** A brand system is fixed by contract; then the fixed part is already decided.

## 55.3 Fidelity: three dimensions and a feedback risk
**Principle.** Prototype fidelity has three dimensions: interactivity, look, and content with navigation. Choose it by what the test must teach.
**How it works.** Low fidelity is fast to make and change and makes participants less intimidated, so it suits early work, structure and free criticism. High fidelity responds realistically and suits response times, complete flows and visual detail, at the cost of build time. Test both levels, since testing only the final product can miss early problems. Wireframe fidelity follows the decision: low for navigation and structure (enough for a site of about five pages), medium for ordered layout, high for near-real clickable versions.
**Moves.**
- Start low and raise one dimension at a time; add type, images and clickable flows once the structure is settled.
- While the design is open use a neutral wireframe style so everyone sees a draft.
- Map flows and ideas first on a rough collaborative board and move to the precise design tool for the chosen direction; practitioners choose a rougher tool on purpose to avoid early fixation on detail, though some teams work directly in the design tool.
**Evidence.** primary-source (fidelity dimensions); practitioner (rough tools, polished mock-up effect).
**Trade-off.** A rough artefact invites feedback and persuades less.
**Risk.** Presenting a finished-looking mock-up too early discourages feedback. Safe alternative: a neutral draft style until the structure is agreed.
**Does not hold when.** Testing response time or visual detail; use high fidelity there.

## 55.4 Learning from reference products
**Principle.** Good interfaces are easier to design after studying proven references and understanding why they work, instead of starting blank or copying screens. What transfers is the sequence of a flow, not the pixel layout.
**How it works.** A flow shows time and effort that single screens cannot: number of steps, information requested and feedback after each action.
**Moves.**
- Pick three or four products in the same category and walk the complete first-use experience; write the sequence as a numbered list, note what stands out and why, then close the references and draw your own version.
- Choose one task (signing up, booking), follow it in three products and compare steps, questions asked before the goal and what the interface shows after each action; adapt the order to your own task.
- Decide consistency first: a spacing scale, a type scale, a few corner radii and a small colour set.
- Observe states on one item page (transitions, button states, image loading, save controls, alignment, shadows, radii). For each detail ask which error it prevents or which doubt it resolves, and imagine removing it. Do not attribute intentions without evidence, and analyse celebrated references with their critics in mind.
**Evidence.** general (method); practitioner (sequence transfers, one practitioner's view). Opinions on flow libraries are divided.
**Trade-off.** References speed learning and can anchor you to someone else's context.
**Risk.** Copying the look of one reference without its reasons yields a clone that does not fit your feature. Safe alternative: copy the logic, never assets or text.
**Does not hold when.** The reference serves a different audience or context of use (ch35).

## Checklist
- [ ] Each artefact reviewed against its own question.
- [ ] Flow includes failure paths, exits and undo.
- [ ] Sitemap agreed before style; fixed and variable parts separated.
- [ ] Fidelity chosen per test; neutral style while open.
- [ ] References studied as sequences, then closed.

## Connects To
ch16 (flows), ch29 (website process), ch30 (prototyping), ch47 (prototype behaviour), ch49 (references, homepage), ch52 (information architecture), ch56 (homepage details).
