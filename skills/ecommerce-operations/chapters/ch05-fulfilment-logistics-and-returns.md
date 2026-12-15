# Chapter 5: Fulfilment, Logistics and Returns

## Purpose
Operational failures ruin promotions more often than weak marketing does. This chapter covers the order path, stock accuracy, KPIs, omnichannel fulfilment, couriers, outsourcing and returns. Consumer-law points (return windows, information duties) are dated theory for Italy and the EU, snapshot 2026-12-04: verify the current text before publishing any policy.

## 5.1 Map the order path before changing anything
- **Principle**: Map the full order path, from payment to a possible return, with one owner and an expected time for each stage.
- **Moves**: Five stages: order intake and verification, picking, packing, carrier shipping, return handling. Assign an owner and expected duration to each. Trace about ten recent orders backwards from delivery to purchase and note where each waited.
- **Evidence**: general (generic framing).
- **Does not hold when**: Orders are very few; direct observation is enough.

## 5.2 Stock accuracy is the base
- **Principle**: Accurate counts per location or partner are the base of fulfilment; an error spreads to every later stage (selling what is not there, not finding it, a waiting customer).
- **Moves**: Mix event-driven updates for fast sellers with periodic full reconciliation as safety net; send double-sale conflicts to an exception queue for a person; test the reservation rule (when stock is held in checkout) on your own system. Let automation handle repetitive work (sync, confirmations, tracking) and people handle exceptions; a system should flag a conflict rather than silently overwrite a count.
- **Evidence**: platform-statement; practitioner (opinions differ on when to reserve stock).
- **Trade-off**: Real-time sync cost against oversell risk.

## 5.3 Few KPIs, one per stage
- **Principle**: Fulfilment time, order accuracy, on-time delivery against the promised date, logistics cost per order, return rate and time to refund.
- **Moves**: Take all figures from one order-management source, not individual carrier reports. Compare with targets set beforehand, read week-over-week trend, and judge a worsening metric in context (a promotion week). Perfect order rate is the product of four shares (on time, complete, undamaged, correct documents), measured on the same set of orders; one weak dimension shows where to act first (vendor formula; thresholds are not standards).
- **Evidence**: general; vendor-benchmark.

## 5.4 Locate delay and pick the right lever
- **Principle**: Delay has two parts, internal handling and carrier transit; only separate measurement shows which one. Choose the improvement from the bottleneck customers actually show.
- **Moves**: Timestamp warehouse departure and delivery. Shipping-cost abandonment points to fees and thresholds; slow delivery to picking and carrier choice; unsatisfactory returns to the return policy. Test on your own data and move to the next lever only after measuring the first.
- **Evidence**: general; vendor-benchmark (abandonment reasons from another market, hypotheses).

## 5.5 Visible costs and a deliverable promise
- **Principle**: Shoppers abandon carts mostly over costs, delivery and trust rather than the product. An aggregate of studies reports an average abandonment near 70 percent (range 55 to 84 percent), mostly English-speaking markets, snapshot 2026-12-04, orientation only (vendor-benchmark). Benchmarks for the same metric differ by source and edition: quote the original page and date.
- **Moves**: Show shipping and total cost near the purchase button, estimated delivery date, a clear returns policy and genuine reviews. Treat ranked reasons as hypotheses for your own store. Promise only delivery you can keep.
- **Evidence**: vendor-benchmark; general.
- **Set the promise in order**: Set real shipping costs per zone first, then promise a delivery time you can meet consistently, and show the estimate on the product page and at checkout where possible. Promising dates you cannot meet costs more than a cautious date: use a conservative estimate with a buffer.
- **Reasons most cited in checkout studies**: extra costs revealed late, slow delivery, low trust when entering card details, a mandatory account, a long or complicated checkout, site errors and unclear returns. Show total cost (shipping and taxes) and delivery time before the final step, allow guest checkout, keep form fields to those needed (one benchmark treats about 12 to 14 as ideal; orientation only), and address trust at the payment step. Fix the reasons your own data confirms before adding tools that only change how the offer is communicated. Evidence: vendor-benchmark, an aggregate of published studies from a research firm; the reasons are survey answers, not exact shares for any store. Shares differ between editions and sources: quote the original page and its date, and compare two sources before relying on one figure.

## 5.6 Courier choice
- **Principle**: Courier choice depends on volume, destinations, the weight actually charged, the product margin and services needed.
- **Moves**: Compare on charged weight and total landed cost, not headline rates.
- **Checks**: Find out whether billing uses the greater of real and volumetric weight. Confirm delivery days (for example Saturday delivery), requirements for special items, insurance and cash-on-delivery support. Offer several couriers at checkout where volumes justify it, and consider pickup points. Coverage, rates and service levels change often and differ by region; online reviews of couriers are signals, not data.
- **Evidence**: general; platform-statement.

## 5.7 Outsourcing storage and shipping
- **Principle**: Outsource when packing competes with growth work, slow delivery loses orders, or stock is needed near customers in several areas.
- **Moves**: Get order-change cutoffs and service levels (accuracy, same-day shipping) in writing from any outside warehouse.
- **Evidence**: practitioner; general.
- **Decision test**: Outsource when packing time competes with growth work, when slow delivery loses orders, or when stock is needed near customers in several regions. Compare the cost per order at a third-party provider with your real cost per order, including your own time. Availability, conditions and rates of a platform's own fulfilment programme change: verify them before building a plan.
- **Does not hold when**: Volume is so low that the provider's minimums exceed your own handling cost.

## 5.8 One stock, many channels
- **Principle**: Physical stores and online sales should draw from one inventory, so a sale in one channel reduces stock everywhere. Omnichannel rests on one source of truth per location, and what checkout shows must be really available.
- **Moves**: Route orders by availability and rules; keep per-site safety stock in the same system. Offer pickup only when every item is at the chosen location; otherwise a transfer with a longer clear estimate. Test the moment the customer switches channel; in-store returns can become a second sale through exchange. Store pickup and ship-from-store cut shipping cost and time but need trained staff and routing rules (survey evidence is one-market, vendor-benchmark).
- **Evidence**: platform-statement.
- **Does not hold when**: A single warehouse and no physical stores.
- **Before buying point-of-sale hardware**: Test the real selling flow (returns, discounts, payments) on the device you plan to use, and keep stock in one place so online buyers are never offered items you do not have. Risk: buying hardware first leads to costly rework; safe alternative: a trial run with your own sales flow. Evidence: general. Plans, hardware offers and tiers are product-specific and dated; app reviews are opinions.

## 5.9 Expanding to other countries
- **Principle**: Expand from a few countries that already generate orders, with margin checked per country.
- **Evidence**: general; practitioner (one practitioner account; the platform describes per-market set-up but gives no thresholds). Tax, customs and consumer rules differ: verify the current text.
- **Moves**: Choose two or three countries that already buy. Set currency, language, prices and content for each market, and calculate the margin per country after duties, shipping and returns. Write an international returns policy before shipping abroad.
- **Does not hold when**: No country outside the home market has shown demand yet; validate first.

## 5.10 Returns
- **Principle**: A return moves through a fixed sequence: request, approval, arrival, inspection, disposition, resolution, closure; each step needs a status and an owner. A policy builds trust only if written and visible where the buyer decides.
- **Moves**: Give each approved return a reference number, inspect before refunding, and set a maximum time to restock, since an item in a box is a lost sale. Write the window, item condition, who pays return shipping, refund form, exclusions and how to request, and show it in footer, on product pages and at checkout. Before changing return fees, label reasons for about a month (changed mind, store error, size, product not as shown); causes are often sizing and photos rather than the fee; store errors are returned free. Generous policies can raise both purchases and returns, depending on what is relaxed. Returns follow the sales peak: forecast the weeks after it.
- **Risk**: Surprise return fees at checkout. Safe alternative: show return costs on the product page before purchase.
- **Evidence**: platform-statement; practitioner (forum testimonies, one thread).
- **Does not hold when**: Legal rights of withdrawal apply regardless of the written policy; verify the current consumer-law text.

## 5.11 Digital goods on a physical store
- **Principle**: Decide delivery and refund handling for digital goods before the first sale.
- **Moves**: Decide how to prevent link sharing (a download limit or an expiry), what happens to a refund when the file has already been downloaded, and how support is given. Test the full flow with a real low-price purchase, including the confirmation email with the download link.
- **Evidence**: general; verify current consumer rules (withdrawal and refund rules for digital content are regulated: dated theory for Italy and the EU, snapshot 2026-12-04, verify the current text). Limits on file size and variants depend on the tool used.
- **Does not hold when**: The digital item is only a bonus inside a physical order with no separate delivery.

## 5.12 What a generous return policy changes
- **Principle**: A generous policy can raise purchases and also returns, and the effect depends on what is relaxed. A satisfying return experience lowers the perceived risk of future purchases, and easy returns support willingness to pay.
- **How it works**: A published review of several studies found that full-refund generosity raises both sales and returns, while leniency on time or effort raises sales less but produces fewer returns.
- **Moves**: Choose which dimension to relax (refund amount, time window, effort) and track both sales and return rate afterwards, by category.
- **Evidence**: primary-source (a published review; findings are qualitative, no percentages).
- **Trade-off**: Higher purchase confidence against return volume and handling cost.
- **Does not hold when**: The category has near-zero return risk or return behaviour is dictated by law.

## 5.13 Thin product information becomes returns
- **Principle**: Buyers open a description to decide whether the item fits their needs. Thin descriptions make them abandon the product or buy the wrong one, which leads to returns.
- **Moves**: Give materials and ingredients, dimensions with clear labels, compatibility with other products and an explanation of what each image shows; translate sizes into everyday terms (for example "fits in the palm of a hand"). Compare return reasons (chapter 5.10) with the product data before changing return fees.
- **Evidence**: vendor-benchmark (category-specific findings; the share of buyers wanting ingredients in one study concerned cosmetics).
- **Does not hold when**: Returns come mainly from damage in transit or store errors.

## Common mistakes
- Using carrier reports for KPIs.
- Promising dates not based on real handling time.
- Changing return fees before labelling reasons.

## When NOT to apply
- Very low volume: manual tracing beats a KPI dashboard.
