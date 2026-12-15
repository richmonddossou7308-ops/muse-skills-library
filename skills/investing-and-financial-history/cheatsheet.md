# Investing and Financial History: Cheatsheet

Educational concepts and history, not advice or forecasts. Figures are dated snapshots; re-test. "Position" = contested view. Chapter references in brackets.

## Where to Start
| Question | First move |
|---|---|
| What is risk? | Separate volatility, loss probability and goal failure [ch01] |
| Which risk is paid? | Market risk yes; single-company risk no [ch01, ch04] |
| Can anyone beat the market? | Arithmetic of active management; persistence evidence [ch02] |
| Is value / a factor still working? | Reasons, persistence, cost, dated data, rival view [ch03] |
| How diversified am I? | Check correlations, shared factors, country, own business [ch04] |
| Is this stock cheap? | State what the price assumes; DCF with conservative inputs, multiple vs history and peers [ch05] |
| What does the yield curve say? | Expectations plus premium; imperfect timing [ch06] |
| What is a covered call really? | Capped upside sold for income [ch07] |
| Why do investors do that? | Name the bias, add a rule [ch08] |
| Why did the crash happen? | Ingredients, trigger, proposed causes, rival account [ch09] |
| Is this a Ponzi or fraud? | Verify independently, run the checklist [ch10] |
| Was the decision good? | Judge at decision time: risk, reason, expected outcome [ch11] |
| How do I compare two returns? | Same horizon, net of costs and tax, IRR on dated flows, annualised correctly [ch12] |
| Is this backtest reliable? | Count independent observations; survivorship; costs; effect size; how many rules tried [ch13] |
| How is a bond priced and what hurts it? | Present value at required yield; duration for rate risk; credit and call for the rest [ch06] |
| What is a leveraged or structured product really? | Daily reset and wipe-out threshold; barrier cliff and issuer risk [ch07] |
| How long will a withdrawal plan last? | Real net return, horizon-dependent rate, sequence risk, left tail [ch14] |
| Is a high yield or promised return real? | Name the risk paid; trace the counterparty; check for new-money dependence [ch06, ch10] |
| Is this commentary or forecast reliable? | Dated and recorded? Scored record? Base rate? Incentive? [ch15] |
| Did the results beat the stock? | Against consensus and guidance, not against last year; the price may already discount it [ch05] |
| What does this fund really cost me? | Expense ratio, spread, tracking difference, lending income, domicile withholding [ch16, ch18] |
| Why does the ETF price differ from the holdings? | Authorised participants, thin or closed underlying markets, indicative NAV estimates [ch16] |
| What do fees do over the horizon? | Ending-value factor, entry charge recovery, fee as a share of expected return [ch17] |
| How is the adviser paid, and what conflicts follow? | Pay model, payments from product providers, share class, exit penalties [ch17] |
| Does tax timing change the choice? | Deferral, netting, base, withholding, basis, exit rules [ch18] |
| Is the stable price of this fund real? | NAV lag, appraisal smoothing, gates, side pockets, fee layers [ch19] |
| How much should be saved? | Saving rate, years to target, order of operations, reserves by function [ch20] |
| Is a "this time is different" claim testable? | Named mechanism, observable, falsifying test [ch09] |

## Figures to Keep in Mind (dated, context-bound)
| Statistic | Value | Where |
|---|---|---|
| Global long-run equity premium over safe assets | about 4.2% a year (since 1900) | ch01 |
| 10-year windows with stocks behind bills | about 6% (developed ex-US), 12% (Canada), 15% (US) | ch01 |
| Index fund fee vs active fund fee (Canada, about 2024) | about 0.19% vs 0.85% | ch02 |
| US funds beaten by an index before fees (1991-2020) | about 55% | ch02 |
| US funds beating an index after fees (1991-2020) | about 30% | ch02 |
| Lifetime US stocks beating bills / the market (1926-2016) | about 43% / 31% | ch03 |
| Large US stocks with a -70% never-recovered loss (1980-2020) | about 44% | ch03 |
| US value premium 1963-91 / 1991-2019 | about 4.9% / 1.2% a year (not significant) | ch03 |
| Chance of a negative value premium (simulated) | about 23% over 23 years, 9% over 10 | ch03 |
| Variance explained by factor models | one-factor about 60-80%, three-factor about 90%, five-factor about 90-95% | ch03 |
| Concentration threshold in a study | a single holding of about 10% | ch03, ch04 |
| 1987 one-day fall | about 22.6% | ch09 |
| Portfolio insurance share of sell volume on the day | about 19% (one estimate) | ch09 |
| House price rise 1998-2006 (US) | about 124% | ch09 |
| Recovery needed after a fall of 20% / 50% | +25% / +100% | ch12 |
| Non-overlapping five-year periods in 4,787 overlapping windows (25 years of data) | about 5 | ch13 |
| Cost of exit rules in one 25-year sample (5-year windows) | about 8-12 points of mean return | ch13 |
| Wipe-out day for a daily-reset product x2 / x3 / x5 | fall of 50% / 33% / 20% | ch07 |
| Duration 6, yield +1 point | price about -5.8% | ch06 |
| Initial withdrawal rate calibrated to 30 years / to 50 years (this model) | about 4% / about 2% or somewhat more | ch14 |
| Calibration check for a stated 70% | about 7 hits in 10 across many judgements | ch15 |
| Ending-value factor of a 1% fee, 7% gross, 30 years | about 0.75 of the fee-free value (derived) | ch17 |
| Ending-value factor of a 2% fee, 7% gross, 30 years | about 0.57 of the fee-free value (derived) | ch17 |
| Entry charge of 3% recovered by a 1-point annual cost gap | about 3 years (derived) | ch17 |
| Years to a target at 4% real return and 4% withdrawal (this model), saving 50% / 25% / 10% | about 18 / 35 / 59 years (derived; assumptions in ch20) | ch20 |
| Single-zero / double-zero roulette return to player | about 97.3% / 94.7% of stakes | ch11 |

## Option Greeks
| Greek | Measures | Note |
|---|---|---|
| Delta | price change per 1 move in the underlying | 0 to 1 calls, -1 to 0 puts |
| Gamma | change of delta per 1 move | peaks near the strike |
| Theta | time decay | hurts the buyer, helps the writer |
| Vega | sensitivity to expected volatility (general knowledge) | |
| Rho | sensitivity to interest rates (general knowledge) | |

## Formulas
| Quantity | Formula | Where |
|---|---|---|
| Annualised return | `(1+R)^(1/years) - 1` | ch12 |
| Log return | `ln(final/initial)`; simple = `e^r - 1` | ch12 |
| Recovery after loss p | `1/(1-p) - 1` | ch12 |
| Modified duration | Macaulay duration / (1 + yield) | ch06 |
| Accrued interest | coupon x days since last payment / days in period | ch06 |
| Rights value | ex-rights price - subscription price | ch12 |
| Portfolio variance (2 assets) | `w1^2 V1 + w2^2 V2 + 2 w1 w2 Cov` | ch12 |
| Required capital | spending / withdrawal rate | ch14 |
| Forward versus trailing multiple | forward = price / next-year estimate; trailing = price / last twelve months | ch05 |
| Fee drag on ending value | `((1 + g - f) / (1 + g))^n` | ch17 |
| Years to recover an entry charge `c` from an annual cost gap `d` | `ln(1 / (1 - c)) / ln(1 + d)` | ch17 |
| Annual growth when gains are taxed each year | about `g x (1 - t)`; deferral gives `(1 + g)^n` before one tax at sale | ch18 |
| Withdrawal-rate capital and saving years | capital = spending / rate; years = `ln(1 + C r / S) / ln(1 + r)` for saving `S` a year | ch14, ch20 |

## Passive Plan Checklist (educational scheme, ch21; verify the current text)
1. Write objective, horizon and risk before choosing instruments.
2. Capacity (arithmetic) and tolerance (feeling) both set the ceiling; write "if it falls by X, I will do Y" in advance.
3. Equity share from horizon and tolerance; money needed within a few years is matched to maturities, not held in equities.
4. One fund per component; check overlap, country weights, currency of exposure; similar funds add no diversification.
5. Bonds: set weight and maturity together (rate risk and issuer risk).
6. Entry method and rebalancing method (calendar, threshold, new cash flows) fixed beforehand; not changed after a fall.
7. Emergency reserve kept outside the portfolio; review on fixed dates.
8. ESG score = weak signal of impact: ask which data, verified or not, which method; never a return promise.
9. "25 times spending" = order of magnitude from a US study, not a guarantee (ch14 14.11).

## Fraud Quick Signs
Smooth high returns; opaque revenue; non-standard adjusted metrics; critics attacked; authority instead of evidence; urgency and secrecy; one person controls trading and settlement; dependence on new money; a fee to release funds; a famous face in an advertisement; a token that pays referrals.
