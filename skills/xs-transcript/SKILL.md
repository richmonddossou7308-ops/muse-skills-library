---
name: xs-transcript
description: Converts SRT, WebVTT or YouTube json3 captions into clean timestamped or plain text (rolling auto-caption lines de-duplicated), and optionally fetches SUBTITLES ONLY for a public YouTube, TikTok, Facebook or X video with yt-dlp if installed - never media, never cookies. Use when the user says "get the transcript", "clean these captions", "convert srt to text", "download subtitles", "transcribe this video", "lấy phụ đề", "chuyển srt sang văn bản", "tải phụ đề", "làm sạch phụ đề tự động".
license: MIT
metadata:
  author: XONE MEDIA
  version: "0.1.0"
  platforms: [youtube, tiktok, facebook, x]
---

# xs-transcript

Turns caption files into text a model (or a person) can read. Rolling auto-captions repeat each line
three times; this removes the repetition. An opt-in `--fetch` pulls subtitles only, using `yt-dlp`
when it is installed. It is the input for `xs-video-edit`, `xs-retention` and `xs-youtube-seo`.

## Tools

```bash
python3 scripts/subs.py captions.srt                         # [m:ss] timestamped text
python3 scripts/subs.py captions.vtt --format text           # one plain paragraph
python3 scripts/subs.py captions.json3 --json                # cues + stats, machine readable
cat captions.vtt | python3 scripts/subs.py -
python3 scripts/subs.py --fetch "https://www.youtube.com/watch?v=ID" --lang en,vi
```

`--fetch` runs `yt-dlp --ignore-config --skip-download --write-subs --write-auto-subs --sub-langs en,vi`
into a temporary folder, reads the subtitle file, deletes it. It only accepts https URLs on YouTube,
TikTok, Facebook or X. If `yt-dlp` is missing the script says how to install it (exit 2). It never
downloads media, never uses browser cookies or credentials, never logs in.

## Before you write

1. Read `~/.xone-social/voice/<profile>.md` if the transcript will be rewritten.
2. Never present a transcript as verbatim if it came from auto-captions: say so, because wording,
   names and Vietnamese diacritics may be wrong. Quotes you reuse must be checked against the audio.
3. Terms of service and rights: fetch subtitles only for your own videos or for research you are
   allowed to do. Do not republish someone else's transcript. If a platform forbids automated access
   to a page, do not work around it - ask the user for an exported caption file instead.

## Workflow

1. If the user supplies a caption file, run `subs.py` on it with the format they need
   (`timestamped` for editing/analysis, `text` for summarising).
2. If they supply a URL, run `--fetch` after confirming the video is public and theirs or allowed. Use
   `--lang` for the languages wanted. If the tool is missing, relay the install hint; do not try other
   downloaders or download media.
3. Check the stats (`--json`): cue count, words, duration. Empty output means no captions exist.
4. Label the source: manual captions vs auto-captions (auto-captions often carry the language code
   plus `auto` in the filename; the script reports which file it read).
5. Hand the cleaned text to the next skill, keeping timestamps when the next step needs timecodes.

## Output format

```
SOURCE: <file or URL>  (<manual|auto|unknown> captions, <lang>)
STATS: <cues> cues, <words> words, <duration> s

<[m:ss] timestamped text, or one plain paragraph>

NOTE: auto-captions - wording/diacritics may be wrong; verify before quoting.

Ship it, or change it?   (Vietnamese user: Đăng luôn hay sửa?)
```

## Pitfalls

- Using `--fetch` on videos you have no right to use, or on private/age-restricted ones (it will
  fail; do not add cookies).
- Treating auto-captions as exact, especially names and Vietnamese tone marks.
- Forgetting `--format text` when you only need to summarise (timestamps waste tokens).
- Rolling-caption duplication left in because the file was already "cleaned" elsewhere - run it again,
  it is idempotent.
- Fetching a whole playlist: the script passes `--no-playlist` on purpose.

## The gate

Nothing here posts, uploads or downloads media. This skill reads and cleans text; a human decides
what to do with it. End every answer with the copy block and:

**Ship it, or change it?** (Vietnamese: **Đăng luôn hay sửa?**)
