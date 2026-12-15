---
name: ig-viral
description: >-
  Find Instagram Reels actually working now in the user's niche, rank them
  by outlier multiple over each account's own median views, name the
  opening formula, and build an attributed swipe file. Use when the user
  says "find viral videos", "what's working in my niche", "reverse
  engineer this account" or "build me a swipe file". Not for auditing the
  user's own posts (ig-audit) or writing hooks from scratch.
license: MIT
---

# ig-viral

Source: postzen-dev/instagram-agent-skill, `skills/ig-viral/SKILL.md`
(MIT, 2026; original pack by Jakeschincariol), recovered as text only.
The upstream ranking script is not bundled; compute multiples directly.

## When to use / when NOT to use

- Monthly trend research, not daily. Formulas last a season.
- Not for scraping at volume, copying videos, or buying engagement data.

## The one idea

**Raw views are not evidence.** A 2M-follower account doing 400k views had
a quiet Tuesday; a 4k account doing 400k found something copyable. Rank
on the **outlier multiple**: views / that account's own recent median.
Above 3x is a signal; below 1.5x is a normal day and teaches nothing.
Collect accounts within about 10x of the user's own size; a formula that
works at 2M often works because it is at 2M.

## Step 1: pick accounts (6-12, user-approved)

- 4 direct: same niche/offer, slightly ahead.
- 4 adjacent: different niche, same audience (formats get borrowed here).
- 2-4 outsized: format only, never cadence or tone.

Also ask for the user's Saved collection: already filtered by their taste.

## Step 2: go and look (reading, not scraping)

Rules that are not negotiable:

- Never log into Instagram for the user, never ask for a password. If a
  page needs login, the user is already logged in or pastes the data.
- Ten accounts, a dozen Reels each, at human speed. No crawler, no
  scraping service, no background loop: automated collection violates
  platform terms and gets accounts action-blocked.
- Copy the formula, never the video: shape, structure, length, cut
  pattern. Not their script, voice or edit. Attribute every row.

Capture per Reel: account, followers, median (middle view count of last
~12 Reels), views, first spoken/on-screen line verbatim, length, CTA,
sound if relevant, date. The median is the important field.

Second corpus when Instagram hides data: YouTube Shorts in the same
niche, where view counts and transcripts are public. The spoken first
line (caption words under 3.0s) is the opening as said, not as written.

## Step 3: rank

Tabulate account, followers, median, views, opening line; compute the
multiple; sort descending. Keep >=3x as outliers; note 1.5-3x as weak
signal. Flag suspected bought reach (paid label, or likes far under
0.5% of views) and exclude it from conclusions.

## Step 4: say what it means, carefully

Report three things only:

1. Which opening formulas over-index in the top third, with counts. Two
   formulas appearing four times each across six accounts is a finding;
   one appearing twice is not.
2. Structural commonalities of the top third vs bottom third: opening
   length, visual payoff, first-frame movement, where the ask sits,
   length bucket, sound use.
3. Unclassified rows: openings no known formula names. Read them by hand;
   they are often next season's formula.

State sample size and confidence plainly: 40 Reels across 6 accounts
supports a claim; 12 does not.

## Step 5: turn it into something to shoot

For the top three patterns, write the user's version: their story, their
number, in the shape that is working, as a line they could say tomorrow.
Never hand back "make a Reel like this one".

## Output

```
SWIPE - <n> reels - <n> accounts - baseline: account median
OUTLIERS (above 3x)
  38.4x  <formula>  "<opening>"  @acct  412,000 (median 10,700)
WHAT IS OVER-INDEXING
  <formula> x5 in top third, 0 in bottom; median opening 8 words vs 19
UNCLASSIFIED (<n>)  <what they share>
YOUR VERSION  <3 lines in the user's voice>
LIMITS  <sample, dates, missing data>
```

Save as a dated swipe file the planning skills can read; never overwrite
a prior date, so shifts in the niche stay visible. Nothing is posted,
followed, liked or messaged by this skill. It reads.
