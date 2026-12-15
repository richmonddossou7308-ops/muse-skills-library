# Chapter 23: Ad Blindness, Image Angles and Retargeting Windows

## Core Idea
Three small gaps in the earlier chapters: viewers filter out anything that looks like an advertisement, one image never carries a promise, and a retargeting audience needs a window that fits the buying cycle. Everything below is a hypothesis to test on your own data. Audience structure, lookalike seeds and platform settings live in `paid-media-management` (ch06); this chapter only adds the conversion-side reading.

## 23.1 Layouts that look like ads get skipped
- **Principle**: Viewers tend to ignore anything that resembles an advertisement, judged by typical position, heavy graphic treatment and nearness to other ads. On mobile, a very large image can be scrolled past as if it were an ad.
- **How it works**: The filter is learned from the page, not from the message. A good offer in an "ad-shaped" box is not seen.
- **Moves**: If the goal is attention, avoid layout cues that signal "ad": banner positions, loud framing, a block packed with other promotions. Content that reads as ordinary page content is more likely to be looked at. Check a page or creative by showing it for a few seconds and asking what the viewer noticed ([ch03](ch03-calls-to-action-forms-trust-and-testing.md) 3.10).
- **Evidence**: primary-source (eye-tracking studies on web pages). Applying it to video feeds or creator videos is a reasoned inference, not a result of those studies.
- **Trade-off**: Content-like placement gets more looks but must not hide that it is commercial.
- **Risk**: Imitating native interface components (fake buttons, system-style notices) draws more looks and erodes trust. *Safe alternative*: make the commercial nature clear and earn attention with a relevant message and a plain layout.
- **Does not hold when**: The viewer is actively looking for the ad's category (search results, a comparison page); there the format is expected.

## 23.2 Image angles: a promise must be seen
- **Principle**: One view rarely lets a buyer judge a product, and ten photos of one product on one background are a single angle. Choose images the way you choose text angles: each shows a different reason to believe.
- **How it works / sequence**: Pick from these angles: the product in use; a detail close-up of materials; a real-life context; proof (a review or a number) on a tidy background; a scale reference (a person or a hand); a short video. Vary framing and message across them.
- **Moves**: A clean main shot first. One image per colour or variant, so the buyer does not guess. Descriptive alt text on each. Compress files so pages load faster. For ads, avoid text-heavy square images, which are cropped on other channels. Product page checks: [ch15](ch15-shop-pages-checkout-and-offer-audit.md) 15.3 and [ch22](ch22-product-listing-and-checkout-extra-checks.md) 22.3, which already ask for several views, close-ups and a photo in use.
- **Evidence**: general. The sequence is a practitioner method; the part with support is several views with zoom.
- **Trade-off**: More images raise production work and load time; compression and a short list of angles keep both in check.
- **Does not hold when**: The product is a commodity bought on price; one clean image may be enough.

## 23.3 Retargeting windows follow the buying cycle
- **Principle**: A retargeting window should match how long a decision takes: short for cheap impulse products, longer for expensive ones. A window copied from someone else's cycle either chases people who have already decided or drops them too early.
- **How it works / sequence**: Build audiences from recent engagement (social interaction, site visits, content viewed, cart, checkout) with windows set from your own time between first visit and purchase. Exclude later stages from earlier audiences so one person is not in two. Start each audience with a small, test-led budget.
- **Moves**: Link ads to consistent, dedicated landing pages; follow up leads by email; promote proof content such as articles and case studies to people who visited. Judge the effect with a control group, not channel-reported conversions ([ch06](ch06-paid-advertising-and-measuring-return.md) 6.12, [ch20](ch20-measuring-incrementality-lift-geo-tests-and-mix-models.md)). For seeds, customer lists and lookalike breadth see `paid-media-management` ch06.
- **Evidence**: general; platform-statement for the multichannel description (no results verified). Window lengths in circulation come from commercial guides and are not verified: choose them from your own purchase cycle.
- **Trade-off**: Longer windows reach more people but repeat the same message to those who were never going to buy.
- **Does not hold when**: Lists are too small for the platform minimum; combine segments or widen the source instead.

## 23.4 Pointers for cards already covered
- **Five-element offer check** (clear value, a real reference price, a real deadline, low risk, easy access): the four-answer frame and levers are in [ch16](ch16-launches-promotions-and-shop-economics.md) 16.1-16.2. Regulated topic (reference prices, Italy/EU, snapshot 2026-12-04): a crossed-out price must be true; verify the current text.
- **Warning thresholds** (bounce above about 60%, fewer than about 2 pages per session): already in [ch01](ch01-diagnosing-a-site-that-does-not-convert.md) 1.3, with the disagreement noted in [ch18](ch18-validating-demand-fit-and-early-traction.md). A call-to-action conversion below about 2% is a further warning sign, a rule of thumb that ch01 1.3 does not list; compare it with your own baseline. One addition: re-review the proposition about every six months and track clicks and sign-ups in A/B tests of the landing page. These are rules of thumb, not universal rules.

## Checklist
- [ ] Creative and page checked for ad-like cues; commercial nature still clear
- [ ] Images cover different angles, one per variant, with alt text and compressed
- [ ] Retargeting window set from the real purchase cycle; later stages excluded from earlier ones
- [ ] Effect of retargeting compared with a control group

## Connects To
- [ch06](ch06-paid-advertising-and-measuring-return.md), [ch15](ch15-shop-pages-checkout-and-offer-audit.md), [ch16](ch16-launches-promotions-and-shop-economics.md), [ch22](ch22-product-listing-and-checkout-extra-checks.md).
- `paid-media-management` for audiences and lookalikes; `ux-ui-expert` for visual hierarchy.
