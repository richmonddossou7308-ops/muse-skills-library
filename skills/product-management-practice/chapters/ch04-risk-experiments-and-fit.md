# Chapter 4: Risk, Minimum Versions, Hypotheses and Product-Market Fit

## Purpose
Plans fail from assumptions nobody tested. This chapter covers how to surface risks early, plan for them, test the cheapest version of a bet, and read evidence of fit. Part 2 extends it with the minimum viable product, validation before release and launch criteria. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 4.1 Premortem
- **Principle**: Imagine the product has already failed and ask why. "Why did it fail?" produces more specific risks than "what could go wrong?".
- **How it works**: Each person writes reasons the project failed; collect them; go through technical, market, social and regulatory risk families; choose three to five failures with the highest probability and impact; give each an owner, a checkpoint and a concrete action due within a month. One practitioner times the exercise at twenty to thirty minutes.
- **Moves**: A risk named in a premortem is handled only if some requirement prevents it. For each reason ask which requirement prevents it; if none, record a gap (ch03).
- **Evidence**: practitioner.
- **Trade-off**: Cheap and fast, but only as good as the people in the room; the time box is one method's choice.
- **Does not hold when**: Used alone: real users or experts should check the findings.

## 4.2 Contingency, stop criterion and rollback
- **Principle**: Every major risk needs a fallback, an early-warning signal and an owner. A plan needs a stop criterion and, if the product replaces something existing, a rollback.
- **How it works**: From the premortem, write for each main risk the fallback, the signal that triggers it, and who acts. Define the condition under which the team stops and reassesses, and what restores the previous state.
- **Moves**: Write the stop criterion before starting, when no one is invested.
- **Evidence**: general.
- **Trade-off**: Contingencies cost planning time and can breed pessimism.
- **Does not hold when**: The work is trivially reversible.

## 4.3 Minimum version and behavioural signals
- **Principle**: A minimum version makes a hypothesis testable at low cost. The best early signal is a behaviour (a sign-up, a click on the price), not a stated opinion.
- **How it works**: Build the smallest thing that can produce a behavioural signal: a short demo video, a two-page landing with a pricing page, a sign-up form. Measure the action, not the praise.
- **Moves**: State the action that counts before building.
- **Evidence**: practitioner.
- **Trade-off**: A fake door measures interest, not real use or revenue.
- **Does not hold when**: Never use such a page to mislead; say honestly when something is "coming soon".

## 4.4 Roadmap items as testable hypotheses
- **Principle**: An item should be an explicit hypothesis about a problem, a change, the users affected and the expected result. Test the riskiest assumption before investing in a full initiative.
- **How it works**: Template: "We believe that [change] for [users] will solve their [problem] and help us reach [result]". Make the impact measurable: "time researchers spend on the site" is testable, "engagement" is not. Start from the uncertainties, reduce ideas to the most impactful, involve stakeholders, test (A/B or multivariate test, prototype, landing page, a few interviews), then decide.
- **Moves**: If the hypothesis is supported, extend it and keep testing; if not, do not release it: learn and rewrite the hypothesis.
- **Evidence**: practitioner.
- **Trade-off**: Small tests cost far less than building but give weaker evidence than real use.
- **Does not hold when**: Traffic or sample is too small for the chosen test; use interviews or a prototype instead.

## 4.5 Product-market fit signals
- **Principle**: A pivot or roadmap choice should rest on evidence. Product/market fit means the product serves a good market; a strong team cannot save a weak one. (Part 2 adds the practitioner test and its threshold from other sources.)
- **How it works**: One signal is a survey asking recent users how disappointed they would be if they could no longer use the product; a share around 40% answering "very disappointed" is a commonly cited sign of fit (practitioner heuristic from a survey of nearly 100 startups, reported in a secondary write-up; not a threshold). Filter respondents to the right users before reading the share, since the filter can change it markedly.
- **Moves**: Split the roadmap in two: double down on what loyal users love, and remove blockers that keep others away, ordered by cost and impact.
- **Evidence**: practitioner.
- **Trade-off**: A survey is quick but measures stated feelings; read it with usage data.
- **Does not hold when**: The user base is tiny or unrepresentative.

## 4.6 The four big risks
- **Principle**: A product team manages four risks: value (will they use or buy it), usability (can they understand it), feasibility (can we build it with our time, skills and technology) and business viability (does it work across go-to-market, contracts, compliance, monetisation and brand).
- **How it works**: A common split gives the product manager value and viability, the designer usability and the lead engineer feasibility; solution decisions are made together.
- **Moves**: Check every solution against all four before committing engineers; test the riskiest assumption of each with the cheapest experiment. Viability is the one most often neglected.
- **Evidence**: primary-source (publisher framing).
- **Trade-off**: Four checks add upfront time but avoid late surprises.
- **Does not hold when**: The ownership split is one publisher's framing and varies by company.

## 4.7 Minimum viable product
- **Principle**: A minimum viable product is the smallest version that gives first users something usable and returns feedback, so that important investments are tested before they are made; its purpose is the most validated learning for the least effort. "Minimum" does not mean "poor".
- **How it works**: Choose the question first (will they pay, will they come back), then build the cheapest form that answers it: a sketch, a video, a manual service or a minimal site. Sell before polishing: put a priced offer in front of people, deliver by hand what is not yet automated, automate only the steps that repeat once demand is proven. In a first release keep only the functions without which the customer cannot reach the main result: list candidates, keep those needed for the core task, and ask of each "if I remove it, is the main task still done well?". The rest goes lower in the backlog (an ordered list, refined and reordered as you learn, with one clear goal to measure progress; ranking labels such as must, should, could, not now are conventional, ch06). Do not make the first release a partial version of many features; it should do its one job well, complete enough to justify switching if customers already use software for the job.
- **Moves**: No-code tools test demand at three levels of evidence: a landing page with one call to action measures interest, not willingness to pay; a clickable prototype of two or three screens tested with a small target group checks understanding and usability, not return use; a micro-MVP with one real function shows behaviour. Pick the level by the question. Build the MVP roadmap around what you need to learn: one database of hypotheses (hypothesis, measure, threshold, status, priority), a board by status, and each piece of feedback linked to the hypothesis it tests. Where points or rewards are used, give them only for actions that matter (sign-up, completing a step, inviting someone), with one clear reward and a milestone reachable in a few weeks; if they do not change behaviour, drop them.
- **Evidence**: general; practitioner for the "complete enough" view (an opinion essay, practitioners disagree) and the points rule of thumb.
- **Trade-off**: Too early can damage reputation and a product below the expected standard can lose to better entrants; an unprotected idea can be copied, so test with protections in place.
- **Does not hold when**: "Minimum" is a judgement, not a formula. No-code shows whether someone wants the product, not whether it can be built and run sustainably (feasibility risk). Tool features should be checked before relying on them; a schedule in an example is not a rule.

## 4.8 Problem framing: from discovery to small tests
- **Principle**: The most common error is starting from a proposed feature instead of the user's problem. In feature-based teams the roadmap is already a list of solutions, leaving little room for discovery; in product teams the team is given a problem to solve. Discovery is uncertain and creative; its aim is the right solution found quickly and cheaply before engineers are committed.
- **How it works**: The four-phase double diamond (Discover, Define, Develop, Deliver) has a problem space then a solution space, each opening then narrowing; it is orientation, not a straight line, and deeper problems send you back. Discover: spend time with the people involved (interviews, field observation, usage data, support tickets) and ask for specific stories ("the last time you did this, what happened?"). Define: group observations into themes (an affinity map: individual notes in limited time, team groups them, vote on clusters), and write a problem statement naming who has the problem, what they lack and why you know it; prefer one narrow, proven problem over a vague vast one. Develop: generate many options, tied to an opportunity (ch05, 5.7), written silently and alone first, then shared and voted so the most senior voice does not dominate; give each idea an experiment. Deliver: test small, drop failures, improve what works.
- **Moves**: Point-of-view statement = user, need, insight: the need is a verb, not a feature, and the statement names no solution ("a user needs to ... in order to ..."); the need should come from research. Then write five to ten "how might we (action) for (user) so that (result)" questions, narrow enough to focus and broad enough to leave room. When someone proposes a feature ask which problem it solves, for whom, and how you know; if you cannot answer, it is a hypothesis, not a requirement: state it as one and test value first. Test the riskiest assumptions: a clickable prototype shown to a few people for comprehension, then a limited real version for actual use. Cadence: start once three or four story-based interviews are done, keep interviewing weekly, review the opportunity map every three or four interviews, compare at least three solutions per opportunity; discovery works on the next one or two sprints while the team delivers the current one.
- **Evidence**: primary-source (model, formulas); practitioner (cadence, silent writing, discovery habit); general (grouping tools).
- **Trade-off**: Weekly discovery costs time every week but avoids locked decisions made on one early study.
- **Does not hold when**: Writing the need as a solution ("a comparison table") or describing a generic user defeats the statement; state the underlying need for a specific user. Cadence figures are one practitioner's, adjust to capacity. The divergent/convergent reading is a classic interpretation.

## 4.9 Design sprint
- **Principle**: A design sprint answers a critical business question through a realistic prototype and customer tests within one week, before costly resources are committed. The name covers several formats, so say which one you run.
- **How it works**: Original five-day shape: Monday goal, problem map and an ambitious but achievable target; Tuesday solo sketching; Wednesday critique, decision and storyboard; Thursday a prototype realistic only in what the customer sees; Friday a handful of customers use it while observed. A team of about four to seven with complementary roles (facilitator, designer, decision-maker, product lead, technical person, business-function member) keeps decisions from being postponed.
- **Moves**: Before day one fix the challenge, team, time and space, a one-sentence question answerable yes, no or maybe, and which results mean continue, change or stop. Gather what is known about customers, competitors and alternatives, and the constraints. Start finding test customers early and confirm availability for the whole week. Shortened versions: list what is removed and the risk accepted.
- **Evidence**: general.
- **Trade-off**: One week is fast but answers a value question for a few people.
- **Does not hold when**: It does not prove that a market will pay. Without a decision-maker or real customers, no format helps. Without a fixed criterion each person reads the results they prefer.

## 4.10 Value proposition and fit between offer and need
- **Principle**: A value proposition is written for each segment, because segments may need different promises: for whom, which problem, why better than the alternatives. Value can be price, performance, convenience or experience. A claim that cannot be checked is a weak promise.
- **How it works**: The value proposition canvas matches one segment to an offer on two sides: the customer profile (jobs, pains, gains, written in interview words and ranked by importance) and the value map (products and services, pain relievers, gain creators). Build the map only after the profile is ranked; only items answering a priority pain or gain belong in it. A product that relieves nothing important is either useless or aimed at the wrong segment.
- **Moves**: Choose one segment first. List the three most important pains and gains and, for each, the element of the map that addresses it, in concrete verbs and, where possible, measurable effects. Delete features that link to nothing. Mark the confidence of each link (seen in several interviews, intuition, hypothesis) and turn the riskiest into tests. Fit is confirmed by behaviour: signs are repeat use, referrals and requests for more; signs of no fit are lukewarm interest and abandonment. Declare the confirmation threshold before interviewing.
- **Evidence**: platform-statement (canvas structure); general (the rest).
- **Trade-off**: The canvas is quick and visual but only a claim until customers confirm it.
- **Does not hold when**: Fit is a judgement supported by evidence, not a measure; a correct proposal can still fail if people cannot use it (usability risk).

## 4.11 Reading product-market fit: further signals
- **Principle**: Fit means the product serves a good market; a strong team cannot save a weak market. The disappointment question (how would you feel if you could no longer use it) is a practitioner test; about 40% "very disappointed" is a cited rule of thumb for strong fit, below which companies often struggle.
- **How it works**: Ask recent users, and pair the question with an open one on the main benefit and what would improve it. Qualitative market signals: demand above capacity, fast revenue growth and fast hiring in sales and support point to fit; weak word of mouth, little customer value and long sales cycles point to its absence.
- **Moves**: Segment the most enthusiastic users and base the roadmap on that group; narrow to the segment with the strongest need rather than chasing prestigious customers or growth before value is proven. Below fit, do not fix a launch date (ch07).
- **Evidence**: practitioner.
- **Trade-off**: A narrow target limits early volume and sharpens the signal.
- **Does not hold when**: Samples of about forty answers are only directional; the 40% figure comes from one author's case study and is a heuristic, not a law; anecdotes do not replace the measure. Changing the product instead of the target, or pursuing growth before value, is the risk; narrow the target and prove value first.

## 4.12 Design thinking and lean testing together
- **Principle**: Design thinking helps understand people and generate solutions; lean testing checks whether the business model holds. The two complement each other: the first writes a credible problem, the second puts a number on the answer.
- **How it works**: Start with empathy, definition and idea generation to write a problem statement (4.8). Then turn the chosen solution into a numeric hypothesis with a threshold (4.4) and test it with a minimum version (4.7).
- **Moves**: Stop early if the research shows the problem is not felt by the people you studied; do not move to solutions to rescue the work already done. Declare the threshold before testing.
- **Evidence**: primary-source.
- **Trade-off**: Doing both adds a stage before building; it costs less than building for a problem nobody has.
- **Does not hold when**: Design thinking has critics who fear it can be superficial. The lean approach fits poorly where prototyping is costly.

## 4.13 Desirability, feasibility and viability
- **Principle**: A good solution balances desirability (people want it), feasibility (it can be built) and viability (it is economically sustainable). It is a close relative of the four risks in 4.6, which add usability as a separate check.
- **How it works**: Score each idea against all three, not only the one you like best. The process is iterative, not linear: when one criterion fails, return to an earlier step and change the idea or the segment.
- **Moves**: Name for each idea which of the three is the weakest and test that one first with the cheapest experiment.
- **Evidence**: primary-source.
- **Trade-off**: Balancing three criteria slows a quick choice but prevents a solution that people want and nobody can pay for.
- **Does not hold when**: A fixed constraint (a mandated system, a regulation) already decides one criterion; record it as a constraint (ch03, 3.2) and judge the other two.

## 4.14 Growth experiments and measurement by product builders
- **Principle**: People who build products can take part in acquisition, activation and retention experiments instead of leaving them to marketing alone. Validate an approach with small experiments before investing in it.
- **How it works**: Agree with the data team that experiments are measured correctly. Be able to set up A/B tests and A/A tests (an A/A test checks that the measurement itself is sound). Choose metrics that mean something about the user: a saved profile says more than a click on "next". Visualise funnels and flows to see where people drop.
- **Moves**: Write the metric and the decision it will drive before the test starts. Check the funnel step by step and test the step with the largest drop first.
- **Evidence**: practitioner (single views; the role has no standard definition yet).
- **Trade-off**: Shared ownership of growth needs close work with marketing and data, and can blur who decides.
- **Does not hold when**: Traffic is too small for a controlled test; use interviews or a prototype (4.4) instead.
