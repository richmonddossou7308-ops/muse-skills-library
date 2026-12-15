# Chapter 6: Margins, Unit Economics and Order Value

## Purpose
Judge a shop by what each order leaves after all variable costs, not by revenue or clicks. This chapter covers contribution margin, order value levers and the cost data that profit-based decisions depend on. Fees change by plan and country: read them from your own statements. Test-checkout and conversion tactics are in `conversion-and-paid-growth`; campaign tuning in `paid-media-management`.

## 6.1 Contribution margin per order
- **Principle**: Variable costs rise and fall with volume: goods, shipping, packaging, payment fees, marketplace fees and returns. Contribution margin is unit price minus unit variable cost; it shows what each sale contributes to fixed costs and profit.
- **Moves**: List variable costs per order and compute contribution per product. Forecast goods cost product by product from the bill of materials. Advertising is only partly variable: budget it as a share of revenue or an acquisition cost per new customer. Read fees from statements rather than guessing, and include the return rate among variable costs (a common mistake is forgetting returns and refunds). Every payment method's cost goes into order margin.
- **Evidence**: general.
- **Trade-off**: Detail against false precision; monthly granularity is enough.
- **Does not hold when**: Fixed-fee models where cost does not scale with orders.

## 6.2 Check the arithmetic before the creative
- **Principle**: If cost per order is close to margin per order, no creative test can close the gap; the lever is the offer and the order value (bundles, packs, subscriptions). For a low-priced product, cost per first order must stay below what margin allows. Judge campaigns against margin: cost per purchase compared with gross margin matters more than a return ratio alone.
- **Moves**: Compute margin per order before spending on tests; if acquisition cost exceeds it, work on offer and order value first.
- **Evidence**: practitioner (simple calculation, not a benchmark).
- **Does not hold when**: Lifetime value of repeat customers justifies a loss on the first order and cash allows it.
- **More moves**: Calculate the maximum cost per purchase the margin allows and compare the campaign's cost per purchase with it; check that order value is high enough to support the spend, since the algorithm needs enough purchase signal (one practitioner's testimony). For a low-priced product compute the break-even cost per first order, raise the first purchase's value with a post-purchase offer toward a more expensive product, bundles or multipacks, and judge customers by their value over 60 to 90 days rather than the first order (a practitioner suggestion; figures depend on margin and product).

## 6.3 Order value: only profit counts
- **Principle**: Higher average order value (revenue divided by orders in the same period) lowers break-even ROAS for a given acquisition cost, if margin holds. It helps only if profit per order rises, not just revenue.
- **Moves**: Levers: free-shipping threshold above the typical order (stated on product and cart pages, tested against shipping cost and margin), bundles and multipacks, upsell and cross-sell. Judge each on profit per order or contribution per session, not AOV alone: higher AOV with lower conversion can earn less, added items must cover discounts and shipping, and an upsell can worsen fulfilment. Check the shipping profile before bundling items with different shipping needs.
- **Evidence**: platform-statement; general.
- **Trade-off**: Revenue per order against conversion and fulfilment cost.
- **Does not hold when**: Customers rarely add items (single-product shops).
- **Median, not only average**: Average order value is revenue divided by orders in the same period; platform documentation defines it on net sales, excluding taxes, shipping and later returns, and definitions vary: re-check before reporting. Compute the median order value too, since a few large orders distort the average. Set a free-shipping threshold a little above the median and check that the extra spend it produces covers the shipping cost; keep it only if conversion and profit hold (platform-statement; general). When ad spend cannot rise, profit can still grow through order value, repeat purchase and conversion, but free shipping and discounts can cost more than the extra margin.
- **Cross-sell and upsell hygiene**: Cross-sell (complementary products) and upsell (a more expensive version) both rely on relevance and compatibility. Show at most about three suggestions in the cart (orientation from one platform guide), avoid stacked popups and carousels since too many options cause decision fatigue, consider offers after delivery, test each addition with a planned sample, and measure average order value, customer value, conversion rate and add-on adoption. The extra offer must give real value or it damages the relationship. Include fulfilment and shipping cost in any test and compare contribution per order between control and variant (practitioner). Company-declared store results are not used here.
- **Tiers and gifts**: Offer bundles with the saving stated against buying separately, and rewards that step up with spend (for example free shipping above one level, a gift above a second, a premium above a third); set levels from your own margins. Evidence: vendor-benchmark (levels in the source are examples only).

## 6.4 Checkout add-ons
- **Principle**: An order bump or checkout offer must be relevant and low-risk, since unwanted extra cost is a main abandonment cause.
- **Moves**: Offer an optional add-on that clearly fits the cart, small relative to the order; measure effect on total and abandonment. Acceptance percentages from isolated anecdotes must not be used as benchmarks.
- **Moves in detail**: An order bump is a related, low-cost add-on offered with one click on the payment page. Keep it clearly below the main item's price, show one or two at most, describe it in a line that also appears in the order summary, and move any second addition to a one-click upsell on the next page. Judge a bundle by three questions: are the items complementary, is the order total clear, can the buyer say no without pressure? Small initial commitments make larger ones more likely (a persuasion-research principle), which is why an add-on works when the buyer is already buying.
- **Evidence**: general; practitioner (ratios come from checkout-software guidance, not a controlled study).

## 6.5 Profit-based bidding needs complete cost data
- **Principle**: Profit-based optimisation is only as good as its cost data. Complete costs, including shipping and returns, sit in several systems and profit arrives later than revenue.
- **Moves**: Collect each product's cost and confirm completeness before using profit as a value; validate the margin file first.
- **Risk**: Inaccurate per-product margins are worse than no data.
- **Evidence**: practitioner.

## 6.6 Know which products can carry acquisition
- See ch02 (2.2). A bestseller that sells only on discount may lack lasting demand; use margin after discount, not list margin, when planning promotions.

## 6.7 Customer lifetime value
- **Principle**: Customer lifetime value equals average order value times purchase frequency times average customer duration; a business earning less per order can have a higher lifetime value through frequency.
- **Moves**: Calculate lifetime value per acquisition channel and compare it with the cost of acquiring a customer. The commonly cited ratio of three to one is only a rough benchmark: read it against margins and the time needed to recover acquisition cost.
- **Evidence**: general (rule of thumb; check against your own margins).
- **Trade-off**: Willingness to pay for acquisition against cash tied up while it is recovered.
- **Does not hold when**: Too few repeat purchases exist to estimate frequency or duration.

## 6.8 Hidden costs in the cost base
- **Principle**: Hidden costs are often missed in store budgets. Platform and payment options should be compared by total monthly cost (subscription, extra transaction fees when a non-native payment provider is used, recurring costs of paid apps), and payment fees can apply to the whole amount paid, shipping included. The cost of moving goods and insuring stock is also easy to forget.
- **Moves**: Estimate the monthly cost at your expected sales volume, adding fees and apps, before comparing options (see 1.2). Apply payment fee rates to the full order total including shipping, and add handling and stock-insurance costs to the cost base before setting prices.
- **Evidence**: general (total-cost comparison); practitioner (the fee base and the forgotten costs are one practitioner's observation).
- **Trade-off**: A fuller cost base lowers the apparent margin, which is the honest figure.
- **Does not hold when**: The provider's fee rules differ; fee bases depend on the provider and the country. Read them from your own statements.

## 6.9 Compare sales channels by contribution margin
- **Principle**: Compare channels by contribution margin (price minus variable channel costs), not by revenue: a channel with higher fees can still pay if its orders need no advertising, and a cheap-fee channel can lose money once advertising is added.
- **How it works**: Build one budget with a column for each channel and one for the total, each with the variable costs of 6.1 plus that channel's fees, advertising share and return rate. The channel decision comes from each column's contribution margin, with the platform and payment comparison of 1.2 and 6.8 feeding the fee lines.
- **Moves**: Cap marketplace advertising spend when the channel's margin falls below the target set in the budget. Re-read fees from statements each period.
- **Evidence**: general. Fee structures differ by channel and country; verify current rates.
- **Trade-off**: A separate column per channel takes more upkeep and shows which channel carries the business.
- **Does not hold when**: One channel only, or channels share costs that cannot be split sensibly (then allocate by a stated rule and say so).

## Common mistakes
- Ignoring returns and payment fees in margin.
- Raising AOV while conversion falls.
- Optimising on return ratio alone.

## When NOT to apply
- Pre-revenue validation, where learning is the goal rather than profit.
