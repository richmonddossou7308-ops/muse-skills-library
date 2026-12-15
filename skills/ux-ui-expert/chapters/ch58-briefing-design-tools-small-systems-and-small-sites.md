# Chapter 58: Briefing Design Tools, Small Design Systems and Small Sites

## Purpose
ch40 and ch48 cover generating UI with AI tools and directing an agent to build pages. ch46 covers design-system governance. This chapter adds three small, practical pieces: a minimal design system a tool can read, the structure of a first design prompt and of revision feedback, and the first decisions for a small personal site and for a page builder. Tool features differ across versions; the practices do not.

## 58.1 A small design system as a short folder
**Principle.** The new rule here: every token carries a one-line usage note on when to use it. For what a small system contains and how to save it as persistent direction see ch48.2; for a minimal token set and role-based naming see ch46 (MVP or small site) and ch22.
**How it works.** A tool that generates screens invents values when none are given. Named tokens with a usage rule leave it nothing to invent.
**Moves.**
- Give each token a name and a one-line usage rule, for example "accent only for primary actions" or "secondary grey only for helper text".
- Keep the brand description to a few lines: who it is for, the tone, what to avoid.
**Evidence.** platform-statement (file names and folder layout depend on the tool).
**Trade-off.** A small folder covers few cases; screens outside it still need judgement.
**Does not hold when.** An existing full design system already exists; then point the tool to it instead of writing a second one (ch46).

## 58.2 The first design prompt
**Principle.** A first prompt is clearer when it states the goal, the audience, the format, the binding content, the references, what to avoid, and a request for two variants.
**How it works.** Each item removes a guess. Two variants give a comparison, which is easier to judge than one unchallenged result.
**Moves.**
- Write the items in that order: goal, audience, format (device, size), binding content (exact texts and numbers that must appear), references (described, ch48.3), what to avoid, then ask for two variants.
- State rules positively ("use X") as well as with prohibitions ("do not use Y").
- Judge the two variants on the same criteria (ch48.5).
**Evidence.** general (the preference for positive rules rests on one practitioner's report).
**Trade-off.** A longer first prompt takes more time to write; it saves rounds later.
Sources disagree: ch40 rule 3 says that telling a tool what not to do often helps more than saying what to do, while one practitioner reports that positive rules work better. Keep both: state the intended style positively and add a short list of prohibitions for the failures seen so far, then check which wording gives the better result with the tool in use.
**Does not hold when.** The task is a minimal fix; then a single direct instruction is enough (58.3).

## 58.3 Point-by-point revisions
**Principle.** Revisions go faster when feedback is point by point and tied to specific elements; regenerating everything discards work that was already approved.
**How it works.** A tool that regenerates the whole screen can change parts that were right. A comment tied to one element changes only that element.
**Moves.**
- Write one comment per element, for example "the title must fit on two lines, move the subtitle below the image".
- Make minimal fixes (a typo, a colour value) directly in the file rather than through a prompt.
- State in the prompt what must not change, and give measurable values rather than adjectives (ch40).
**Evidence.** general (comment and direct-edit features differ across tool versions).
**Trade-off.** Many small comments take longer to write than one general request, and miss problems that are not yet noticed.
**Does not hold when.** The direction itself is wrong; then restart from the brief (58.2) instead of patching.

## 58.4 First decisions for a small personal site
**Principle.** A personal site needs three decisions first: who reads it, which single action it should drive, and what feeling it should give.
**How it works.** These three answers decide the content, the call to action and the visual tone before any layout exists (ch42 on one goal per surface, ch24 on the reader of a portfolio).
**Moves.**
- Build one page with real content first (name, role, a few projects, one contact), because placeholder text hides layout problems (ch42).
- Add sections one block at a time and check the preview after each, on phone and desktop (ch48.4).
- Keep the order of sections for the chosen action (ch56 gives a typical personal-site order).
**Evidence.** general (a practical sequence; no measured effect).
**Trade-off.** One real page first delays the visual exploration; it avoids redoing layouts around invented text.
**Does not hold when.** The site is a multi-author or multi-purpose site; then plan the structure first (ch29, ch49).

## 58.5 Check a page builder against the project's requirements
**Principle.** Before building on a page builder, check its limits against the project's requirements, because a missing feature found late forces a migration.
**How it works.** Builders trade control for speed (ch48.6). The limits that matter are the ones the project needs, so list them first and test each one in the tool.
**Moves.**
- List the needs: number of pages, a blog, search fields (titles, descriptions, URLs), commerce, forms and where their data goes, analytics, a custom domain, and export of the content.
- Test each requirement in the tool before committing, in the current version.
**Evidence.** practitioner.
**Trade-off.** The test costs an afternoon; a late migration costs far more.
**Risk.** Trusting a remembered feature list. Safe alternative: sources disagree on page limits and features of builders, which change over time, so verify each in the current version.
Sources disagree: ch48.6 says a project that needs a blog, sales or serious analytics is past a builder's limits, while this section lists blog, commerce and analytics as requirements to test in the builder. Reconcile: those needs are the tests, not an automatic rejection. Some builders cover a basic blog, a small shop or an analytics hook, others do not, and a heavy need (large catalogue, custom reporting) is where a builder fails. Test each need in the current version; if it fails, or the need is heavy, choose another tool.
**Does not hold when.** The page is a short-lived campaign page (ch48.6).

## Checklist
- [ ] Brand description plus named tokens, each with a one-line usage rule.
- [ ] First prompt: goal, audience, format, binding content, references, what to avoid, two variants.
- [ ] Revisions one comment per element; minimal fixes made directly; "do not change" stated.
- [ ] Personal site: reader, single action, feeling; one real page first.
- [ ] Builder limits tested against the project's list before committing.

## Connects To
ch22 (colour tokens), ch24 (portfolio reader), ch40 (AI-assisted UI), ch42 (goal, real content), ch46 (tokens and governance), ch48 (directing an agent), ch49, ch56.
