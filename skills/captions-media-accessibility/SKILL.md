---
name: captions-media-accessibility
description: Provider-independent captions/accessibility direction: plan, author, review, localize, burn in, export and QA captions, SDH, transcripts, audio description, muted readability. Not for kinetic styling alone.
---
# Captions and Media Accessibility
Source: calesthio/generative-media-skills captions-media-accessibility (MIT, text-only recovery).
Captions are production assets, not polish.
Legal claims: name standards, recommend qualified review; file alone promises nothing.
## When to use / When NOT to use
- Use: caption/SDH/transcript/audio-description planning, QA, localization.
- Use: muted mobile readability, flashing/motion safety.
- Not: kinetic styling alone; post captions/hashtags.
## Classify first
- Content: prerecorded/live/audio-only/video-only/silent social.
- Need: deaf/HoH captions, translated subtitles, SDH, transcript, description.
- Target: social burn-in, web sidecar, broadcast, training, archive.
- Risk: visual text, charts, multi-speaker, lyrics, flashing, low contrast, UI overlays.
- Truth: locked mix/final picture; ASR/TTS drafts are starting points.
## Standards facts
- WCAG 2.2 prerecorded captions A 1.2.2, live AA 1.2.4, description AA 1.2.5.
- Flashing max 3 per second unless below thresholds (2.3.1).
- Contrast floor 4.5:1, large text 3:1, as burned-pixel design target.
- Closed toggles, open permanent, subtitles translate, transcripts untimed.
- Quality: accuracy, synchronicity, completeness, placement.
- WebVTT UTF-8, WEBVTT header, period ms, ordered cues.
- SRT counter/timing comma ms/text/blank, UTF-8 delivery.
- Platform guides are platform-specific, not universal law.
## Heuristics
- Sidecar preferred when supported; burn in only when always-visible required.
- Keep editable master even when burning in.
- Edited captions final; auto-captions are draft alignment.
- Cues 1-2 lines, balanced, phrase breaks, readable duration.
- Compress only nonessential redundancy, preserve key vocabulary.
- Appear near onset, leave near end, no overlaps, never lead reveals.
- Reposition off faces, lower-thirds, UI, charts, legal supers, controls.
## Master inputs
- Locked video/audio, final script/transcript, speaker list/pronunciations.
- Glossary names/products/terms, music/lyrics status, on-screen text list.
- Formats, timecode policy, language tag, style guide.
## Per-cue rules
- Words in order; paraphrase only when permitted/necessary.
- Preserve tone, meaningful slang/repetition/hesitation.
- Speaker ID when picture does not; names only after reveal.
- Non-speech audio only when meaning/mood/safety/story needs it.
- Lyrics when audible/important, subject to rights.
- Never reveal mystery speaker/twist early.
## Breaks and timing
- Break at clause/phrase; never split article-noun, name, aux-verb, prep-object.
- Align to final audio, avoid flicker gaps, readable interruptions.
- Fast legal text: push back, do not shrink captions.
## Burned-in design
- Contrast on all representative frames; box/shadow/stroke/gradient as needed.
- Phone-size preview, platform UI margins, never over faces/products/charts.
- Kinetic captions are not accessible captions if words omitted/too fast/low contrast.
- Colour alone never encodes speaker/meaning.
## Transcripts/description
- Basic: speech, speakers, meaningful sounds, cleaned ASR.
- Descriptive adds essential visuals/on-screen text/actions.
- Integrated description cheapest: narration says essential visual.
- Present-tense observable facts, before/during moment, not over dialogue.
## QA
- Accuracy/sync/no overlap/1-2 lines/duration/speaker per cue.
- UTF-8 valid syntax, ordered cues, language tag, master archived.
- Contrast/safe zone/muted legibility/flashing frames checked.
