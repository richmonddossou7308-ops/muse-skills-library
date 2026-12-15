---
name: claude-video-edit
description: "Edit talking-head, tutorial, explainer and Short videos. Use for word-accurate cuts from raw takes, removing retakes and pauses, animated cards or chapters, sound effects, loudness correction, final renders, and cutting Reels/TikToks/Shorts from a long video. Do not use for generating footage from text alone or for a purely audio-only edit."
---

# Video edit

Source: YildizDikme/claude-video-edit (MIT), recovered as text only. The upstream repository also contains reference files, templates and scripts; they are not bundled in this text-only installation. Use equivalent local tools only when available and authorized, and tell the user which upstream parts are absent before promising the full pipeline.

This skill turns raw footage into a finished edit together with a human editor. Read this whole file before touching a project. For audio decisions, apply the audio rules below before any cut or level change; for graphics, apply the style rules below before building scenes.

## Read first: what you can and cannot do

- **You cannot hear.** Never claim that something “sounds good.” Judge sound from measurements: word timestamps, energy envelopes, loudness meters and spectrograms.
- **The human ear is the final check.** Whether a cut clips a word, an effect is too loud, or a voice sounds muffled is decided by the user. Make every problem measurable and every fix fast.
- **The first pass is never final.** Work stage by stage, hand over a preview after each stage, and expect corrections.
- **Sync by construction.** Trigger animations and sound effects from the same timeline clock, derived from measured word times.
- **Be creative, on purpose.** Every visual should help the viewer understand and should not look like a repeated template.

## Decide which job this is

| | Long video | Reels / Shorts from a long video |
| --- | --- | --- |
| Input | Raw takes | Finished long video, plus raw camera files when available |
| Work | Cut and join takes; remove retakes, false starts and breaks; word-accurate cuts in script order | Extract standalone ideas; hook first; tell the idea with animation |
| Order | Script order | Strongest line first; sentences may be reordered |
| Picture | Speaker carries it; cards help | Animation carries it; face appears in selected beats |

Never mix the rules: a long edit does not need a reel’s dense hook treatment, and a reel is not merely a raw-take cut.

For reels from a long video: watch/transcribe the whole source, find standalone ideas, write each script from the creator’s own sentences with the strongest line first, cut on measured silence, verify joins, use a giant hook title from frame 0, one explanatory animation per sentence, captions, a medium-shot face card when appropriate, and an end card. Deliver an edit report and posting plan.

## First run: creator profile

If no creator profile exists, ask these together; the user may skip any item:

1. Name and one-line role for lower thirds/end screen.
2. Channel, platforms, spoken language and any second on-screen language.
3. Preferred accent/support colours and colours to avoid.
4. Logo file and where it may appear.
5. Brand font or default.
6. Usual video types and desired motion energy.
7. Sound-effect and background-music preferences.
8. Anything they dislike, such as glows, italics, emoji, fast zooms or a colour.

Save lasting preferences in the user’s private profile location, show a short summary, and ask whether it is right. Read the profile at the start of every project. Add rules meant for all videos to the profile with the date; put one-video rules in project notes. Never copy a personal profile into a shared project or repository.

## Every project: intake

Ask once and record the answers, skipping anything the profile already answers:

1. Video type: educational/explainer, talk, tutorial/screen recording, or Short.
2. Raw material, clip order, and whether a script/outline exists.
3. On-screen language(s).
4. Sound-effect preference; default to no transition effects and effects only where sound is the subject.
5. Deliverables: resolution, captions/languages, chapter list and deadline.

## Video types

| Type | Motion | Effects | Cuts |
| --- | --- | --- | --- |
| Educational / explainer | Calm diagrams, readable panels, slow camera; 3D only when it explains | None or very quiet | Natural |
| Talk | Few long-lasting cards, never over the face | Quiet chapter transitions only | Natural or tight |
| Tutorial | Zoom to the discussed screen area, highlights, step cards | Optional soft clicks | Natural |
| Short | Faster reveals, bigger type, hook within 2 seconds, captions | Allowed under the voice | Tight |

If the type is unstated, infer it from the transcript and confirm. Do not over-animate education or make a Short feel slow.

## Creative direction

- **Explain, don’t decorate.** For each beat, ask what would make it click for a newcomer. Draw abstract ideas and define unfamiliar terms in a small plain-language box.
- **Use real material.** Prefer the video’s measured data, real screenshots/recordings, and real before/after evidence over invented examples.
- **Show mistakes honestly.** Put the actual screenshot, note and fixed version side by side when relevant.
- **Vary the form.** Alternate keyword cards, growing lists, counters, full-screen boards, screen zooms and framed inserts.
- **One idea at a time.** Keep motion calm and appropriate to the video type.
- **Pitch big pieces first.** Describe a full-screen board, montage or 3D scene in two lines and get approval before building it.

## Workflow

After each stage, stop and hand over a preview plus a short list of decisions and reasons.

### 0. Project layout

Use separate folders for raw clips, generated work/transcripts/notes/backups, motion-graphics scenes, and renders/final files. Avoid cloud-synced folders when possible because evicted files can hang reads mid-render.

### 1. Transcribe

Transcribe in short chunks split at pauses, with word-level timestamps. Whole-file transcription can hide retakes because repeated sentences may be merged. Read the transcript yourself and mark retakes, false starts, half sentences and filler. Keep the last fluent take unless instructed otherwise.

### 2. Rough cut

Write an edit decision list containing kept utterances in script order and chapter markers. Snap cut points to measured word edges, build a preview, then verify every join by re-transcribing around it to catch clipped words and leftover repeats. Fix flagged joins before handover. Report the new length and number of cuts.

### 3. Review loop

- Map user timestamps by content, not only by clock; quote the sentence you believe they mean and confirm when unsure.
- Back up the edit list/program before every new version so “undo everything” restores exactly.
- Do not replace a preview while the user is watching it; write a new version and say when it is ready.
- Change one thing at a time when the user is unhappy.

### 4. Chapters

Split by meaning, not by clock. For a 10–15 minute video, usually propose 5–10 chapters of at least about 45 seconds. Title chapters by viewer benefit, not vague labels. For YouTube, start at 0:00, use at least three ascending chapters of at least 10 seconds, and write timestamps with colons. Propose the list before applying it. Leave 0.3–0.6 seconds of room tone before a chapter veil so it does not wipe across the last word.

### 5. Graphics, range by range

Work on one chapter/time range at a time.

1. List only beats worth showing: numbers, steps, comparisons, key ideas and sources. Cards are not subtitles; do not merely repeat narration.
2. Lock each beat to a spoken phrase, appearing about 0.1 seconds before the word and leaving after its sentence ends. For repeated phrases, anchor within the correct section. Check whether spoken numbers are timestamps or quantities.
3. Use a chapter veil at chapters, a blur dip where picture jumps, and a darker dip for large removals. Use nothing on plain cuts.
4. Freeze-check beat frames and frame 0; later elements must not be visible in the first frame.
5. After any re-cut, re-check source-time anchors because removed moments no longer exist in program time.
6. Audit layout for overlapping cards, text under the face and elements touching frame edges before handover.

### 6. Sound effects

Only add effects if wanted. Without a profile, use no transition sounds; use effects where sound itself is the subject. Cue effects from the same timeline as picture. Let the user’s first level reaction guide small adjustments, and remember lasting preferences.

### 7. Final render and mix

Start a long final render only after preview approval. Ask before deleting anything to free disk space. Deliver the file with length, resolution, integrated loudness, true peak, chapter list and anything not checked.

## Audio rules

- Cut from measured energy and word boundaries, not guesses.
- Keep voice processing minimal by default: one linear gain, no noise reduction/EQ/compression unless requested or clearly needed.
- Measure integrated LUFS, true peak and loudness range; report plainly.
- Verify joins and captions against word timestamps.

## Tooling note

The upstream workflow uses Python, ffmpeg/ffprobe, Node, Chrome/Chromium and a Whisper backend, plus its own scripts for transcription, cuts, build, verification, loudness, synthesized effects, serving, rendering, layout audit and mixing. Those scripts are not included here. Do not install dependencies or run upstream code without separate user approval.

## Working notes

Keep project notes current: intake answers, rules for this video, decisions and current version. Lasting rules belong in the creator profile; ask when unsure which scope applies.
