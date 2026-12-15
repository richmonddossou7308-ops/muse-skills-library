# Chapter 11: Testing Problems and Demand Before Building

## Purpose
How to check, with people outside the team, that a problem is felt and that demand exists before money or software is committed. Interview technique is in ch02; evidence grading is in ch01; segments are in ch05.

## 11.1 Hypotheses are checked outside the company
**Principle.** Business hypotheses must be checked with people outside the company before building or spending. Most early hypotheses will be wrong, and a refuted one is useful because it changes the direction.
**How it works.** Discovery means learning from people who may have the problem, not selling to them. An interview that pitches the product produces distorted feedback.
**Moves.**
- Ask how the customer works today and about concrete recent episodes of the problem, not about your idea.
- Identify who decides and who pays; they are often different people.
- Before starting, write the questions and a decision threshold in advance (for example "if fewer than half of the interviewees mention this problem, change segment"). Fix the threshold before the interviews so it does not drift to match the results.
- Pair interviews with observation of the real task or with behavioural data: people misremember, omit details and give socially desirable answers, and watching someone complete the task is worth more than hearing about it.
**Evidence.** primary-source (observation beats self-report); practitioner (threshold example, no controlled study).
**Trade-off.** Early checks slow the start and often say no.
**Does not hold when.** The idea is a small reversible test that costs less than the research.

## 11.2 Interest is not demand
**Principle.** Interest in a problem is not demand for your product, and a signal that costs the person nothing (a waitlist sign-up, a click, a compliment) is interest. Demand is shown by signals that cost something: time, data, money or an introduction.
**How it works.** Product-market fit means a product satisfies a good market; testing demand for the problem alone does not test it for the product. A sign-up is the cheapest yes there is.
**Moves.**
- Read recurring complaints in reviews, forums and social posts to validate that the problem exists, then describe the before-and-after change the customer wants; if you cannot, fit may be missing.
- Talk to a small group of sign-ups: what do they do today, and would they pay?
- Ask for a costly commitment instead of counting clicks: a deposit, a pilot, a booked slot, a follow-up meeting, an introduction. Treat compliments and "I would use it" as noise.
- Do not buy growth with advertising before the product delivers value.
- Feedback questions: four or five at most, one open (what made you sign up), one on current behaviour, one on price, one asking for an interview contact.
**Evidence.** practitioner; general.
**Trade-off.** Strict signals reject some real early demand and are slow to collect.
**Sources disagree:** one practitioner says only money or time from customers counts as validation; other guidance accepts clear signals of interest as a first step. Treat it as a judgement and label what level of signal each decision rests on.
**Does not hold when.** The product is free or the cost of switching is trivial; then the costly signal is time or data, not money.
**Risk.** Treating landing-page clicks as proof of demand. Safe alternative: ask for a deposit, a pilot or a booked slot.

## 11.3 A one-sentence problem statement first
**Principle.** Write who has the problem, what they need, why, and how they cope today, before choosing any solution.
**How it works.** Pattern: "[person] needs [need] because [reason]; today they use [alternative], which has the limit of [limit]". If you cannot name what people use today, the problem may not be felt or you have not listened enough.
**Moves.**
- Compare candidate problems by how frequent they are, how intense, whether people can pay, and how large the market is.
- Keep the template as a teaching model and check it against interview notes.
- Strong offers often start from a frustration many customers share in a category: ask potential customers what they dislike about the category, keep their exact words, then restate the problem as a promise the offer could keep. A founder's account of how an idea began is one-sided; use the method, not the story.
**Evidence.** general.
**Trade-off.** A tidy sentence can hide a problem that has several layers (see ch05, 5.6).
**Does not hold when.** The need is felt but has no word yet; start from observation (see 11.6).

## 11.4 A low-fidelity concept before building
**Principle.** A short concept (slides, a sketch or a wireframe) tests whether people understand the value proposition before anything is built. Polite praise is weak evidence; a concrete next step is strong evidence.
**Moves.**
- Show a short deck (problem, solution, three steps, expected price, one clear ask) to a small group of target people in a short call.
- Note what they did not understand, what they asked to see, and which action they took next (a request for a preview, a second meeting).
**Evidence.** primary-source (UX research practice).
**Trade-off.** A sketch tests comprehension, not willingness to use the finished product.
**Does not hold when.** The concept cannot be understood without experiencing it.

## 11.5 Manual service tests
**Principle.** Before building software, check that a service can be delivered by hand, repeatedly, at an acceptable cost. Test the process with real customers first.
**How it works.** A concierge test delivers the service manually and visibly to a few real customers, so you learn the process without building anything. A "Wizard of Oz" test lets users experience a system that looks automatic while a person runs it behind the scenes, so complex technology can be tested without being built.
**Moves.**
- Concierge: time every step and note its cost per customer; note where the flow stalls, what customers ask that you did not expect, and which part they value. Ask for a small payment, because a friendly customer can be indulgent. Write a short end-of-week page on the surprises. A handful of customers (about five to ten) is a practical rule of thumb; if the manual service fails with ten, software is unlikely to fix it.
- Wizard of Oz: prepare a script for the hidden operator, limit the manual part to the interactions under test, and observe what users ask and where the illusion breaks.
- Automate only after the manual version shows which steps matter and that the margin holds; check the cost per customer at higher volumes, because manual delivery can hide the real cost of scale.
**Evidence.** primary-source (Wizard of Oz); general (concierge, counts).
**Trade-off.** Manual tests are slow per customer and teach little about scale.
**Does not hold when.** Delivery by hand is impossible (a regulated or safety-critical service).
**Risk.** Promising features the real product cannot deliver, or hiding that a person runs the system. Safe alternative: say openly that the service is manual, or explain it at the end of the test.

## 11.6 Latent demand and frustrations
**Principle.** Latent demand is a problem people feel but do not yet search for in the words you know. It shows where people discuss the problem, and it is tested with unscripted conversations, not read as demand.
**Moves.**
- Read the discussions and questions of the target role; note the repeated phrases and questions; group keywords by topic to see how people describe the need; check trend neighbours and seasonality; read the themes that repeat in competitors' reviews.
- Then run unscripted conversations with prospects. One practitioner reports that five or six such calls exposed a problem nobody on the list felt strongly (single testimony; a reason to test, not evidence of demand).
- Ask potential customers what they dislike about the category and keep their words.
**Evidence.** general (no standard definition or dataset); practitioner.
**Trade-off.** Latent demand costs more conversations per finding than stated demand.
**Does not hold when.** A search-demand curve already exists for the need.

## 11.7 Listening before and after a launch
**Principle.** Before a launch the job is to listen to a small list; the subject of a launch is the problem and the change the audience wants, not the product itself.
**Moves.**
- Make a free promise to a defined market, collect sign-ups on a dedicated page, poll the list about objections and interest, then publish pre-launch content. A first listening phase is short; it lasts as long as it takes to collect enough answers, not a calendar period (no source fixes a duration).
- Send a poll about the planned product, record receptivity and objections, then send a thank-you and an update.
- Take the words from poll answers and write, in one sentence, the result users get in their own terms. If you cannot say what users would lose without the solution, the subject is weak (practitioner heuristic).
**Evidence.** practitioner (one launch method; no outcome data).
**Trade-off.** A list of friendly sign-ups can overstate receptivity (see 11.2).
**Does not hold when.** There is no way to reach a defined group before the launch.
**Note.** Messages to people on a list need a lawful basis such as consent: dated theory for Italy/EU, snapshot 2026-12-04; verify the current text.

## Checklist
1. Is a decision threshold written before the interviews?
2. Does the evidence include a signal that cost the person something?
3. Is the problem statement one sentence, with today's alternative named?
4. Was a concept or manual test tried before building?
5. Is any hidden manual operation disclosed to the user?
