# Chapter 3: Requirements, Context and Story Maps

## Purpose
Most requirement failures start upstream: poor understanding of the client, incomplete or outdated information, unclear communication and unrealistic timelines. This chapter shows how to fix context first, write testable requirements, arrange them on a story map and review the set. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 3.1 Context before functions
- **Principle**: Establish who uses the product, in which situation and on which device, what they do today instead, and what success means for the sponsor, before listing functions. If the team cannot state in three lines who the product is for and which problem it solves, it is not ready to write requirements.
- **How it works**: Hold a guided conversation with the sponsor and at least two real users and capture the answers on a one-page context sheet: users, problem, current alternatives, goal, success metric, constraints.
- **Moves**: Reread the three lines whenever a requirement is proposed. Ask someone outside the project to explain back who it is for; hesitation means the sheet is vague. Each line should be verifiable or refutable.
- **Evidence**: general; practitioner for the three-line test.
- **Trade-off**: Depth depends on project size; a small project needs a short sheet, not none.
- **Does not hold when**: The requirement set is tiny and the context is already shared and written down.

## 3.2 Constraints, opportunities and risks
- **Principle**: These are different things; keep separate lists so a constraint is not confused with a preference.
- **How it works**: Three columns. Constraints: regulation, budget, existing systems, fixed deadlines, platform rules. Opportunities: data already available, channels, skills. Risks: dependencies, missing skills, uncertain adoption, each with probability, impact and action.
- **Moves**: Put platform review rules in the constraints column at the start. One platform guideline states that an app creating accounts must also let users delete the account from inside the app and must ask consent before collecting data (platform-statement, snapshot 2026-12-04; verify the current text). A mobile app must be complete and working during review, with demo accounts and live services for reviewers, must offer real functionality (not a repackaged website or a collection of links), and digital content may need the platform's own in-app purchase (platform-statement, snapshot 2026-12-04; verify the current text).
- **Evidence**: general; platform-statement for review rules.
- **Trade-off**: Early rule-reading adds work up front and saves rejection late.
- **Does not hold when**: The product is not distributed through a review-gated platform.

## 3.3 What a requirement is
- **Principle**: A requirement states what the product must let people do, with which qualities and within which constraints; it does not prescribe the solution, and it must be provable with a fact or a test.
- **How it works**: Write outcomes ("the user chooses one of three delivery options before paying"), leaving design and build to the team. Each requirement links a goal, the user behaviour that achieves it, the function that enables it and the metric that confirms it; without purpose the function has no reason to exist, without an outcome nobody knows if it worked. A job story ("when [situation], I want [action], so that [outcome]") puts the situation first; a user story and a job story both work if the chain is complete.
- **Moves**: Replace solution wording (a particular menu) with the outcome. If you cannot say how to prove it is met, add a number or acceptance criterion.
- **Evidence**: general.
- **Trade-off**: Outcome wording leaves freedom but can feel vague to reviewers who want screens; add acceptance criteria.
- **Does not hold when**: The solution is itself a constraint (a mandated system); then record it in the constraints column, not as a requirement.

## 3.4 Quality of a single requirement and of the set
- **Principle**: A good requirement is unambiguous, testable, clear, factually correct, feasible, independent of the others, atomic and free of an implied solution. A set must also be coherent, non-redundant and complete, which only reading the whole set shows.
- **How it works**: Words such as "robust", "user-friendly", "quickly", "etc." and "to be defined" make a requirement untestable. A sentence joined by "and" or "but" often hides two requirements. Passive sentences hide the subject.
- **Moves**: Read each requirement against the checklist and rewrite only failures: replace vague words with a measurable condition (the team chooses the number), make the subject explicit, split compounds. Read the set for conflicts (two date formats), duplicates and missing cases (international shipping).
- **Evidence**: practitioner (criteria from a requirements-engineering guide; weights are judgement).
- **Trade-off**: Strict atomicity multiplies items; keep them traceable.
- **Does not hold when**: Early exploratory work, where precise wording would be false precision.

## 3.5 Story maps
- **Principle**: A story map arranges work in two dimensions: activities across the top in the order you would explain the system, tasks in sequence below each, stories below the tasks sized for one iteration. Higher stories are more necessary; the top row forms the walking skeleton, the smallest complete system to build first.
- **How it works**: Build left to right and top to bottom so essential functions appear early across the whole system and no release lacks a fundamental piece.
- **Moves**: Walk the map with users and stakeholders to find missing steps, move stories by priority, draw one horizontal release lane per release. Add tasks that web maps often lack for mobile (first launch, permission requests, offline use, recovery after a refusal). For SaaS, treat roles and permissions, onboarding to first value, billing, data handling and deletion, and isolation of customer data as activities.
- **Evidence**: primary-source (method of its originator); general (mobile and SaaS additions).
- **Trade-off**: Other mapping styles exist; the map is large to maintain.
- **Does not hold when**: The product is a single flow of a few steps; a list suffices.

## 3.6 Multi-tenant products
- **Principle**: A tenant is a customer account; several users of one organisation form one tenant.
- **How it works**: Model tenants and users separately, because isolation, identity, cost and compliance decisions depend on the distinction.
- **Moves**: Write tenant isolation and tenant-level deletion as requirements with test criteria.
- **Evidence**: platform-statement (cloud architecture guidance).
- **Trade-off**: Separation adds modelling cost early.
- **Does not hold when**: Data protection duties apply to the product; verify the current legal text with a qualified professional.

## 3.7 Questions, scenarios and non-functional needs
- **Principle**: A fixed set of questions asked of every requirement exposes gaps a feature list hides; the unanswered questions are the most useful output.
- **How it works**: Ask who uses it and when; which data it needs and where it comes from; what happens if it is missing or fails; how it will be tested; which exceptions exist; who maintains it after launch. Test each requirement against alternative scenarios: a distracted user, no network, a payment error, missing data, a traffic peak, a changed rule.
- **Moves**: For each story note only the questions you cannot answer, with an owner. Write non-functional requirements (performance, security, accessibility) separately, each with a measurable target and a verification method.
- **Evidence**: general (a working checklist, not a standard). Targets are project-specific.
- **Trade-off**: A long checklist slows small items; apply it in full to risky ones.
- **Does not hold when**: Used as a substitute for talking to users.

## 3.8 The requirements document and sign-off
- **Principle**: The final document states what, not how.
- **How it works**: A summary at the top, scope and purpose, stakeholders, use cases, requirements, assumptions, constraints, dependencies, timeline and an evaluation plan; each requirement carries its reason, observable outcome and acceptance criterion. No single standard format exists.
- **Moves**: Before sign-off check the four upstream causes (client understanding, outdated information, unclear communication, unrealistic timelines). Keep an open-questions section with owners and dates, number each version and name who updates it.
- **Evidence**: general.
- **Trade-off**: A complete document dates quickly; assign an updater.
- **Does not hold when**: The team works in short cycles with continuous conversation; keep a lighter living version.
