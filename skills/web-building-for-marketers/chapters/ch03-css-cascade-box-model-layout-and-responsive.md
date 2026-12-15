# Chapter 3: CSS, the Cascade, the Box Model, Layout and Responsive Design

## Purpose
CSS decides appearance and layout. Most layout bugs come from five things: the cascade, the box model, margins, the choice between flex and grid, and missing mobile basics. Evidence labels: primary-source, platform-statement, practitioner, general.

## 3.1 Where styles live

- **Principle**: Keep styles in an external stylesheet so one file styles many pages. Inline styles are the hardest to maintain.
- **Moves**: Link one stylesheet from the head. Use an internal style block only for a single page or when the files cannot be edited; avoid style attributes. Group rules by section with comments as headings. Style repeated components with shared classes (one class per component, for example a button) so one change updates every instance; define colours, fonts and default element styles once so a rebrand is a single edit.
- **Evidence**: primary-source; general.
- **Trade-off**: A shared class couples every page that uses it; a very small one-off page may not need the structure.
- **Does not hold when**: Email templates and some embedded contexts require inline styles.

## 3.2 The cascade: origin, specificity, order

- **Principle**: When several rules target the same element, the browser chooses by origin, specificity and order: an inline style beats a sheet rule, an id beats a class, a class beats an element, and ties go to the later rule.
- **Moves**: Style through classes and keep ids for anchors and links. Write link states in the order link, visited, hover, active, so hover and active take precedence. When a rule seems ignored, look for a more specific rule or a later one before adding more force.
- **Evidence**: primary-source; platform-statement.
- **Trade-off**: Class-only styling needs naming discipline.
- **Does not hold when**: Third-party widgets that ship their own high-specificity rules; override them in one commented place.

## 3.3 The box model and margins

- **Principle**: By default, padding and border are added to the width you declare for a box; the border-box model makes the declared size include them. Vertical margins between adjacent block elements collapse into the larger value.
- **Moves**: Set `box-sizing: border-box` on all elements (and pseudo-elements) at the top of the stylesheet so declared size matches rendered size and padded elements do not overflow their container. When calculating the space between two blocks, expect the larger margin, not the sum; a negative margin reduces a positive one. Check third-party components afterwards, since some set their own box model.
- **Evidence**: primary-source; platform-statement.
- **Trade-off**: None meaningful.
- **Does not hold when**: Legacy code that relies on the default model; test before changing globally.

## 3.4 Flexbox and Grid

- **Principle**: Flexbox arranges items along one axis; Grid aligns rows and columns together in two dimensions.
- **How it works**: In a flex container, `justify-content` works along the main axis and `align-items` along the cross axis; centring in both directions needs both. The default stretch on the cross axis gives columns equal height. Flex-grow distributes free space by ratio, so only the proportions between values matter (equal values for equal shares, double for double). The `flex` shorthand sets grow, shrink and basis; a single number sets grow only.
- **Moves**: Use flex for menus, rows of cards and footers; Grid when rows and columns must line up. For a row of cards use `display: flex`, `flex-wrap: wrap` and a `gap`, with a base width per card; wrapping starts a new row when space runs out. To place image and text side by side on wide screens, use flex with a gap and vertical centring, and let it wrap or switch to a column on narrow screens. Limit paragraph width in `ch` units for readable lines (around 60 as an example, not a rule). To move a single item along the main axis, use auto margins.
- **Evidence**: primary-source; platform-statement.
- **Trade-off**: Items with different content heights may not align across wrapped rows without extra rules; Grid solves it.
- **Does not hold when**: Very old browsers; check the support you need.

## 3.5 Containers and width

- **Principle**: Constrain content width with `max-width` and centre it with automatic side margins.
- **Moves**: One container with `max-width`, `margin: 0 auto` and horizontal padding, reused by every section. A maximum instead of a fixed width avoids horizontal scrolling on narrow screens and large empty areas on wide ones. Fixed pixel widths cause horizontal scrolling on phones. The value itself is a design choice, not a standard.
- **Evidence**: platform-statement.
- **Trade-off**: A maximum width leaves empty margins on very wide screens; choose deliberately.
- **Does not hold when**: Full-bleed sections, which break out of the container on purpose.

## 3.6 Responsive: mobile-first and breakpoints

- **Principle**: Design for narrow screens first, then add layout for wider ones. Media queries are optional when flexible layouts already adapt. Place breakpoints where the content breaks, not at device sizes.
- **Moves**: Write base styles for a single column; add `min-width` queries as space allows; set images to `max-width: 100%`; include the viewport meta tag (ch02). Test responsive layouts in three passes: the design tool's responsive view, real devices in portrait and landscape, and the published page. Debug from the outside in (container, then card, then responsive behaviour) with the browser's developer tools showing the box model and flex containers, resizing through several widths.
- **Evidence**: platform-statement; primary-source. Desktop-first approaches exist and are debated; this is the approach the platform guidance describes.
- **Trade-off**: Mobile-first needs a plan for large screens; desktop-first needs a plan for small ones.
- **Does not hold when**: Internal tools used only on desktops.

## 3.7 Type and units

- **Principle**: Size text in `rem` so it follows the user's base font setting; viewport units alone can block browser zoom.
- **Moves**: If fluid sizing is needed, combine a `rem` value with a viewport term inside `calc`. For full-height sections on mobile, prefer the small or dynamic viewport units over plain viewport height, because the browser toolbar appears and disappears and plain viewport height can be taller than the visible area; provide a fallback for older browsers. Web fonts can delay text and shift the layout, so use few families and few weights (ch09).
- **Evidence**: platform-statement. Zoom and unit support vary by browser; test with the zoom feature.
- **Trade-off**: Fluid type is harder to reason about than fixed steps.
- **Does not hold when**: Never skip the zoom test.

## 3.8 Positioning

- **Principle**: Use positioning for special cases and build the page layout with flex and grid.
- **How it works**: `static` is the default and ignores top and left. `relative` keeps its place in the flow but shifts visually. `absolute` leaves the flow and positions against the nearest positioned ancestor, so set `position: relative` on the parent. `fixed` stays anchored to the viewport. `sticky` behaves like relative until a threshold, then holds its place. `z-index` only sets relative stacking order.
- **Moves**: For a sticky header, use `position: sticky; top: 0` with a filled background and a `z-index`; a sticky element sticks only inside its parent, so an ancestor with `overflow: hidden` can break it. A fixed element leaves the flow, so the content after it may need a top margin; when linking to a section, give the target a top margin or scroll offset so the header does not cover its heading (check the current offset technique before reusing one).
- **Evidence**: platform-statement; general (practitioner consensus on flex and grid for layout).
- **Trade-off**: Absolute positioning is precise and brittle.
- **Does not hold when**: Overlays and floating buttons, which exist to leave the flow.

## 3.9 Motion in CSS

- **Principle**: Animate `transform` and `opacity` rather than layout properties, so animations do not shift the layout. Scroll-linked animation can be built with CSS alone, without JavaScript, by tying animation progress to scroll position.
- **Moves**: Respect the reduced-motion preference (ch04). Effects that depend on external resources can fail silently: if a mask does not load, the element can vanish without any visible error, so check the console and test with the resource blocked.
- **Evidence**: general; platform-statement. Support for scroll-linked CSS varies by browser; verify.
- **Trade-off**: Fewer animation options than a script library.
- **Does not hold when**: An effect needs logic the stylesheet cannot express.

## 3.10 Checks that only the live address shows

- **Principle**: Some effects depend on resources the page loads, and local file loading can behave differently from the published address.
- **Moves**: Test masks and similar effects on the published address over HTTP or HTTPS, since local loading can make a mask transparent; keep essential content visible without the effect and make sure the shape does not cut away important parts of the image. For the browser-support of scroll-linked CSS, check current compatibility and handle reduced motion separately.
- **Risk**: A mask that fails to load makes the element disappear silently. Safe alternative: test on the published page and keep the content usable without the effect.
- **Evidence**: primary-source (developer documentation); check browser support at the time of use.
- **Trade-off**: One more check per release.
- **Does not hold when**: The page has no effect that relies on external resources.

## Practical checklist
1. Border-box set globally, viewport tag present, one container class.
2. Layout by flex or grid; positioning only for sticky and floating parts.
3. Text in `rem`; zoom tested.
4. Breakpoints where the content breaks; tested on real devices and the published page.

## Common mistakes
- Fighting specificity with more specificity.
- Fixed pixel widths.
- Full-height sections using plain viewport height on mobile.
- A sticky header with transparent background or a clipping ancestor.
