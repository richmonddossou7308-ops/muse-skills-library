---
name: ig-profile
description: >-
  Score an Instagram profile out of 100 against a 12-part rubric and rewrite
  what loses points: searchable name field, bio, pinned three, highlights,
  link, grid legibility. Use when the user says "optimize my profile", "fix
  my bio", "score my Instagram" or "why don't people follow me". Not for
  captions (ig-caption) or post analytics (ig-audit).
license: MIT
---

# ig-profile

Source: Jakeschincariol/instagram-agent-skill, `skills/ig-profile/SKILL.md`
(MIT, 2026), recovered as text only. The upstream rubric file is not
bundled; the rubric below reconstructs its 12 items and weights from the
published skill text. No account or tool required.

## When to use / when NOT to use

- Use when Reels travel but follows do not (ig-audit's profile-problem
  diagnosis), or before a launch/push.
- Not for buying followers or engagement: a profile converts real visitors.

## Principle

The profile is not a storefront people browse. It is a **decision screen**
arrived at from one Reel, with about three seconds to answer: is there
more of that here, and is it for me?

## Input

Ask the user to paste or screenshot: name field, handle, bio, link
destination, highlight names, pinned posts, first nine grid covers, plus
the goal (grow following / sell / land clients / authority) — bio CTA,
link and pins change by goal. Never log into Instagram on their behalf.

## Score it (100 points, be honest)

Most profiles land in the 30s-40s on first pass; a generous score is
useless. Show every item.

| Item | Pts | Full marks looks like |
|---|---|---|
| Name field | 12 | Name + searched words, <=30 chars |
| Bio first line | 12 | Who it is for + what changes |
| Pinned three | 10 | Proof / offer / introduction, three jobs |
| Highlights | 8 | 4-6, named for buyer questions, ordered |
| Grid legibility | 8 | First nine readable at thumbnail size |
| Profile photo | 8 | Clear face/subject, reads small, high contrast |
| Handle | 8 | Short, memorable, brand-consistent |
| Bio proof/offer | 8 | One proof or plain offer in remaining chars |
| Link | 8 | One goal-matched destination |
| Category label | 6 | Set (creator/business), one clear niche |
| Search keywords | 6 | Topic words people type, in name+bio |
| Consistency | 6 | One topic promise across bio, pins, grid |

## Rewrite in fix-first order (descending points lost)

Do not rewrite everything at once; the user must actually change each
field. Copy-ready blocks, in this order:

1. **Name field (30 chars).** The bold line under the photo, not the
   handle; this is what Instagram search matches. Format:
   `{Name} | {what you do, in searched words}`. Give three options.
2. **Bio line one.** Who this is for and what changes. Not a job title,
   not adjectives, not a pipe-separated identity list. Remaining ~150
   characters: one piece of proof or one plain offer. No invented proof.
3. **Pinned three.** Best proof, clearest offer explanation, best
   introduction. Highest leverage, four taps. Unpinned, the grid shows
   whatever posted last — a coin flip.
4. **Highlights.** 4-6 named for visitor questions (Start Here, Proof,
   Offer/How it works, FAQ, About), consistent covers, short names that
   do not truncate. Delete "Random", "Life", "2023".
5. **Link.** One destination matching the bio's promise. Five are allowed;
   two is already a menu, and a menu converts worse than a door.
6. **Grid covers.** First nine at thumbnail size; covers chosen, not
   frame-one accidents; ~four words of cover text reads in one glance.
   (Cover design itself belongs to the cover skills.)

## Output

Score table, rewrites in fix-first order, then an honest re-score delta.
If the rewrite reaches 84 and not 98, say 84 and what the rest needs
(usually a grid, a story habit, a pinned post that does not exist yet —
none of that is a rewrite). Nothing is saved to Instagram by this skill;
the user edits each field, then ig-audit measures follows per reach
before/after over the next 10+ posts rather than declaring victory.
