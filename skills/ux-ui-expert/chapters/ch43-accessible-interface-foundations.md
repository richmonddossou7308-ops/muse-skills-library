# Chapter 43: Accessible Interface Foundations: Contrast, Focus, Text Settings and Meaning in Markup

## Purpose
The small, checkable rules that keep a screen usable for people who zoom text, use a keyboard, see colour differently or rely on a screen reader. Each section gives the mechanism, the move and the limit. Numbers come from the accessibility guideline and are a dated snapshot (2026-12-04): verify the current text before relying on them, and note that local legal duties are not covered here (see ch22 for the European Accessibility Act framing). Color roles are in ch22, the typography laws in ch21.

## 43.1 Contrast is a measurable requirement
**Principle.** Text contrast is not a matter of taste. Normal text needs a ratio of at least 4.5:1 against its background; large text needs at least 3:1.
**How it works.** Large text means at least 18 pt, or 14 pt in bold (about 24 px, or about 18.5 px in bold). The thresholds are strict: a ratio of 4.499:1 fails, so a value is never rounded up. Non-text parts a user needs to identify, such as field borders and control outlines, use a 3:1 minimum. Inactive controls, pure decoration and text inside logos are exempt.
**Moves.**
- Check every text and background pair in the palette before approving it, at full precision, and keep a margin above the threshold.
- Start with the places where errors happen most: the primary button, text over coloured backgrounds, and copy on coloured banners.
- Measure the weakest part of the design: for gradients and background images, the area where contrast is lowest; for interactive elements, hover, focus, pressed and active states one at a time, not only the default.
- Check dynamically generated colours, because some generated combinations are poor.
- A blurred or translucent background behind text can reduce legibility; check the contrast again after the effect is applied (ch35).
- Brand guidelines should not exempt body text just because a logo has no contrast requirement.
**Evidence.** primary-source (the minimum-contrast and non-text-contrast criteria at level AA).
**Trade-off.** A strict floor narrows the usable palette; light grey on white is the usual casualty.
**Does not hold when.** The element is in the exempt list (inactive control, decoration, logo). Automatic checkers measure solid colours only, so gradients and images still need a manual check. Verify the current text of the standard.

## 43.2 Colour never carries meaning alone
**Principle.** Some people do not distinguish certain colours, so a state or a difference carried only by colour is lost for them.
**How it works.** The same rule covers errors, statuses, charts and navigation: add a second cue (a label, an icon, a shape, an underline or a heavier font weight).
**Moves.**
- Signal the active menu item with an underline or weight as well as colour, and check that the active text colour also clears the contrast floor.
- Put a text label or icon next to any colour that signals a state, such as red for an error.
- Keep the palette small (roughly two primary and two secondary colours is usability guidance, not a rule), because many similar colours blur meaning.
- Interactive controls and the graphics needed to understand content also need enough contrast.
**Evidence.** primary-source for the colour-alone criterion; practitioner for the colour counts.
**Trade-off.** A second cue adds visual weight; keep it light but present.
**Does not hold when.** The colour is purely decorative and nothing depends on it. Do not assume colours have universal meanings either: interpretation varies across cultures (ch20, ch22).

## 43.3 Keyboard focus and its pairing with hover
**Principle.** Keyboard users need to see which element is current. Removing the focus indicator without a replacement hides their position on the page.
**How it works.** Whatever changes on hover needs an equivalent on keyboard focus. An outline is drawn outside the box and does not change layout; a border is part of the box and changes its size.
**Moves.**
- Style the visible-focus state clearly and consistently with the hover style, on links, buttons and every other control.
- Use an outline for a highlight that must not move neighbouring content; use a border when the line should count in the element's size.
- Write the markup in its logical order first. Reordering with CSS changes only the visual order; keyboard and screen-reader order follow the markup, so fix the HTML and keep the focus order consistent with what is on screen.
- Use a button when the element changes content on the page (a filter that updates a list) and a link when it goes to another page or section; give action buttons an explicit type.
**Evidence.** platform-statement (focus, outline and box-model behaviour); general (button versus link).
**Trade-off.** A visible focus ring can look heavy on a minimal design; restyle it, do not delete it.
**Risk.** Removing the focus outline with nothing in its place, or using visual reordering to repair a badly ordered document. Safe alternative: a clear custom indicator, and correct markup order.
**Does not hold when.** A different, equally clear indicator already replaces the default.

## 43.4 Text settings that respect the reader
**Principle.** Text must survive the visitor's own settings: installed fonts, browser text size, zoom.
**How it works.** A font is used only if it is installed on the visitor's device, so a font setting is a fallback list. Relative units follow the size the user chose; fixed pixels do not.
**Moves.**
- List preferred fonts in order, quote names containing spaces and end the list with a generic family (serif, sans-serif, monospace, cursive, fantasy).
- Size body text in rem or em. Rem relates to the root size and is more predictable, because em values multiply when nested. Avoid viewport units alone for text, since they can block zoom; combine them with rem inside a calc().
- Use a unitless line height so it scales with the font size, and limit the line width with a max-width in ch units (around 60ch).
- Prefer left alignment for reading text. Justified text creates uneven gaps between words; if it is used, enable hyphenation.
**Evidence.** platform-statement (units, line height, line length); primary-source (fallback list, justified text).
**Trade-off.** Relative sizing makes layouts less predictable than fixed pixels; test at larger text sizes.
**Does not hold when.** The default root size is changed by the browser or user, which is the point of the rule.
**Sources disagree:** the line-height range given for body text here (a number around 1.5 to 2) is wider than the 1.4-1.5 band in ch21 law 3; both are guidelines. Test with real content on the target devices.

## 43.5 Sizing and spacing that follow the content
**Principle.** By default the content decides an element's size, which is more flexible than a fixed width. Fixed values break when text, language or zoom changes.
**How it works.** Block elements fill the available width; inline elements ignore width and height, so check the display type before setting a size. Spacing between items belongs on the container so no extra space appears at the edges.
**Moves.**
- Avoid fixed widths where content can vary; set a max-width on forms and text blocks.
- Use gap, row-gap and column-gap on flex or grid containers instead of a margin on each item.
- Choose breakpoints where the content starts to break, not at the widths of popular devices: resize until the layout fails, add a breakpoint there, and express it in relative units such as em.
**Evidence.** platform-statement (sizing and breakpoint guidance); practitioner (gap on the container).
**Trade-off.** Content-driven breakpoints give you more of them to test than a fixed device list.
**Does not hold when.** A component genuinely needs a fixed size (an icon, an avatar); then fix only that axis.

## 43.6 Meaning lives in the markup
**Principle.** Assistive technology reads structure, not appearance.
**How it works.** Background images carry no text alternative. Heading levels build the page outline that screen readers navigate.
**Moves.**
- Keep an image that conveys information as a content image in the markup with alt text; use background images only for decoration, and check text contrast across the whole area where text sits over one.
- Use a heading level only for a real section. Decorative banners and slogans are often marked up as headings only for their size; style them with CSS and check the outline with developer tools or an outline extension.
- Write link text that names its destination (ch44.5).
**Evidence.** primary-source (alt text, background images); general (heading outline).
**Trade-off.** Semantic markup means the visual size cannot be borrowed from a heading tag.
**Risk.** Choosing a heading level to get a visual size. Safe alternative: the correct level plus a style.
**Does not hold when.** An image is purely decorative: it carries an empty alternative and no meaning.

## Checklist
- [ ] Every text/background pair measured at full precision, margin above 4.5:1 / 3:1, weakest area and every state included.
- [ ] No meaning by colour alone; active item has a second cue.
- [ ] Focus-visible styled wherever hover is; markup in logical order.
- [ ] Font fallback list, rem sizing, unitless line height, capped line length.
- [ ] Informative images in markup with alt; heading outline clean.
- [ ] Breakpoints set where content breaks; spacing on containers.

## Connects To
ch18 (states, dark mode), ch21 (laws, contrast), ch22 (colour roles, EAA), ch35 (translucent surfaces), ch44 (labels and links), ch46 (tokens).
