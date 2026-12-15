---
name: tiktok-trend-research
description: >-
  Research TikTok trending hashtags, sounds and top niche videos by region,
  judge a sound's lifecycle stage, and build a niche/trending/branded
  hashtag mix, using official APIs when approved or manual/CSV evidence
  otherwise. Use when the user asks "what sounds are trending", "which
  hashtags", "should I jump on this sound" or wants competitor cadence.
  Not for publishing (cross-post-video-skill) or paid ads.
license: MIT
---

# TikTok trend research

Source: CraftOS-dev/craftbot-agent-bundles,
`agents/video-creator/skills/tiktok-trend-research/SKILL.md` (2026),
recovered as text only and adapted: paid scrapers are demoted to explicit
opt-in, because the user does not pay without agreement.

## When to use / when NOT to use

- Use for region-scoped trend, sound and hashtag evidence before filming.
- Not for scraping at volume, fake engagement, or copying other creators'
  videos. Trends are hypotheses to test on the user's own account.

## Data sources, honest costs (June 2026 landscape, re-verify)

| Source | Status | Cost |
|---|---|---|
| TikTok Research API (official) | Developer Portal approval, 5-10 business days, research/commercial terms | Free |
| TikTok Commercial Content API | Brand account | Free |
| Manual research in app / Creative Center | Anyone | Free, human speed |
| User's own TikTok Studio analytics | Own account | Free |
| Apify trending scrapers | Public scrapers, can break when TikTok changes frontend | Paid (~$30/mo class) |
| RapidAPI wrappers / Phyllo | Varies / enterprise | Paid |

Default to free paths. Name any paid path's price and get explicit
agreement before using it; never put API tokens in chat, files or URLs
shared with third parties. Respect rate limits (Research API ~1,000
requests/day class) and cache snapshots.

## Recipes

1. **Hashtag query (official API)**: query videos by hashtag name and date
   window; fields: id, create_time, username, description, view/like/
   share counts, hashtag names, music_id, duration. Aggregate locally.
2. **Trending hashtags snapshot**: one dated list per region
   (`countryCode` is mandatory; trends are region-locked). Diff daily
   snapshots to see risers, not just today's top.
3. **Videos by hashtag**: top 30-50 per tag; rank by outlier multiple
   against each creator's own median when available, not raw views.
4. **Sound discovery**: aggregate `music_id` usage over recent videos;
   growth rate beats total count. Commercial Content library for
   brand-safe sounds.
5. **Sound lifecycle**: a trending sound typically lives 5-10 days;
   joining on day 2-4 maximises the window. Decision heuristic: average
   engagement velocity in the first 48h above the niche median = green
   light, provided the sound fits the content honestly. Check copyright:
   sounds vanish mid-trend, and a TikTok sound is not automatically
   licensed for Reels/Shorts — verify before cross-posting.
6. **Hashtag mix per post**: 2 trending (only if genuinely relevant) +
   3 niche + 1 branded, 5-8 total maximum. Hashtag stuffing is
   downranked; irrelevant trending tags hurt topic classification.
7. **Competitor cadence**: last N uploads of named competitors, views and
   posting rhythm, read at human speed or via approved API. Compare
   formats, never copy scripts.
8. **Creator tiers for partnerships**: nano 1-10k, micro 10-100k, mid
   100k-1M, macro 1M+; engagement rate usually falls as followers rise.
   Vet for bought reach before recommending anyone.
9. **Own-account timing**: bin own engagement by hour from TikTok Studio;
   report sample size per window. Own history beats generic charts.
10. **Brand safety**: maintain a blocklist (gambling, alcohol, political,
    controversial) and check trending tags against it; banned categories
    vary by region.

## Output

```
TRENDS <region> <date>  source: <path, cost>
HASHTAGS RISING   <tag> <views> <growth> <fit for user: yes/no + why>
SOUNDS            <sound> stage: rising/peaking/declining (day ~n)
                  evidence: <uses, 48h velocity vs niche median>
                  verdict: jump / skip, because <one line>
MIX FOR NEXT POST 2 trending + 3 niche + 1 branded = <list>
LIMITS  <snapshot date, region, sample, paid/free path>
```

## Rules

- Every trend claim carries region, date and source; stale trend advice
  presented as current is worse than none.
- Sound IDs change on re-upload; cross-reference by audio identity when
  persisting across days.
- No pods, bought views, follow/unfollow or comment spam. The ethical
  optimisation is fit + timing + completion, measured on own analytics.
