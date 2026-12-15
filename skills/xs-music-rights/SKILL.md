---
name: xs-music-rights
description: Pre-publish compliance check for music content on social platforms, not legal advice. Checks cover and composition rights, business accounts using popular tracks instead of the Commercial Music Library or Meta Sound Collection, AI disclosure toggles (YouTube altered or synthetic content, TikTok AI-generated content, Meta AI info), and risky claims wording in English and Vietnamese against the licence type (XONE B2B is non-exclusive and time-limited; custom songs can be exclusively owned; marketplace is perpetual; AI Maker is personal non-commercial). Use when the user says "is this safe to post", "copyright check", "can we use this song", "do I need to label AI", "Content ID", "cover song rights", or in Vietnamese "đăng bài này có sao không", "kiểm tra bản quyền", "dùng bài này được không", "gắn nhãn AI", "độc quyền", "không bản quyền".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-music-rights

Run this before a music post is written, and again before it is published. It turns a post plan into
ERROR / WARN / INFO findings with a confidence on each rule and tells you the exact AI-disclosure
toggles to set. It also scans the caption or voiceover claims for wording that would be false for the
licence being described, in English and Vietnamese. **This is not legal advice.** It encodes platform
policy and XONE company policy as understood on the review date in `references/platform-music-rules.md`.

## Tools

```bash
python3 scripts/rights.py post_plan.json
python3 scripts/rights.py post_plan.json --json
echo '{"platform":"instagram","account_type":"business","audio_source":"cover"}' | python3 scripts/rights.py - --json
```

Input fields: `platform` (a key from `../xs-platform-specs/platforms.json`), `account_type`
(creator | business), `audio_source` (original | cover | licensed_library | platform_library |
ai_generated | xone_catalog), `ai_visuals`, `realistic_people`, `ai_disclosed`, optional
`commercial_library`, optional `licence` (b2b | marketplace | custom | ai_maker; defaults to b2b for
xone_catalog), and `claims` (the text to scan). One object, a list, or `{"posts": [...]}`.
Exit 0 = no ERROR, 1 = at least one ERROR (do not publish), 2 = bad input. Reference rules with
confidence and what to verify in the app: `references/platform-music-rules.md`.

## Before you write

1. Read the voice profile; reply in the user's language (Vietnamese or English). Findings keep their rule ids.
2. Ask only what the tool needs: platform, creator or business account, where the audio comes from, whether visuals or voices are AI-made or realistic, which XONE licence the text describes.
3. Never invent a rule, a policy page or a legal conclusion. If a rule is `low` confidence, say so and tell the user to check the app.

## Workflow

1. Build the post plan JSON from the user's answers (one object per platform post).
2. Run `rights.py --json`. Any ERROR means the post is blocked until fixed.
3. For each ERROR/WARN give the finding, the confidence, and the concrete fix from the tool; rewrite risky claims with the safe wording below.
4. List the **disclosure toggles** to set, platform by platform, exactly as printed; after the user confirms they are set, rerun with `ai_disclosed: true`.
5. Say once at the end what the tool does not cover: composition lookups, mechanical licences for streaming releases, sync licences, territory rules. A rights professional decides edge cases.

### XONE wording cheat sheet

| Describing | Say | Never say |
|---|---|---|
| B2B catalogue licence | "licensed for your business, non-exclusive, for the licence term" / "được cấp phép sử dụng, không độc quyền, có thời hạn" | exclusive, độc quyền, sở hữu, ownership, perpetual, vĩnh viễn, royalty-free forever |
| Custom-written song | "exclusively owned by the buyer" / "sở hữu độc quyền" (confirm in the contract) | "copyright free" |
| Marketplace licence | "perpetual licence" / "giấy phép vĩnh viễn" | "exclusive", "you own the song" |
| AI Maker (consumer) | "personal, non-commercial use" / "dùng cá nhân, phi thương mại" | anything commercial, ownership claims |
| Any covers/catalogue/library | "licensed music" | "copyright free", "no copyright", "không bản quyền", "không lo bản quyền" |

## Output format

```
Rights check (not legal advice) - <platform> / <account type> / <audio source>: BLOCK | REVIEW | OK
ERROR [high] <rule>: <message>
   fix: <fix>
WARN  [medium] <rule>: ...
INFO  [high] ...
Disclosure toggles to set:
  - <platform>: <exact setting>  (confidence <level>)
Safe wording for the claims: "<rewrite>"
Not covered here: composition lookup, mechanical/sync licences, territory rules.
```

## Pitfalls

- Saying "copyright free" or "no copyright". Not true for covers, library, catalogue or licensed music; Content ID can still claim.
- Describing a B2B licence as exclusive, owned or perpetual. It is non-exclusive and time-limited. "Non-exclusive" is the correct word and is never flagged.
- Promoting AI Maker output for business use, or posting it from a business account.
- Expecting revenue from a cover: Content ID claims on covers are normal and the publisher may monetize, block or mute.
- Business accounts on TikTok, Instagram and Facebook using popular tracks instead of the Commercial Music Library / Meta Sound Collection.
- Treating a `low` confidence rule as settled. Check the app; menu names change.
- Forgetting that cover audio released to streaming services needs a mechanical licence; this tool does not cover it.

## The gate

This skill checks and advises; it never publishes, sets toggles, files disputes or contacts a rights
holder. A human sets every toggle and decides every WARN. End with the safe-wording block and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?** (Vietnamese line when the user writes in Vietnamese)
