---
name: xs-repurpose
description: Turns one source asset (long video transcript, song release, blog post, Short) into native versions for every platform - YouTube community post, Shorts, TikTok, Instagram Reels, Facebook Page post and Reel, X post or thread, Threads, LinkedIn - each with its own hook, length, hashtag and link norms, then lints and humanizes every output. Use when the user says "repurpose this", "turn this into posts for every platform", "cross-post", "announce this release everywhere", "one video many posts". Vietnamese triggers - "tái sử dụng nội dung", "chuyển thành bài cho mọi nền tảng", "đăng lên nhiều kênh", "thông báo bài hát mới", "cắt video dài thành Shorts".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# Repurpose one asset into native posts

One source, many native versions: not the same text pasted eight times. Each platform gets its own hook, length and call to action from `references/matrix.md`; every output is linted and checked for AI tells before it reaches the human.

## Tools

```bash
python3 ../xs-caption/scripts/lint.py post.txt --platform instagram,tiktok
python3 ../xs-threads-x/scripts/thread.py draft.txt --platform x
python3 ../xs-platform-specs/scripts/specs.py --platform tiktok
```

Reference: `references/matrix.md` (norms per platform). No dedicated script: the work is writing; the scripts above verify it.

## Before you write

- Read the voice profile `~/.xone-social/voice/<profile>.md` (`xone-global` English; `xone-media` Vietnamese; artist profiles per artist). No profile: ask for three real posts first.
- Get the facts from the source only. Never invent streams, quotes, credits, dates, chart positions or links. Missing = ask or omit.
- Rights check for music: do we have the right to use this audio on each platform? If unsure, ask; do not assume.
- Read `references/matrix.md` for the platforms in scope.

## Workflow

1. Extract from the source: the one-sentence promise, 3 to 5 strongest moments (with timestamps if video), the asset link, the single call to action, and verbatim quotes (keep them verbatim, label paraphrases).
2. Pick the platforms with the user. Default set for a release: Reels, TikTok, Shorts, Facebook Page + Reel, X, Threads, YouTube community post, LinkedIn only if there is a business angle.
3. For each platform write the native format from the matrix: hook in the first line, the platform's length sweet spot, hashtag and CTA norms, link placement.
4. Do not cross-post the same file blindly: remove other apps' watermarks (a TikTok watermark on Reels hurts reach), re-crop to the platform's safe zone, re-write the hook for the platform.
5. Lint every text output: `xs-caption` lint per platform; for X/Threads chains `xs-threads-x` thread.py. Fix ERRORs, review WARNs.
6. Run `xs-humanizer` detect on every output and revise what it flags, then lint again.
7. Deliver the pack in the format below, with a posting-order suggestion (not a schedule; humans publish).

## Output format

````
## Source: <title> - promise: <one sentence>
### <Platform> - <native format>
```
<copy-ready text>
```
Lint: <result> | Humanizer: <result> | Media: <aspect, length, audio note>
(repeat per platform)
Open questions: <missing facts or rights>
````

## Pitfalls

- Same text on every platform: reads as spam and wastes each platform's native hook.
- Using a platform-branded export (TikTok watermark) on Reels or Shorts.
- Putting the link in an Instagram caption (not clickable) or in the first line of an X post.
- Claiming audio rights or availability in the sound library without checking.
- Posting everything at once: stagger so each platform's version can be tuned by what the first showed.
- Counting by eye: use the lint, especially for X with Vietnamese.

## The gate

Nothing here publishes, schedules or sends. Humans publish. End with the pack and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?**
