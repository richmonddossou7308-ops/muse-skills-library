# Chapter 9: Performance and Page Experience

## Purpose
Speed and stability are decided by markup, styles, images, fonts and third-party code, and measured on real visits. This chapter fixes the measurement frame; later sections extend it with hosting and content-system causes. Evidence labels: primary-source, platform-statement, practitioner, general.

## 9.1 Three metrics, judged at the 75th percentile

- **Principle**: Page experience on real user loads depends on three metrics measured at the 75th percentile of loads: Largest Contentful Paint (LCP), Interaction to Next Paint (INP) and Cumulative Layout Shift (CLS), and all three must pass.
- **How it works**: The platform states targets of LCP up to 2.5 seconds, INP up to 200 milliseconds and CLS up to 0.1. A page passes only if all three meet their thresholds at the 75th percentile of real visits, not on a single test run.
- **Moves**: Use the targets as orientation, read field data from real users when it exists, and use lab tools only as estimates. Verify the current thresholds in the platform's documentation.
- **Evidence**: platform-statement. The thresholds are a dated snapshot as of 2026-12-04.
- **Trade-off**: Field data lags changes and a new site has none yet; lab data is immediate and approximate.
- **Does not hold when**: A page with too little traffic for field data; rely on lab estimates and say so.

## 9.2 Where the build decides the score

- **Principle**: Much of the score is set by choices made in HTML and CSS.
- **Moves**: Reserve image space with `width` and `height` and serve files at display size, so the layout does not jump (CLS) and the largest element is not a needlessly large file (LCP) (ch02). Use few font families and weights, since web fonts can delay text and shift the layout (ch03). Animate `transform` and `opacity` rather than layout properties (ch03). Treat third-party scripts as a cost on the browser's main thread, which affects responsiveness (ch07). Load scripts with `defer` so they do not block the page (ch04).
- **Evidence**: platform-statement; general.
- **Trade-off**: Leaner pages can mean less visual richness; decide per page.
- **Does not hold when**: The slowness comes from hosting or a third-party service rather than the page itself; measure before changing markup.

## 9.3 Good and poor ranges, and the field window

- **Principle**: Each metric has a good and a poor range: the platform states good as LCP up to 2.5 s, INP up to 200 ms and CLS up to 0.1, and poor as above 4 s, 500 ms and 0.25; values between are "needs improvement". Real-user data is aggregated over a rolling window of about 28 days, so a fix shows in field data only gradually.
- **How it works**: A page passes only when most real visits fall in the good range at the 75th percentile, judged separately for mobile and desktop.
- **Moves**: Read lab results as estimates before launch; after launch read field data. Measure real-user speed before a promotion, not during it. Re-test after adding any app, tag or plugin, because each one can worsen the metrics.
- **Evidence**: platform-statement. Thresholds and window are a dated snapshot, 2026-12-04; verify the current text.
- **Trade-off**: Field data is slow and honest; lab data is fast and approximate.
- **Does not hold when**: A new site or a low-traffic page has no field data; say that lab estimates are being used.

## 9.4 The four parts of the largest element's load time

- **Principle**: The load time of the largest element breaks into four parts: server response, resource start delay, download duration and render delay. Speeding up one part can shift time to another.
- **How it works**: The proportions between parts are indicative and differ by page.
- **Moves**: Find which part dominates before choosing a fix. Make the main image visible in the HTML with high priority and no lazy loading; reduce blocking styles and scripts; optimise files and serve them from a CDN; reduce redirects and improve caching. Measure again after each change.
- **Evidence**: platform-statement.
- **Trade-off**: A fix for one part (for example a preload) can cost another if misused.
- **Does not hold when**: The largest element is text; then the font and the server response matter most.

## 9.5 The hero image and lazy loading

- **Principle**: The main image often sets how quickly the largest part of the page appears. Lazy loading the first visible image delays the largest element and worsens LCP.
- **Moves**: Apply lazy loading only to images below the fold and load the first visible image immediately. Compress the hero image, use modern formats and sizes suited to the device. Preload a background image the browser would otherwise discover late, give one or two key images high fetch priority, set explicit dimensions, and avoid font swaps that move the layout.
- **Evidence**: platform-statement; general (lazy loading). Check the current metric definitions.
- **Trade-off**: High priority for everything means priority for nothing; choose one or two images.
- **Does not hold when**: The hero is a video or a text block; apply the same idea to the actual largest element.

## 9.6 Typical fixes by metric, and fonts

- **Principle**: Each metric has typical fixes: LCP responds to sized and compressed images, caching and a current server-language version; CLS to reserved space for images, banners and embeds; INP to lighter scripts and fewer plugins.
- **Moves**: A cookie banner that pushes content down worsens layout shift, so reserve its space in the layout. For fonts, prefer a system font for body text and one font for headings in WOFF2; choose the `font-display` policy knowing that `swap` shows text at once while `optional` avoids layout shift but may skip the font if it arrives late; test custom font settings on a real page, not only in a settings panel. Measure before and after each intervention.
- **Evidence**: general (fixes by metric); platform-statement (font display). One high score on a site with a builder and many plugins is one example, not a rule.
- **Trade-off**: A system font is fast and plain; a custom font carries the brand and the cost.
- **Does not hold when**: The slowness comes from hosting or a third-party service; see ch10 (10.11).

## 9.7 Slow pages: where to look first

- **Principle**: Slow pages are often caused by third-party scripts (payment, reviews), oversized images or hosting rather than by the builder or the theme.
- **Moves**: Check the network requests in the browser's developer panel, find the largest and slowest items, and change one thing at a time (ch10, 10.11). A speed score published by a hosting or plugin vendor is marketing unless the method is published.
- **Evidence**: practitioner; vendor-benchmark (vendor scores). Check on each site.
- **Trade-off**: A leaner page loses some features or tracking.
- **Does not hold when**: The page is an interactive application, where script cost is the product.

## Practical checklist
1. Do all three metrics pass at the 75th percentile, on mobile and desktop separately?
2. Do all images have dimensions and a sensible file size?
3. Are fonts, animations and third-party scripts kept to what the page needs?
4. Is the first visible image loaded immediately, not lazily?
5. Was speed re-tested after each new tag, app or plugin?
