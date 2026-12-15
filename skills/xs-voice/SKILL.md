---
name: xs-voice
description: Creates, updates and loads voice profiles so every other xs- skill writes like the real author or brand. Builds a profile from three real posts, videos or transcripts, stores it in ~/.xone-social/voice/<profile>.md, and ships starting profiles for xone-global (English) and xone-media (Vietnamese). Use when the user says "set up my voice", "learn my writing style", "make a voice profile", "write like me", "update my tone", or in Vietnamese "tạo hồ sơ giọng văn", "học giọng của mình", "viết giống mình", "cập nhật giọng thương hiệu".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-voice

Every skill in this pack reads a voice profile before it writes. Profiles live in
`~/.xone-social/voice/<profile>.md`. Built-in starting points are in `templates/`: `voice.md` (generic English
template), `xone-global.md` (English, global/US-first music brand) and `xone-media.md` (Vietnamese, music licensing
for Vietnamese businesses and listeners).

## Tools

```bash
mkdir -p ~/.xone-social/voice
ls ~/.xone-social/voice                              # existing profiles
cp templates/xone-global.md ~/.xone-social/voice/xone-global.md      # install a built-in (never overwrite an existing file)
cp templates/voice.md ~/.xone-social/voice/<artist>.md              # start a new profile
python3 ../xs-humanizer/scripts/detect.py sample.txt                # check a sample you wrote for AI tells
```

## Before you write

1. Check whether `~/.xone-social/voice/<profile>.md` exists. If it does, read it fully and do not overwrite it
   without the user's say-so; show a diff of proposed changes.
2. Samples must be REAL: three posts, captions or transcripts the person wrote or said, unedited. If they paste
   AI-written text, say so and ask for something they actually wrote.
3. Never invent biography, results, numbers, awards or quotes to make a profile look richer. Unknown stays blank
   or "ask me".

## Workflow

1. **Pick a base.** Brand for global English: start from `xone-global.md`. Vietnamese brand or business: `xone-media.md`.
   A person or artist: `voice.md`. Copy it to `~/.xone-social/voice/<profile>.md`.
2. **Collect three samples.** Ask for three real pieces, ideally of different platforms. Transcripts of speech are best for video.
3. **Infer, then show.** Extract: sentence length, openings, contractions, humour, emoji habits, punctuation, words
   they repeat, words they would never say, what they refuse to claim. Quote short real phrases verbatim under "How I
   actually sound"; label paraphrases as paraphrases.
4. **Fill the template.** Write each section in the profile's own language (Vietnamese brand profiles stay Vietnamese).
   Keep "What I will not claim" strict: no invented numbers, no unverified results.
5. **Test.** Write a 3-line sample post in that voice, run `detect.py` on it, and ask: "does this sound like you?"
   Adjust once or twice at most.
6. **Save.** Write the file to `~/.xone-social/voice/<profile>.md`. Tell the user the path. To update later, add
   new samples and revise only the sections that changed.

## Output format

```
VOICE PROFILE - <profile> - <language>
Path: ~/.xone-social/voice/<profile>.md
Based on: <n> real samples (<platforms>)
Key traits: <3-5 bullets>
Hard nevers: <list>
Test line: <one sample sentence in this voice>

Ship it, or change it?        (Vietnamese users: Đăng luôn hay sửa?)
```

## Pitfalls

- Building a profile from marketing copy or AI text. The result sounds like nobody.
- Generic traits ("friendly, professional"). Capture concrete habits and real phrases.
- Mixing languages: an English global profile must not drift into Vietnamese and the reverse.
- Letting a profile license fake claims. The "will not claim" section is binding for every skill.
- Overwriting a profile the user already edited.

## The gate

Nothing here publishes, posts, schedules or sends. This skill writes a local profile file only; the human publishes.
End every answer with **Ship it, or change it?** (**Đăng luôn hay sửa?** for Vietnamese users).
