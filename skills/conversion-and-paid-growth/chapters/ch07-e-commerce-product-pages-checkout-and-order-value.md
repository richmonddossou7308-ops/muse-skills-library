# Chapter 7: E-commerce: Product Page, Checkout and Order Value

## Core Idea
In a shop, three things come before traffic: **conversion rate, average order value and repeat purchase**. The product page replaces the shop assistant, the cart and checkout must remove friction and surprise, and order-value levers must respect margin. Work on the funnel step with the largest loss, comparing yourself with your own history, not with sector averages.

## 7.1 Funnel audit first
- **How it works / sequence**: In analytics, count product views, add-to-cart, checkout start, payment, purchase, by device and source. The step with the largest relative loss is the target ([ch01](ch01-diagnosing-a-site-that-does-not-convert.md)).
- **Moves**: Test the checkout yourself, including payment and the confirmation email; a 100% discount code allows a full test without paying. Test on real phones.
- **Evidence**: Practitioner consensus.
- **Does not hold when**: The product is a poor match with price and brand (same product, higher price, unknown brand). Conversion techniques cannot fix a value gap.

## 7.2 The product page as the shop
- **Principle**: Answer every question the shopper would ask in a shop.
- **Moves**:
  - Benefits and price near the top; several photos, images with people or in use, variants shown for real; a short film of use where it clarifies.
  - Size or fit guide, delivery and returns information, availability, and a visible way to ask a question.
  - A description that answers objections and tells the product story; written for the shop, not pasted from the manufacturer or machine-generated without review.
  - FAQ and honest comparisons; reviews with replies; a clear "why this one".
  - Aspirational products shown in context and supported by content that includes the product.
- **Evidence**: Practitioner consensus.
- **Does not hold when**: The product is a commodity bought on price; then speed, availability and delivery terms dominate.

## 7.3 Reviews
- **Moves**: Request reviews automatically after delivery (time it after the usual delivery period); show count and average; answer reviews; incentives tied to an action (a photo in a review, a referral) are fine when they do not buy positive scores. With no reviews, an honest verdict from the owner is acceptable; fake reviews are never acceptable ([ch08](ch08-mistakes-risky-practices-and-limits.md)).
- **Evidence**: Practitioner consensus.

## 7.4 Category pages, navigation and entry pages
- **Moves**: Category pages carry a short introduction, subcategories, best sellers and a choosing guide; avoid dozens of options with no help. Order top-level categories as customers think. Offer filters, breadcrumbs and a clear menu; segment home pages for the buyer types: those who search (give them search and filters) and those who browse (give them curated paths). Cold traffic should land on an entry page (a category, a guide, a single hero product), not on the checkout or a generic home page.
- **Evidence**: Practitioner consensus.

## 7.5 Cart and checkout
- **Principle**: The checkout is not the place for surprises.
- **Five fixes for abandonment**: (1) support impulse buying (a clear action, social proof, popularity indicators, delivery date); (2) show shipping cost and total early, with a free-shipping threshold; (3) offer **guest checkout**; (4) restore credibility at decision points (guarantee, returns, secure payment marks, contact details); (5) offer several payment methods, including wallets and instalments where suitable.
- **Moves**: Keep the checkout short and familiar; avoid mandatory accounts, captchas and extra steps; do not show the final price only after the address; show the delivery date; send reminders for abandoned carts with consent and one clear action.
- **Evidence**: Practitioner consensus. Abandonment figures quoted (tens of percent) and payment-provider uplift claims are **Unverified**; measure your own.
- **Does not hold when**: Regulation or fraud risk requires extra steps; keep them but explain why.

## 7.6 Raising order value
- **Principle**: Raise value per order with relevant offers, not pressure.
- **Levers**: bundles; cross-sell **complementary** products, never a rival version of the same item; tiered thresholds (free shipping or a gift just above the most common order); loyalty points; an upsell at checkout described honestly; subscriptions priced with the monthly equivalent shown; a very premium option that anchors the others; "shop the look".
- **Moves**: Set the threshold slightly above the most frequent basket value. Test one lever at a time. Do not enable an upsell by default without the buyer understanding it.
- **Evidence**: Practitioner consensus for the levers; thresholds are **Position**.
- **Trade-off**: Heavy upselling raises order value and can lower trust and increase returns.

## 7.7 Discounts and acquisition by email
- **Principle**: A discount spends margin; calculate it.
- **Moves**: A welcome discount can be rational if repeat customers repay it; in thin-margin products a 10% discount may erase the whole margin of a first order. Offer an incentive tied to an action (sign-up, referral) and segment the pop-up by interest. Keep promotions tactical, not your positioning; measure the share of orders at full price. Broad site-wide discounts of 5-10% have little pull and train customers to wait; a seasonal sale works better with a clear aim (acquire, clear stock, reactivate), a few deep discounts on entry products, early access for the list, and campaigns started early. Do not present old stock as a bargain.
- **Evidence**: Position; the specific percentages are **Unverified** and depend on margin.

## 7.8 Loyalty and repeat purchase
- A visible programme with clear benefits and a sign-up incentive; replenishment and renewal reminders before expiry; post-purchase flows; a "benefit bar" below the menu with three or four points (delivery, returns, support), scrollable on mobile.
- **Contested**: Showing delivery terms on every page versus only in key places. Decide by testing for your traffic type.

## 7.9 Platform choice and business model
- **Position**: Choose the platform by budget, in-house skills, expected volume, need for content and search control, and integrations; "the agency knows it" is not a reason. Ensure you own the data and have access. Have at least one paid and one organic channel, and cover both new and returning customers. A large brand's tactics do not automatically scale down.

## 7.10 Checkout fields and accounts
- **Principle**: Long checkout forms and forced account creation add friction; each field not needed for delivery or payment lowers completion.
- **Moves**: Field-level simplifications: 15.6. A vendor study reports checkout forms averaging well above what delivery and payment need (snapshot 2026-12-04; orientation only).
- **Evidence**: vendor-benchmark.

## 7.11 Browsing context and local payment methods
- **Principle**: Conversion can differ by context: a checkout opened inside an in-app browser may lack the autofill and wallet payments a standard browser offers.
- **Moves**: Test checkout in the browsers and apps your audience actually uses; confirm autofill and wallets work in each; compare conversion by context. When a funnel leaks, compare add-to-cart and checkout rates to see whether the cause is price, offer or an ad-site mismatch, and check that payment methods used locally are available.
- **Evidence**: practitioner; the source has a commercial interest, so treat any figure as anecdotal.

## 7.12 Depth for top products
- For the top products write deeper unique content and place reviews and photos near the purchase decision. One guide suggests descriptions up to about a thousand words for the top tens of products: an indication, not a threshold.
- **Evidence**: practitioner.

## 7.13 Free-shipping threshold versus discount, tiers and gifts with purchase
- **Principle**: A free-shipping threshold changes the size of the basket, while a percentage discount changes only the price; they can be tested against each other. A gift or a discount on slower products can beat a discount on the best seller, which often sells anyway.
- **Moves**:
  - Test free shipping above a set order value against a percentage discount and compare average order value and margin per order for each, not conversion alone. Keep a threshold only if conversion and profit per order both hold.
  - Base the threshold on the order-value distribution (the median is less distorted by a few large orders than the mean), try a level slightly above it, and show the amount still missing in the cart so that buyers can reach it.
  - Tiered discounts (a small discount above one spend level, a larger one above a higher level) work when the first level sits just above the current typical order, so the upgrade is reachable. Compare the cost of the discount or shipping offered with the extra margin on orders that reach the threshold.
  - Instead of discounting the best seller, compare a free gift above a cart threshold, or a discount on slower products, by the cost of each per unit sold.
  - A gift has high perceived value at low cost when the item is cheap to produce and ship and relevant to what is in the cart; generic gifts unrelated to the cart add clutter without raising purchases.
- **Evidence**: practitioner (one merchant's suggestions and a discussion consensus, not measured here); platform-statement for the rule that the threshold sits near the typical order value and is kept only if conversion and profit hold. The right level depends on margin and shipping cost.
- **Sources disagree:** this skill gives the threshold as slightly above the most frequent basket (7.6) and slightly above the average order value ([ch15](ch15-shop-pages-checkout-and-offer-audit.md) 15.12); this section adds the median. Decision rule: read the distribution (median, mean, mode), pick a level just above the typical order that still looks reachable, and test it.
- **Risk**: A gift that devalues the brand, or offers unrelated to the cart. *Safe alternative*: a small, relevant item whose cost you have compared with the discount it replaces.
- **Regulated topic** (promotional offers, gifts and price reductions, Italy/EU, snapshot 2026-12-04): verify the current text.

## Common Mistakes
- Mandatory registration; final price only after the address.
- Thin or manufacturer-copied product text.
- Generic category titles and no guide.
- Cross-selling a competitor's variant of the same item.
- Site-wide low discounts; permanent discounting.
- Cold traffic to the home page or to checkout.
- Scarcity timers that reset.

## Checklist
- [ ] Funnel by step, device, source
- [ ] Product page answers what a shop assistant would
- [ ] Reviews requested after delivery
- [ ] Shipping and total visible early; guest checkout; several payment methods
- [ ] Threshold set above the common basket
- [ ] Discount calculated on margin
- [ ] Entry page chosen for cold traffic
- [ ] Checkout tested on mobile with a full test order

## Connects To
- [ch03](ch03-calls-to-action-forms-trust-and-testing.md), [ch05](ch05-funnels-lead-magnets-and-email.md), [ch06](ch06-paid-advertising-and-measuring-return.md), [ch08](ch08-mistakes-risky-practices-and-limits.md).
- `ux-ui-expert` ch32 (transactional flows), ch42 (page structure, decoy effect), ch37 (trust); `pricing-and-sales-negotiation` ch04 and ch11 (option ladders, packaging); `marketing-mba` ch03.
