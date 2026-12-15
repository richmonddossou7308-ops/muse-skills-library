---
name: vertical-retail
description: 'Retail and e-commerce domain knowledge for specifying a small-business storefront product: SKU versus variant, channel-aware inventory, reorder point with lead time and safety stock, landed-cost margin, available-to-sell, pricing floors and cart recovery consent. Use when writing catalog, inventory, pricing or cart sections of a retail product spec or auditing a shop system design. Not for running a shop day to day (use stock-take-plan, shrink-report) or marketing copy.'
---

# Vertical Retail

## When to use this skill
- Specifying or auditing a storefront, catalogue, inventory, pricing or
  cart-recovery system for a small retailer.
- Checking a data model for variants, channels and stock before building.
- Explaining why a naive shop build oversells or stocks out.

## When NOT to use this skill
- Day-to-day shop operations: use stock-take-plan, shrink-report or
  retail-shift-handover.
- Marketing copy, promotions or listing optimization.
- Tax, payment-card or legal compliance advice for any jurisdiction: flag
  and defer to qualified local advice and the payment provider's rules.

A storefront that "has products and a cart" is table stakes. The value is in
the parts platforms do badly: multichannel inventory, reorder math and cart
recovery with consent. For a Benin seller the channels are typically own
site, WhatsApp catalogue, Facebook or Instagram shop, marketplace and in
person, with cash and Mobile Money payment.

## 1. Domain vocabulary
- **SKU vs variant:** a variant is one buyable configuration (red, large; or
  6 metres, indigo). Its SKU is the unique code that variant is counted
  under. A product is the parent; you stock, price and sell variants.
- **Multichannel / omnichannel:** selling across several channels.
  Omnichannel adds one inventory pool behind all of them. Channel awareness
  is the whole game for small-business inventory.
- **Reorder point:** average daily demand times lead time in days, plus
  safety stock. Lead time is supplier days from order to receipt. Safety
  stock buffers demand and lead-time variance. Reordering without all three
  is wrong.
- **Cost of goods and margin:** margin = (price - cost) / price. Landed cost
  = unit cost + transport + duties + handling. Margin must use landed cost,
  not invoice cost, which matters for imported watches and fabric.
- **Available to sell:** on hand minus allocated to open orders minus safety
  stock. Customers buy against available-to-sell, never raw on hand.
- **Backorder vs preorder:** backorder is out of stock now, will refill;
  preorder is not released yet with a future date. Different promises.
- **Cart abandonment rate:** 1 minus completed checkouts over carts created.
- **Average order value and conversion rate:** orders over sessions.
- **Fulfilment:** pick, pack, deliver. Dropship means the supplier ships
  direct and stock is the supplier's feed, not yours.
- **Minimum advertised price:** a supplier-imposed price floor a pricing rule
  must respect where such an agreement exists.

## 2. Non-obvious domain rules
- **Do not fight the big platforms head-on** on generic checkout. The wedge
  is their weak spots: multichannel inventory plus reorder, and cart or
  order recovery on the channel customers actually use, often WhatsApp.
- **Variants explode combinatorially.** Size times colour times material
  multiplies. The model, interface and import flow must assume many variants
  per product, each with its own SKU, price and stock.
- **Inventory must be channel-aware.** The same SKU sold on site, WhatsApp
  and in person must decrement everywhere, or the shop oversells. For
  perishables, available-to-sell also needs a production or expiry date.
- **Pricing rules interact with floors.** A promotion rule must clamp to a
  margin floor on landed cost, and to any agreed price floor. A rule that
  can price below landed-cost margin is a bug, not a discount.

## 3. What a naive build gets wrong
- **Products without a variant model:** a flat product with one price and
  stock breaks at the second size or colour.
- **Single-channel inventory:** stock only in the storefront guarantees
  overselling across WhatsApp and in-person sales.
- **Reorder without lead time or safety stock:** "reorder under 10" stocks
  out during supplier lead time.
- **Recovery messages without consent or suppression:** messaging after
  refusal or purchase burns trust and may breach platform or local rules.
  Honor opt-out and quiet hours; one polite reminder, then stop.
- **Pricing that ignores the margin floor.**

## 4. Must-model entities

| Entity | Key fields |
|---|---|
| Product | id, title, option axes such as size or colour, the parent |
| Variant | product, option values, SKU, price, landed cost |
| InventoryLevel | variant, channel or location, on hand, allocated, safety stock, expiry where relevant |
| ReorderRule | variant, reorder point, reorder quantity, lead time days, supplier |
| PricingRule | scope, trigger, action, margin floor, price floor |
| AbandonedCart or open order | customer contact with consent state, line items, value in FCFA, payment method, recovery state, suppression |

Keep the variant option matrix and channel-keyed inventory explicit; they are
the two things naive specs collapse.

## 5. Per-product notes
- **Storefront:** catalogue, checkout, owned channel and search visibility.
  The one thing: product-to-variant model and clean indexable URLs, fast on
  a phone.
- **Inventory:** stock across channels, reorder before stockout. The one
  thing: channel-aware levels plus reorder-point math.
- **Pricing:** rules reacting to demand and margin. The one thing: every
  rule clamps to the margin floor on landed cost.
- **Order recovery:** win back abandoned orders with timed, consented
  messages. The one thing: consent, suppression and timing.

## 6. Compliance flags
- Tax and invoicing rules are jurisdiction-specific; note the requirement in
  the spec and defer calculation and filing to qualified local advice.
- Messaging consent, opt-out and quiet hours must be designed in.
- Payment data should stay with the payment provider; never collect Mobile
  Money PINs or card numbers in the shop system.

## Output
Contribute a Retail domain section to the spec: model, reorder formula,
pricing floors, recovery consent, wedge, compliance flags and catalogue
import path, each in one line with the rule behind it.

Source: adapted from jeremybrasher/grokbot-skills, vertical-retail (MIT
reported by directories), retrieved as text 2026-12-12; Benin channel and
Mobile Money notes added, foreign tax and card specifics removed.
