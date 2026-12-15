# Chapter 15: Shop Pages, Checkout and Offer Audit

## Core Idea
Online shoppers have no assistant to ask, so every page must answer what a shop clerk would answer aloud: what this is, the final price, how long delivery takes, what happens if it does not work out, and what other buyers say. Most abandonment reasons reported in usability research are about **trust and friction**, not the product. This chapter turns [ch07](ch07-e-commerce-product-pages-checkout-and-order-value.md) into page-by-page audits. Operations (stock, fulfilment, returns handling) stay with `ecommerce-operations`.

## 15.1 Read the funnel as step ratios
- **Principle**: A shop funnel is a chain of step-to-step rates; the step that falls furthest below your own history is the bottleneck. A store-wide conversion rate hides large differences between segments.
- **How it works / sequence**: Measure the share that proceeds at each step: sessions, product view, add to cart, checkout start, purchase. Split by device, channel and product category and compare each segment with its own past. If product view to cart drops, check product information, price, photos and late display of shipping costs. If checkout to purchase drops, check payment methods, errors and forced registration. Work through four families in the order the losses appear: checkout friction, lack of trust, a weak mobile experience, an unclear value proposition.
- **Moves**: Use landing-page views, not link clicks, as the base for post-click rates: clicks include people who never saw the page, so the ad would be blamed for loading problems it does not control. Analytics sessions are a cleaner base if tracking and session definitions are consistent across tools.
- **Evidence**: general; platform-statement for the four families (a platform guide, not an independent study). Published benchmarks vary by category and price and are mostly unsourced.

## 15.2 Home page and listing pages
- **Principle**: A visitor must understand within seconds what the shop is, what it sells and where to start.
- **Moves**:
  - Home page: a clear statement of the offer, two or three main categories that are easy to see, some real products with photo and price. A full-page promotional banner with no recognisable product leaves a visitor from an ad unsure they are in the right place. Map the page block by block (message, destination, commercial priority) and flag any block that serves neither brand nor commercial goal.
  - Listing pages: users compare items inside a category and expect consistent information for comparable products. Check what each card shows (image, name, price, availability), how filters and sorting behave on a phone, how many products load; run one realistic task (find an item under a stated price) and note where you get stuck.
  - Marketplaces put total cost and delivery date next to the price and summarise reviews; copy the clarity about cost and time, not the marketplace model.
- **Evidence**: primary-source for the home-page guidance (usability research for e-commerce, applied to general stores); vendor-benchmark for the listing and marketplace observations.

## 15.3 The product page checklist
- **Principle**: One photo rarely answers a buyer's questions; the page needs a descriptive name, zoomable recognisable images, the full price with any specific costs, clear explained options, availability per variant, and visible feedback after adding to the cart.
- **Moves**:
  - Several views, close-ups and a photo in use; concise description with unfamiliar terms explained; the same specification fields for every variant so variants can be compared. For comparison, a table with the same rows per category; keep product images clean.
  - Answer the objections raised during comparison with formats that fit the product: a short video, customer content, a comparison with alternatives, an FAQ, a size guide.
  - Put the returns rule, delivery time and payment security next to the buy button, identical to the policy pages. Show key advantages (such as free shipping) early.
  - Avoid a block of related products that hides key facts.
  - Audit ten pages against one list (name, images, price, options, availability per variant, cart feedback, text, several images, consistent variant data, key advantages, verified reviews), score each item absent, partial or complete, mark the most frequent gaps and fix those before exceptions.
  - High-ticket items: reduce perceived risk rather than push speed (engraving, gift wrapping, insured delivery, easy returns, appointments or remote advice, clearly presented); the buyer looks for reassurance, not a discount.
  - A layered offer reduces guesswork: education and consultation before the product, a guided-selection tool, products grouped into routines or kits (one brand's public approach, a snapshot).
- **Evidence**: primary-source and vendor-benchmark (usability research guidance; effect sizes not measured here); general for the audit method.

## 15.4 Reviews that are easy to scan
- **Principle**: Buyers read negative reviews as well as positive ones, so hiding criticism lowers trust.
- **Moves**: Show positive and negative reviews with a summary, sorting and filters; show reviewer context such as size or intended use; mark verified purchases; check a sample of pages including variants. Use real customer content with consent. Fabricated testimonials or reviews presented as genuine are never acceptable ([ch08](ch08-mistakes-risky-practices-and-limits.md)).
- **Evidence**: primary-source and vendor-benchmark. One user's view that comparison videos from real use work better than invented testimonials is an opinion.
- **Regulated topic** (review display, structured data and consumer rules, Italy/EU, snapshot 2026-12-04): verify the current text.

## 15.5 Cost and delivery before the end
- **Principle**: Shipping cost and delivery time revealed only at the end of the path surprise buyers and push them out, so they belong on the product page.
- **Moves**: State whether shipping is free or paid and the delivery time on the product page, before the cart; show total cost including shipping, taxes and fees as early as possible. A case comparison in usability guidance shows the same product converting differently depending on where shipping is first revealed. At peak seasons customers judge clarity more than speed: show delivery time and total cost before checkout, availability per variant so visitors do not add unavailable items, update delivery estimates in real time, announce delays immediately.
- **Evidence**: primary-source for the case comparison (magnitude not quantified); vendor-benchmark for the peak-time guidance (from another market).

## 15.6 Checkout friction audit
- **Principle**: Abandonment reasons recur: extra costs, slow delivery, distrust of entering card data, mandatory account creation, long forms; declined cards and few payment options add to them.
- **How it works**: Count the form fields and remove those not needed to deliver or invoice; make each error message say what is wrong and where; review a sample of recordings of sessions that stopped to find the hesitation point. Recommended simplifications: one full-name field, billing the same as shipping by default, secondary address lines and the coupon field hidden behind a link, guest checkout first, account creation offered on the confirmation page. Place recognisable payment methods and a readable returns policy close to the card fields; explain why a phone number is requested.
- **Evidence**: vendor-benchmark (aggregates of many studies, mostly US surveys, with an unweighted average; one compilation says its research is being redone). Use only as orientation for where to look; re-check the current source before quoting any share.
- **Risk**: Requiring account creation before purchase. *Safe alternative*: guest checkout with an optional account after the order.
- **Does not hold when**: Regulation or fraud risk requires extra steps; keep them and explain why.

## 15.7 Cross-sell and upsell in proportion
- **Principle**: Upsell moves the buyer to a more expensive version of the item viewed; cross-sell proposes complementary items. Both work only when relevant and proportionate to what the buyer already spends.
- **Moves**: Suggest complementary products that match the cart; platform guidance suggests keeping cart suggestions few (three or fewer); send post-purchase emails after delivery, not before.
- **Evidence**: platform-statement (the number is the platform's recommendation, not tested here).

## 15.8 Pop-ups by moment
- **Principle**: The right pop-up depends on the moment: sign-up for a first visit, back-in-stock alert on a sold-out product, cart reminder, exit offer, share invitation after purchase.
- **Moves**: One pop-up per moment, one action each, matched to what the visitor is doing. Measure orders from subscribers, not only sign-ups.
- **Evidence**: general.
- **Sources disagree:** one report (from a pop-up tool vendor) finds more sign-ups when the discount pop-up appears immediately; another account prefers waiting for at least one interaction and using exit intent for visitors who viewed two or more products. [ch03](ch03-calls-to-action-forms-trust-and-testing.md) 3.3 calls a time delay of several seconds the mildest variant. Decision rule: test both timings with the same offer on your own store.
- **Regulated topic** (consent for email capture, Italy/EU, snapshot 2026-12-04): verify the current text.

## 15.9 Recovering abandoned carts
- **Moves**: Show shipping early, since late costs are the typical cause; filter recovery messages by intent signals such as cart value, depth in checkout and returning visitors; address the real objection first and use discounts sparingly, because a discount in every reminder can teach customers to abandon on purpose. Recovery percentages quoted by commenters are opinions: do not promise them.
- **Evidence**: general.

## 15.10 Product-finder quizzes
- **Principle**: A quiz works when it starts from a purchase decision customers find hard, asks three to five closed questions and shows at most two or three products with the reason for each.
- **Moves**: Use the answers to segment follow-up emails (first-party data); ask for an email only with explicit consent ([ch05](ch05-funnels-lead-magnets-and-email.md) 5.3).
- **Evidence**: general.
- **Regulated topic** (consent, Italy/EU, snapshot 2026-12-04): verify the current text.

## 15.11 Vendor case studies on 3D and augmented reality
- **Principle**: Case percentages from vendors, supplied without a stated method, are hypotheses, not expected results.
- **Moves**: A/B test the product page with and without the feature, measuring orders and returns over the same period.
- **Evidence**: vendor-benchmark.

## 15.12 Options, payment methods, shipping thresholds and mobile action bar
- **Principle**: On products where fit or quantity matters, buyers hesitate when the page does not explain what each option means.
- **Moves**:
  - Explain every option (size, colour, quantity, content) in real units, keep the information identical across variants and show stock per variant; let reviewers state their own size or use so others can judge fit. No public source measured the effect of a size guide on returns: treat return-reduction claims as unverified.
  - Payment: declined cards and a short list of methods cause abandonment, so offer what your buyers already use, especially on mobile (wallets, buy-now-pay-later where available, manual methods such as bank transfer or cash on delivery where they fit). Fees and availability by country must be checked with each provider.
  - Saved details: a checkout that stores contact and payment details reduces re-entry on repeat purchases; test the effect on repeat orders instead of relying on vendor uplift figures. Fees and availability differ by country.
  - Shipping: customers compare prices more carefully when shipping is clear from the start. State free shipping on the product page, in a top bar and in the cart; set a threshold a little above the average order value and show the remaining gap (common practice, not source-confirmed: choose from your own order data); if free shipping is not possible, include the cost in the price and say so.
  - Mobile: on a long product page the add-to-cart action can be far away, so a persistent action bar keeps it reachable: a large thumb-sized button, the selected variant and price, hidden near the footer. No public study measured this change: test it.
  - Social proof: place ratings, reviews and certifications next to the price and the buy button, with customer photos, and summarise positive and negative feedback. An eye-tracking study cited second-hand reports shoppers look at negative reviews more than positive ones.
  - Match the ad's promise (for example free shipping) on the landing page without a different banner.
  - A synthesis of many studies reports a cart abandonment average around 70% across sites; the studies span many years and averages mix sites, so re-check current figures before quoting and use only as orientation. (reasons: 15.6)
- **Evidence**: vendor-benchmark for the abandonment reasons (same aggregate as 15.6); primary-source for the shipping effect; platform-statement for social-proof placement; general for the mobile bar.
- **Risk**: Revealing shipping only at the last step, a sticky bar covering content (forced account creation: 15.6). *Safe alternatives*: a clear total or shipping included, a compact bar that hides near the end of the page.
- **Regulated topic** (reviews, marketing consent from checkout data, Italy/EU, snapshot 2026-12-04): verify the current text.

## 15.13 Audit order, accumulating problems, checkout levers and review collection
- **Principle**: A store audit follows the sales path and starts with what blocks the purchase: product page, product data, then checkout, then visibility. Several moderate usability problems can push visitors out more than one severe problem does.
- **Moves**:
  - Order: product page (title, images, original description, shipping and return information), then structured data, then checkout costs and trust points; rank fixes by impact on sales. Audit product pages and checkout for many small issues, not only the most visible one, and fix the cumulative friction. A usability study found that most shops fall short on several of them.
  - A shop that does not sell: first separate the right traffic from the funnel leak. Check whether search queries show buying intent or only information requests (such as opening hours); measure the rate at each step (product, cart, checkout, purchase); check whether shipping costs appear late; review listing approvals in any marketplace or shopping feed. If abandonment is far worse than reported norms, fix checkout before buying more traffic.
  - Product page details: buttons instead of drop-down menus for sizes (menus hide availability), scale references and images of people using the product, price per unit, an estimated total near the buy button, and the return policy linked from the page. Record the questions customers repeat before buying and fix the page where each arises ([ch21](ch21-service-product-and-high-ticket-pages-and-help-tools.md) 21.7).
  - Checkout (field rules: 15.6; mark required and optional fields): show the delivery **date** rather than only the speed. Levers to review for your market: local payment methods, local currency, fewer fields, and upsell or related products in the order summary; a payments platform's documentation describes the options but gives no uplift figures. Measure conversion from cart to successful payment, split by device and country; declined payments are a separate signal to watch. Change one thing at a time (payment method, wallet or currency) and compare over a full weekly cycle; small drops in abandonment add up to large revenue but need large samples to read.
  - Reviews: the benefit grows quickly over the first few reviews and then levels off; purchase probability peaked at ratings below perfect, and a verified-buyer badge added a measurable lift (a university study of 2017 on a US market; the figures are dated and not re-verified, so use them as orientation only, [ch03](ch03-calls-to-action-forms-trust-and-testing.md) 3.7). Collect reviews before peak periods (ask after delivery, use samples or a post-purchase request), show the average and the badge close to the price and the buy button, do not hide the average, reuse verified reviews in ads and emails. Place ratings and count near the title and reviews with customer photos higher up; reply publicly to negative ones.
  - Visual tools (size, style or fit visualisers): start from a question, such as which products have the most returns for "not what I expected", then test as in 15.11. Provider and customer stories are single cases with undisclosed methods.
  - Home page of a shop: structure as in 15.2, then shipping, returns and review signals. Measure it by the rate at which visitors move to a product or category page, not only by seasonal banner clicks.
- **Evidence**: general for the audit method; vendor-benchmark for the usability-study findings (several studies, sample and year vary); platform-statement for the checkout levers and the review-placement ranking; primary-source for the reviews study (dated).
- **Risk**: Hiding negative reviews. *Safe alternative*: keep genuine reviews visible and use verified reviews only.
- **Regulated topic** (reviews and consumer rules, Italy/EU, snapshot 2026-12-04): verify the current text.

## Common Mistakes
- Revealing shipping and total cost only at the last step.
- One photo, manufacturer text, no variant data.
- Hiding negative reviews.
- Forced accounts and long checkout forms.
- Discount in every cart reminder.
- Copying a marketplace's model instead of its clarity.
- Using link clicks as the base for conversion steps.

## Checklist
- [ ] Step ratios by device, channel and category, on landing-page views
- [ ] Home and listing: offer clear, categories visible, real products with price
- [ ] Product page: audit of ten pages against one list
- [ ] Reviews: positive and negative, sortable, verified labels
- [ ] Shipping, delivery time and total cost before the cart
- [ ] Checkout: fields counted, guest checkout, errors readable
- [ ] One pop-up per moment; timing tested
- [ ] Recovery messages by intent; discount held back

## Connects To
- [ch07](ch07-e-commerce-product-pages-checkout-and-order-value.md), [ch03](ch03-calls-to-action-forms-trust-and-testing.md), [ch13](ch13-budget-break-even-and-scaling-paid-spend.md), [ch16](ch16-launches-promotions-and-shop-economics.md).
- `ecommerce-operations` for fulfilment and returns; `ux-ui-expert` ch32 and ch42; `digital-analytics-and-tracking` for event design.
