# Chapter 50: Usability Research Practice Details: Questions, Tasks, Severity and Measures

## Purpose
The working details that make small usability studies trustworthy: how to turn a topic into a question, how to word tasks and interview prompts, how to rank and report what you saw, and why one measure is never enough. Sample-size rules and method menus are in ch08 and ch27, reporting of small samples in ch07, ethics in ch09. Figures here are orientation, not norms.

## 50.1 Experience is wider than the interface
**Principle.** User experience is the set of perceptions and reactions a person has from using, or expecting to use, a product, service or system. The visible interface is one part; content, data, support and the path before and after use are others. Usability is a quality of the interface; UX is the whole.
**How it works.** A usable screen can sit on a product that still fails the person, because the content behind it does not answer the need or the process around it is broken. You can influence what people feel, not control it.
**Moves.**
- When an experience fails, check content, data, services and process before the layout.
- Judge the interface from a few screens, but judge the experience by walking the full path a user takes to a goal (ch12, ch16).
- For a digital product where the app and the bill are the product, map each customer pain point to the screen that resolves it: that screen deserves the most attention.
- Treat an advert and its landing page as one journey with one promise (attention, click, landing page, action); if one step breaks, the later steps do not count. Several ad angles landing on one generic page is a practitioner observation of clicks without sales, not a measurement.
**Evidence.** primary-source (the standard definition of UX; where UX ends and marketing begins is debated); practitioner (the ad journey observation).
**Trade-off.** A wide definition makes every problem "a UX problem"; keep the unit of analysis a task.
**Does not hold when.** The question is purely visual (a spacing or contrast fix); treat it at screen level (ch18, ch43).

## 50.2 From topic to question to method
**Principle.** A research objective is a question you can answer, not a topic, and the question then determines the method.
**How it works.** Methods differ on three dimensions: what people say versus what they do, why something happens versus how many people it affects, and the context of use. Surveys and card sorting capture what people declare, limited to what they are aware of and willing to report; A/B tests and eye-tracking observe behaviour. Good research mixes the two sides of each pair.
**Moves.**
- Turn "understand users" into a question such as "where do people stop during sign-up?" and choose the method from it.
- For an important decision combine at least one attitudinal and one behavioural method, and one qualitative and one quantitative.
- Start from data you already hold (analytics, support reports, search logs, reviews, earlier research) to decide where to look; use observation to explain why.
- Write a one-page plan: objective, participants, method, schedule, consent to record. Split roles (lead, observer and note-taker, recruiter); a solo researcher splits them over time, because leading and noting at once lowers quality.
- Judge a design source by whether it shows its method and data; treat popular reading or course lists as orientation, distrust vendor benchmarks without a stated method, and check a popular principle against the original research.
**Evidence.** primary-source (method dimensions, mixing); general (plan, roles, source checking). Community threads are opinions.
**Trade-off.** A narrow question can miss the unexpected; keep one open prompt at the end of a session.
**Does not hold when.** The study is deliberately exploratory (ch03); then the objective is a theme to discover, stated with its limits.

## 50.3 Tasks and questions that do not steer
**Principle.** Give participants a goal, not instructions, and ask about concrete past episodes, not opinions.
**How it works.** Telling people where to click tests you. A leading question suggests the answer and contaminates the data. A concrete event helps recall more than a general description of a process.
**Moves.**
- Phrase a task as an objective ("book a visit for Tuesday"), not a control ("click Book"). Use real content rather than placeholder text.
- In interviews ask "tell me about the last time you did X", then "what happened next?" and "tell me more". Stay neutral, do not interrupt, and replace "do you like our app?" with an open question about a past episode.
- Ask people to explain aloud what they understand from a short text or screen.
- For a usability test, set about five real tasks, let people try without guidance and observe where they hesitate; thinking aloud and recording are common practice.
**Evidence.** primary-source (episode recall, neutral questioning); general (goal-style tasks).
**Trade-off.** Goal-style tasks need a realistic scenario written in advance.
**Risk.** Asking for the answer you want. Safe alternative: a neutral open question about a concrete past episode.
**Does not hold when.** Participants cannot recall the episode; observe in context (ch08).

## 50.4 Rank, count and report small samples
**Principle.** Rank problems by seriousness and by how many users they affect, not by which one you saw most vividly; with small samples report counts.
**How it works.** A serious problem that affected three of five people outranks a minor one seen once. A percentage on five people suggests precision you do not have.
**Moves.**
- Group observations by theme, count participants per theme and agree the severity scale with the team (it is a judgement).
- Write "four of five participants stopped here", and record each design decision beside its evidence so the team argues from observations.
- Test in small rounds and retest after each change, because a redesign can create new problems. About five users reveal most problems when users and tasks are similar; for very different groups test three or four per group. A single user can mislead.
- Plan at least three versions: gains are largest early and shrink, and a later version can score below an earlier one on some measures. Judge the trend across rounds, not a single result; fix the specific elements that caused trouble rather than replacing everything with untested ideas.
- Testing a prototype before launch is much cheaper than fixing a live product.
**Evidence.** primary-source (the small-sample model; iterative case studies, a few cases and not a law); general (ranking, counts).
**Trade-off.** Small rounds find recurring issues, not rare ones or effect sizes.
**Does not hold when.** You need an estimate of how many people are affected: use a quantitative method with a much larger sample (ch09).

## 50.5 What usability is made of, and why one measure misleads
**Principle.** Usability is how easily people complete tasks with an interface, in five components: learnability, efficiency, memorability, errors and satisfaction. It is not a fixed property of a design; it depends on users, tasks and context.
**How it works.** Each component has its own measure: how fast a newcomer completes a task, how fast an experienced user does, how many errors occur, whether people resume after a break, and how satisfied they are. A task can get faster because a useful step was removed or an important confirmation skipped.
**Moves.**
- Combine time on task with error counts and satisfaction; ask whether a faster result hides a skipped step.
- Use heuristic review and user testing together: heuristics find some problems, testing finds what they miss. Typical heuristics: visible system status, words from the user's world, exit and undo, consistency, error prevention, recognition over recall, flexibility for experts, minimalist design, clearly explained errors, help in context. A chart with plain labels and a last-updated value passes several at once.
- Run the "no instructions" check: if people must be told how a screen works, it is not clear enough. Check that the most likely action is visible first, labels use customers' words and every step has a way out.
- Experts and beginners need different things; one screen may not serve both equally well.
**Evidence.** primary-source (components, heuristics); general (combining measures).
**Trade-off.** Heuristics are rules of thumb, not measurements, and are cheaper than testing; they do not replace it.
**Does not hold when.** The product is a one-off with a single known user; observe that person directly.

## Checklist
- [ ] Objective is a question; method chosen from it; one attitudinal and one behavioural source for big decisions.
- [ ] Existing data reviewed before sessions; roles split.
- [ ] Tasks are goals; prompts are neutral and about past episodes.
- [ ] Problems ranked by severity and number affected; counts, not percentages.
- [ ] More than one usability measure; three rounds planned.

## Connects To
ch03 (research types), ch07 (small-sample reporting), ch08 (methods, sample size), ch09 (experiments), ch12 (UX scope), ch27 (recruiting, interviews), ch34 (heuristic review), ch41 (audit).
