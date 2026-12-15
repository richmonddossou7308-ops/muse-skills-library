# Chapter 6: Roles, Decision Rights and Alignment

## Purpose
How to make it clear who decides, who does, who is consulted, and how several functions work on the same definitions. Role lists come from vendor guides and practitioner accounts and are proposals; small teams combine roles but still need to know who decides what.

## 6.1 Responsibility matrix (RACI)
**Principle.** A RACI assigns each task four roles: Responsible does the work, Accountable answers for the result and approves it, Consulted gives input in a two-way exchange, Informed is kept updated one way. Every task needs at least one Responsible; keeping one Accountable per task avoids decision bottlenecks, although some frameworks do not require exactly one (the single-Accountable rule is a convention, not a standard).

**Moves.**
- Build it at the start of projects with several parties, or when tasks stall because no one owns the decision. Consult only the necessary experts and inform the rest afterwards; when everyone is consulted, decisions slow down (practitioner experience).
- Variants add roles (Support, Driver, Approver, Contributor; DACI and similar).
- Risk: several people accountable for the same task, a matrix so granular it cannot be used, or one left to age. Safe alternative: one Accountable per task, coarse-grained, updated.
- Map decision rights before a go-live: who approves field or rule changes, who owns data governance, who can escalate adoption problems.
- Name an owner for each responsibility of a launch (vision, product data, channels, customer voice, sales explanation, support, reporting).

**Evidence.** General. A RACI shows who does what, not how activities connect, so it is not a complete plan.

**Trade-off.** Clarity costs the effort of writing and updating it.

**Does not hold when.** Two people share all the work and talk daily; a sentence is enough.

## 6.2 One accountable person, every affected department has a voice
**Principle.** A cross-functional project needs one accountable person with the final say, while every department it affects has a voice. Deciding everything by consensus stalls the project: consult every affected team, then let one named person decide.

**Moves.**
- A sponsor approves the project and keeps it focused. Document which support tasks belong to the internal team and which to a vendor, with expected response times.
- The person who runs a shared system owns the process, the data, the configuration, the training and the reports, and is the reference point when something goes wrong; give the role a mandate, including the power to refuse fields and automations that no decision needs. The title is not defined consistently in open sources.
- A testing or experimentation programme can be centralised, decentralised or hybrid; start with a small core covering critical skills and a person who verifies tracking, then let teams run their own tests on shared infrastructure and a shared archive once the culture matures (role lists from vendor guides; which structure works best is not verified).
- A programme that touches marketing, product, engineering, data, finance, support and legal needs one programme owner and a lead per function, a decision on who approves changes, and shared objectives, because separate teams tend to optimise against each other. Programmes often stall after launch when nobody owns optimisation: name an owner who reviews outcome, cost and risk signals together and decides the next test.

**Evidence.** Platform-statement (governance guidance for the system-ownership points); practitioner for the rest; vendor guidance for the programme-ownership example.

**Trade-off.** A single decider can be wrong; consultation limits the damage.

**Does not hold when.** A decision is reversible and low-stakes: let the nearest competent person decide.

## 6.3 Shared language and handoffs
**Principle.** Alignment is a shared language, not a periodic meeting: teams need the same definitions of customer, stage and result. Handoffs between functions break when each uses different data and definitions.

**Moves.**
- Ask each function to write separately who the ideal customer is and why they choose you. If the answers diverge, the problem is alignment, not a channel.
- Agree in writing the definitions (for example qualified lead, accepted lead, closed deal) before a launch and check results against them weekly. Review the criteria on a schedule against actual results and feed final statuses back into spending decisions.
- Each handoff has an owner and written entry and exit criteria; each indicator is defined once. One shared sheet of definitions is usually enough for a very small team.
- Shared goals and joint meetings work only when incentives, data and responsibilities are shared too; otherwise coordination becomes a formality. Choose a few metrics the functions own together.
- Quote-to-cash and similar changes work when limits (such as discount ceilings) and approval paths are set in advance: approve automatically within the limit, involve finance only for exceptions, name owners, train with real cases, review each quarter, define one success indicator and a check date.

**Evidence.** General and practitioner. Sources disagree on how long full alignment takes (one says no extra budget, another says many months); both are consulting content. Claims that aligned companies grow faster were not verified and are not used. The quote-to-cash point rests on one forum thread.

**Trade-off.** Shared definitions limit local freedom to define success favourably.

**Does not hold when.** The functions serve different customers; align on handoffs only.

## 6.4 Role descriptions
**Principle.** A role description separates result metrics from activity metrics and is most accurate when written with the person who already does the job and checked against the system's data. Where the two disagree, one of them is wrong.

**Moves.** For each role set a measurable quarterly goal, controllable weekly activities and criteria for moving to the next role. Count what the receiving function accepts (qualified leads accepted by sales) rather than what is generated. Typical team roles: a revenue sponsor, an operations lead for priorities and roadmap, an analyst, an administrator for the system and data quality; smaller teams combine them.

**Evidence.** General; the role list comes from one vendor article.

**Trade-off.** Result-only measures pass market risk to the individual; activity-only measures reward motion (see ch02).

**Does not hold when.** A role is new and unprecedented: draft it, then revise after a quarter.

## 6.5 Procedures as an asset
**Principle.** A standard operating procedure makes a repeated task consistent and reduces interruptions to the people who know it. It becomes a company asset when someone owns it, it has a review date, and it is used and updated after each project.

**Moves.**
- Write procedures first for steps that repeat (kick-off, quote, delivery, review, billing), while doing the work, short enough to be read.
- One owner, one review date, one place for all of them; update after each project with what was learned. Re-check every few months.
- Have newcomers write their own checklist after hearing the assignment and review their work against it (one testimony from another sector). The idea that a documented set raises an agency's value is reasonable but unsourced.

**Evidence.** General and practitioner.

**Trade-off.** Upkeep time; stale procedures mislead.

**Does not hold when.** The process is still being invented; document after the second repetition.

## 6.6 Stakeholder mapping
**Principle.** A stakeholder is anyone who can influence or be influenced by the decisions or results of a project, inside or outside the organisation. Left off the list, they usually surface late, at a cost.

**Moves.**
- List everyone, including uncomfortable ones such as legal or support. Map by power (influence) and interest, and note what each risks losing; involve high-power, high-interest people closely, keep high-power, low-interest people well informed, and low-interest people informed.
- Keep a register with name, role, expectations, influence and preferred communication; the expectations column is where conflicts show first. Build it in three steps: a categorised list, prioritisation, a visual such as a table or grid; a third dimension, often attitude, can be added.
- Revisit at each major phase.

**Evidence.** General (a simple grid, not a validated model).

**Trade-off.** Mapping people by power can feel political; keep it factual.

**Does not hold when.** The group is a handful of known people: a conversation replaces the grid.

## 6.7 Values, incentives and sustainable programmes
**Principle.** A value is credible when written as observable behaviour and linked to real decisions; it is visible when it becomes a rule in a process.

**Moves.**
- Write for each value what people do when they practise it, and connect it to one recent decision ("feedback is direct" becomes "feedback on your work arrives within a week"). Three well-proven values beat eight generic ones: start from moments when a decision made the team proud or someone left because a value was not respected. Write the rule in the hiring or review process that enforces it (for example a scoring scale where "maybe" counts as no).
- Personal values are broad preferences that work as priorities, mattering most when two good options conflict; list about ten, reduce to three to five, write one observable behaviour for each, and record a case where you broke one. Teams judge values by what leaders do.
- A decision test from one company's culture document: would you fight hard to keep a team member who wants to leave? If not, act on the situation or the person early and cleanly. Heuristic only; employment rules (dated Italy/EU snapshot 2026-12-04: notice, grounds, consultation, protection of certain categories) are regulated, so verify the current text and involve a labour-law professional.
- A sustainable programme has one owner, a weekly rhythm, a measurable goal and a known cost; three followed consistently beat eight abandoned. Count weekly hours, who does them and what stops if they stop: a steady, modest cadence beats a spike followed by silence, and a programme that absorbs the founder's week is not sustainable if the founder also serves clients.

**Evidence.** General and practitioner; examples from single company documents or forums are not measured.

**Trade-off.** Credible values cost real decisions.

**Does not hold when.** The practice behind the value is absent in interviews: the value is not real.

## 6.8 Cross-cutting roles and shared documents
**Principle.** A cross-cutting role (for example a sustainability owner) is delivered when it is tied to leadership responsibility, budget and incentives, not left to one enthusiast. It needs a written mandate, a budget and a reporting line before it starts.

**Moves.**
- Clarify what the role decides, what it only advises on, how much budget it controls and whom it reports to; without these, reporting work grows and influence stays low. Place it high enough to influence product, purchasing and finance decisions; link executive objectives to incentives and put efficiency measures or supplier requirements into budget and purchasing rules. The role has no standard definition, so the mandate is written per organisation.
- For a shared document such as a business plan: one person coordinates and signs it, each section is written by whoever knows it best, and specialists check the financial and tax parts. Ask who will read it and for what purpose before assigning work: a bank reader weighs the financial check, an internal reader needs sections written by those who run them. The tax part is regulated (dated Italy/EU snapshot 2026-12-04): have it checked by a qualified accountant and verify the current text.

**Evidence.** General.

**Trade-off.** A strong mandate competes with existing owners.

**Does not hold when.** The organisation is tiny: one named person with a one-line mandate suffices.

## 6.9 Stakeholder analysis: refinements
A stakeholder analysis is a prioritised map, not a complete list, because a full list usually exceeds the time available: focus on the few who matter most and repeat it to follow changes in attitude. The power-interest grid is the most common structure, with a third dimension (often attitude) by colour or symbol; other classifications use power, legitimacy and urgency, or threat and cooperation potential, so choose the one that fits the decision. The quadrant-by-quadrant strategies were not verified in sources: check any such advice. For each person who matters, decide one action and one owner; the key question is who keeps the map updated and why, not which tool draws it. Risk: sharing a power grid with the people placed on it can offend them and mislead the team; safe alternative: keep it an internal planning tool with neutral labels. Evidence: general. Extends 6.6.

## Checklist
1. Every task has one Accountable.
2. One decider, all affected teams consulted.
3. Definitions written once, reviewed on a schedule.
4. Each handoff has an owner and entry/exit criteria.
5. Procedures have owner and review date.
6. Stakeholder register revisited each phase.

## Common mistakes
- RACI nobody updates; consensus decisions; different definitions per team; rewards on raw counts; values as adjectives.

## When NOT to apply
- Roles that carry legal liability (data protection officer, safety roles): dated Italy/EU snapshot 2026-12-04; verify the current text.

## Handoffs
- Metrics and incentives: [ch02](ch02-goals-okrs-and-measurement.md). Adoption: [ch07](ch07-leading-change-and-adoption.md). Hiring and capacity in small agencies: `small-agency-operations`.
