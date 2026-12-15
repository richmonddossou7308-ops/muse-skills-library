---
name: xs-viral-research
description: Finds which posts and videos really outperformed on competitor or reference accounts by ranking them as an OUTLIER MULTIPLE (views divided by the median of the same account's recent posts), across YouTube, Shorts, TikTok, Instagram, Facebook, X, Threads and LinkedIn, then names each winner's hook formula and engagement rate. Use when the user says "what's working in my niche", "find viral posts", "outlier videos", "swipe file", "competitor research", "reverse-engineer this channel", "why did this blow up", or in Vietnamese "tìm video viral", "bài nào đang chạy", "phân tích đối thủ", "nghiên cứu kênh cover", "so sánh với kênh khác".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-viral-research

Raw view counts rank how big an account is, not how good an idea is. This skill ranks every collected
post as a multiple of its OWN account's median, so a 160k video on a 20k-median channel beats a 400k
video on a 2M-median channel. It then names the hook formula (when `xs-hooks` is installed) and the
engagement rate per platform, so the output is a short list of ideas worth studying, not a leaderboard
of big accounts. It reads data you collected. It never logs in, never scrapes behind a login, never posts.

## Tools

```bash
python3 scripts/swipe.py collected.json                         # ranked outliers, 1.5x and up
python3 scripts/swipe.py collected.csv --min 2.0 --days 90      # stricter, last 90 days
python3 scripts/swipe.py collected.json --platform tiktok --json
cat collected.json | python3 scripts/swipe.py - --json
```

Input (JSON list, `{"posts": [...]}`, or CSV): `platform, account, id or url, title or caption, views,
published_at`, optional `likes, comments, shares, saves, duration`. See `examples/collected.json`.
Flags: `--min` (outlier multiple, default 1.5), `--platform`, `--days` (window ends at the newest
collected post), `--min-posts` (default 4 per account), `--json`.
Hook formulas load from `../xs-hooks/data/hooks.json`; if that file is absent the tool says so and
skips classification instead of failing. Platform limits come only from `../xs-platform-specs/platforms.json`.

## Before you write

1. Read the voice profile (`~/.xone-social/voice/<profile>.md`); if none exists, ask for three real posts and write it.
2. Know the brand: `xone-global` studies English, US-first accounts (covers of trending hits, original-song channels); `xone-media` studies Vietnamese accounts.
3. Never invent a number, a view count or a source. Every figure in your answer comes from the file you were given.

## Workflow

1. **Pick 5-15 reference accounts**: direct rivals, accounts one size up, and 2-3 outside the niche that your audience also watches. For XONE GLOBAL include cover channels of trending English songs and original-song channels; for XONE MEDIA include Vietnamese music and small-business music accounts.
2. **Collect 8-30 recent posts per account** (the median needs at least 4; more is better) using only the legal routes below.
3. **Save as JSON or CSV** with the fields above. Keep the account name identical on every row of that account.
4. **Run `swipe.py`.** Start at `--min 2.0`; lower to 1.5 if nothing clears. Read the skipped list: thin accounts mean "collect more", not "no winners".
5. **Study the top 5-10 winners by hand**: open the post, note the first 2 seconds, the title or caption's opening line, length, format, and what the comments ask for. The script classifies the hook from the words only; it cannot see the video.
6. **Name patterns, not posts.** Report formulas that appear in two or more winners, formats that repeat, and one idea to test per platform. One winner is an anecdote.
7. **Hand off:** hooks to `xs-hooks`, short-video structure to `xs-short-video`, captions to `xs-caption`.

### How to collect the data legally

Allowed: (a) **your own exports**: YouTube Studio / TikTok / Instagram / X analytics CSV for your own accounts; (b) **public listings read by a person** (channel Videos tab sorted by popular, a public profile) and typed or pasted into the sheet; (c) **optional MCP data providers you have configured yourself**, reads only: e.g. TubeLab MCP for YouTube channel and video stats, or a TikTok MCP for public profile/video stats. If none is configured, say so and ask the user to paste or export.
Not allowed: logging in as the user to read private analytics of other accounts, scraping behind authentication, bypassing rate limits or paywalls, buying follower/engagement data of unknown origin, or any tool that posts, follows or likes. Public counts are public; collecting a few dozen of them by hand or via a read-only provider is the whole job.
When a provider returns a field you do not need, drop it; do not keep personal data of commenters.

## Output format

```
Outliers (heuristic, from the data collected): <N posts, M accounts, threshold Kx>
1. 8.00x [youtube] @Account  160,000 vs 20,000 median  ER 6.06%
   "<title or opening line, verbatim>"
   hook: <formula or "unclassified (xs-hooks not installed)">   format: <short/long, duration>
   why it may have worked (labelled as a guess): <one sentence>
Patterns across winners: <formula x2, format x3 ...>
Test next (one per platform): <idea, which skill writes it>
Gaps: <accounts skipped for thin data, fields missing>
```

Then the copy-ready block (the idea briefs to hand to `xs-hooks`) and the gate line.

## Pitfalls

- Ranking by raw views. The whole point is the multiple against the account's own median.
- Median from fewer than 4 posts, or from a window mixing a viral month with a quiet year: use `--days`.
- Comparing engagement rate across platforms: platforms define views differently. Compare within a platform.
- Calling the multiple a prediction. It describes what already happened on public accounts.
- Treating one winner as a rule. Look for the same formula in at least two winners.
- Copying a winner's wording. Copy the structure; write your own words in the voice profile.
- Collecting commenters' names or personal data. You only need counts.

## The gate

This skill researches; it does not post, follow, like, comment, log in or schedule. End every answer with
the copy-ready idea briefs and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?** (use the Vietnamese line when the user writes in Vietnamese)
