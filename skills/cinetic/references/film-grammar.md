# Film grammar: how a film is built

A film tells what happens to someone, in beats, each doing one job and handing something to the next — not a
list of slides/features. Structure layer (story, concept, sections, lengths, chaining, joins, rhythm,
escalation), deciding *what happens when*, at 30 fps. Motion: `motion/*.md`, [library.md](library.md); other
formats: [formats.md](formats.md); menus/tables/examples: [detail files](#detail-files).

## Story

"This was the situation, then this happened, so now this" — never "it does A, B and C". Five lines, first
block of `BEATS.md`, before the concept:
1. **Who** — one person, team or object followed from the first second; for a tool, the person using it or the
   thing they make, never the logo.
2. **Want and cost** — what they want, what it costs today, as one concrete picture that gets worse (pile grows,
   clock runs, counter climbs); one picture escalating, not three problems.
3. **Turn** — the moment it changes, at 20-30 %: a "but", a rival, the product taking over the same object; on
   the music, the clearest frame of the film.
4. **Steps** — 3-5 things done to the same object after the turn, each cause and effect, each re-using the last
   result.
5. **Payoff** — a visible change in the hero's life/world paying back the cost picture, never a statement alone,
   with one opening image returning changed.

**Turns are shown, not told:** turn, second turn, every claim and step are events in a real surface (product,
named integration, device, place). Never headline alone on empty frame or text swapped in a static card (token
join, [joins](#joins)). Test: one sentence with "until/then/so"; "and"-list -> rewrite line 4. Timing:
[lengths and acts](#1-lengths-and-acts). All later choices serve this story; letter-count/habit/rule-satisfying
is not a reason. Mini-stories: [examples](film-grammar-examples.md).

## Concepts

Form telling the story (opening/middle/end). Sixteen cover most launch/brand films; problem/demo/proof/lockup
~1 in 5; "one task" commonest, not the rule. Choose per SKILL.md step 3, write under story in `BEATS.md`;
devices serve it. Defined + claim map in [menus](film-grammar-menus.md#the-sixteen-concepts): 1 one task start to finish · 2 shape that
becomes everything · 3 built from a point · 4 one object, many worlds · 5 one unbroken camera · 6 one sentence
· 7 the case · 8 before and after · 9 the number · 10 a conversation · 11 a day · 12 one artefact, many verbs ·
13 map and dive · 14 manifesto with pictures · 15 four clocks · 16 montage on the beat. Concepts per format:
[formats.md](formats.md). **Product shown follows concept:** UI really used (task, artefact, update, explainer),
output/object (shape, point, object, number), or words (sentence, case, manifesto); UI by real pointer or
visible state changes.

## 1. Lengths and acts

Launch 30-45 s default, ≤60 s; shorter only when asked. Other formats [formats.md](formats.md) (wins where
shorter); tables in [menus](film-grammar-menus.md#acts-by-length). **Beat** = one idea taken in; **shot** =
between real cuts; beats average 1.4-2.2 s, joined as "one continuous camera"; count both. Beat length set by
action ([action](#action-and-escalation)), not a cap; one feature = one action + one result; needs a sentence
-> two beats. Always: turn 20-30 %; ≥45 s second turn 55-70 %; climax 80-88 % = the "many"; mark last ≤2.5 s;
no >~8 s without place/mode/stakes change.

## 2. Sections and structures

### Structures
Concept decides section order. Eleven orders — journey; problem/reveal/features; name first, then proof;
transformation only; world relay; loop or panels; montage; argument; narrated explainer; cold open; identity
reel — sequences and concepts in [menus](film-grammar-menus.md#structures).

### Sections of a problem-reveal launch film (one structure of eleven)
Hook, problem, pivot/held question, reveal, features, proof, climax, lockup/CTA — job, share, frames, entry and
exit per section in
[menus](film-grammar-menus.md#sections-of-a-problem-reveal-launch-film-one-structure-of-eleven).
Rules: **open on a device, not a company introduction** (first 2-3 s motion with an idea; never static logo); show product/artefact by 3-5 s unless teaser; problem escalates to one held beat 45-75 f; reveal on biggest hit after breath gap; features are chapters with real state changes, centrepiece 1.5-2x; climax re-uses the film's objects; lockup the only rest (creep 3-5 %, music decays); CTA one line cut on 20-40 f after mark. Full rules: [menus](film-grammar-menus.md#problem-reveal-rules).

## 3. How ideas chain

**Every beat is caused by the one before it** — premium vs template. Pick ≥2 devices per film.
### 3.1 Shared element (the object becomes the next beat)
Beat N's key element physically becomes N+1's. `motion/turns.md` (object hand-off).
### 3.2 Sentence relay (the line carries across cuts)
Outer words hold across the cut, middle word becomes the thing it describes; or last word carries to B's new ground.
### 3.3 Recurring hub (chapters)
N feature objects (3 ideal, 4 max) recur; dive into one per chapter, snap back; climax hub wired to product.
### 3.4 Hero relay (one through-line object)
One shape near centre every scene, re-meant by attachments, ends as logo; position/radius within ~5 px across joins.
### 3.5 One invented product carried through every feature (verb ladder)
One invented artefact, every feature run on it in verbs, each re-using the last result; client's real domain.
### 3.6 Recurring word or shape (the rhyme)
Key word returns 2-3x in new roles; opening device closes the film.
### 3.7 Grounds follow the story
Ground/mode/accent change only on story place/state change, whole frame at once: [ground changes](#ground-changes).
Full detail: [menus](film-grammar-menus.md#how-ideas-chain-detail).

## Joins

Every join carries the watched thing large (object, sentence, card, picture) or is a hard cut on a musical
event. Never a token (full stop, small pill, dot) carried while all else changes. One move: A's exit = B's
entrance, no stopped gap ([stay in motion](#stay-in-motion)); best joins use the scene's own stuff, carrying
two things at once. Start from [library-turns.md](library-turns.md), adapt; hand-build the rest
(`motion/turns.md`). Eight classes — carry the subject, match on shape, word still being read, movement through
the cut, cause and effect, camera into/out of object, material bridge, hard cut on the beat — build detail in
[joins/rhythm](film-grammar-joins-rhythm.md#join-classes). Never: ground change round a small
object or before the object; flood/iris ending before covering the frame; window opening full-frame with old
scene left round its edge; light/dark switch without story reason; flash to hide a cut. Card text swapped in
place is a token join, ≤once per film; second time change the object (notification, reply, new surface).

### The join test
Required before the final. List every join in `BEATS.md`:
`frame | last subject of A | first subject of B | what is carried | class | on a beat?` Then: (1) nothing
carried -> on a beat and one of the four allowed hard cuts, else rebuild; (2) carried thing is A's last subject,
≥~1/6 frame tall, else rebuild; (3) at switch frame whole frame covered (object, blur, dive) — no partial
circle, gap, or ground before object; (4) every ground/mode/accent change has its story reason written beside
it; (5) two same-class joins in a row fine, three is a pattern — vary the third; (6) export every join at real
size (`node scripts/frames.mjs joins`) before the final and after any fix touching it; every cell clean —
nothing cut by frame/container, no overlapping text, empty slab, one-frame pop/ground flip, camera snap,
misaligned parts, or leaving before the cut. An uncleanable join becomes simpler: hard cut on the beat beats a
broken transition. `JOINS` export/`--at`: [joins/rhythm](film-grammar-joins-rhythm.md#the-joins-export).

## 4. Rhythm

### 4.1 The pace curve
Plan beats-per-second, not a list (pace = how often things change, not frame fullness); problem-reveal curve in
[joins/rhythm](film-grammar-joins-rhythm.md#41-the-pace-curve). Alternate FAST, SLOW, FAST,
SLOW, FAST, HOLD; deliberate pause (breath gap 6-18 f, or held beat keeping its idle) before climax and reveal.
### 4.2 Shot and beat lengths (30 fps)
New beat every 0.8-2.2 s; change larger than a caret ≥every 0.5 s except while reading; statement 30-45 f, titles 2-4 words, reading hold `words/3 + 0.5` s; claim + lockup ≤1/5 of film (105 f under 18 s), never shorten reading time or pad the middle; feature 75-180 f (centrepiece ≤300 f), genre montage 9-18 f, transitions 6-12 f. Full rules: [joins/rhythm](film-grammar-joins-rhythm.md#shot-and-beat-lengths-30-fps).
### 4.3 Accelerating cadence
Lists, swaps, builds **compress**, never march. Measured cadences, readable-steps limit, `stagger`,
decelerating counterpart: [joins/rhythm](film-grammar-joins-rhythm.md#43-accelerating-cadence).
### 4.4 Designed silences
Near-silent opener earning the music, breath gaps before hits, long-film breakdown, end drop-out — numbers in
[joins/rhythm](film-grammar-joins-rhythm.md#44-designed-silences).
### 4.5 Cut on motion
Hard cuts land **while something moves**, on the fastest frame of an accelerating exit, never after a settle; B
enters already moving the same way, lockup included (mark enters mid-move). Cut after dead stop = "next slide".
### 4.6 Holds that are read
Never a still frame: settled elements keep slow life (creep 0.5-1 % scale/20 f, drift 0.5-2 px/f, breathing
light, counter, caret). Only lockup's last moments may freeze, after creeping (`check` excludes last 1.5 s).
### Stay in motion
- **Nothing fully still** — the one statement of the limits; other pages link here. `frames.mjs check` fails
  >15 still frames in a row before the last 1.5 s, or >15 % still frames; names 9-15-frame runs. Good films
  ~7 % still. Fix with an idle (`live`, directed drift, slow push, breath), never a wiggle; held beats keep it.
- **Nothing stops dead:** landings cover most distance early, settle over 12-20 f more (exponential approach).
- **Exponential/logarithmic curves are the house way:** entrances fast-in, long settle (expo-out); from-rest
  moves ease in/out; zooms constant ratio/frame (`logScale`), never linear; successive moves match speeds at
  the seam. Never linear ramp, whole-pixel stepping, one-frame pop, camera snap. Stepped clock
  ([two clocks](#5-two-clocks)) only for digital-by-nature content, never position/scale/camera.
- **Every exit is the next entrance** ([joins](#joins)). **Judge every frame**, never a sheet: consecutive
  strips, join images, `frames.mjs motion`. Helpers: [motion/entrances.md](motion/entrances.md#smooth-motion).
- **Result held until read** (0.7-1.5 s, longer by reading time) with idle life, then becomes next object.
  Never a hold with nothing to read (empty field, finished state saying nothing, camera parked on the understood).

## Action and escalation

### Clarity of action

Before (8-15 f: actor + target, arc in), during (1-3 f flip, 10-30 f work in words/counter), after (20-45 f: readable result where it happened, held, then next object). Scrolls need a reader and a reasoned stop. Detail: [joins/rhythm](film-grammar-joins-rhythm.md#clarity-of-action).
### Escalation: one, then more, then many

One thing large/near held 1.5-2 s, second 0.8-1 s, cadence compresses as camera pulls back; dense "many" frame gathers into one object. One per act; ≥30 s films two or three. Detail: [joins/rhythm](film-grammar-joins-rhythm.md#escalation-one-then-more-then-many).
## 5. Two clocks

**Digital steps, physical eases.** Smooth every frame: camera, footage, light, mass. Stepped on twos/threes: pixels, mosaics, voxels, assembling mark, scramble glyphs, sprites, stop-motion paper. Combine in one shot; stepped on `fe = Math.floor(frame/2)*2` (or `/5*5`), camera on `frame`. Editorial brand: graphics on twos; glass/light: ones + one stepped accent. Detail: [joins/rhythm](film-grammar-joins-rhythm.md#two-clocks).

## 6. Four worked structures

Skeletons: swap product/nouns/world, keep jobs/proportions/joins. Tables:
[examples](film-grammar-examples.md#6-four-worked-structures).
### A. Hub and dive (platform launch, 60 s, no voice-over)
Infrastructure/platform, three pillars; worlds: block grid, dark stage, terminal.
### B. Sentence relay (consumer spot, 15 s)
Content is pictures/places/people; worlds: ink on white, editorial paper.
### C. UI chain (feature launch, 45 s, with voice-over)
AI product, real flow input→processing→result→action; worlds: product colour/dark stage/white.
### D. Hero relay (brand or agent film, 35-45 s, very few cuts)
Personal/creative/calm product; worlds: soft air, dark stage with glass. Verb-ladder (concept 12): fast list
hook, promise, name, 3-4 verbs on one artefact, light human beat, artefact in world, lockup. Explainer order:
[formats.md](formats.md#explainer).
### Update film
"Version N is out", existing users: 8-20 s, one beat per change (2-4), no problem act. Show the change, not a
feature list; UI one calm component at a time (camera 1.2-1.6x); intro ≤1.2 s; version number is the only number
animating for its own sake. Table: [examples](film-grammar-examples.md#update-film); spec:
[formats.md](formats.md#feature-update).

## Compositions

Tag every `BEATS.md` row; no adjacent rows share a tag; ≥4 per film; ≥15 s one `spectacle` row; one-task/number/one-artefact/update one `output-big` row (≥120 px). One artefact followed, never two unrelated demos; one scale jump per film, macro moment in UI films; series rotate compositions; one claim per shot on the object. Full rules: [menus](film-grammar-menus.md#compositions).
### One thing at a time

One subject, one thing to read per shot; UI one component at a time, phone-readable, built in steps; number/claim its own shot; world designed in code, photograph only by the imagery bar. Full rules: [menus](film-grammar-menus.md#one-thing-at-a-time).
### The tags
`full-ui` `macro` `giant-type` `type-on-surface` `ground` `statement` `split` `quantity` `panels` `object`
`surface` `stack` `picture` — frame contents and uses in
[menus](film-grammar-menus.md#the-tags). "Caption + centred card" every row = template: make the
card the frame, push into its detail, or caption on the ground, never on a plate.

## Devices

Lookalike films share concept and devices, not content. After story + concept in `BEATS.md`, write a **Devices** block (one line per slot; slots by family in [joins/rhythm](film-grammar-joins-rhythm.md#devices-slots-by-concept-family)), picked library first ([library.md](library.md)) then menus, by story need, not habit or examples (worked blocks: [examples](film-grammar-examples.md#three-devices-blocks)). One family of moves, varied: nothing identical or >2x (dive + snap-back = one); signature returns 3-8x by different moves; type arrivals count, claim unlike statements. Budget: ≤1 colour flood, wall only for literal quantity, ≤2 odometers. Full rules: [menus](film-grammar-menus.md#devices).
### Strong moves often

Designed moves (a slide could never do it) carry a film; plain rises/fades read cheap. ≥1 every 3-4 s (15 s ≥4, 30 s eight, 45 s twelve), listed in Devices with start frames, linked end-to-start; plain text rises/fades ≤2 lines. Joins named by class, ≥2 from the scene's own objects, [join test](#the-join-test) passes. Never the default chain or an example's sequence by habit; reason beside every pick. Full rules: [menus](film-grammar-menus.md#strong-moves-often).
### Type treatment
One per film, repeated hook→claim ([type.md](type.md#8-few-words-built)): light sweep, heat glow cooling,
decode, word swap, type on surface, picture in line, born tint — taken from product's object/world. Born tint
is an option, not the default.
### Openings
Frame 0 never empty, already moving; story decides what's there (hero, cost visible, story object, first words,
sting mark). One thing first, held to read, then a second, then more ([escalation](#action-and-escalation)).
Ten openings (hero and cost, macro pull-back, cut-on stack, hot question, fast list hook, drop-in, four clocks,
giant cropped word, point to object, blueprint) + recipes:
[menus](film-grammar-menus.md#openings).
### Ground changes
May stay on one ground throughout. Ground/mode/accent change only on story place/state change, whole frame at
once under one clean turn carrying the subject ([joins](#joins)), reason written in the join test. Ground =
flat clean colour, real picture or bold designed scene, never faint gradient
([palette rules](worlds.md#palette-rules-all-worlds)). Whole-frame turns (dive; iris/grow; subject stays, place
changes; movement through cut; flood from object) + recipes:
[menus](film-grammar-menus.md#ground-changes). Never ground before object, object suddenly
accent-coloured, colour flip with nothing carried, or flash.
### Spectacle
The shot that could never be a slide (1.5-2.5 s, `spectacle` row, films ≥15 s), usually the "many" climax
80-88 %. Pick by claim — wall only for literal quantity. Count frames in `T`; one, not two. Claim menu and
widest-frame graphic rules (accent thumbnail-visible, labels ≥28 px, ≤~16 labelled endpoints, no tiny pale
cells): [menus](film-grammar-menus.md#spectacle).
### Integrations

Never logo tiles: artefact through real places, object-lock swap, sentence slot swapping partner marks, one host real in macro — or none if the brief doesn't hinge on them. Logo-only tour ≤15 %; artefact each host's largest text (≥60 px); real marks/faithful screens, never rough mocks. Full rules: [menus](film-grammar-menus.md#integrations).
### Lockups

Mark born from what's on screen, launch/feature settles ≤2.5 s, invented mark has an idea, lockup varies per film, letter spacing fixed from frame one. Ten births + recipes: [menus](film-grammar-menus.md#the-ten-lockups). Never static logo card/fade to blank; claim on designed ground/calm payoff, never a plate, full reading time, said once; mid-film name = turn, end mark small + CTA; explainer/brand/event end card ≤4 s creeping. Full rules: [menus](film-grammar-menus.md#lockups).

## 7. Planning discipline

1. Story block, concept line, beat list — before any motion.
2. One `timeline.ts` (seconds→frames once) drives picture **and** sound; duration = sequences − overlaps.
3. Every join: class + what it carries ([join test](#the-join-test)); "cut" alone is not an answer; no move
   identical or >2x ([devices](#devices)).
4. Mark held beats (≤1/act, each with idle), breath gaps, stepped-clock elements.
5. Poster frame named in `BEATS.md` before building — crafted thumbnail image, never centred line on ground;
   build first, judge as still alone, hold ≥1.5 s in film.
6. Copy: titles 2-4 words, sentence case, real nouns, never lorem; statement ends without full stop unless
   needed. Stills per beat + sheet before full render; review with `taste.md`; [polish loop](taste.md#5-the-polish-loop) — first cut is never the film.

## Detail Files

- `~/workspace/custom-skills/cinetic/references/film-grammar-examples.md` — mini-stories, four beat tables +
  update film, Devices blocks. Open with `muse.read` when adapting a structure or checking Devices.
- `~/workspace/custom-skills/cinetic/references/film-grammar-menus.md` — concepts, acts, structures, sections,
  tags, openings, ground changes, spectacle, lockups, full compositions/devices/strong-moves/integrations
  rules. Open with `muse.read` when picking from a menu or looking up a table/rule.
- `~/workspace/custom-skills/cinetic/references/film-grammar-joins-rhythm.md` — join builds, `JOINS` export,
  pace/cadence/silences, Devices slots, action/escalation/two-clocks/beat-length detail. Open with `muse.read`
  when building/exporting joins or timing a list/silence.
