---
name: discounts
description: 'Optimize the wording, sizing and display of price discounts, sale prices and coupons: percentage versus amount off, sale badge and strikethrough price, depth check, coupon format and time limit. Use when choosing percentage-off versus amount-off, writing a sale badge or banner, sizing a discount, or deciding a coupon format. Not for setting the full price itself or non-price-cut promotions (use promotion-plan).'
---

# Discounts

## When to use this skill
- Choosing between percentage-off and amount-off.
- Writing the sale badge, strikethrough price, banner or message subject.
- Sizing a discount: how deep is too deep.
- Choosing coupon format, store-wide versus product-specific.
- Deciding whether to add a time limit.

## When NOT to use this skill
- Setting the full price itself.
- Promotions that are not price cuts (gifts, bundles, pre-orders): use
  promotion-plan for the full plan and margin math.
- Framing a reference price that was never really charged: that is deceptive.

Turn a planned discount into the exact numbers and wording that make it look
biggest and most credible. People react to the size of the numeral they see,
not the arithmetic, and very large discounts read as a quality warning.

## Inputs
Collect, or state your assumption:
- Full price P and either sale price S or discount D, where D = P - S. P must
  be a price actually charged for a reasonable period before the sale. If it
  was not, there is no discount to frame.
- Currency, normally FCFA for local retail.
- Scope: one product, one category, or the whole store.
- Where it appears: product page, banner, coupon code, WhatsApp message.
- Reason for the sale (seasonal, clearance, launch, birthday). If none, say so.

## Procedure
1. **Check the reference price is genuine.** A struck-through "was" price
   never really charged is deceptive pricing. Rules on reference prices vary
   by jurisdiction; this skill does not state Beninese law. Confirm P was the
   real selling price, and flag local-rule uncertainty instead of ruling on it.
2. **Compute the three numbers.** D = P - S; off percent = D / P; higher
   percent = D / S. Example: P = 90, S = 60, D = 30, off = 33 percent,
   higher = 50 percent.
3. **Check the depth.** Above 40 percent off, warn: deep discounts signal low
   quality, and at 60 percent or more they tend to reduce sales, especially
   for lesser-known brands. Propose capping at 40 percent and adding a gift or
   bundle instead. Exception: explicit clearance or shutdown, stated as reason.
4. **Pick amount versus percentage by the numeral.** If P is 100 or more in
   the currency's units, show the amount off. If P is under 100, show the
   percentage. In FCFA almost every price is 100 or more, so amount-off
   wording such as "5 000 F de moins" is normally the bigger numeral; still
   show the percent when the audience compares across products.
5. **If percentage: recalculate against the sale price.** "Was X percent
   higher" where X = D / S. Cap: if X exceeds 100 percent, fall back to plain
   percent off or the amount.
6. **Keep the price ending consistent.** Sale price ends the way the full
   price ends. In FCFA, keep round endings consistent, for example
   20 000 F to 15 000 F. Always show full price next to sale price.
7. **Coupons.** Store-wide coupon: percentage off. Product-specific coupon:
   amount off. If a coupon stacks on a markdown, apply the depth check to the
   combined discount.
8. **Phrase the condition before the reward.** "Spend this amount and get
   this amount off", not the reverse. Practitioner tip, not a measured finding.
9. **Time limit, if any.** Short, 24-48 hours, tied to a stated reason, with
   timezone. Never fake a deadline, and avoid quantity scarcity wording that
   angers people who miss out; state real stock only when true.

## Output

| Item | Value |
|---|---|
| Full price | stated in FCFA |
| Sale price | stated in FCFA |
| Display | full price struck through, sale price, amount or percent wording |
| Badge / headline | wording with real end date and timezone if used |
| Coupon, if any | scope and format |
| Warnings | depth over 40 percent, higher percent over 100, reference price unverified |
| Why | one line per choice, citing the rule |

## Common mistakes
- Choosing a small amount-off figure when the percentage is the bigger numeral.
- Rejecting a very deep discount only on margin grounds; quality signalling
  is the bigger problem.
- Changing price endings between full and sale price.
- Treating a countdown as the main sales driver.
- Using quantity scarcity for urgency.
- Striking through a price never actually charged.

## Quick reference
| Situation | Do |
|---|---|
| Full price 100 or more | Amount off |
| Full price under 100 | Percentage, as "was X percent higher" |
| D / S over 100 percent | Plain percent off or amount |
| Discount over 40 percent | Warn; cap or swap for gift or bundle |
| Store-wide coupon | Percent off |
| Product coupon | Amount off |
| Sale price ending | Same as full price |
| Wording | Condition first, then reward |
| Urgency | Short real time limit with reason; no fake scarcity |

Source: adapted from checkout-page/ecommerce-skills, discounts, retrieved as
text 2026-12-12; FCFA and jurisdiction notes added. Effect claims are
study-context, not guarantees.
