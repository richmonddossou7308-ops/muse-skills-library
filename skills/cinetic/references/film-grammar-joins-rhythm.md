# Film grammar: join classes, cadence and silences

Build detail for [film-grammar.md](film-grammar.md): how each join class is built, the `JOINS` export the join test reads, rhythm (pace curve, measured cadences, designed silences), Devices slots by concept family, action clarity, escalation, the two clocks, and shot and beat lengths.

## Join classes

| Join | How to build it |
|---|---|
| **Carry the subject** | The object the eye is on at the end of A (about a sixth of the frame tall or more) is the object at the start of B, at the same screen spot and within 10 % of its size; the new world assembles under or around it, or arrives while it moves (`MorphBox`, `DiveInto`). |
| **Match on shape** | End A on a silhouette (a phone edge-on, a dark card, a ring, a bar) and start B with a different object of the same silhouette at the same place and size; hold it 4-8 f before it changes (`ShapeMatch`). |
| **The word still being read** | The sentence continues across the cut at the same baseline (the second half arrives on the new picture), or the line stays fixed while what is behind it swaps, or the key word lifts out of the line and becomes the next scene. |
| **Movement through the cut** | Cut on the fastest frame of an accelerating exit (whip, rise, pull-back); B starts moving the same way at the same speed and decelerates; motion blur on both sides; the whole frame moves (`WhipGate`, `Shove`). |
| **Cause and effect** | A ends on the action (a press, a send, a drop); B is its result forming (6-20 f of development) where the action happened (`WindowOpen` from the pressed button into its window, `GrowIris` into a full scene). |
| **Camera into or out of the object** | Dive through a shape until the frame is fully covered, rack focus between two layers over a background that stays, or pull back from a detail until it is one of many (`DiveInto`). |
| **Material bridge** | Only with the film's own texture, and only when it builds the next image (the pile's cells become the next word); never generic noise (`DotReveal`, `BlockBurst`). |
| **Hard cut on the beat** | Right on the story's turn, the second turn and the cut into the mark; elsewhere only on a music event (a kick, a drop, a stop) or a new act in a tour that opens mid-action, and there the join carries the subject wherever it can. Both sides move: A on its fastest frame, B already moving ([cut on motion](film-grammar.md#45-cut-on-motion)). Never two in a row. |

## The `JOINS` export

`node scripts/frames.mjs joins` exports every join at real size: the whole move, from 2 frames before its first
to 4 after its last, 960 px cells in rows of six, one image a join (`--full` for 1920 px cells).

The film exports its joins beside `T`, so the command needs no list: `export const JOINS = [{ at: T.turn, len: 14 },
{ at: T.dive, len: 20 }];` (each move's first frame, where anything of the join starts to move, and how many frames it
runs until the new scene has landed; plain numbers or fields of a `T` made of plain numbers, arithmetic allowed).
`--at 120+14,245+20` overrides it. A bare frame (`T.cut`) gives only the nine frames round it, and the command lists
it: faults sit before and after a join's planned frame, so give every move its length. A move over 36 f is sampled
evenly and the image says so: split it to see every frame.

## Rhythm

### 4.1 The pace curve
Plan the film as a curve of beats per second, not a list (here for the problem-reveal structure; pace is how often
things change and how much the viewer can follow, not how much is in the frame):

```
problem  ████████████  fast, piling up (0.6-0.9 s per beat)
pivot    █             ONE held beat (45-75 f), still creeping
reveal   ███           medium, one big hit
features ██████ ████ ██████   medium, each chapter fast-in / readable-hold / fast-out
proof    ████████      faster (accelerating lists, counters)
climax   ██████████    fastest
lockup   ██            slow; the only rest
```

Alternate tension and release: FAST, SLOW, FAST, SLOW, FAST, HOLD. Put a deliberate pause (a breath gap of 6-18 f,
sometimes a held beat that keeps its idle) right before the climax and right before the reveal.

### 4.3 Accelerating cadence
Lists, swaps and builds must **compress**, never march. Measured cadences that work:
- build list rows: 9, 9, 9, 7, 5, 4, 3, 3 frames between rows;
- example swaps in a field: 7, 7, 7, 7, 7, 5, 5, 5, 3, 3, 3, 3, 3, 3, 4 frames;
- deck entries alternating front and back every 7-8 frames.
Items the viewer must read stay about 0.15-0.2 s (5-6 f) apart and show at most about five readable steps; past that, the
rest arrives as one compressing run, not more single steps.
The kit's `stagger(i, base)` compresses with `pow(i, 0.82)`; for a stronger ramp, hand-write the interval array.
Decelerating cadence is the counterpart for emphasis: a colour wave across a word that *slows* letter by letter (2, 2,
2, 2, 3, 4, 4, 4 f) makes the last letters feel weighty; holding back the final word of a line by ~14 f is the punch.

### 4.4 Designed silences
- A near-silent opener (1-3 s) that "earns" the music: the bed enters on the first word, not on frame 0.
- Breath gaps: the bed drops 10-20 dB for 6-18 f before each act's hit.
- A breakdown in long films: the beat stops for 5-10 s in the middle under the most intimate beat, so the drop that ends
  it lands hard.
- The end: a 0.4-0.7 s drop-out before the final kick, or a hard stop of the music under a lockup of 2.5 s at most.

## Devices slots by concept family

The slots follow the concept:

| Concept family | Slots |
|---|---|
| launch-shaped (one task, the number, before and after, map and dive, one artefact, a conversation, a day) | signature, opening, text arrivals, type treatment, joins, spectacle (15 s or more), output-big where required, integrations, ending |
| continuous (the shape that becomes everything, built from a point, one unbroken camera, one object through many worlds) | signature (the primitive or object), stages or stops, text arrivals, type treatment, the light changes on one ground, ending |
| type-led (one sentence, the case, manifesto) | the sentence, text arrivals, type treatment, joins, the picture inside the line, ending |
| loops and montage (four clocks, montage on the beat) | signature, cells or scenes, relays between them, text arrivals, ending (none for a loop) |

## Clarity of action

Before/during/after, so the viewer can tell what happened. **Before (8-15 f):** actor (pointer, finger,
character, caret) and target in one frame, actor arcs to it, camera may push in. **During (1-3 f contact, then
10-30 f work):** target visibly flips state, then working state in words/counter ("Reading 3,412 comments";
percentage only when the number is the point). **After (20-45 f):** result where the action happened, readable
(UI text ≥30 px), held until read, then next scene's object; a press is answered by its target. **Scrolls/lists**
need a reader (counter/marker saying what it is) and a stop with a reason (travels to the one row, picks it out).

## Escalation: one, then more, then many

One thing first, alone, large, near, held 1.5-2 s; second 0.8-1 s; cadence compresses (9, 7, 5, 4, 3, 3 f) as
camera pulls back — count grows, subject never lost. Ends in a deliberately dense "many" frame (wall, pile,
reel), gathering into one object (turn's word, result, mark). One escalation per act; ≥30 s films have two
(problem, product) or three.

## Two clocks

**Digital steps, physical eases.** Smooth (every frame): camera, footage, light, mass — `ease.out`/`ease.inOut`,
springs. Stepped (twos/threes): pixels, mosaics, cell growth, voxels, assembling mark, scramble glyphs, handles,
spinner 45°/frame, sprites 2-3 f/cel, stop-motion paper 5 f/step (6 fps). Combine in one shot (stepped mosaic,
smooth push). Stepped on `fe = Math.floor(frame/2)*2` or `/5*5`; camera on `frame`. Editorial/handmade brand:
graphics on twos, photos/footage on ones. Glass/light: all ones, one stepped accent.

## Shot and beat lengths (30 fps)

New beat every 0.8-2.2 s (30 s film: 15-30 beats); inside a beat, something larger than a caret changes ≥every
0.5 s except while reading; statements/results rest their reading time, still moving
([stay in motion](film-grammar.md#stay-in-motion)). Flaws: hold with nothing to read; beat too fast to follow — viewer must
say what happened in each. Statement 30-45 f; titles 2-4 words; nothing needs >1.5 s to read; reading hold
`words/3 + 0.5` s minimum (9 words = 105 f), checked aloud. Ending budget: claim at full reading time while its
image moves, then lockup ≤2.5 s (claim may stay as subline); together ≤1/5 of film (105 f under 18 s). Doesn't
fit ⇒ shorten middle or claim, never reading time; never pad middle for a longer ending. Feature chapter =
its action, usually 75-180 f, centrepiece ≤300 f. Genre montage 9-18 f/shot; holographic cuts 2-8 f;
transitions 6-12 f.
