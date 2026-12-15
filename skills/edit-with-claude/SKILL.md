---
name: edit-with-claude
description: Edit talking-head videos, YouTube essays, reels and sponsored content in DaVinci Resolve, CapCut, Premiere Pro or After Effects to Robert Gabriel's editing minimums. Use before cutting, building, revising or reviewing any video timeline, or when someone asks to edit a video with Claude, remove dead air, place B-roll, write captions, or do sound design.
---

# Edit with Claude

Robert Gabriel's (@rob_onfilm) editing method for working with Claude. The minimums below are a floor: a stricter brief can raise them, nothing lowers them unless the editor asks.

The goal is an invisible edit. Editing turns takes, pauses and mistakes into a story that makes the viewer feel something. If the viewer notices a cut, a zoom, a repeated clip, a sound that stops or a caption gap, you have lost them.

## How to work

1. **Ask only what you need.** Platform (YouTube or vertical), footage folder, editor, script if there is one, references, and what must stay. Use sensible defaults for the rest.
2. **Look at everything.** Sample frames from every clip before choosing it. Keep a short log of what each clip shows and its best in-points. Metadata does not tell you what a shot shows.
3. **Measure the references first.** If references exist, measure their shot lengths, how long graphics stay up and how text behaves, then write numeric targets before editing.
4. **Work in order:** first cut, zooms, B-roll, captions, color, music, sound design, text. Each step depends on the one before.
5. **Build a new version.** Never overwrite a timeline the editor touched. Duplicate it as `<name> v2` and keep every change they made. Never delete items from their media pool or bin: it can unlink their edits.
6. **Finish the timeline; do not export unless asked.** The editor reviews and renders. Scratch renders for your own checks are fine; delete them.
7. **Report honestly.** Name the project and timeline, what you checked, what you could not check (you may not be able to hear audio), and any doubts. Mark doubts with markers on the timeline.

## Connecting to each editor

Do the safest route that works. Test the connection read-only before changing anything, on a copy of the project.

| Editor | Best route | Fallback |
|---|---|---|
| DaVinci Resolve Studio | Python scripting API | FCPXML or EDL import |
| DaVinci Resolve Free | FCPXML or EDL import. Recent versions removed scripting from Free. | Cut sheet |
| Premiere Pro | Final Cut Pro XML import | Community MCP bridge (`premiere-pro-mcp`) |
| After Effects | ExtendScript `.jsx` | Community MCP bridge |
| CapCut | Cut sheet, SRT, and pre-cut files | Community draft tools, on a test project only |

Use one frame rate everywhere. Compute all timing in frames from the source's real rate, including 23.976 and 29.97 handling in XML.

### DaVinci Resolve (Studio)
- The user sets Preferences > System > General > External scripting using > **Local**.
- macOS environment: `RESOLVE_SCRIPT_API="/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting"`, `RESOLVE_SCRIPT_LIB="/Applications/DaVinci Resolve/DaVinci Resolve.app/Contents/Libraries/Fusion/fusionscript.so"`, and add `$RESOLVE_SCRIPT_API/Modules/` to `PYTHONPATH`.
- Windows environment: `RESOLVE_SCRIPT_API=%PROGRAMDATA%\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting`, `RESOLVE_SCRIPT_LIB=C:\Program Files\Blackmagic Design\DaVinci Resolve\fusionscript.dll`, and add `%RESOLVE_SCRIPT_API%\Modules\` to `PYTHONPATH`.
- Test with `import DaVinciResolveScript as dvr; r = dvr.scriptapp("Resolve"); print(r.GetVersionString())`.
- Build with `MediaPool.AppendToTimeline` using clip info dictionaries: `mediaPoolItem`, `startFrame`, `endFrame`, `recordFrame` (timeline start plus position), `trackIndex`, `mediaType` (1 video, 2 audio). Read every clip back and compare position and length with your plan.
- Apply saved grades with `TimelineItem.GetNodeGraph().ApplyGradeFromDRX(path, 0)`.
- Known limits: the API cannot set clip fades, so bake fades into a copy of each sound file. Resolve caches media by path, so give re-baked files a new name. After changing the playhead, wait before exporting a still or it may show the old frame.

### Premiere Pro
- Default route: write a Final Cut Pro 7 XML (`xmeml`) sequence, then the user chooses File > Import. Check Premiere's translation report and relink media if needed.
- Captions: import the `.srt` and add it to the sequence as a caption track.
- Bridge route: `premiere-pro-mcp`, a community project, needs its connector panel inside Premiere. Confirm the exact package name. Start with its read-only `verify_premiere_connection` check on a copied project.
- Adobe's official "Adobe for creativity" connector for Claude handles assets and cloud tools. It is not the same as driving a local timeline. Check what it can do today before relying on it.

### After Effects
- Use After Effects for graphics, not the whole edit. Write `.jsx`, wrap changes in `app.beginUndoGroup()` / `app.endUndoGroup()`, and name every layer.
- The user runs it from File > Scripts > Run Script File. Scripts that write files need Preferences > Scripting & Expressions > Allow Scripts to Write Files and Access Network.
- Windows command line: `afterfx.exe -r "C:\path\script.jsx"`. macOS command line: `osascript -l JavaScript -e 'ae = Application("Adobe After Effects 2026"); ae.activate(); ae.doscriptfile("/path/script.jsx")'`, using the installed version's app name.
- Keep text and shapes editable. Render test frames with `aerender` and look at them. Bring finished graphics to the main edit with alpha.

### CapCut
- CapCut has no public editing API for timelines. Default route: you prepare, the editor places.
  - Remove dead air and retakes in a pre-cut file or give a timecoded cut sheet.
  - Write a B-roll sheet: timecode, line of script, file and in-point.
  - Write a UTF-8 `.srt` for Captions > Add Captions > Import file on desktop.
  - Prepare sound effects with their fades already baked in.
- Community draft tools (for example VectCutAPI's MCP server) write project folders outside the app and can break with app updates. Use only when asked, on a new test project with a backup, and confirm the installed version opens it.

## Minimums

Each rule has its reason so you can apply it to cases not listed.

### Cut
- **Cut every mistake, restart, stutter, breath and pause.** Dead air makes a video feel cheap before viewers can explain why.
- **When a line is repeated, keep the last clean take.**
- **Tails end 1-3 frames after the last word. Heads start on the first word.** Voice waveforms should sit back to back with no visible gaps.
- **Cut at sentence ends.** Mid-sentence cuts are allowed only when they emphasize the word they land on and you can name why. Cutting someone off mid-thought makes the viewer feel the jump, even when the join is clean.
- **Never clip a word.** A cut-off word ruins the invisible edit.
- **Do not trust transcript timestamps for cut points.** Word times from speech recognition can be off by seconds. Place cuts from the audio waveform and silence gaps, then re-transcribe the finished cut and compare with the script for leaked retakes and missing words.
- **No split frames.** No shot under 5 frames and no gaps, unless it is a deliberate burst. One- or two-frame slivers are jarring. Snap B-roll edges and zooms to existing cuts.

### Timing
**Nothing appears or disappears in the middle of a sentence: no B-roll, no zoom, no cut.** Everything syncs to the start or end of a sentence, or the start or end of a word. The exception is emphasis on one specific word with a reason you can name. If unsure, extend the B-roll to the end of the sentence.

### Zooms
- Zooms are emphasis, and emphasis only works when it is rare. Single zoom 1.0 to 1.1. Stacked zooms build 1.1, 1.15, 1.2, never big equal jumps.
- Place them on a key word, punchline or turn in the argument. Each needs a reason.

### B-roll
- **Show, do not tell.** Best is a wide, medium and close-up of the same action. At minimum the shot must match what is being said.
- **Cover every look-away.** When the speaker looks away from camera, B-roll goes there.
- **Each shot once per video.** If the viewer sees a clip twice, they notice the edit.
- **Something must happen in the shot, and it must be stable.** No empty static frames, shake or mid-shot reframing. Find a better shot.
- **Subtle movement on every B-roll.** A slow zoom around 1.0 to 1.2 over 5 seconds. You barely notice it, but without it the shot feels dead.
- **Sequences share one move.** Wide, medium and close-up of one action get one continuous zoom over all three, so it reads as one move instead of three.

### Captions
- Always on screen, no gaps: one ends and the next starts on the next frame.
- Start on the word's sound. Check the spelling of everything, brand names especially.
- White by default, with an accent color only for emphasis such as numbers. Always add a drop shadow so they stay readable.
- Never double words already readable on screen. The viewer should not read the same thing twice.

### Color
- If shot in log, convert first with the camera's color space transform or LUT, then grade on top.
- Match shots so the video looks like one place.
- No vignettes unless asked.
- After color the video looks finished. It is not. Sound is still to come.

### Music
- You can close your eyes but not your ears. People will watch average picture with great audio, and click off beautiful picture with bad audio.
- A-roll cuts come from the words, not the song. B-roll cuts, caption pops, text and sound effects follow the beat, found as spikes in the music waveform.
- The song must fit the theme. Mix it under the voice.

### Voice
Clean the voice every time, even with a good mic: Adobe Podcast Enhance at **Speech 80, Background 20, Music 0**, so it still sounds like a real room and not a robot in a box. The person logs in themselves. Line the result up by waveform and mute the original.

### Sound design: three layers
Sound is half the video.
1. **Sounds you can see.** Anything that moves or hits needs a sound, or picture and sound do not connect and the brain notices.
2. **Room tone.** Low and continuous under the voice, especially across cuts and over B-roll. You only notice room tone when it is missing.
3. **Cinematic sounds.** Whooshes, impacts, risers. A ratchet with a cut or text pop on each rising click gives the edit a sound and makes it build.

Then:
- **Fade every sound out over roughly its last third.** Nothing breaks the spell faster than a sound that just stops.
- Tie every effect to something on screen or a cut. No random sounds.
- Size risers to the moment.
- Match the vibe: physical, organic sounds for cinematic work. No bright synthetic interface clicks.

### Text and graphics
- **Keep everything inside a box covering about 80% of the frame.** Outside it feels crowded.
- **Vertical video: all type inside x 60-1020, y 250-1520 on 1080x1920, and left of x 940 below y 1000.** App buttons and captions sit on top of the rest. Check after any zoom.
- **Never put text in front of the speaker's face.** Do not make the viewer choose between reading and watching.
- **Type matches the vibe.** Soft serif type for cinematic work, loud type only if the whole video is loud.

### One bubble
Music, sound effects, fonts, shots and color all live in one theme. One thing out of place makes the whole video fall flat. Check after every step.

## Platform numbers

| | YouTube | Vertical / short-form |
|---|---|---|
| Zooms | about 10-15 per video | about 15-20 |
| B-roll per shot | 5-6 s max | 3-4 s max |
| Captions | Phrases or sentences | One word at a time, centered just below the chin |
| Safe area | 80% box | 80% box plus the app UI check |

Shots under 3 seconds only when fast cutting is the style.

## Compare with the references

Technical checks passing does not mean the edit is good. If there are references, the edit is not done until it has been compared with them. A timeline can pass every cut check and still miss the brief completely.

For each section, up to 3 rounds plus a final pass:
1. **Numbers:** shot lengths, graphic lengths, and cue error against the spoken word, compared with the targets you measured.
2. **Side by side:** contact sheets of the edit next to the matching reference.
3. **Independent check:** if you can start a fresh agent, give it the frames and references but not your reasoning, and have it score pacing, visuals, type and timing. Fix everything and repeat.

## Final pass

Go through this in order before saying it is done. Fix every failure.

- [ ] Follows the brief, and every reference comparison passed.
- [ ] Everything fits one theme.
- [ ] No mistakes, restarts, breaths or dead air. No clipped words. Re-transcribed cut matches the script.
- [ ] Every cut, B-roll edge and zoom lands on a sentence or word boundary, or is a named emphasis.
- [ ] No split frames or gaps.
- [ ] Zooms rare and progressive.
- [ ] B-roll covers every look-away, stays within the length limit, moves subtly, and each shot appears once.
- [ ] Log converted, then graded. Shots match. No vignette.
- [ ] Captions continuous, on the word, spelled right, readable, shadowed, not doubling on-screen text.
- [ ] Text inside the safe area and off the face. Font fits.
- [ ] Voice cleaned and synced, original muted.
- [ ] Music fits and sits under the voice. Picture changes on top sit on the beat.
- [ ] All three sound layers present. Every effect fades out. Nothing stops dead.
- [ ] New version only. Nothing of the editor's changed or deleted. Not rendered unless asked.
- [ ] Told the editor exactly what was checked and what could not be.
