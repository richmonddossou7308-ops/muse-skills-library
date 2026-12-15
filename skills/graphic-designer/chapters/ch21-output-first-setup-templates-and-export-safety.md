# Chapter 21: Output-First Setup, Templates, Export Safety and Mockups

## Core Idea
Most avoidable production failures are decided before the first shape is drawn: the file was started without knowing where it would live, the template was never tested by anyone else, the export contained more than intended, or a screen mock-up was taken for a print proof. This chapter adds the setup, reuse and delivery habits that sit between the craft chapters (ch02, ch10, ch12) and the hand-over rules (ch01, ch20). Print-specific finishes and packaging stay in ch12; numeric accessibility thresholds stay with `ux-ui-expert`.

Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general. Figures are orientation only; the printer's or platform's current specification always wins.

## 21.1 Brief Before Tool
- **Principle**: A graphic is a visual translation of a message for a specific audience, so each choice answers a question from the brief, not personal taste. (general)
- **How it works**: Before opening any software, write three lines: the audience, the takeaway they must grasp in about two seconds, and the action wanted (attend, book, reply). A one-sentence purpose ("cover for a series on one topic") then governs references, type, colour and image. A board or file named only "ideas" guides nothing.
- **Moves**:
  1. Write the three lines, then pick type, colour and image against them.
  2. Choose the tool by its final use: browser-based template tools suit social pieces and documents that non-designers must keep updating; complex print work, identities built from scratch and refined vector drawing suit professional software, or a check with the printer about accepted formats. (practitioner; tool features change)
  3. Move from idea to file in stages, each cheaper to change than the next: small thumbnails (title, image, action), then grey blocks that fix proportion and hierarchy without colour, then a prototype with final text, real photo and logo, then review.
  4. Replace placeholder text with the real copy early. A headline one line longer than planned can break a balance that looked perfect.
- **Trade-off**: Writing the brief lines costs a few minutes; skipping them usually costs a rebuild after the first review.
- **Does not hold when**: the brief itself is missing or contradictory. Then ask the owner of the direction (`art-director`, `creative-director`) instead of inventing it.

## 21.2 Output Decisions: Raster, Vector, Units, Bleed
- **Principle**: Decide the output before creating the file: where it will be used, its real physical or screen size, and whether it needs bleed. (general)
- **How it works**: Raster images are pixel grids and suit photographs and textures; vector graphics are defined by shapes, stay sharp at any size and suit logos, icons and simple illustrations. Enlarging a low-resolution raster blurs it; converting raster to vector is harder than the reverse; vector is unsuited to continuous-tone photos. Screens are measured in pixels; print is planned in physical units because the physical format is what matters, and canvas pixels are not print dimensions.
- **Moves**:
  1. Match export to use: transparent PNG or scalable SVG for graphics, JPG for photographs without transparency, PDF for print.
  2. Ask the printer for its specification instead of assuming. As orientation only, print files are often prepared at about 300 dpi and screen files at about 96 dpi.
  3. Print has three zones: **trim** (the final cut edge), **bleed** (artwork extending beyond the trim) and the **safe area** inside the trim where text and logos stay. Bleed is commonly about 2 to 5 mm (about 1/8 inch) depending on the printer; keep text a few millimetres inside the trim.
  4. Set margins and guides once on the template and reuse them; recreating them by hand adds drift. Keep the same offset from the edge for the same element across slides or posts.
  5. RGB is additive (screens emit light) and CMYK is subtractive (inks absorb light); each has its own gamut, so some vivid screen colours cannot be printed as seen, and conversion depends on the device and its ICC profile rather than on one formula. When print is the main use, choose within the CMYK gamut from the start.
  6. For print the printer's specification overrides general rules, and a printed proof is the real test. Practitioners disagree on how well some print processors handle sRGB, so run a proof.
- **Evidence**: general for formats, units and gamut; practitioner for the printer-first rule.
- **Trade-off**: Setting up for the strictest output first costs flexibility if the piece is later reused on another medium.
- **Does not hold when**: a tool's default margins or export presets differ from the printer's values; the printer's values win.
- **Risk**: Text placed near the trim is cut off when the cut shifts slightly. Safe alternative: keep it inside the safe margin.

## 21.3 Templates and Reuse
- **Principle**: A template is a ready design in which only content changes. It is reusable only if someone who did not build it can use it without breaking its rules. (practitioner)
- **How it works**: Fixed elements are locked, variable ones are free, and the variants cover the common cases. A ready-made template found elsewhere is a skeleton to adapt, not a finished work. (practitioner)
- **Moves**:
  1. Build from the brand colours and fonts; lock the logo, bands and footers; leave text and images free.
  2. Use realistic placeholder text at its maximum length so overflow shows up, and add a short instruction page. Name and group layers.
  3. Five variants (cover, text content, image content, quote, closing) cover most presentation and document cases.
  4. **Stranger test**: have someone who did not build it make a piece, and count how often they break a rule; fix those points first. Where use is wide, add brand checks and approvals, because even well-built templates get broken.
  5. Fit before use: format first, then a structure that suits the real text length. Prefer templates with few elements to replace. If changing one colour means editing dozens of objects, it is a poor base.
  6. When adapting a found template, replace colours, headlines and images; keep to a few brand colours (three to five) and one or two fonts; check image quality and export settings; preview on a phone. (practitioner; the counts are one guide's suggestions)
  7. Reuse a template for recurring work by duplicating and renaming it.
- **Trade-off**: Locking protects consistency and removes room for the occasional deliberate irregularity; allow a documented exception path.
- **Does not hold when**: the piece is one-off and its content differs from the template's assumptions; build a custom layout.

## 21.4 Resizing Across Formats
- **Principle**: Automatic resizing moves and scales elements but does not rethink hierarchy. Each format needs its own check. (practitioner)
- **Moves**:
  1. Duplicate the project before resizing so the original survives.
  2. At each format's real size, check text, alignment, subject crops and distance from the edges. A vertical format needs more title space and different safety margins.
  3. When the content differs a lot between formats, rebuild from a template made for the new format.
  4. For print, a format change also changes bleed and safe margins.
- **Does not hold when**: the formats share a ratio and content; a straight scale may then be enough, still checked by eye. Resize feature limits are tool- and plan-specific.

## 21.5 Export Safety, Delivery and Mock-ups
- **Principle**: Colours, compression and contents can change between the design and its destination, so test the exported file where it will be used. (practitioner)
- **Moves**:
  1. Before delivery: zoom to 100 percent to check typos and edges, check transparency where it matters, name files clearly (client, project, format, version), keep the editable original plus an archive copy, and open the exported file on the real medium (a phone, the live site).
  2. Read the text aloud and check punctuation; then view the piece at its real use size. Typos are the most visible error in client-facing work. (general)
  3. File weight is a trade-off: heavy files load slowly, over-compressed files show artefacts. Compare format and compression levels at real size on the destination, not at full zoom. (general)
  4. **Cropped images in PDF**: a PDF exported from a design with cropped images can keep the full original inside the file, recoverable with third-party tools. When an image must not circulate uncropped, export PNG or JPG instead. Test with a sample file, since behaviour depends on the tool. (practitioner)
  5. **Watermarks are a deterrent, not protection**: they can be cropped, resized, compressed or denoised away, and a digital copy is identical to the original. For client drafts send low-resolution versions with a semi-transparent mark (about 20 to 40 percent opacity, or repeated diagonally); a corner mark is easy to crop, a mark on the subject resists cropping but disturbs the image. Release final files after approval or payment, which is common professional practice, not a legal requirement. (general)
  6. **Mock-ups**: a scaled or real-size model used to demonstrate the work and collect feedback, most useful early when changes are cheap. Use the real format of the medium, match perspective and light, show the system across several media and not only the logo, and keep to up to three in a logical sequence (context of use, detail, system). Do not fill every frame with mock-ups. (general)
  7. **A mock-up is not a print proof**: screen colours differ from printed colours, so colour approval for print needs a physical sample or the printer's proof. (general)
  8. **Small-size mark**: a favicon or app icon must be square and legible at 16 pixels. Prepare a square master (at least 512 by 512 pixels), simplify the symbol instead of shrinking the full logo with its text, and use a transparent background when it sits on varied grounds. Browsers cache favicons for a long time, so an old icon may persist after a change. (platform-statement)
- **Trade-off**: Extra checks add minutes per delivery; the cost of a wrong print run or an exposed original is higher.
- **Does not hold when**: the piece never leaves the design file (an internal draft); then skip format tests but keep naming and archive habits.

## Common Mistakes
- Starting a file before the output size, bleed and printer values are known.
- Placeholder text left until the end; the final copy then breaks the layout.
- A template nobody else has tried; first real use finds the broken rules.
- Sending a PDF of cropped images when the uncropped originals should stay private.
- Treating a watermark as protection, or a screen mock-up as colour approval.
- Resizing by scaling alone and calling every format done.

## Checklist
1. Audience, two-second takeaway and action written down?
2. Output, size, bleed and safe area set from the printer or platform spec?
3. Raster and vector used where each belongs; export format matches use?
4. Template: fixed parts locked, real maximum-length copy, tested by a stranger?
5. Each format checked at real size; hierarchy rethought, not only scaled?
6. Export opened where it will live; contents of the file checked (cropped originals)?
7. Mock-ups limited and labelled as context; print colour approved on a proof?
8. Small-size mark simplified and legible at 16 pixels?
