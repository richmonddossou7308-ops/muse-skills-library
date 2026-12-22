# Library: type — exits, voice lines and captions

Open before using any of these pieces: each entry gives the example, props and defaults, timing numbers and caution. The common contract (props every piece takes, statement style, the Never list) and the selector table are in [library-type.md](library-type.md).

## Exits
### PushApart
An exit made by what arrives: the gap between the two halves of a short line prises open while a dot grows in it and the
camera creeps in, then a cut in: the object whole in the middle with a small settle, the halves pushed to the frame's
edges, out of focus, sliding off.
```tsx
<PushApart left="Meet" right="Pico" from={T.line} at={T.push} objSize={420} size={130} node={<AppIcon size={420} ... />} />
```
- Props: `left`, `right`, `from` (the line cuts on), `at` (the push starts), `node` (drawn at `objSize`), `objSize` (420),
  `dur` (16), `size`, `color`, `x`, `y`, `font`, `weight`.
- Numbers: phase one 16 f: the camera 1 to 1.3x, the dot 1.5 % to 16 % of the object (log space); on the cut the camera
  is 1.75x, about 40 % of each half shows at the edges, blurred 9 px, sliding off over 12 f.
- Caution: the object must be worth the frame (the product's icon, its character, its device); a generic shape wastes the
  move.

### BlockOut
An exit that is also a turn: on `at` the line is replaced by a solid block of its own width, as if the words were
selected; two frames later the block grows to cover the whole frame (the next shot starts on its colour) or snaps shut to
the right.
```tsx
<BlockOut text="Done in seconds" from={T.line} at={T.out} block={INK} cover={NIGHT} size={130} />
```
- Props: `text`, `from`, `at`, `mode` (`cover` or `collapse`), `block`, `cover`, `dur` (12 cover, 7 collapse), `size`,
  `color`, `x`, `y`, `font`, `weight`.
- Numbers: the block is the line's ink width plus 0.06 em a side and 0.86 em tall from the cap line; the cover grows in
  log space (in-out, 12 f) from the block's box to the frame.
- Caution: the next shot must start on exactly the cover's colour, or the turn reads as a colour jump.

Two other exits: the mask that closes is `RiseLine`'s `leaveAt`; the hard cut on the beat is `WeightLine`'s `leaveAt` (or the end of a
Sequence).

### CutAway
A held line taken apart by cut: from `at` it loses whole words from its end, two a frame, the rest re-centring on every
step, or from its start, one every two frames, the rest staying where it was. The next phrase then cuts on alone.
```tsx
<CutAway text="Your files sit in six different apps" at={T.out} />
<CutAway text="Get data from anywhere" at={T.out} from="start" per={2} />
```
- Props: `text`, `at`, `per` (1), `step` (2 from the end, 1 from the start), `from` (`end`, `start`), `size`, `color`,
  `x`, `y`, `font`, `weight`.
- Numbers: a five-word line is gone in 3 frames from the end; from the start a word every 2-3 frames, nothing moves.
- Caution: a hard cut is still the default exit; use this when the taking apart is the point.

### SlideOff
A held line leaves sideways at speed: it creeps, then accelerates (each frame's step 1.3 times the last) and smears more as it
goes, and the cut comes while it moves. Two lines can shear apart, the first to the left and the second to the right.
```tsx
<SlideOff lines={['Plan less', 'ship more']} at={T.out} dur={14} dir="shear" size={150} />
```
- Props: `lines` (one or two), `at`, `dur` (14), `dir` (`left`, `right`, `shear`), `leaveAt` (default `at + dur`),
  `size`, `color`, `x`, `y`, `font`, `weight` (600).
- Numbers: 45 % of the width over 14 f; the smear 0.15 of the speed in px, up to 0.35 em on the last frames.
- Caution: an exit at speed belongs where the next shot starts moving the same way; before a still shot it stumbles.

### EatSquares
A name eaten from the left, a glyph a frame, while a row of solid squares grows in its place, each from a speck to full
size, until only the squares remain: the word becomes a mark or the start of a grid.
```tsx
<EatSquares text="Gridwork Studio" at={T.eat} size={96} color={ACCENT} />
```
- Props: `text`, `at`, `per` (1), `count` (4), `size`, `color`, `square`, `leaveAt`, `x`, `y`, `font`, `weight`.
- Numbers: a square starts when the eaten front passes its place and grows 22, 50, 80, 100 % over 4 f; squares 0.62
  em, 0.45 em apart, the row centred where the word was.
- Caution: the squares must lead somewhere (a mark, a grid of results).

### ClipExit
An object slides across a held line and the letters are cut at its leading edge: the line goes behind the thing the
film shows next. Sideways, the object and the line travel toward each other (the line slides into the icon while the
icon moves over it); from below, a window rises over a heading and cuts it at its top edge.
```tsx
<ClipExit text="Your team in one view" at={T.out} w={150} h={150} node={<AppIcon size={150} ... />} />
```
- Props: `text`, `at`, `dur` (2 frames a word sideways, 6 from below), `from` (`left`, `right`, `below`), `node`, `w`,
  `h`, `meet` (0.5), `rest` (from below: where the object stops), `objectAt`, `size`, `color`, `x`, `y`, `font`,
  `weight`, `idle` (true).
- Numbers: sideways a critically damped push from rest that lands on its last frame (half-way at 30 % of the time);
  the object starts a quarter em clear of the line's first letter (show it from the start with `objectAt`); from below
  6 f ease-in; the object then keeps a slow idle (`idle`).
- Caution: the object must be what the film shows next; a plain shape crossing the line reads as a wipe.

## Voice lines and captions
### InkLine
The voice-over line: words join a centred line one at a time, each cut on in a tint that becomes the ink, while the
line re-centres behind it. The tint is a grey (the default), an accent, a path
of hues walked one a frame (`HUE_PATH`: sand, cyan, sky, blue, deep blue; any path may be passed, kept clear of
violet and green), or `'heat'`: the word printed in warm light that sweeps in from the right. The
new word lands with 40 % of its space, which opens (`space="open"`), or lands wide and closes (`"close"`).
```tsx
<InkLine text="Your plans live in one place" times={[T.a, T.b, T.c, T.d, T.e]} size={104} color={INK} />
<InkLine text="What if your week planned itself" at={T.q} gap={7} tint={HUE_PATH} />
<InkLine text="Notes that write themselves" at={T.n} tint="heat" space="close" />
```
- Props: `text`, `at`, `gap` (9) or `times`, `size` (110), `color`, `accents` (`{ index: colour }`), `tint`, `settle`
  (4), `inkOn` (`age`, `next`), `enter` (`cut`, `smear`, `blur`, `rise`), `space`, `lead` (0), `tau` (2),
  `anticipate` (0), `fit` (0: share of the width a longer line is set to, from its first word; never a size jump
  per word), `leaveAt`, `x`, `y`, `font`, `weight`
  (500), `tracking`. `inkLineLayout` gives the words' places for anything that frames the line.
- Numbers: the re-centre glides from rest, critically damped with a 2 f time constant (9 % on the arrival frame, half
  by frame 3, settled by frame 10, a long tail); `lead` puts a share on the arrival frame (0.3 or more reads as a jump); grey to ink in 4 f; the hue path 9 steps, one a frame; the heat sweep 6 f, sine in-out. For a line that slides
  before the word comes, `anticipate={2} tau={3.5}`; for a word that shoves in from the right, `enter="smear"`.
- Caution: one word every 6-12 frames; faster than 4 frames the tint never shows. Pass `fit` when the line could outgrow
  the frame.

### CornerLine
InkLine framed by four small corner marks that jump outward with the line as each word lands. On the first frames each
mark is a doubled dash in a flash colour that drops to one bar, then settles to a small square (or an L bracket).
```tsx
<CornerLine text="Plans that keep themselves" at={T.tag} gap={9} size={92} flash={ACCENT} />
```
- Props: `text`, `at`, `gap` (8) or `times`, `size` (84), `color`, `tint` (a deep rose settling over 18 f), `settle`,
  `mark` (`square`, `bracket`), `markColor`, `flash`, `lead` (0.65), `space` (`still`), `anticipate` (1), `leaveAt`,
  `x`, `y`, `font`, `weight`.
- Numbers: marks 0.35 em beside and 0.25 em above and below the ink; doubled dash 2 f (two 10 x 3 px bars in a row, 4 px
  apart, at 1080 p),
  one bar 2 f, then a 7 px square (at 1080 p); the gap opens one frame before the word and 65 % of the move lands on
  its frame.
- Caution: structure for one framed line at a time; never frame every line of a film.

### FaceCycle
A caption that tries on faces: each new word arrives in a pixel face in the accent, cuts to the sans in a bold italic
in the accent, then lands in the sans and the ink. `flip` turns one word back to the italic later (in the line's weight, so it
never crowds its neighbours), the accent of the finished line (`serif` makes that middle face an italic serif, only for a brand whose voice is a serif).
```tsx
<FaceCycle text="Every draft finds its reader" at={T.cap} gap={4} size={72} accent={ACCENT} flip={{ index: 1, at: T.cap + 40 }} />
```
- Props: `text`, `at`, `gap` (4) or `times`, `size` (64), `color`, `accent`, `holds` (`[2, 4]` frames in the pixel face
  and the italic), `align` (`center`, `left`), `flip` `{ index, at }`, `serif`, `leaveAt`, `x`, `y`, `font`, `weight`, `glide`
  (4), `idle` (true).
- Numbers: a word every 3-4 f; 2 f pixel (the sans in a heavier weight rasterised to cells of 0.085 em), 4 f bold italic
  (weight 650), then the sans; all by cut. A centred line glides to its new centre (`glide`, half-life 4 f; 0: by cut);
  the finished line keeps a slow idle (`idle`).
- Caution: a caption device for small and middle sizes; the faces change by cut, never blend, and the italic appears
  as a passing state (the line's voice stays the sans).

### TypeHead
Typed text with a coloured head: the line types at the kit's believable cadence and each new letter lands in the accent
and cools to the ink a few frames later (`by="letter"`), or the word being typed stays in the accent until it is done
(`by="word"`).
```tsx
<TypeHead text="Find the slides from Tuesday" at={T.q} size={84} accent={ACCENT} caret />
```
- Props: `text`, `at`, `cps` (25), `typed` (characters shown as already typed), `by`, `accent`, `hold`, `settle`,
  `caret`, `align`, `size`, `color`, `leaveAt`, `x`, `y`, `font`, `weight`, `seed`.
- Numbers: a letter about every 1.2 f; its first frame 40 % of the accent, then the accent for 4 f, cooled over 3 f; by
  word: cools 6 f after the word ends, over 4 f.
- Caution: never a burst; when time is short show a prefix as already typed (`typed`).

### CaretFollow
The prompt said big: the caret blinks twice at the centre, then the line types at a giant size, centred and growing from
the middle; once it is as wide as the frame the camera holds the caret instead, jumping with it in short smeared moves,
so the start of the line leaves the frame.
```tsx
<CaretFollow text="Plan a dinner for twelve on Friday" at={T.prompt} accentFrom={5} accent={ACCENT} />
```
- Props: `text`, `at`, `cps` (11), `blinks` (2), `fill` (0.95), `edge` (0.6), `follow` (0.6), `accentFrom`, `accent`,
  `size` (52 % of the height), `color`, `caretColor`, `leaveAt`, `y`, `font`, `weight` (350), `seed`, `glide` (2).
- Numbers: blinks on 10 f, off 6 f; the caret half the frame's height (cap height 38 %); a letter every 2-4 f; centred
  until 95 % of the width, then the caret held at 60 %, the camera closing 60 % of its gap a frame (about 0.15 of the
  width over 2 f) with a smear of 6 % of its speed in px; while centred the line glides to each letter's centre
  (`glide`, half-life 2 f; 0: re-set on each letter).
- Caution: one per film; keep the prompt under about 40 characters.

### LightStreak
A caption born from a horizontal streak of light: thin streak lines the width of the word, the word inside them, the
word doubled and smeared sideways, then sharp; it dies back the same way (a ghost to the left, a smeared band, the
streak, gone). Stepped like a tube settling.
```tsx
<LightStreak text="Everyone has a story" at={T.cap} leaveAt={T.capOut} size={76} />
```
- Props: `text`, `at`, `leaveAt`, `size` (64), `color`, `glow`, `x`, `y`, `font`, `weight`.
- Numbers: in 7 f (a dim streak 3 f, a bright one 1 f, the word smeared and doubled 3 f), out 8 f in reverse after a
  2 f ghost; the streak is three lines 0.025 em thick, 0.06 em apart, smeared 0.3 em and fading to both ends; the
  word's smear 0.18 em.
- Caution: on dark grounds and footage; on paper the streak reads as a smudge.

### StepWhip
A stepped, hand-made entrance: each word cuts on inside its own slot, its letters shifted right and cropped at the
slot's edge, and jumps left in halving steps on a 12 fps clock until it sits; no word is ever drawn away from its place
(so the line never starts spaced and closes), the line never re-centres, and the spacing breathes a little while it
holds.
```tsx
<StepWhip text="Your inbox is a little full" times={[T.a, T.a + 2, T.a + 4, T.b, T.b + 2, T.b + 4]} still={T.b + 30} />
```
- Props: `text`, `at`, `gap` (2) or `times`, `breathe`, `still`, `size` (80), `color`, `leaveAt`, `x`, `y`, `font`,
  `weight`, `seed`.
- Numbers: offsets 0.72, 0.38, 0.19, 0.09, 0.05, 0.02, 0 of the word's own width, held 2 or 3 f each, a 0.08 em sideways smear on the second step
  only; the gaps move by up to 0.08 em every 2 f while holding.
- Caution: one line of short words; never on a calm brand.

### WordTicker
A sentence said as a running ticker: each new word comes in from the right and slides into place, pushing the words
before it to the left; once more than a few words are on, the oldest drop off by cut. Now and then a glowing block
flashes over a word for 2 frames, as if it were selected.
```tsx
<WordTicker text="Sorting every note by hand" times={[T.a, T.b, T.c, T.d, T.e]} keep={3} flashes={[{ at: T.d + 4, index: 3 }]} />
```
- Props: `text`, `at`, `gap` (8) or `times`, `keep` (3), `flashes` (`[{ at, index }]`), `flash` (colour), `size` (120),
  `color`, `leaveAt`, `x`, `y`, `font`, `weight`.
- Numbers: a word lands from 0.45 of the width to the right on an exponential arrival (half-life 1 f: 75 % in the
  first 2 f, 97 % by f5, a tail through the beat); the line re-centres on the same curve, each arrival adding its share
  so nothing snaps when the next word lands; a flash is 2 f with a glow of 0.12 em.
- Caution: short words on the beat; the flash at most twice in a line.

### TokenBlocks
Code (or a structured line) grows as blocks becoming words: each token first appears as a box of its colour at 35 %, the
width of the token, then its text cuts on inside and the box clears.
```tsx
<TokenBlocks lines={[[{ text: 'const', color: KEYWORD }, { text: ' ' }, { text: 'route', color: NAME }]]} at={T.code} size={48} />
```
- Props: `lines` (rows of `{ text, color }` tokens; spaces are tokens too), `at`, `rate` (1.5 tokens a frame), `size`
  (44), `color`, `lineHeight` (1.6), `x`, `y` (the top-left), `font` (the mono), `weight`, `seed`.
- Numbers: a box holds 3-6 f before its text, then clears 2-4 f later (seeded); boxes rounded 0.08 em.
- Caution: code, a query or structured lines; in prose the boxes read as redaction.
