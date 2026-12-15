# Chapter 15: Accessible, Exportable and Checked Decks

## Purpose
A deck is used in three places: on the screen in the room, in the hands of someone who reads it later, and through assistive tools. The same build choices serve all three. This chapter covers how a deck is built so that its structure survives export and screen readers, how to test legibility fast, and how to keep track of what was actually sent. Menu names are software-specific and are left out; see `slide-software-techniques`. Evidence labels: **primary-source**, **platform-statement**, **practitioner**, **general**.

## 15.1 Build from layouts and placeholders
- **Principle**: Titles and body text placed in layout placeholders inherit the master's styles and give a reading order that assistive tools can follow; loose text boxes do neither.
- **How it works**: the master holds colours, fonts, placeholders and logo as the single place of style. Choosing the layout that matches the content comes before adding objects.
- **Moves**: set the slide format (16:9 is the widespread widescreen standard) and the master before adding content; delete unused layouts; use a placeholder for every title and body; check on the venue's screen that the resolution matches, since a mismatch crops the edges.
- **Evidence**: platform-statement for placeholders and reading order; general for the 16:9 default.
- **Trade-off**: more setup before the first slide.
- **Does not hold when**: a one-off decorative slide needs a free-form composition; keep its objects named and ordered anyway.

## 15.2 Minimum size and contrast
- **Principle**: Text that cannot be read from a distance will not be read in a room, and low contrast fails for many viewers.
- **How it works**: the web accessibility standard sets minimum contrast ratios of 4.5:1 for normal text and 3:1 for large text (about 18 pt, or 14 pt bold). A vendor guideline suggests 18 pt as a floor for slide text; this is a guideline, not a legal requirement.
- **Moves**: use short lines or keywords; keep body text well above the floor (the type scale in chapter 4 gives 24 to 32 pt on a 1920 by 1080 canvas, and 32 or more for a large room); verify contrast pair by pair. Two fast tests: review the deck as thumbnails, and if the message of a slide cannot be read at that size it carries too much; view each slide from about two metres, and if it is not legible, cut content.
- **Evidence**: primary-source for the ratios (verify against the current text of the standard); platform-statement for the 18 pt floor; practitioner for the thumbnail and distance tests.
- **Trade-off**: less text per slide, more slides, or notes carrying the detail.
- **Does not hold when**: the deck is a document read on a desk; then smaller text is acceptable (see chapter 1, slides versus document) but contrast still applies.

## 15.3 Real lists, step slides and reading order
- **Principle**: Screen readers announce structure only if the structure is real.
- **How it works**: a bulleted or numbered list built with the list function is announced with its count; paragraphs imitating a list are not. Screen readers read objects in the order they were added, not in their visual position.
- **Moves**: keep lists to three to five items, one line each; reveal items one at a time only when the talk needs the sequence; for three parallel items, three side-by-side blocks with a short title and one line each often read better than a list. When a progression is built as near-identical slides with one element added per copy, check the reading order on each copy. Alt text is added to meaningful images and charts; decorative shapes are marked as decoration.
- **Evidence**: platform-statement for reading order and list announcement; practitioner for the duplicated-slide technique.
- **Trade-off**: many step slides make the file heavy and harder to edit.
- **Does not hold when**: the deck is only ever projected and never shared; the structure still helps maintenance.

## 15.4 Tables and status that do not depend on colour
- **Principle**: A table is for exact values; a chart is for comparison or trend; and meaning must never rest on colour alone.
- **How it works**: dense tables are hard to read on screen. For accessibility, simple structure survives better: few rows and columns, no merged or nested cells, no fixed widths, the first row marked as a header, numbers right-aligned or aligned by decimal point.
- **Moves**: use thin horizontal lines instead of borders; highlight the row or column under discussion and grey out the rest; if the message is a comparison or a trend, draw a chart; if exact values are needed, keep the table or move it to an appendix. For status (milestones, risk, progress) combine an icon and a colour, so that the status survives greyscale and colour-blind viewing.
- **Evidence**: platform-statement.
- **Trade-off**: the two-level merged header recommended in chapter 7 for clarity conflicts with the no-merged-cells rule.
- **Sources disagree:** chapter 7 builds two-level headers with merged cells, while accessibility guidance asks for no merged cells. Choose by audience: a projected deck can merge; a deck that will be shared or read by assistive tools should repeat the group label in the cells instead.
- **Does not hold when**: the table is a screenshot; then alt text must carry the content.

## 15.5 Footers and exports
- **Principle**: A deck is checked in the format in which it will be used, not in the editor.
- **How it works**: footer elements that are not switched on in a layout can disappear, variable fonts may not export as expected, and hidden slides and links behave differently in a PDF.
- **Moves**: keep only slide number, date and a short fixed name in the footer, aligned the same way and inside the safe margins; slide numbers help when someone asks to return to an earlier slide. Choose the export setting by use: the smallest option only when file size matters; for PDF, include accessibility tags when offered. Then check page by page: footers, hidden slides, links, alternative text and fonts.
- **Evidence**: platform-statement; export options depend on the software version.
- **Trade-off**: a slower export step.
- **Does not hold when**: you present only from the original file in the same software; still export a PDF as a backup.

## 15.6 Links and QR codes on shared slides
- **Principle**: A slide may be sent as a PDF, so a link must make sense without the screen.
- **How it works**: descriptive link text ("download the report") survives; "click here" does not.
- **Moves**: use descriptive text for links; beside a QR code print its address; keep the same style as the opening slide.
- **Evidence**: platform-statement.
- **Trade-off**: a longer line of text.
- **Does not hold when**: the slide is projected only and the address is long; then shorten the address.

## 15.7 Keep the editable original and a dated copy of what was sent
- **Principle**: You must know what the audience saw.
- **How it works**: each version that leaves your hands is named with its date; the source file stays editable and separate.
- **Moves**: when presenting on another machine, bring both the PDF and the original, and check colours and resolution on the projector itself. A deck rebuilt from a source file follows chapter 14.
- **Evidence**: practitioner.
- **Trade-off**: more files to manage.
- **Does not hold when**: a single shared document is the only copy and its version history is kept.

## Quick checklist
- [ ] Format and master set first; all titles and body text in placeholders.
- [ ] Contrast checked pair by pair; thumbnail test and two-metre test passed.
- [ ] Real lists; reading order checked on step slides; alt text on meaningful images.
- [ ] Tables simple; status uses icon plus colour.
- [ ] Exported file checked page by page (footers, hidden slides, links, fonts).
- [ ] Links are descriptive; QR codes have their address printed.
- [ ] Editable original kept; sent version dated.
