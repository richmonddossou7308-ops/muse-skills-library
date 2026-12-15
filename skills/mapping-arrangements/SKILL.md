---
name: mapping-arrangements
description: Maps a song's sections bar by bar, what enters and leaves, and the longest stretch where nothing changes. Use for an arrangement map, a section breakdown or to find where a track loops.
license: MIT
---

# Mapping an arrangement

Read only. Never change the session while mapping it, even if a fix looks obvious.

## 1. Read the song

With monody connected:

- `monody:get_project` for the tempo (its `tempoMap`, not the brief's bpm), the length and the tracks. A large project answers with an overview: read the tracks with `trackIds` (clip summaries and devices), then the notes with `clipIds`, a few clips at a time. One answer holds 20,000 characters, about 180 notes. A read over that is refused (`answer_too_large`): ask for fewer clips. If one clip alone is refused, map it by its span and say so.
- `monody:get_composition` for sections and markers.
- `monody:song_verify` with `{"action": "repetition"}` for each part's longest loop. It reads notes only and changes nothing.

With another DAW's MCP server, use its read-only tools for tempo, time signature, tracks, clips and their notes, and locators. Do not call any tool that edits. If it cannot read notes, map clips and say so.

With no DAW connected, ask the producer to paste one line per part, plus the tempo and time signature. For a drum track, one line per drum sound if they can:

```
part | bars where it plays (e.g. 1-24, 33-56) | muted (yes/no)
```

## 2. Build the grid

- Columns are bars of the song's meter; in 4/4, bar = floor(beat / 4) + 1.
- Rows are tracks, except drum kits: each drum sound is its own row, named from the pad that plays that note (monody: the `instr.sample` device whose `padNote` matches the pitch).
- A row plays in a bar when one of its notes sounds in that bar. A clip's span is not enough: a kick can stop inside a clip. Audio clips count by their span.
- Muted tracks and muted clips play nowhere. Group and return tracks are not rows.

## 3. Find the sections

- If the song has sections or locators, use their names and bars, and still list what enters and leaves.
- Otherwise a section starts on a phrase line (bar 1, 5, 9, 13...) where a row enters or leaves and stays that way for at least 4 bars.
- A change off a phrase line is a transition (a clap one bar before the drop). List it with its bar under the section it leads into or out of.
- A row that comes and goes in runs shorter than 4 bars is "in and out". List it beside the section; do not cut for it.
- If most changes miss the phrase lines (odd phrase lengths, pickups), cut at the changes themselves and say so.
- Name a section by what plays ("kick and hats", "everything but bass"), never by a guessed genre label.

## 4. Find what does not change

- The longest unchanged stretch: the longest run of bars where no row enters or leaves, transitions and in-and-out rows aside. Give its bars, its length in bars and seconds, and its share of the song.
- Quote each part's longest loop from the repetition check (bars and cell length). Without that tool, say which parts repeat the same notes bar after bar.

## 5. Write the map

1. One line: tempo, meter, length in bars and m:ss.
2. A table: Section | Bars | Starts (m:ss) | Playing | Enters | Leaves.
3. Transitions and in-and-out rows, with their bars.
4. The longest unchanged stretch and the loops inside it.
5. What you could not read (audio contents, frozen tracks, missing tools).

Seconds at a fixed tempo: start of bar b = (b - 1) x beats per bar x 60 / bpm.

Before you answer, check: the section lengths add up to the song's length, every row that enters leaves later or plays to the end, and every number in the map came from a read.

Describe, do not judge. Do not say whether the arrangement works; the producer listens and decides.

## Worked example (from the source article's 56-bar song)

Reading notes rather than clip spans changed the map: a first draft that read clips showed drums in every bar, while the note-level map found the kick out for bars 25 to 32, five sections starting at bars 1, 9, 25, 33 and 49, and two 16-bar stretches where only the open hat and rim come and go. The run read 1,242 notes. Lesson: always verify a part's presence at note level before claiming it plays in a bar, and report in-and-out rows separately instead of cutting sections for them.

## Output template

```
Tempo / meter / length: <bpm> BPM, <meter>, <bars> bars (<m:ss>)

| Section | Bars | Starts | Playing | Enters | Leaves |
|---|---|---|---|---|---|
| <name by what plays> | 1-8 | 0:00 | kick, hats, bass | kick, hats, bass | — |
| <name by what plays> | 9-16 | 0:16 | kick, hats, bass, pad | pad | — |

Transitions: <bar, what happens, section it leads into/out of>
In and out: <row, bars where it appears>
Longest unchanged stretch: bars <a>-<b> (<n> bars, <seconds> s, <share>% of the song)
Loops: <part — longest loop in bars, cell length>
Not read: <audio contents, frozen tracks, missing tools>
```

Fill every cell from a read, never from a guess: if a value could not be read, write it under "Not read" instead of estimating it. Keep section names descriptive of the parts playing, and keep judgement out of the map.

## Muse installation note

Source: monody.ai, 'Claude Skills for music production' (9 Dec 2026), mapping-arrangements skill (MIT), copied from the article. Text only; a DAW MCP server (monody or other) is optional and not installed here.
