# Chapter 2: HTML Structure, Semantics, Accessibility Basics and Forms

## Purpose
HTML tells the browser, search engines and assistive technology what each piece of content is. Most accessibility and discoverability basics are decided here, before any styling. Evidence labels: primary-source, platform-statement, practitioner, general.

## 2.1 Plan, then markup

- **Principle**: Plan the structure and content of a page before writing markup.
- **How it works**: Pages share parts (header, navigation, footer) and differ in content. A single-page site has a few predictable sections, each of which maps to a semantic element.
- **Moves**: List the shared elements, sketch the structure of each page, collect the real content, group it, draw a simple site map. Then write markup.
- **Evidence**: platform-statement. The steps are a common method; the order changes with project size.
- **Trade-off**: Planning takes time before anything is visible; it prevents restructuring later.
- **Does not hold when**: A throwaway prototype.

## 2.2 Skeleton and syntax

- **Principle**: A page has a fixed skeleton and a few syntax rules prevent most errors.
- **How it works**: Begin with the doctype, then `html`, `head` (character encoding, title, viewport) and `body`. Close inner elements before outer ones. An unquoted attribute value containing spaces is split into several attributes.
- **Moves**: Always quote attribute values. Declare the viewport meta tag with `width=device-width` from the start; without it mobile browsers assume a wider layout and media queries do not trigger as designed (ch03).
- **Evidence**: primary-source; platform-statement.
- **Trade-off**: None meaningful.
- **Does not hold when**: Never.

## 2.3 Choose elements by meaning

- **Principle**: Generic containers carry no meaning; use them only when no semantic element fits.
- **How it works**: `header` is introductory content, `nav` the main navigation, `main` the unique content (once per page), `article` a self-contained block, `section` a thematic group (usually opened by a heading), `aside` side content and `footer` closing information. Landmark elements let screen-reader users jump straight to header, navigation, main content and footer.
- **Moves**: Put `nav` inside `header` and a list of links inside `nav`; a list suits related items with no sequence. Use `footer`, not a generic container, for copyright and contact details. Use links to go to another page or section and buttons for actions.
- **Evidence**: primary-source; platform-statement. The legally required content of notices is outside this skill; verify the current text for Italy and the EU (snapshot 2026-12-04).
- **Trade-off**: Slightly more thought per block than dropping in generic containers.
- **Does not hold when**: A purely decorative wrapper that exists only for layout.

## 2.4 Headings express structure, not size

- **Principle**: The heading level expresses the structure of the document, not the size of the text. Assistive technologies and search engines rely on it.
- **Moves**: One main level-1 heading per page where possible; keep levels in sequence (under a level 2 use level 3, never jump to level 4); keep nesting to about three levels unless the content needs more; control visual size with CSS.
- **Risk**: A span styled to look like a heading has no meaning for screen readers or for navigation by headings. Safe alternative: a real heading element.
- **Evidence**: primary-source; platform-statement.
- **Trade-off**: A design may want a small level-2 heading; solve it in CSS, not by changing the level.
- **Does not hold when**: Never for content pages.

## 2.5 Links and anchors

- **Principle**: Link text must name the destination, and internal links should use relative or root paths so they survive a change of domain.
- **Moves**: Write the destination (and file type for a download) instead of "click here". Open a link in a new tab only deliberately and say so in the text, because it can disorient people who rely on the back button. For jumps inside a page, each `href="#name"` must match an element `id="name"` exactly; a duplicated or mistyped id silently breaks the link. Keep the same letter case in both places.
- **Evidence**: primary-source; platform-statement.
- **Trade-off**: Descriptive link text is longer; it is also better for scanning and for search.
- **Does not hold when**: Icon-only links still need an accessible name.

## 2.6 Images: alternative text and reserved space

- **Principle**: Alternative text depends on the role the image plays, not on what the picture shows. Declaring width and height reserves space so the page does not jump.
- **How it works**: Decide the role first. An informative image gets a short description of its meaning; an image inside a link describes the destination or action; a decorative image, or one that repeats text nearby, gets an empty `alt` so it is not read twice. A portrait carries meaning, so describe its purpose rather than writing "photo".
- **Moves**: Set `width` and `height` (pixels, no units) so the browser reserves space before loading, and `max-width: 100%` to fit the container. The attributes do not resize the file: export the image at the size it will be shown rather than scaling one very large file. Use descriptive file names and relative paths; do not link images hosted on other servers.
- **Evidence**: primary-source; platform-statement. Responsive image sources (several sizes per image) exist and are not detailed here.
- **Trade-off**: Preparing sizes costs time; it saves load time (ch09).
- **Does not hold when**: Images that are inserted by a system that sets dimensions for you; check the output.

## 2.7 Forms: labels, names, action and method

- **Principle**: A form control sends its data only if it has a name, and the form needs an action and a method. A form can look finished while lacking the storage or sending logic.
- **How it works**: `action` is the address that receives the data, `method` how it is sent. A GET form puts the data in the URL; a POST form puts it in the request body, the usual choice for sensitive or large data. Name-value pairs must be processed by something at the receiving address.
- **Moves**: Give every control a `name`; end with a submit button; avoid a reset button, which can wipe typed data by accident. Connect every label to its control (`for` matches the control's `id`): clicking the label focuses the field and assistive technology uses it as the accessible name. Set action and method explicitly on every form. Before launch, submit a real test and confirm the message actually arrives. Validate on the server too (ch04, ch07): checks in the browser improve feedback but can be bypassed.
- **Evidence**: platform-statement.
- **Trade-off**: Server-side handling needs a backend or an external service; choose and verify it separately.
- **Does not hold when**: A form that only filters content on the page and never sends data.

## 2.8 Alt, labels and landmarks as a minimum accessibility set

- **Principle**: A small set of habits covers a large share of basic accessibility: real headings, landmarks, descriptive links, alt text by role, labelled controls, readable text sizes (ch03) and respect for the reduced-motion preference (ch04).
- **Moves**: Check these by keyboard and with a screen-reader navigation by headings once per template. Compliance duties (for example for public bodies or e-commerce) are regulated: snapshot 2026-12-04, Italy/EU; verify the current text. This is theory, not legal advice.
- **Evidence**: general; primary-source for the element semantics.
- **Trade-off**: Basics are cheap; a full accessibility review needs specialists and testing with people.
- **Does not hold when**: A site with legal accessibility obligations needs more than these basics.

## Practical checklist
1. One level-1 heading, levels in order, landmarks present.
2. Every image has a role, an `alt` that fits it, and dimensions.
3. Every link names its destination; every in-page link matches an `id`.
4. Every form control has a label and a `name`; the form has action and method; a test submission arrives.

## Common mistakes
- Headings chosen for size.
- "Click here" links and unlabelled fields.
- Duplicate `id` values.
- A form that looks complete but sends nothing.
