# Working commands

Run in the film project; `<S>` = absolute path to this skill's `scripts` (quote paths with spaces). Python 3.10+, FFmpeg (libx264), ffprobe: audio index, grids, review. NumPy: measured timing, optional renderer/mixer, pace. OpenCV: compositor/previews. Project environment; nothing installs in the skill. Brisk start: [effects and pace](effects.md).

Summary only — full code/examples/edge cases are in the detail files at the end. Open the matching one before using a tool in earnest.

## Find a score and the right take

Cleared project files or an original recording first. `suggest` searches [70 music selections by 18 artists/ensembles, 57 sound sources](catalog.json) offline (editing idea + source page each). Audition ≥2 different contenders over the same shot (rests, attacks, ending); confirm the recording's terms, keep file + permission record. Loyalty Freak may link albums (confirm that release's licence); BigSoundBank credit = recording page's author.

`--match` all terms; `--prefer` tag-fit ranking; `--shortlist` then favours varied artists/instrumentation. `--used <sheet>` (repeatable) skips linked source pages, never follows links (shared albums exclude several; mirrored/linkless credits can miss); `--avoid` one full title/artist each. Verify credits side by side. `st.audition([("audio/a.wav",9.5),("audio/b.wav",24.0)],"work/compare.wav",seconds=8)` compares 2–8 takes: private 48 kHz stereo WAV, equal excerpts 0.5 s apart, constant gain/fades, shared loudness target lowered if headroom demands; align accents to the same frame; returns `at_s`/levels/gains; keep out of shared packages.

```text
python <S>/sound.py suggest music --prefer "live chamber expressive counterpoint" --shortlist 4
python <S>/sound.py suggest fx --prefer "bristle grain wet" --shortlist 3
python <S>/sound.py suggest music --prefer "plucked mechanical" --used earlier/credits.md --shortlist 3
python <S>/rhythm.py audio/score.mp3 --bpm 117 --out score
python <S>/rhythm.py audio/latch.wav --fx --frame 360
python <S>/sound.py add music theme --file audio/score.mp3 --credit "Track and artist" --terms "License and link" --source "https://example.org/track" --bpm 117 --zero .08 --tags "pulse"
python <S>/sound.py add fx latch --file audio/latch.wav --credit "Recording and creator" --terms "Recorded for this film" --hit 96 --tags "metal click"
python <S>/sound.py list fx --match click
python <S>/sound.py grid music theme --fps 60 --start .08 --seconds 40
python <S>/sound.py grid fx latch --frame 360
python <S>/sound.py verify music
python <S>/sound.py credits music theme --edits "Excerpt edited to picture, faded and mixed with sound effects."
```

Index `audio/library.json` (`--library` overrides), entries preserved; omit tempo/beat = free timing; `--zero` s, `--hit` ms. `credits` rechecks SHA-256, prints public credit/source/terms/edits only (no private/signed data, only takes in cut); reconfirm rights per destination. CC BY: title/artist/original+licence links/edit; Scott Buckley and Kevin MacLeod have own forms.

`rhythm.py`: `--start`/`--zero` are **source seconds**, `--seconds` limits, no `--bpm` = tempo candidates; `map.svg`/`timing.csv` split source vs edit time/frames/attacks/level/bass. Competing phase ≈ offbeat; count half/double-time; never force free playing onto a pulse. Effects: attack ≠ head silence ≠ peak (gear tick ≈11 ms, latch ≈96 ms) — match picture, keep lead-in, trim head if placement <0 at opening, isolate with `--start`/`--seconds`; air reads best at body peak.

## Drive a small motion with a recording

[One load, damped response](type-and-vfx.md#let-a-sound-move-one-part) from a stem. `rhythm.decode(path,rate=48000,stereo=True)`; `rhythm.pressure(samples,(low,high))` maps band RMS (−50→−20 dBFS default) to 0–1 — thresholds by ear/extremes, not calibrated pressure. `start` = first sample's edit time; `.at()` single/array any order; Hann `window_ms=30` delays ≈half width, longer separates tones; several bins/band (1000/`window_ms` Hz); attack 4 ms, release 55 ms — onset = contact, response = material after. `.flex(hz=6.5,damping=.62)`: oscillator at 400/s, same units, <1 rings, =1 critical, signed/overshoot; well below half film rate; test shutter; re-measure stretched audio.

## Listen against one picture

Quick: `st.audition`. Full mixes: `listen.py` (NumPy, FFmpeg `ebur128`, local only); open output `index.html` (`guide.json` = measurements).

```text
python <S>/listen.py master.mp4 --cues points.json --out work/guide
python <S>/listen.py master.mp4 --effects effects.wav --cues points.json --out work/foley
python <S>/listen.py mixes/piano.wav mixes/strings.wav --compare --picture cut.mp4 --cues points.json --out work/choices
python <S>/listen.py mixes/final.wav --compare --speaker --fps 60 --out work/translation
```

Originals linked in place (same drive), untouched; comparison copies private. `--compare` ≤8 aligned takes; `--picture` one H.264 constant-rate cut from zero. Best aligned 48 kHz WAV; mono/stereo 0.4–300 s; `--fps` (60) for audio timelines; output WAV or MP4/AAC with picture.

Effects stem: full-length stereo PCM from zero, same automation/processing/gain/sidechain; verify stem sum first. `--effects` per film in order → private MP4, AAC, no gain change, frame-checked duration; loop action, **S** toggles Full/Effects. Comparison: one gain/take, loudness from `--target` −18 LUFS down if headroom demands, measured post-encode, audition only; **Reveal recording** after choosing by ear. `--speaker`: mono average 280 Hz–6.4 kHz (lost pitch/phase/thin/shrill) — rough, check a device. `--cues` `[{"frame":149,"action":"First strike","before":1.2,"after":2.4}]` (defaults 1.4/2.4; within shortest item); Loop cue; Space/brackets/L/M/arrows/comma/period; browser seek error. Waveform peaks, <180 Hz blue, >2.5 kHz warm; **Mix & controls**: loudness, true peak, worst 100 ms mono drop — listen there before raising anything. Live music by performer/movement/source (Musopen file/movement/ensemble; Open Goldberg = one recording); Freesound item licence only; record edits even if credit voluntary.

## Keep the camera and event in agreement

Pixels/radians; pose maps local→parent; context order translate/rotate/scale. Prefer vectors/native camera to draw.

```python
import sys; sys.path.insert(0, "<S>")
import stage as st
press = st.frame(12, bpm=117, fps=60)
def camera(t):
    p = st.travel(t,.8,1.57)
    return st.Pose.focus((1270,680), st.arc(p,(1270,680),(1000,690),(960,540)), st.zoom(1,4,p))
world = camera(1.2); tip = world.point((1270,680))
handle = world.child(st.Pose(x=1260,y=672,angle=.09))
local = camera(1.4).inverse().child(handle)  # same world pose, new parent
```

`Pose.match` segment→segment; `track` through (time,px,px/s) points (check overshoot); `arrive/settle/travel/zoom/arc` per signature. `Pose.fit` least-squares similarity from ordered correspondences — check exchange motion; position match hides abrupt stops. `st.handoff(out,in,cut)` → `max_px`, `max_velocity_change`; 3D uses projected points, same instant, `point`/`velocity_point` locate offenders; judge vs speed/acceleration/feature size.

### Space moving silhouettes

Project outlines, measure visible edges (no padding/shadow), keep sequence. `st.row_offsets(edges,gap,limits=(80,880))`, `center=480` at rest, blend `travel`/`mix`. Screen-px translations; no `center` = spaced neighbours keep motion; minimises squared shifts; `center` = exact equal gaps; widths kept; blend keeps gap. Fresh projections each sample (feedback drifts); top/bottom vertical; 3D unproject at depth + shadow, remeasure on perspective change; impossible = `ValueError`, recompose/fewer; crossings planned separately.

## Keep type sharp through a camera move

`lettering.py`: `skia-python` + `uharfbuzz`, local sans at real weight/coverage, runs shaped whole, outline in surface transform; complex scripts/bidi/fallback/colour need a layout engine. Specimen before storyboard (new PNG each): `python <S>/lettering.py --specimen type.png --text "Hi 04:25 AV gq" fonts/Regular.ttf fonts/UI.ttf` (blue sans, orange inspect, x omitted + nonzero + `shape` raises; metadata can lie — inspect capitals/punctuation/1/substitutions in real copy, record family/file/licence/axes/decision).

`caption(font,text,size=62,y=.55)`: size at 1080 short edge, y centre fraction, ink-centred, one line, 10%/9% margins; shorten failures, rebuild wide for portrait, assert `fits(box)`. `font_report(file).axes` drives HarfBuzz+Skia; bad axes fail early; confirm static weights; manual real-size check. Native text: product metrics; `select("word")`/`clusters` preserve spacing ([type-and-vfx.md](type-and-vfx.md) pinned/reveal); `width` = advances, `ink` = curves, boxes l/t/r/b pre-camera; pre-check values/kern pairs, `tnum` by eye; long label = better shot.

Moving camera: `st.sample_count(witnesses,t,fps=60,shutter=.42,spacing=2)` (cap ~32, verify capped spacing), margins ≥24 px throughout, `ink` bounds, keep first/last/nearest frames, `samples=exposures` at fastest parts, cuts via `cut=True` + render `cuts`, real-speed check. 125 px/f × .36 = 45 px: 6 samples 7.5 px spacing, 23 <2 px. Samples only where fast, or less exposure; `spacing=1` fine features; no cuts in velocity estimates.

### Stabilize moving thumbnails

Shrinking tilted detail may skip mips: compare with area-reduced reference; shimmer → `st.raster_passes(source,size,opacity)` ≤2 source-over draws, opacities summing to requested. Output-px midlines, opaque sources, cached area-filtered sizes, same bounds, clip once; transparent = premultiplied shader, steep = anisotropic; controls/text/pointers at final resolution.

## Render and mix

`scene(t,frame)` → RGB `(1080,1920,3)` uint8; t = positions, frame = stepped/impacts/signs/shot; alpha/AA correct, holds sharp.

```python
st.render(scene,"contact.mp4",40,start=330,stop=400,samples=3)
st.render(scene,"picture.mp4",40,fps=60,cuts=[360,1590],samples=lambda t:5 if 5.2<t<6.7 else 2,
          threads=4,cache="work/parts",chunk=240,inputs=[__file__,"fonts/Regular.ttf"],revision="take 1")
hit = st.Cue("audio/latch.wav",360,96,0,.24,-12,"latch",pan=.12); print(hit.contact())
st.finish("picture.mp4","launch.mp4",40,60,bed=("audio/score.mp3",.08),cues=[hit],ducks=[(360,.16,.08,5)],log="cues.json")
```

Unique revisions; `st.expose` stills (`linear=True` bright reflections); `check(frame)` policy/second; test budget first. Recovery: Python-file scene, everything in `inputs`, `revision` for outside changes, deterministic incl. samples; 240f parts SHA-256-reused, packet-copy assembly with PTS/DTS checks, destination protected, room for parts+picture; omit cache set together = continuous; inspect joins. `Cue`: file, frame, **source hit ms**, trim/length s, peak dBFS, action, `pan`/`speed`/`reverse`/`tail`; duck (frame,lead,recovery,dB); same frame picture+sound.

Click: `contact()` `rise_ms`/`peak_ms` vs picture contact (+ = late), `source_ms` untrimmed. `at_peak()` audition (−20/+35 ms; narrow on `multiple`, widen on `edge`); ear for rolls/breath/swells; key pre-travel; own filters via `st.contact(dry,hit_s)`. Bed array or `st.music_cut` frame-aligned with pre-beat overlap; `mix_audio` premix; `finish` loudness pass + AAC mux, picture unchanged, remeasure. `sync_cues` same Cues → `review --cues` (±85 ms, + = late); `find_hit` edited take, loops/tails/processing mislead — listen before shifting.

### Follow the picture in stereo

Track point/group centre in final projection; separate separating groups. `dry.follow([(350,958),(355.5,800),(360,568),(365,522)],width=1920,reach=.6)` replaces pan; reach = edge balance, offscreen clamps, frames increase, holds outside, subframe fast turns, one shot. `sound(fps)` contact; same fps everywhere; follows edited contact; mono power constant, stereo content kept; check mono/quiet.

## Check color on a short proof

Representative frames, same pipeline+muxer; dark neutral/pale/brand vs source. `python <S>/review.py proof.mp4 --color-only` (limited Rec.709 H.264): expect 1/1/1, full-range 0; (2,2,1) hides behind merged reports; partials checked manually. Full-range RGB for Rec.709 — convert, then mark, inspect mux:

```text
-vf "scale=in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv
```

HDR/wide/other transfers convert upstream; tagging changes no values.

## Review a delivered file

### Read the script on its own

Plan fields: `line` actual editorial words, `role`, `label` editor text, `readable` first legible frame, `read_until` first failed frame, `carry`/`feature`. `python <S>/review.py --plan edit.json --seconds 6 --fps 60` → JSON, no movie needed. Read lines in sequence (purpose timing, demo vs story gaps); overlaps once in `clear_frames`; no score proves quality.

### Play the words before there is a movie

`--html --out work/rehearsal`: Space/arrows/Shift-second, line jump, repeat isolate, green = clear union, drag timeline, `#film-2@87` position (score reselected on reopen). Repeated `--plan`/`--name` compare (shared ≥3-token lines; noun swaps hide sameness). **Add audio** local, forgotten on close; neutral type — verify in export. Export `--launch --edit --html`: **Script** loops clear intervals, **Words only** neutral rehearsal (off = real font/occlusion), **Frames** prev/first/mid/last/next sheets, **Reads** incl. nonverbal; sheets recognise nothing.

Edit map: from 0, increasing frames, beat to next beat; `sample` absolute or middle; `kind` product/action/result/context/effect/copy/brand; `feature` exact spelling; first three counted, absences listed. **Edit** jumps/loops, **Frames** ≤24/PNG; compare `edit-01.png`/`overview.png`.

```text
python <S>/review.py launch.mp4 --fps 60 --size 1920x1080 --seconds 40 --max-peak -1 --web --auto --html --cues cues.json --frame 1590 --detail 360 960 540 --width 256 --out proof
```

`proof/index.html` (movie by path; strips sign off, browser seek imprecise). **Compare cut** B same duration in-tab, all data = A, match mix/cadence, also muted. `--detail FRAME X Y` clamped native crop, `--width`, scanline row Y 6 rows/frame; points share decode. `overview.png`, `strip-*.png` amber requested (`--radius`, `--at`). `report.json` indices/anomalies/errors; `delta.csv` change/luma vs (L+R)/2 peak (cancellation possible); `--cues` JSON/CSV, offsets identify no sound; evidence `match`/`weak`/`ambiguous`. `--web` preset only (progressive H.264 yuv420p limited 709 square constant 48 kHz AAC matched starts). `--minimum`, `--strict-cadence` (incl. 24/25/30/50→60; slow/blend hides), `--silent`, `--auto` inspect extras. Suggestions ≠ failures; recheck mux after repair.

## Choreograph a line and a change of shape

[Shot method](launch.md) first; [motion.py](../scripts/motion.py) exact positions, no style. Detail file has code.

Word/image exchange: baseline held, ink-centred, middle swapped (f90), shutter-wide positions, real image in returned rect; width-test all frames, parent clip, true width/subframe, RTL visual order, ligatures intact. Travelling line: rigid word, pose from curved edge (`Polyline.pose`, +offset down LTR, closed wraps, unwrap angles); `quad_gap` bounds (0/<0/>0), full shutter, stroke included, counters separate. Shape→opening: pinned landmarks by **vertex index** (1–4, first = seam), arc-length pairing, winding aligned, holes separate; area misses self-intersection. Material reveal: `ridge` coverage + vanishing response, [0,1] masks, shared units; `reveal_mask` cellular; `center_mark` once, settled hold. Tip: `imprint` first-touch solve, same path tool/mask, bake, fractional sampling, `develop`/`wet`; split lifts/coats, earliest wins, tight crop (~63 MiB/1080p at 2/axis).

## Test the opening without a title or a soundtrack

Withhold brief/filename. `python <S>/study.py launch.mp4 alternate.mp4 --first-look --out work/look` (NumPy/FFmpeg, packet-per-picture). `01-open.png`: 16 slot middles/6 s (first third <18 s) — write product/promise/audience at phone size before `01-rest.png` (25 slots). Same order per film; `times.json` frames/times; holds repeat; private originals; confirm stills in full-speed playback.

## Read every other frame

Streamed local movie, fresh folder, **private sheets**.

```sh
python <S>/study.py sample.mp4 --every 2 --out work/survey
python <S>/study.py montage.mp4 --every 2 --panel all --out work/four
python <S>/study.py montage.mp4 --every 1 --panel br --span 70 103 --out work/corner
python <S>/study.py sample.mp4 --every 1 --span 135 145 --ink dark --region .42 .44 .64 .55 --out work/word
```

Overview first, key second + preceding context; L→R T→B, number = original frame, right = seconds; note readable/quiet/interruption; still words → surrounding space. `--span` [start,stop); `--every 1` at transfers; ≤160 pics 448 px, survey 192; elapsed time across rates. Panels keep numbers/clock. `-check-` possible one-frame changes — inspect joins. `sequence.json` frames/extra/motion (mean abs change, first 0); cut/camera/exposure alike. Word measure: fractional `--region`, `--ink`, all positions; bounds preview px, centre/size % whole view, `touches_region` clipping; luma-128 includes neighbours — verify silhouettes/baseline by glyph.

## Compare two moments

`python <S>/study.py wide.mp4 narrow.mp4 --pair 75 118 --before .45 --after .75 --out work/entrance` aligns events at zero (new folder; `--sound` private excerpts; `--views br full` four-up). Arrows, **0** origin; muted then each soundtrack; anticipation/direction/wobble/stop; try shot order. **D** drag reading areas (inside → around → unmarked); still line/fast frame common. Legibility/surprise decide; copy no art. Overlap timeline steps on either picture; amber origin; `pair.json`. Graph ≤544 px, ≥22-level change, dot = change centre (can mislead); 6 px box grid, background counts, `tiles` base64 bytes/cell. Audio interval peaks; browser lag — review for measurement. One movement ≤6 s.

## Measure a motion reference

≤352 px stream, presentation timestamps; tracking needs `opencv-python-headless` (absent = unavailable, `--tracking on` requires). New output.

```text
python <S>/study.py reference.mp4 launch.mp4 --out work/movement.json
python <S>/review.py launch.mp4 --web --fps 60 --seconds 45 --edit edit.json --launch --html --out work/launch-review
```

`changes` ≤8, ≥0.6 s apart; tenth-second ≥22-level samples miss transitions — step joins. `scale_runs` >1.4%/interval, |log| ≥0.073; `nearby_reversals` 1.5 s; `tracked_fraction` availability. `final_image` union offsets % (blind to brand/grain/text); `quiet_tail_seconds` >0.1% change; confirm centred ending. `--launch --edit` `carry`/`motion`/`readable`; **Reads** loops interval, `read_until` first outside (total = end hold, overlaps ok). Example: clear f69, picture f90, covered f123 = 0.90 s read 69–122.

## Detail Files

- `references/tools-audio.md` — all sound examples/behaviour. Open with `muse.read` before choosing/indexing/auditioning/comparing recordings.
- `references/tools-camera-type.md` — Pose/handoff/row_offsets, lettering, exposure, raster_passes code. Open with `muse.read` before camera/type work.
- `references/tools-render-review.md` — render/cache/Cue/stereo, colour, rehearsal/edit-map, all review flags. Open with `muse.read` before rendering/mixing/reviewing.
- `references/tools-choreography.md` — exchange/travelling-line/contour/ridge/imprint code. Open with `muse.read` before choreography.
- `references/tools-study.md` — first-look, frame sheets, pair comparison, measurement. Open with `muse.read` before reference study.
