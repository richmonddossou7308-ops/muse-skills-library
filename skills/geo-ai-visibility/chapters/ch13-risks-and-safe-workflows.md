# Chapter 13: Risks, Practices to Avoid and Safe AI-Assisted Workflows

## Core Idea
GEO attracts shortcuts, and AI tools make shortcuts cheap to automate. Many tactics break platform rules or erode trust; some are simply unproven. This chapter lists the main risks with a safe alternative for each, and sets rules for using AI assistants inside SEO and GEO work (keyword data, drafting, automation, credentials). It describes risks, not how to carry them out. For the checklist of positive practices see [chapter 6](ch06-checklist-and-best-practices.md).

Labels: **consensus**, **position**, **contested**, **unverified**.

## Risk register

| Practice | Why it is a risk | Safe alternative |
|---|---|---|
| Buying links or mentions in bulk, private blog networks, expired-domain redirects, "thousand links" packages | Against platform guidelines; penalties and scams (consensus). A minority accept reliable paid placements when disclosed to the client as a risk (contested) | Earn placements with data, expert input and relationships ([chapter 10](ch10-third-party-mentions-and-earned-media.md)) |
| Fake, purchased or incentivised reviews; review gating | Prohibited on major platforms; legal exposure in some jurisdictions | Ask every customer at the same point; reply to all |
| Hidden text, hidden instructions to models, cloaked content | Filtered more effectively over time; reputational damage | None; write for people |
| Mass-generated generic content, many pages published at once on a young site | Dilutes authority; viewed as scaled low-value content | A few reviewed pages with first-hand input, staggered release |
| Near-duplicate location or service pages (doorway pages) | Duplication; cannibalises the real page ([chapter 8](ch08-entity-geo-for-local-service-businesses.md)) | One strong page per real intent with genuinely different content |
| Disguised sponsored content on news sites | Reputational and policy risk; platforms have acted against it | Disclosed sponsorship, or an editorial approach |
| Anonymous accounts promoting a brand in forums | Violates community rules; backlash | Transparent identity, useful answers |
| Clickbait titles on pages that do not deliver | Harms trust and engagement | Titles that match the page |
| Chasing the detector score of AI text | Detectors disagree on identical text; utility is what counts | Human revision, real experience, checked sources |
| Impersonating or fabricating personal stories | Misleading; fails verification | Real cases and data |
| Using competitor names in ad text | Unfair practice, possible legal risk | Compare with your own differentiator |
| Treating leaked documents or viral tips as rules | Interpretations are hypotheses | Test with before-and-after measurement |

## Misleading efficacy claims

- Single-page, single-day experiments (a change visible within hours) are fragile and not reproducible. Repeat before generalising.
- Case figures from agencies and vendors are promotional unless methodology is public. Treat them as anecdotes ([chapter 5](ch05-case-studies-and-data.md) lists the caveat for market figures).
- The same statistic repeated in many places often shares one origin ([chapter 7](ch07-cross-source-consensus.md)).
- Tool scores (authority, difficulty, optimisation) are proprietary and differ by vendor; use them as relative signals.
- Do not promise visibility numbers or rankings to clients.

## Using AI assistants inside the work

**Data first.** A model without data invents or estimates search volumes, difficulty and competitor lists. Give it a real data source (an export or a metered data service) and verify a sample against the source. Set location and language explicitly; test on two real sites before trusting the first output.

**Drafting.** Use models for outlines, structure, brainstorming, checks and first drafts; keep voice, facts and experience human. Process that works: approve research and outline, then draft in sections, then edit with an expert. Verify every link and quotation; generated references are sometimes fabricated. Do not publish raw output.

**Context documents.** Per-client folders or projects holding voice samples written by the person (not by a model), a site map with titles, an experience document (cases, results, customer questions), and a list of terms to avoid. Whether a banned-words list helps is contested; test it.

**Automation.** Repeating tasks (feeds to posts, sheet-driven page generation, review replies) can be automated, but:
- Anything that publishes in a client's name, replies to reviews, or contacts third parties must go through human approval as a draft. Never run unattended publication.
- Automate only positive-review replies at most, delayed by hours; negative ones are handled by a person.
- Test on a dummy profile or sandbox first; check field mappings with real data; run one full cycle before adding branches.
- Monitor spend with limits and alerts; re-check automations weekly, then monthly when stable.
- Stagger publication; do not release dozens of pages in one batch.

**Credentials and data.**
- API keys and tokens live in an environment file or a secrets manager; never in chat, prompts, shared notes, spreadsheets, public pages or repositories. Encoding a key (for example Base64) is not protection.
- Keep client data separate: one project and one credential set per client; never mix one client's data into another's work.
- Do not give a model's agent unrestricted file or permission access on live work without reviewing the risk; keep agents in isolated environments with spending caps.
- Do not send personal data, customer messages or sensitive documents to external services without consent and a privacy check.
- Do not publish a custom assistant that contains credentials. Public chat widgets need a server-side key, a domain allow-list and testing of the links they propose.

**Images and media.** Disclose generated images where it matters; do not alter property or product photos so that they misrepresent reality; do not use real people's likenesses without written consent; do not reuse third-party logos or music without rights. Generated images are drafts, mockups or moodboards unless quality and rights are confirmed.

**Lead capture.** A lead magnet requires valid consent for email collection and a disclaimer where results could be read as advice (for example financial calculators).

## When NOT to apply

- Do not skip the safe alternative because a competitor appears to benefit from a risky tactic; short-term gains are often reversed.
- For regulated sectors (health, finance, legal) this chapter's bar is a minimum, not a ceiling; add professional review.

## Handoffs

- Secrets, access control and testing practice: `software-engineering-practice`, `coding-with-agents`.
- Judging claims and evidence: `scientific-thinking`.
- Brand and ethical communication: `brand-strategy-storytelling`.

## Key Takeaways
1. The risky tactics are mostly the same everywhere: bought links and reviews, hidden text, scaled low-value content, doorway pages, anonymous promotion.
2. Treat efficacy claims, tool scores and case figures as unverified until repeated on your own data.
3. Give models real data, keep humans on voice and facts, and approve every external action.
4. Secrets, client separation and consent are non-negotiable in any automation.
