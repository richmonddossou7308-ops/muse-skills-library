# Chapter 23: Formats, Units, Resolution and Print Delivery

## Core Idea
The same content shown on a phone, a printed sheet and a large display is three designs, because the destination sets size, colour mode, file type and how much text fits. ch21 covers setting up the file and the export habits; this chapter adds the arithmetic and the format decisions behind them: which file type for which content, how units and resolution relate, how colour is handed to a printer, and what a print-ready file contains. Photo capture, retouching and image-editing workflows are outside this skill.

Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general. Figures are orientation only: the printer's or platform's current specification always wins.

## 23.1 Five Questions Before Choosing a Template or Size
- **Principle**: Starting from a default size and adapting later usually breaks the layout, so the destination is fixed first. (general)
- **How it works**: A template tool's default sizes and export options may be built for another market, product or plan, so they are checked against the real destination before designing. (practitioner; based on single user reports)
- **Moves**:
  1. Answer five questions: purpose (inform, sell, enrol), channel (screen or paper), final format, file type to deliver, deadline.
  2. Ask the printer for its specification, since bleed and margins vary by product. Confirm size, colour mode and file type before the first shape is drawn.
  3. Treat three destinations (screen, phone, printed sheet) as three layouts, not one layout scaled.
- **Does not hold when**: the piece never leaves the design tool (an internal draft); the questions still cost almost nothing.
- **Risk**: A default canvas adapted at the end. Safe alternative: set the destination size first and keep the checklist in the template.

## 23.2 File Format by Content and Destination
- **Principle**: The file format follows the content and the destination. (primary-source)
- **How it works**: Raster images are made of pixels and lose sharpness when enlarged; vector images are built from paths and stay sharp at any size. Lossy compression (JPEG) suits photographs where a small quality loss is acceptable; lossless raster (PNG) suits graphics with text, hard edges or a transparent background; SVG suits icons, logos and diagrams on screen. Vector files often need specialised software to edit.
- **Moves**:
  1. Ask three questions in order: photo or shape? screen or paper? is transparency needed?
  2. Keep a logo used on both print and web as a vector master and export raster versions for each use.
  3. Use a short looping raster animation for small loops and a video format for longer animations.
  4. **Animated GIF**: limited to 256 colours, so dithering helps smooth gradients but adds file size. Dither gradients, not flat colours; set frame duration deliberately; reduce the dimensions to keep the file small; preview the loop before export. (platform-statement; durations from one tutorial are specific to that animation)
  5. Newer formats such as WebP and AVIF give smaller files, but support differs between tools; check before delivery. (primary-source)
- **Trade-off**: A single master serves everything but must be exported per destination; skipping the export step is the usual source of blurry logos.
- **Does not hold when**: the destination specifies its own format; its specification wins.

## 23.3 Units
- **Principle**: Units follow the medium: screens use pixels, print uses millimetres or centimetres plus bleed, and typographers measure type in points. (primary-source)
- **How it works**: One typographic point is 1/72 inch (about 0.35 mm) and 12 points make one pica. In web styling 12 points map to 16 pixels at 96 pixels per inch, an assumption about a standard screen density that real screens do not always meet.
- **Moves**:
  1. Digital: size in pixels to the channel's dimensions.
  2. Print: size in the final dimension plus bleed.
- **Does not hold when**: the screen density differs from the standard assumed in the point-to-pixel mapping.

## 23.4 Resolution Is Pixels Divided by Print Size
- **Principle**: Resolution is pixels divided by print size. Changing the stated pixels per inch changes the print size but not the pixel count, and enlarging a small image cannot add detail. (primary-source)
- **How it works**: Reducing an image is safe; enlarging invents pixels. A large poster needs more pixels, not just a higher ppi value, and a digital project converted to print gains no pixels.
- **Moves**:
  1. Before placing an image, compute the effective resolution: pixels divided by the inches of the printed size.
  2. If it is too low, prefer a smaller print or a different source.
  3. About 300 pixels per inch is a widespread printing convention, and one reference gives about 150 to 300 for CMYK work; it is not a universal standard, so confirm it with the printer. (general; printer decides)
- **Trade-off**: A larger source costs file size and time; the cost of a soft print is higher.
- **Does not hold when**: the image is vector or text, which has no pixel count to protect.

## 23.5 Export by Destination
- **Principle**: Web images are judged by their pixel dimensions; print needs a resolution, a colour space and a conversion that the printer controls. (general)
- **Moves**:
  1. Screen: size the image to the largest display width needed, export in a format that fits the content, reduce the long side, and use a standard screen colour space (sRGB is what many tools assume for untagged images). Save each combination as a preset so it is not reconfigured every time.
  2. Print: agree format and colour profile with the print lab and keep the file at the required resolution; the printer often performs the conversion to CMYK.
  3. Weight: reduce file size to what the output needs before sending; do not save a JPEG again after each edit, because every save adds loss. Keep the original and export once to the final format, or work in a lossless format. (general)
- **Sources disagree**: guides give different pixel sizes and quality values for web export, differences between "save for web" and "export as" options are opinion, and practitioners differ on whether print files should be RGB or CMYK. Check the result on your own images and ask the printer. (practitioner)
- **Does not hold when**: a platform specifies exact dimensions or formats; its current specification overrides any general figure here.

## 23.6 Colour Handed to a Printer
- **Principle**: When a brand colour must match exactly, rely on a reference value from the printer, not on the screen. (vendor-benchmark)
- **How it works**: Screens emit light and mix additively (RGB); print inks absorb light and mix subtractively (CMYK). The gamuts differ, so some bright or fluorescent screen colours cannot be printed and look duller on paper. No universal conversion formula exists; the result depends on colour profiles, rendering intent and the press.
- **Moves**:
  1. Work in RGB for screen. For print, check colours early and assume bright screen colours dull on paper.
  2. Ask the printer which colour mode and file it needs. For brand colours request a standard reference value; for small black text ask whether it prefers black ink only.
  3. Print a test on the real paper before final approval, because the screen does not show the result.
- **Sources disagree** on RGB or CMYK as the file mode and on export options; ask the printer rather than assuming.

## 23.7 What a Print-Ready File Contains
- **Principle**: In print, margins protect content from the cut and bleed protects the edge from white slivers; they are separate functions. (vendor-benchmark)
- **How it works**: A print file needs bleed and, when the printer asks for them, crop marks. A screen format exported for print loses both and leaves white edges after trimming.
- **Moves**:
  1. Keep text and logo inside the trim by a safety distance; extend backgrounds and images beyond the trim by the bleed.
  2. Export a print-ready PDF with bleed (and crop marks when required). Leave crop marks out of the file when the printer adds them.
  3. Convert text to outlines, or embed fonts, for printers whose systems may not have the fonts (check the printer's preference).
  4. Verify the printer's margin and trim rules before sending.
  5. Check backgrounds and patterns for hairlines that may disappear and fine textures for moire before final output.
- **Sources disagree** on the numbers: one supplier suggests about 5 mm of safety margin and 3 mm of bleed, a reference gives 2 to 5 mm of bleed depending on the printer, and a common convention is about 3 mm (1/8 inch). The printer's own specification takes precedence.
- **Risk**: Exporting a print job as PNG, which drops bleed and crop marks. Safe alternative: export a PDF set for print with bleed.

## 23.8 Fonts That Travel
- **Principle**: Fonts that depend on a service or a company environment may not work outside it. (practitioner; based on user reports, check the current behaviour of the software)
- **Moves**:
  1. For a file that will travel, choose fonts installed everywhere or freely licensed.
  2. For documents sent to clients, send a PDF.
  3. Check the licence before embedding a font in a shared file, and prefer static font files over variable ones when export is involved.
- **Risk**: A font available in only one company or cloud environment used in a file others must open. Safe alternative: a system font, or a PDF.

## Common Mistakes
- Starting from a default size and fixing the destination later.
- Calling a raster logo "the master".
- Raising the stated ppi and believing detail was added.
- Exporting a print job as PNG; trusting a screen colour for a brand match.
- A cloud-only font in a file other people must open.

## Checklist
1. Purpose, channel, final format, file type and deadline answered?
2. Format chosen by content (photo or shape), medium and transparency?
3. Effective resolution computed from pixels and print size?
4. Units match the medium; type in points for print?
5. Export set per destination; saved once from the original, not re-saved?
6. Brand colour confirmed by a printer reference; a physical test seen?
7. Print PDF has bleed, safe margin and outlined or embedded fonts per the printer?
8. Fonts will open on the receiver's machine?
