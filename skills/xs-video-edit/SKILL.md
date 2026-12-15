---
name: xs-video-edit
description: Turns an SRT/VTT transcript into an edit decision list (silence gaps, filler words in English and Vietnamese such as "um", "uh", "ừm", "à", "kiểu", "thì là", repeated retakes) and finds 20-60 s self-contained clips in a long transcript, ranked by first-line hook, completeness and length, with a placeholder for a new first line. Use when the user says "cut the dead air", "remove ums", "find the best clips", "cut shorts from this video", "repurpose long video", "edit list", "cắt khoảng lặng", "bỏ chữ ừm à", "tìm đoạn hay để cắt short", "cắt clip ngắn từ video dài".
license: MIT
metadata:
  author: XONE MEDIA
  version: "0.1.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook]
---

# xs-video-edit

Two deterministic helpers for an editor working from a transcript. `deadair.py` produces a
timecoded edit decision list (what to cut and why). `shorts_finder.py` proposes where to cut short
clips from a long video. Both read captions with cue-level timing; they never touch video files.
Everything is a suggestion for a human editor to confirm by ear.

## Tools

```bash
python3 scripts/deadair.py transcript.srt --gap 0.8 --pad 0.2          # EDL, human readable
python3 scripts/deadair.py transcript.vtt --json                        # machine output
python3 scripts/shorts_finder.py transcript.srt --min 20 --max 60 --top 5
python3 scripts/shorts_finder.py transcript.srt --json
```

Get a transcript with `xs-transcript` (`subs.py`) or export SRT from the editor. Exit code 2 = no
cues found. Heuristics only.

## Before you write

1. Read the voice profile `~/.xone-social/voice/<profile>.md` before writing any new first line.
2. Never invent a timecode. Every in/out comes from the script output or the transcript. If the
   transcript is auto-captions, say that timings and wording may be off.
3. Quotes from the video stay verbatim; any rewritten line is labelled as a new line.

## Workflow

**A. Dead air and fillers**
1. Run `deadair.py`. Kinds: `gap` (silence over the threshold; cut range keeps the pad so breaths
   survive), `filler` (cue is only filler), `filler-in-cue` (filler inside a sentence - review by
   ear, cue-level timing only), `retake` (a cue repeated almost word-for-word - keep the LATER take).
2. Confidence matters: HIGH = safe to cut; LOW = words like "like", "à", "kiểu", "tức là" are often
   real content. Review LOW items; do not blanket-delete them.
3. Report totals (seconds removable) and list the cuts in timeline order for the editor.

**B. Clips from a long video**
1. Run `shorts_finder.py`. Each candidate has in/out time, duration, score, the existing first line,
   topic words and notes (weak first line, ending may be cut mid-thought).
2. For every candidate write the **new first line** (the script leaves a `<<WRITE ...>>` placeholder):
   8 words or fewer, makes sense with zero context, true to the clip. Then say if the clip needs a
   captioned context card.
3. Send chosen clips to `xs-short-video` for the beat sheet, platform lengths and captions.
4. Note rights: clips from covers or licensed audio carry the same restrictions as the source.

## Output format

```
EDIT LIST (suggestions; confirm by ear)       # part A
 CUT   hh:mm:ss.mmm -> hh:mm:ss.mmm   gap 1.9 s            [HIGH]
 CUT   ...                             filler "ừm"          [HIGH]
 REVIEW ... filler in cue: like (LOW) "..."
 CUT   ...                             retake of 03:12      [HIGH]
Removable: <n> s of <total> s (+<n> s of retakes)

CLIPS (heuristic ranking, not a prediction)   # part B
#1 in hh:mm:ss -> out hh:mm:ss (<n> s) score <n>
   existing first line: "<verbatim>"
   NEW FIRST LINE: <written by the model>
   notes: ...

Ship it, or change it?   (Vietnamese user: Đăng luôn hay sửa?)
```

## Pitfalls

- Cutting LOW-confidence fillers automatically; "like", "à", "kiểu" are often meaning.
- Treating a retake flag as an order: a deliberate repeat for emphasis is not a retake.
- Cutting a clip that starts mid-reference ("and that's why it...") without a new first line.
- Trusting auto-caption timing for frame-accurate cuts - use it to find the spot, then cut by ear.
- Gap cuts with no pad: the edit sounds robotic.
- Inventing quotes for the new first line that the speaker never said and presenting them as theirs.

## The gate

Nothing here edits, exports or uploads video. This skill proposes; a human edits and publishes. End
every answer with the copy block and:

**Ship it, or change it?** (Vietnamese: **Đăng luôn hay sửa?**)
