# Chapter 15: Return Arithmetic and Fund Selection

> Educational concepts, not investment, tax or legal advice. Dated theory for Italy/EU, snapshot 2026-12-04. Illustrations use constant assumptions and ignore taxes and fees unless stated; they are not forecasts. Verify the current text of any rule or product document.

## Core Idea
In this model, two skills sit under every product choice: converting results into comparable numbers (simple, annualised, real, net) and reading the structure of a fund before its name. This chapter adds the arithmetic and the product-level checklist that ch02 to ch05 assume. Allocation, risk tolerance and behaviour belong to `investing-and-financial-history`.

## 15.1 Simple, annualised and real return
- **Principle**: a simple return is final price divided by initial price, minus one; it leaves out dividends, fees and taxes unless added separately. Annualised return turns a multi-year result into one rate; real return removes inflation.
- **How it works**: annualised = (ending value / starting value)^(1/n) - 1, gross of taxes and broker costs unless adjusted. Real return is nominal minus inflation, approximately: 3% nominal with 2% inflation is about 1% real; exactly, 105 after one year at 5% with 3% inflation is about 101.94 in real terms. Closing prices may exclude dividends.
- **Moves**: multiply the starting amount by the price ratio to get the final value; rebase several assets to 100 to compare over the same period; read calendar-year returns and the maximum drawdown (fall from a peak to the next trough) next to the annualised figure, because two investments with the same annualised return can have very different paths.
- **Evidence**: general.
- **Trade-off**: one rate is easy to compare but hides the path.
- **Does not hold when**: cash flows occur in between (use IRR on dated flows, ch02 2.2).
- Verify the current text of any rule mentioned.

## 15.2 Compounding with contributions; the effect of costs
- **Principle**: compound interest reinvests returns so they earn returns; costs reduce compound growth, so a one- or two-point annual difference can change the final result a lot.
- **How it works**: with periodic contributions, FV = PMT x ((1 + i)^N - 1) / i, i the periodic rate, N the number of periods. Most growth arrives in the later years, so a delay costs more than it seems. The rule of 72 (72 divided by the rate in percent) estimates years to double and is reasonably accurate between about 6% and 10%. For a lump sum, FV = PV x (1 + i)^n.
- **Moves**: compare the same gross return at two cost levels over the same horizon; check the total annual cost in the key information document before buying; a monthly simulation uses a monthly rate derived from the annual rate and compares final capital with total contributed.
- **Evidence**: general.
- **Trade-off**: constant-return illustrations are clean; real series contain sequence risk (a fall close to the moment the money is needed), so model real historical series when possible. The simulation leaves out taxes, spreads and changing returns.
- **Does not hold when**: returns are negative early and contributions stop.
- Verify the current text of the product documents.

## 15.3 Net from a tax-inclusive amount
- **Principle**: when an amount already includes a tax, net = gross / (1 + rate) and tax = gross - net. This differs from net = gross x (1 - rate), used when the tax is deducted from the amount (ch12 12.7).
- **Moves**: keep the rate as one parameter taken from the rules in force and not typed in many places; round only for display or use exact decimals when amounts must be exact.
- **Evidence**: general (rate not verified here).
- **Does not hold when**: the rate depends on the operation; check the one that applies.
- Verify the current text and the rate that applies.

## 15.4 What an ETF is and why its price tracks its value
- **Principle**: an ETF tracks an index and trades on an exchange like a share; authorised intermediaries create and redeem units in blocks, and this arbitrage keeps the market price close to the net asset value.
- **How it works**: the investor buys on the exchange, not from the fund. Gaps between price and net asset value can open in stressed markets.
- **Moves**: in volatile markets compare the intraday price with the net asset value.
- **Evidence**: general.
- **Does not hold when**: the underlying market is closed while the ETF trades, which widens the gap.
- Verify the current text of the product documents.

## 15.5 Legal structure: fund versus debt security
- **Principle**: fund-structure ETFs keep their assets separate from the manager's assets. ETCs and ETNs are debt securities: the holder is an unsecured creditor of the issuer and is paid last if the issuer fails.
- **How it works**: the protection depends on the type of collateral behind the product (a swap or physical assets).
- **Moves**: ask how the product earns, what it holds and who pays if the issuer fails; read the legal structure and the issuer's collateral.
- **RISK**: assuming an ETN carries the same protection as a fund. Safe alternative: read the structure and collateral before deciding.
- **Evidence**: primary-source.
- Complements ch04 4.5 (tax category of ETN/ETC) and ch01 1.4 (segregation of securities). Verify the current text.

## 15.6 Replication and specific ETF risks
- **Principle**: replication can be full physical, sampled or synthetic; a synthetic fund replicates the index through a swap and so adds counterparty risk. A sample is cheaper but can raise tracking error.
- **How it works**: ETF-specific risks are counterparty risk for synthetic replication, tracking error, price deviation from net asset value and, in leveraged products, the effect of daily rebalancing.
- **Moves**: identify the replication method in the fund documents; for a synthetic fund check the counterparty and the collateral; check the historical tracking difference and whether the product is leveraged.
- **Evidence**: general.
- **Does not hold when**: the fund is a plain physical, unleveraged one on a liquid index; most of these risks then fall away.
- Verify the current text of the product documents.

## 15.7 A short checklist, and what "cheapest" hides
- **Principle**: funds can be compared with a short checklist: index, total annual cost, fund size and age, track record, tracking difference, replication method, accumulating or distributing, trading currency versus currency of the holdings, liquidity and spread.
- **How it works**: the total cost is more than the expense ratio: commissions, spreads and taxes sit outside it; tracking difference measures how far the fund's return departs from its index, and depends on costs and liquidity. The distribution policy changes when income arrives and how compounding works. The currency of the underlying assets sets exchange exposure, which can differ from the trading currency. A small fund carries a higher risk of closure; several years of track record give more evidence than a short one (thresholds in guides are reference points).
- **Moves**: read the key investor document first. When two funds track the same index, lower total cost, larger size and simpler structure are generally preferable, unless a stated need justifies otherwise; accept a more complex structure only for a stated reason. Do not buy what you do not understand. Compare all-in costs and tracking difference over long periods.
- **Evidence**: platform-statement for the checklist; general for the rest.
- **Trade-off**: the checklist is a filter, not a ranking; single-year noise can dominate small differences (ch04 4.6).
- **Does not hold when**: the funds track different indices, where only a like-for-like comparison is meaningful.
- Verify the current text of the product documents; this is an illustrative comparison, not a product recommendation.

## 15.8 Tax depends on fund type and custody regime
- **Principle**: taxation of fund income depends on the fund type and the custody regime; accumulating funds do not pay tax on reinvested income immediately.
- **Moves**: before comparing two funds after tax, check the current rates, the withholding rules and whether the bank acts as withholding agent; stamp duty on investment accounts is a separate charge to check.
- **Evidence**: primary-source (rates and rules are not recorded in this update).
- See ch04 for categories and regimes. Verify the current text on official sources.

## 15.9 Small recurring purchases
- **Principle**: for small recurring purchases, fixed per-transaction fees and whole-share rules weigh heavily on each instalment, so compare the cost per instalment, not only the annual cost.
- **Moves**: check whether the broker buys whole units only and whether introductory conditions expire; compute the fee as a percentage of each instalment.
- **Evidence**: practitioner (individual testimonies; conditions change).
- Complements ch01 1.8 and ch11 11.6. Verify the current conditions.

## 15.10 Active versus passive: net of cost
- **Principle**: an active manager must first recover fees and then beat the market; historically most active funds have lagged their index over long periods, a pattern documented since the 1970s.
- **Moves**: compare returns net of all costs, not gross; low turnover and a known index composition keep costs down.
- **Evidence**: general (a historical pattern, not a guarantee; check current benchmark reports).
- **Does not hold when**: a market segment is thinly covered or a manager's cost is low and persistent; evidence for such cases is not in this skill.
- Verify the current text of any benchmark report.

## Common mistakes
- Quoting an annualised figure as if it were net of costs and tax.
- Treating an ETN or ETC as a fund.
- Judging two funds by expense ratio without tracking difference, size and currency.
- Confusing trading currency with exposure currency.

## Links
- ch02 IRR and duration; ch04 ETF tax and costs; ch12 verification; ch13 budget; `investing-and-financial-history` (allocation, factors, behaviour).
