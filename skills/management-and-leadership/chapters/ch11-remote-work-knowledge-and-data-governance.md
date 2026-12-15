# Chapter 11: Remote Work, Knowledge and Data Governance

## Purpose
How to run a team whose members are not in one room, how to keep what the team knows in one findable place, and how to treat data as a management matter (strategy, roles, quality) rather than a tool purchase. Most material is general or practitioner; the data-strategy definitions come from public guidance and platform statements. Employment and data-protection points are a dated Italy/EU snapshot (2026-12-04): theory only, verify the current text. No health or wellbeing content.

## 11.1 Remote and flexible work: organisation matters more than location
**Principle.** The effects of remote work depend mainly on how it is organised, not on location alone. Evaluation based on visibility (who is seen at the office) can disadvantage people who work away from it. Real flexibility means deciding where and when the work is done, not being reachable at all times.

**How it works.** Agree results and deliverables explicitly and judge those, not hours or presence. Treat constant availability as a cost to be designed out. Fixed working hours, a defined place to work and planned contact with colleagues keep the arrangement workable.

**Moves.**
- Define in advance how results are judged; do not assess remote workers by presence.
- Without body language, compensate: ask open questions to read the other person; for sensitive topics use voice or video, then send a short written summary; under time pressure discuss only one or two points and move the rest to a debrief.
- In a mixed or distributed team, write down the key points of a criticism rather than leaving them to be read between the lines (directness norms differ by culture; check each person's preference instead of relying on country stereotypes).
- When redesigning a role, distinguish job enrichment (more autonomy, authority and control over how work is done) from job expansion (more tasks only). Introduce enrichment with preparation and support; with a heavy workload it feels like overload.

**Evidence.** General. Based on secondary summaries of studies; productivity results cited point in both directions and vary by sample and sector. The cultural-directness point comes from a second-hand summary: practitioner.

**Trade-off.** Judging results needs clear deliverables up front, which costs planning effort.

**Does not hold when.** The work must happen in one place or at one time (shared equipment, live service): then agree the fixed part explicitly.

**Regulated aspects.** Remote arrangements, working time, equipment, expense rules and any monitoring of employees are governed by employment and data-protection rules (dated Italy/EU snapshot 2026-12-04; agreements and notices are typically required and differ by contract). Verify the current text and involve a labour-law professional.

## 11.2 A shared knowledge base with one source of truth
**Principle.** A distributed team needs a shared knowledge base that people update, with standard templates for recurring records such as meeting notes. Keep one source of truth for each kind of record, linked to related records, and let people see the same data through different views.

**How it works.** One table for projects, one for tasks linked to projects, one for meeting notes, and a wiki for working rules. The same task list can serve as a status board, a deadline calendar or a table filtered by person: change the view, not the data.

**Moves.**
- Use one standard page layout for meeting notes; use mentions and comments for collaboration.
- Write every record so that the next reader can act without a follow-up question: state the decision, the owner, the next step and the date in the record itself, and link the context instead of repeating it.
- Keep the space current: an outdated base is worse than none. Give it an owner and a review date (see procedures, ch06).

**Evidence.** Platform-statement for the template and database recommendations (tool features change; the principle does not); general for the rest.

**Trade-off.** Writing records costs time now and saves questions later.

**Does not hold when.** The team is two or three people in daily contact; a shared note is enough.

## 11.3 Data culture: people before tools
**Principle.** In data work, people, processes and culture are usually a bigger obstacle than technology. A data mindset changes through visible leadership commitment, judged by actions and investment rather than speeches.

**How it works.** Diagnose the blocker before buying tools: ask whether people, processes or culture hold back the use of data. A simple sign of data culture is what happens when a number does not add up: if someone owns the source and can correct it there, data is being managed; if the figure is fixed by hand every month, it is not.

**Moves.**
- When a figure is wrong, trace it to its source, fix it there, and check whether the same error can recur. Treat recurring manual fixes as a warning sign.
- Start with simple initiatives tied to precise business questions that give quick results; support adoption with a central catalogue and self-service access.
- Update the data strategy regularly (public guidance suggests yearly) with a road map from the current state to the desired one.

**Evidence.** Primary-source: a single 2020 executive survey reported culture, people and processes, not technology, as the main obstacle, and only about a quarter of respondents saying they had built a real data culture; later editions were seen only in secondary summaries. The manual-fix diagnostic is general, not a published study.

**Trade-off.** Cultural work is slow and hard to show on a dashboard.

**Does not hold when.** The data is genuinely unavailable or broken at the technical level; then fix the system first.

## 11.4 What a data strategy is, and is not
**Principle.** A data strategy describes how an organisation manages its data to support its business strategy. It serves the business strategy, not the reverse: business objectives decide which data is needed. It is not a technology plan, not just a data warehouse, not just governance rules and not something IT can solve alone.

**How it works.** Strategy is the choice of which objectives to serve and what to give up (see ch01); buying a cloud platform, opening a data lake or launching a dashboard are tactics. A document that lists only projects, an IT budget or dashboards is an implementation plan. Public definitions use different words but converge on three points: a plan linked to objectives, clear responsibilities, and measurement of results. No content list is canonical.

**Moves.**
- Check the document for named business objectives and named owners; if missing, rewrite it around decisions and results first.
- Test each data tactic with one question: which goals do we serve with data, and what do we give up?
- Check the plan answers why (objectives), who (responsible people) and how (people, processes, technology); a missing pillar means missing purpose, ownership or capacity.
- Work in this order: business goals and specific use cases; technical and human obstacles; road map with timelines and metrics; governance controls on quality, privacy, security and compliance; small visible wins; scale with reports and training.
- Strategy works at three levels: corporate, business and functional. A data strategy usually sits at the functional level, so anchor it upward: align it with the business strategy and give it a senior sponsor.
- Start with a meeting between leaders and business-unit heads to identify objectives, then select use cases; review progress against business milestones, such as impact on revenue, at regular intervals.
- To explain it to a non-technical executive: the plan states which decisions and results the organisation wants from data, who is responsible for what, and with which rules and tools.
- Retrospective on a failed initiative: which business objective was missed, which data would have helped, who was responsible, where the chain broke (collection, quality, access or use); mark the first missing item as the likely weak point.

**Evidence.** Platform-statement and primary-source (public government and vendor guidance; the sources list different components, so this order is one reasonable sequence, not the only one). General for the three-level taxonomy and the why/who/how check, which are syntheses.

**Trade-off.** A strategy anchored in business goals may leave attractive technical projects unfunded.

**Does not hold when.** The organisation is too small for a function-level strategy: a short written list of decisions that need data and who owns each is enough.

## 11.5 Data governance: decisions, roles and quality
**Principle.** Data governance is the system of guidelines, policies, standards, procedures and practices that decides how data is created, managed and reused. Governance (the decisions and who takes them) is separate from management (carrying them out). A general reference lists five components: data principles, quality, metadata, access and lifecycle.

**How it works.** Name who decides on each component and who executes the decision, and assign the decision before writing the procedure. Typical roles are a chief data officer, a data protection officer, a data steward (who translates business needs into technical specifications) and line managers; role names vary and the list is not exhaustive. Quality dimensions include accuracy, completeness, consistency, timeliness, validity and uniqueness.

**Moves.**
- Assign a data steward to each data area and set checks and audits on each quality dimension.
- Rules and objectives need a way to be monitored, or they stay on paper; governance without business goals stalls.

**Evidence.** General (structure from a general reference that itself asks for more sources) and platform-statement for roles and dimensions; verify details against primary sources.

**Trade-off.** Governance adds approval steps and slows self-service.

**Does not hold when.** The data is small and held by one person: a written note of where it lives and who may touch it is the whole system.

**Regulated aspects.** Personal data, retention periods, access rights and the role of a data protection officer are governed by data-protection law (dated Italy/EU snapshot 2026-12-04). This chapter gives management theory only: verify the current text and involve a qualified professional.

## 11.6 Choosing feedback and performance tools by function
**Principle.** Choose tools by function, not by product: one-to-one notes, goals, continuous feedback, structured reviews, multi-source feedback and engagement surveys.

**Moves.**
- Build a simple map: one column per function, one for the tool already in use, one for the gap. If a gap does not hurt, buy nothing.
- Check team adoption, integration with existing tools, data privacy and cost per person. A small team can use a shared document for one-to-one notes and a form for surveys.
- Before any peer-feedback ritual, state its purpose, frequency and use of data, with few qualities and one recent example per comment; without it people read it as surveillance (see ch04, 4.10).

**Evidence.** Practitioner.

**Trade-off.** Fewer tools means less data and less automation.

**Does not hold when.** A regulator or contract prescribes the process.

**Regulated aspects.** Employee personal data needs a legal basis and an information notice; evaluation and monitoring tools may need agreements (dated Italy/EU snapshot 2026-12-04). Verify the current text; not legal advice.

## Checklist
1. Results and deliverables agreed; remote staff judged on them, not presence.
2. One source of truth per record type, with owner and review date; records readable without follow-up.
3. Blocker diagnosed (people, process, culture, tool) before buying.
4. Data strategy names objectives and owners; tactics tested against "what do we give up?".
5. Each governance component has a decider and an executor.
6. Tool map by function before any purchase.

## Common mistakes
- Judging remote staff by visibility; expanding a role and calling it enrichment; an unmaintained wiki; a "data strategy" that is a tool list; manual monthly fixes accepted as normal; governance rules with no owner.

## When NOT to apply
- Legal, labour or data-protection decisions: dated Italy/EU snapshot 2026-12-04; verify the current text and involve a professional.

## Handoffs
- Strategy as choice: [ch01](ch01-management-leadership-and-strategy.md). Roles and procedures: [ch06](ch06-roles-decision-rights-and-alignment.md). Feedback and listening: [ch04](ch04-feedback-listening-and-difficult-conversations.md). Adopting tools: [ch07](ch07-leading-change-and-adoption.md). Software team practice: `software-engineering-practice`.
