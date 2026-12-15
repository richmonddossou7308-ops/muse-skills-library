---
name: xs-hooks
description: Writes and scores opening hooks for YouTube, YouTube Shorts, TikTok, Instagram, Facebook, X, Threads and LinkedIn in English or Vietnamese, using a bank of 32 formulas (24 general + 8 for music and story posts) and a scorer with three styles - marketing (stakes, curiosity), emotional (resonance, restraint) and twist (genre flips, recognisable covers). Use when the user says "write a hook", "first line", "opening", "make this intro stronger", "score my hook", "rank these hooks", "why does nobody watch past 3 seconds", "hook for a cover", "song teaser opening", or in Vietnamese "viết hook", "câu mở đầu", "dòng đầu bài đăng", "mở đầu video", "chấm điểm hook", "làm câu mở hấp dẫn hơn", "hook cho bài cover", "câu mở cho video nhạc".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.1.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-hooks

A hook is the first beat: the first ~3 seconds of a short video, the first ~15 seconds of a long one,
the first line of a text post (the part above the "see more" fold) or the cover slide of a carousel.
This skill drafts hooks from a formula bank, scores them with a script instead of eyeballing, and
returns a ranked shortlist in the user's language.

## Tools

```bash
python3 scripts/hookscore.py --hook "one hook" --platform tiktok            # score one
python3 scripts/hookscore.py hooks.txt --platform x --format text-post      # rank many (one per line)
python3 scripts/hookscore.py --lang vi --json hooks.txt                     # force language, JSON
python3 scripts/hookscore.py --style emotional --hook "..."                 # force the music/story scorer
```

`--format` is `short-video` (6-14 spoken words), `long-video` (9-24), `text-post` (first line must
fit the platform fold, read from `../xs-platform-specs/platforms.json`) or `carousel` (cover headline
4-12). Vietnamese is counted in syllables and its bands are scaled. The formula bank is
`data/hooks.json`; each formula has `best_for` platforms and formats, an English and a Vietnamese
example, `fails_when` and a `style`.

Three scoring styles, picked automatically from the matched formula (override with `--style`):

| Style | Formulas | Properties scored |
|---|---|---|
| `marketing` | the 24 general formulas (statistic, mistake, myth bust…) | specificity, address, stakes, curiosity, brevity |
| `emotional` | Human Moment, Sensory Memory, Unsaid Line, Lyric Cold Open, Memory Question, Story Behind | specificity (images count), address ("for everyone who…" counts), **resonance**, **restraint**, brevity |
| `twist` | Genre Flip, First Notes | specificity (a quoted song title counts), curiosity, **restraint**, brevity |

A hook with no matched formula is scored `emotional` when it carries two or more lived-moment cues
(mom, home, voice, still, last time / mẹ, nhà, giọng, vẫn, lần cuối…) and no stakes words.
`restraint` punishes hype ("better than the original", "hay nhất", "INSANE"), `!!`, shouting caps
and emoji piles.

## Before you write

1. Read the voice profile: `~/.xone-social/voice/<profile>.md` (see `xs-voice`). No profile: ask for
   three real posts or transcripts first. `xone-global` writes English, `xone-media` writes Vietnamese.
2. Ask for the one thing the piece delivers (the payoff) and the audience in one phrase.
3. Never invent a number, name, result or quote. The examples in `hooks.json` are shapes, not facts.
   If the user has no real number, pick a formula that needs none: Question Gap, Direct Callout,
   Stop Warning, Myth Bust.
4. Write in the language the user writes in. Do not translate a hook word for word: Vietnamese hooks
   should be rebuilt in natural spoken Vietnamese.

## Workflow

1. **Pick formulas.** Filter `data/hooks.json` by `best_for` containing the platform key and the
   format. Choose 6 that fit the payoff. Mix at least three different shapes. For a song, cover or
   story post start from the `emotional` and `twist` formulas; do not bolt fake stakes onto music.
2. **Draft 8-10 hooks.** Use real material only. One idea per hook. Confirm the title or cover
   promise in the first sentence. No greeting, no "who I am".
3. **Score.** Put the hooks in a file, one per line, and run `hookscore.py` with the right
   `--platform` and `--format`.
4. **Fix the weakest property.** The script prints it with a fix. Rewrite the bottom hooks once,
   re-score, keep the top 3. Do not loop more than twice.
5. **Check the fold.** For a text post confirm the first line fits the fold and that the line makes
   sense if the reader never taps "see more". For a short video say it aloud: if it does not fit in
   about 3 seconds, cut.
6. **Humanise.** Run the winners through `xs-humanizer` (`detect.py`) so they do not read as AI copy.

## Output format

```
HOOKS - <platform> <format> - <language>
Payoff: <one line>

1. <hook>   [<formula>]  score <n> <BAND>  weakest: <property>
2. <hook>   ...
3. <hook>   ...

Recommended: #<n> because <one honest reason>.
Needs from you: <any real number, name or proof the hook asks for, or "nothing">
Scores are a heuristic, not a prediction of views.

Copy-ready:
<the recommended hook, plain text>

Ship it, or change it?        (Vietnamese users: Đăng luôn hay sửa?)
```

## Pitfalls

- Treating a high score as a promise. The scorer separates deliberately weak hooks from real ones;
  it cannot rank two good hooks reliably.
- Inventing the number a formula wants ("97% of creators..."). That is fabrication. Ask or switch formula.
- Scoring a hook in the wrong `--format`: a 22-word hook is fine for long video and dead for Shorts.
- X weights non-Latin-1 characters double, and every Vietnamese letter with a tone-stacked mark
  (ạ ả ấ ầ ể ệ ...) counts 2. A Vietnamese hook that "looks short" can overflow the fold.
- Comparing scores across styles. An emotional 70 and a marketing 70 measure different things;
  rank options of the same style against each other.
- Inventing a "story behind the song" or an unsaid line the artist never lived. Use a true story or
  frame it as the song's character.
- Starting with a greeting or the channel name. The script flags this as filler; fix it, do not defend it.
- Ending the hook by answering its own question (the "because ..." tail). Leave the gap open.

## The gate

Nothing here publishes, posts, schedules or sends. This skill writes; the human publishes. End every
answer with the copy-ready block and **Ship it, or change it?** (**Đăng luôn hay sửa?** when the user writes Vietnamese).
