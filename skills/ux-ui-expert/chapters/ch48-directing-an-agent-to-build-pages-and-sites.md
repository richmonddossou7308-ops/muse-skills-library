# Chapter 48: Directing an AI Agent to Build Landing Pages and Small Sites

## Purpose
ch40 covers generating UI with AI tools and design-to-code handoff. This chapter adds the order of work, the persistent design direction, the use of references, self-checking and fair comparison when an agent builds a landing page or a small multi-page site. Tool capabilities change quickly; the practices below do not. AI drafts are starting points: a professional designer usually still has to finish visual work for clients.

## 48.1 Structure first, then text, then look
**Principle.** Build in order: the section structure, then the copy, then the visual design; in presentations begin from the single message each slide must carry.
**How it works.** A wireframe lists the page's sections in order; the visual design is applied only after that structure is approved.
**Moves.**
- Ask the agent for the sections first (title and promise, proof, how it works, objections, call to action). This section order is a common landing pattern, not a fixed rule.
- Approve the structure, then the copy, then apply the design system. Plan before change: have the agent describe its changes before making them.
- Fix the visual system and the real copy before building the layout: two colours, one typeface, the real texts, the number of items to show (three or four is a practical number for a small portfolio) and images prepared already resized. Real text lengths make layout decisions easier.
- Plan pages and navigation before colours, fonts and images (ch49).
**Evidence.** general.
**Trade-off.** More approval steps than one-shot generation, fewer correction rounds later.
**Does not hold when.** The project is a throwaway test where speed beats structure.

## 48.2 A small system, saved as persistent direction
**Principle.** A landing page needs only a small design system, and a multi-page site stays coherent only when the visual direction is fixed once and saved as persistent instructions.
**How it works.** Vague requests ("make it nicer") cause many correction rounds; precise style terms plus explicit limits on what must stay intact reduce them.
**Moves.**
- Define the palette with verified contrast ratios (ch43), two typefaces, a type scale, a spacing scale and three or four components (button, card, form, header), then reuse them.
- Fix the direction with precise words (calm, bold, premium), store them in the project instructions so each prompt reuses them, and name what must not change (for example: a large serif title in the hero, one dark primary button, footer untouched).
- Build the home, services, about and contact pages as separate blocks that reuse the saved direction. When several projects must look the same, set the shared colours, type and components once.
- Decide early what stays fixed across the site (grid, spacing, colours, type) and what varies (each page's content).
**Evidence.** platform-statement (one builder's documentation; the reduction in corrections is not measured); general (small system, shared system).
**Trade-off.** An early direction can be wrong and is then reused everywhere.
**Does not hold when.** Shared-system features depend on the product plan; check current terms.

## 48.3 References as described compositions
**Principle.** Real reference sites help an agent reach a concrete direction, but only as a described composition, never as copied text or images.
**How it works.** What transfers is structure, rhythm and typography handling, in your own words.
**Moves.**
- Collect two to five pages; for each note what to take (structure, rhythm, typography), what not to take, three style words and the section order; ask for a similar structure with your own content.
- Pass them to the agent as descriptions. The claim that this makes a page look less AI-made rests on one testimony and was not verified.
**Evidence.** general (method of practice; not tested).
**Trade-off.** Describing takes longer than pasting an image.
**Risk.** Copying text, images or assets from a reference site. Safe alternative: describe the composition and write new content.
**Does not hold when.** The reference is the client's own existing asset.

## 48.4 Let the agent check its own result
**Principle.** An agent does better when it can verify the page against the brief at several widths.
**Moves.**
- Open the page at desktop, tablet and phone widths and check contrast, readability and that the main button is visible. These checks are manual unless automated tests exist.
- Tell the agent that the new page may use only the design system's tokens and the copy from the brief, with no images or phrases taken from references.
- Check every text and layout before publishing.
**Evidence.** platform-statement (best-practice recommendation).
**Trade-off.** Verification adds a pass; it replaces most correction rounds.
**Does not hold when.** The page has no clear brief to check against.

## 48.5 Compare alternatives fairly and keep one motion effect
**Principle.** Alternative versions of the same brief are a fair comparison only when every version is judged with the same criteria and the cost of each attempt is counted.
**Moves.**
- Use one list for every version (clarity of message, style consistency, mobile rendering, number of corrections needed), count the cost of each attempt, and work on copies so the original stays untouched.
- One motion effect per page, placed in service of the message; after adding it, check page weight and the mobile view (ch37 on restraint, ch35).
**Evidence.** general (cost units are product-specific; the motion limit is a taste-based judgement, no measurement).
**Trade-off.** A strict list can reward the measurable over the memorable.
**Does not hold when.** The versions answer different briefs.

## 48.6 Judging a page made with a builder
**Principle.** Judge a builder-made page by its purpose, by how it reads on a phone, by its contrast and hierarchy, and by whether the project needs features the builder lacks.
**Moves.**
- Purpose first. On a phone check one column, large text and clear buttons. Check contrast and hierarchy: one title, one action.
- If the project needs a blog, sales or serious analytics, the builder is past its limits.
- Check the result with real users when possible.
**Evidence.** practitioner.
**Trade-off.** Builders trade control for speed.
**Does not hold when.** The page is a short-lived campaign page.

## Checklist
- [ ] Sections approved before copy; copy before look.
- [ ] Real copy and two colours/one typeface fixed first.
- [ ] Direction saved as persistent instructions with a "do not change" list.
- [ ] References described, never copied.
- [ ] Page checked at three widths; tokens-only rule given.
- [ ] Versions compared on one criteria list; one motion effect.

## Connects To
ch33, ch35, ch37, ch40, ch42, ch43, ch46, ch49.
