# Chapter 22: Product Pages, Listings and Checkout: Extra Checks

## Core Idea
Chapters [ch07](ch07-e-commerce-product-pages-checkout-and-order-value.md) and [ch15](ch15-shop-pages-checkout-and-offer-audit.md) give the shop audit. This chapter adds sharper lenses to it: a four-question frame for a product page, a way to judge listing pages by behaviour and not by size, checkout requirements written as checkable statements, a list of cheap checkout fixes, and a sober view of 3D and augmented reality. Everything here is a hypothesis to test on your own store; none of it is a benchmark.

## 22.1 Four questions behind every product page
- **Principle**: A product page answers four buyer questions in a fixed order: what is it, why do I want it, can I trust it, and what does it cost and when does it arrive.
- **How it works / sequence**: Map the standard elements to the questions. *What is it*: title, images, specifications. *Why do I want it*: benefits, a use scene, a comparison. *Can I trust it*: reviews, returns, contact, certifications you hold. *Cost and arrival*: price, availability, shipping, delivery date.
- **Moves**: Build or audit the page by question, not by element. Then check each element against the real specification sheet and the real policies, so that the page says what the product and the shop actually do. A question with no element behind it is the first gap to fill.
- **Evidence**: general; a common structure in shop practice. The usability research sometimes quoted for it was not checked, so no figures are given.
- **Trade-off**: A page built for all four questions grows long. Put the answers a buyer needs to decide first and keep the rest one scroll away.
- **Does not hold when**: The product is a commodity bought on price and speed; then the fourth question dominates and the page can be short.

## 22.2 Highlights instead of long blocks, key facts first
- **Principle**: Readers skim, and they read the beginning of a description more carefully than the end. A description built as short highlights invites more exploration than one long block.
- **Moves**: For a complex or important product, turn the description into a few main features, each with an image, a short title and one short paragraph. Put the key points first. Keep a short, concise description beside a headline that names the main features. Show price, options, stock status and shipping information in the first screen, before the add-to-cart action, and show a clear confirmation after the item is added.
- **Evidence**: vendor-benchmark (usability guidance; the structure is little used and no effect size is given here). Test on your own pages.
- **Trade-off**: The structure suits complex products more than simple ones; a simple item with six highlight blocks looks padded.
- **Does not hold when**: The buyer already knows the product (a repeat purchase of a familiar item); a compact spec line is enough.

## 22.3 Read the page as a scroller, then rank three hypotheses
- **Principle**: Audit a product page twice: once against what a buyer needs to decide, once as someone who only scrolls.
- **How it works / sequence**:
  1. *Decision elements*: images that inform (the product in use, details, enlargements clearly larger than the thumbnail) rather than decorate; price, shipping, returns and contact visible without forced steps; reviews, preferably from an external source; one visible call to action, repeated; on mobile, the action reachable and the main content loaded within the public standard noted in [ch01](ch01-diagnosing-a-site-that-does-not-convert.md) 1.8.
  2. *Scroller's read*: read only the first two paragraphs and the headings. Do they explain what is being bought?
  3. *Output*: three hypotheses ranked by expected impact and effort, written as "if I change X, Y will rise, because Z" ([ch10](ch10-experiment-design-and-statistics.md) 10.2).
- **Moves**: For a large or bulky item, express size in a relatable scale and give dimensions without ambiguity (labelled length, width, height and the unit). Check that the checklist items match the real product and policy pages, not an older version.
- **Evidence**: general. A checklist generates hypotheses; it does not predict effect sizes. Overlaps [ch15](ch15-shop-pages-checkout-and-offer-audit.md) 15.3 and 15.13, which hold the fuller list.
- **Does not hold when**: The page is a template for hundreds of items; audit a sample of ten and fix the template.

## 22.4 Listing pages: judge by behaviour, not by catalogue size
- **Principle**: A listing page does its job when people move from the list into products and the filters match what they look for. A large catalogue of thin pages is not the same as a well-curated one.
- **Moves**:
  - Track the rate from list view to product view, and how many users apply each filter. If filters are rarely used and exits are high, the filters that matter are probably missing; interview or watch a few buyers to find which.
  - Prefer fewer products with good, original descriptions to many with thin, manufacturer-only text.
  - **Position effect**: click-through depends on position as much as on the product. Compare click-through for items in the same position before concluding that one underperforms. If a lower-placed item clearly beats the ones above it, test moving it up.
- **Evidence**: general (reasoned from the metrics; no fixed benchmark). Confirm any change with a test ([ch10](ch10-experiment-design-and-statistics.md)).
- **Trade-off**: Fewer products can cut long-tail search entries; weigh that against the cost of maintaining thin pages.
- **Does not hold when**: The catalogue is small enough to read in a few screens; then position and filters matter little.

## 22.5 Checkout requirements as checkable statements
- **Principle**: At checkout, the requirements that matter most are the ones that remove the reasons people leave. Write them as short user stories with criteria that someone can tick.
- **How it works**: Examples: "the total cost, including delivery, is shown before the payment step"; "a visitor can buy without creating an account"; "the delivery time is stated before the card details"; "the number of steps is no higher than N". Rank the stories by the weight of the reason they address; the heaviest are the first candidates for must-have.
- **Moves**: Test each story with one full test order on a real phone ([ch07](ch07-e-commerce-product-pages-checkout-and-order-value.md) 7.1). Final priorities depend on your shop and on your own abandonment data.
- **Evidence**: general.
- **Regulated topic** (price display and pre-contract information for online sales, Italy/EU, snapshot 2026-12-04): rules constrain what must be shown before the order is placed; verify the current text.

## 22.6 Small checkout frictions that are cheap to fix
- **Principle**: Hidden shipping costs and distractions inside the checkout are common, cheap-to-fix causes of drop-off.
- **Moves**: Show shipping cost before the checkout; reduce the header to a progress indicator; place the card payment option near the top; avoid pop-ups inside the checkout. If the shop sells subscriptions, test mixed carts too, since accounts may be required there.
- **Evidence**: practitioner (merchant accounts in one discussion). Check each change against your own checkout data; change one thing at a time and compare over full weekly cycles.
- **Sources disagree:** one practitioner view makes the discount-code field visible in the cart, so that people do not leave to look for codes elsewhere; [ch15](ch15-shop-pages-checkout-and-offer-audit.md) 15.6 and [ch07](ch07-e-commerce-product-pages-checkout-and-order-value.md) 7.10 hide the coupon field behind a link so that people without a code are not sent searching. Both rest on reasoning and testimony, not measurement. Decision rule: test the visible field against the link on your own checkout, and watch the share of buyers who leave after opening the field.
- **Regulated topic** (checkout cost display and consumer information, Italy/EU, snapshot 2026-12-04): verify the current text.

## 22.7 A checkout funnel only where products are sold
- **Principle**: A dedicated checkout flow with order bumps and one-click upsells fits selling products. A page that only collects contacts does not need it; there a landing page with a form is enough.
- **Moves**: Add funnel steps only where a product is sold, and keep each one measured separately ([ch16](ch16-launches-promotions-and-shop-economics.md) 16.11). Treat checkout length and complexity as a recognised cause of abandonment: every extra step must earn its place.
- **Evidence**: general. Whether a given tool works with your page builder is not covered here; check the tool's current documentation.
- **Does not hold when**: A lead capture feeds a paid offer later; then the funnel starts at the paid step, not at the form.

## 22.8 3D and augmented reality: where they help, and what comes first
- **Principle**: Platform documentation lists four main shopping uses of 3D and augmented reality: virtual try-on, placing a product in a real space at scale, 3D inspection of a product, and social filters. They help where seeing scale or fit reduces buyer uncertainty, such as bulky or fit-sensitive products.
- **Moves**: Fix price, delivery and checkout problems before investing in 3D or AR; a practitioner view holds that they are a nice-to-have that does not repair problems earlier in the funnel, though they can help furniture and bulky goods when the models are well made. If you try one, test it as in [ch15](ch15-shop-pages-checkout-and-offer-audit.md) 15.11.
- **Evidence**: platform-statement for the uses; practitioner for the ordering. Results quoted by vendors have no published method and are indicative only.
- **Trade-off**: Good models cost time and money to build and keep current; a poor model hurts more than none.
- **Does not hold when**: The product is simple and well understood from a photo.

## 22.9 A catalogue that follows content moments
- **Principle**: A shop linked to content (releases, seasonal collections, gift sections) can organise products around those moments.
- **Moves**: Organise products by title or event, time launches around releases, add gift sections by recipient and budget with a budget filter, and offer a sign-up incentive for email. Check every promotional date and condition on every page before launch.
- **Evidence**: general; observed on one brand's store on one day and not verified on other catalogues.
- **Risk**: Promotion dates and terms that contradict each other confuse buyers and invite complaints. *Safe alternative*: one source of truth for dates and terms, read by every banner and page ([ch16](ch16-launches-promotions-and-shop-economics.md) 16.1).
- **Regulated topic** (promotional conditions and price claims, Italy/EU, snapshot 2026-12-04): verify the current text.

## Common Mistakes
- Auditing by element instead of by buyer question.
- Counting products instead of clicks into products.
- Concluding that an item underperforms without comparing it with items in the same position.
- Buying 3D or AR before fixing price, delivery and checkout problems.
- Adding bumps and upsells to a page that only collects contacts.
- Changing several checkout details at once.

## Checklist
- [ ] Product page covers the four questions; each element checked against real specifications and policies
- [ ] Scroller's read done; three hypotheses ranked by impact and effort
- [ ] Listing: list-to-product rate and filter use tracked; position effect checked
- [ ] Checkout requirements written as tickable stories; test order done on a phone
- [ ] Coupon-field placement tested, not assumed
- [ ] Dates and terms of promotions consistent everywhere

## Connects To
- [ch07](ch07-e-commerce-product-pages-checkout-and-order-value.md), [ch15](ch15-shop-pages-checkout-and-offer-audit.md), [ch16](ch16-launches-promotions-and-shop-economics.md), [ch10](ch10-experiment-design-and-statistics.md).
- `ecommerce-operations` for catalogue data, feeds and returns; `ux-ui-expert` for page structure and form craft.
