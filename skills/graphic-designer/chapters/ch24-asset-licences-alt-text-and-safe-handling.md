# Chapter 24: Asset Licences, Alternative Text, Symbols and Safe Handling of Files

## Core Idea
Every element in a deliverable arrives with conditions: a licence from the place it came from, a way for people who cannot see it to get its meaning, and a destination that may render it differently. This chapter collects those conditions as checks a graphic designer runs before delivery. It is craft guidance, not legal advice; licence and copyright questions are regulated topics, taught here as dated theory (Italy and EU, snapshot 2026-12-04) and each section on them ends with "verify the current text". Numeric accessibility thresholds stay with `ux-ui-expert`.

Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general.

## 24.1 A Usable Image Needs Three Things
- **Principle**: A usable image needs enough resolution, photographic quality and a clear usage licence. (platform-statement)
- **How it works**: Free stock libraries typically allow editing and use without credit, but forbid reselling unmodified copies, implying that a person or brand endorses your product, and using images as a trademark. Recognisable people and places can require releases even under a free licence.
- **Moves**:
  1. Check the licence of the platform you download from, each time, and keep the source and licence in the project file.
  2. Reduce a file to what the output needs before sending, and check that its resolution suits the projected or printed size (ch23).
  3. Credit the source when the licence requires it.
- **Trade-off**: Keeping source records takes a minute per image; reconstructing it after a complaint is far costlier.
- **Does not hold when**: the image is made by the designer or the client supplies it with a stated right of use.
- **Regulated topic**: licence and copyright terms differ per asset and change over time. Dated theory, Italy and EU, snapshot 2026-12-04; verify the current text.

## 24.2 Template, Library and Icon Licences
- **Principle**: Elements from a design tool's template or asset library (images, fonts, template parts) carry their own licence terms, which can restrict commercial use or use as a trademark. (general)
- **Moves**:
  1. Before delivering client work, check the licence of every element used, especially when a logo is part of the file.
  2. Check third-party icon sets as you would photos and fonts, and texture images as you would photos.
  3. Check a font's licence before embedding it in a shared file (ch23).
- **Does not hold when**: every element is original to the project.
- **Regulated topic**: terms differ by asset and plan and change over time; re-check before each delivery. Dated theory, snapshot 2026-12-04; verify the current text.

## 24.3 Client Files in Cloud Services
- **Principle**: A fast cloud design tool is still a third-party service. (general)
- **Risk**: Uploading unreleased client files to a cloud design service without checking how it stores data. Safe alternative: read its data terms and keep sensitive files in storage agreed with the client.
- **Regulated topic**: data-protection duties depend on the file and the contract. Dated theory, Italy and EU, snapshot 2026-12-04; verify the current text.

## 24.4 Alternative Text and Decorative Images
- **Principle**: Images can carry information that some audiences cannot see, so their alternative text is written deliberately. (platform-statement)
- **Moves**:
  1. Give each informative image a short alternative text of one or two sentences that does not repeat the nearby text and does not begin with "image of".
  2. Mark purely decorative images as decorative.
  3. If an image contains text, repeat that text where it can be read as text (for example on the slide).
  4. Put text over an image only on a uniform area or behind a tint, and check its contrast by hand: automated accessibility checks may miss contrast problems on text over images (ch22).

## 24.5 Symbols Add Meaning or Add Noise
- **Principle**: An icon should add meaning; decorative icons add noise. (platform-statement)
- **Moves**:
  1. One icon set with consistent stroke weight and style, aligned to the grid, with the same line or fill style, palette and optical size; choose icons simple enough to read at the reduced size.
  2. Pair a meaningful icon with a short keyword label. Never let a symbol be the only carrier of an important meaning.
  3. Mark purely decorative elements as decorative.
- **Emoji**: each platform draws an emoji in its own style, so the same character can look, or be read, differently on another device. In an exported image (PNG, PDF) the emoji keeps the appearance it had when exported; in text that others copy to other devices it may change. Use few, with a simple meaning, beside the text and never in place of a key word. (general; the character standard defines meaning, not appearance)

## Common Mistakes
- Assuming "free" means no conditions.
- A logo or font inside a template used as if it were cleared.
- Alternative text that repeats the caption or starts with "image of".
- A symbol or emoji standing in for the key word.

## Checklist
1. Source and licence of each image, font, icon and texture recorded?
2. Logos and trademarks inside templates checked?
3. Client files kept in storage the client agreed to?
4. Informative images have alternative text; decorative ones are marked?
5. Text over images checked by hand for contrast?
6. Icons from one set, labelled where meaning matters; emoji only beside words?
