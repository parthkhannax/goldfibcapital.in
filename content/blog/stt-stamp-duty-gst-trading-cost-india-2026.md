---
slug: stt-stamp-duty-gst-trading-cost-india-2026
title: "STT, Stamp Duty, Exchange Fees and GST Drag on Trading (April 2026 Update)"
seo_title: "STT Hike April 2026: Futures 0.05%, Options 0.15% Drag"
short: "2026 STT hike & trading cost drag"
description: "Statutory trading costs in India after the 1 April 2026 F&O STT hike (futures 0.05%, options 0.15%): stamp duty, exchange fees, GST and breakeven."
cluster: investor-tax
level: intermediate
order: 27
date: '2026-12-23'
keywords:
  - STT hike 1 April 2026 futures options
  - futures STT 0.05 percent India 2026
  - options STT 0.15 percent intrinsic value
  - total trading cost calculator India NSE
  - STT stamp duty GST brokerage drag
  - deductibility of STT capital gains India
answer: "Effective 1 April 2026, Finance Act 2026 raised STT on derivatives: equity futures sales jumped from 0.02% to 0.05% (+150%), options sales rose from 0.10% to 0.15% of premium (+50%), and exercised options rose from 0.125% to 0.15% of intrinsic value. Combined with stamp duty, exchange fees, SEBI charges, and 18% GST, statutory friction materially lifts breakeven bars."
takeaways:
  - "Futures STT climbed 2.5x to 0.05% on the sell leg—adding ₹3,000 extra tax per ₹1 crore notional futures turnover."
  - "Equity cash delivery STT stayed at 0.10% on both buy and sell legs; equity intraday stayed at 0.025% on the sell leg."
  - "For capital-gains investors, STT is NEVER deductible as a transfer expense—though brokerage, exchange charges, stamp duty, and GST are deductible."
  - "For F&O traders reporting business income, STT IS deductible as a normal business expense against trading profits."
faq:
  - q: "What are the exact STT rates in India effective 1 April 2026?"
    a: "Effective 1 April 2026: Equity Futures sell = 0.05% of traded price; Equity Options sell = 0.15% of option premium; Equity Options exercised (in-the-money expiry) = 0.15% of intrinsic value (paid by purchaser). Cash equity delivery remains 0.10% on both buy and sell legs, and intraday cash remains 0.025% on the sell leg."
  - q: "Is STT paid on losing trades too?"
    a: "Yes. STT is a turnover tax collected by the exchange on every executed transaction regardless of profit or loss. A high-frequency or scalping strategy can finish flat before costs and still lose a meaningful fraction of capital purely to STT."
  - q: "Can I deduct STT from my capital gains or F&O profits?"
    a: "It depends on your tax head. For investors declaring Capital Gains, STT is strictly NOT deductible from sale consideration or added to purchase cost. However, for active F&O or intraday traders declaring Business Income, STT is allowed as a deductible business expense."
  - q: "Why does buying deep in-the-money options near expiry hurt more in 2026?"
    a: "Exercised stock options attract 0.15% STT on the entire intrinsic value (spot minus strike) on the buyer's side—up from 0.125%. That makes accidental ITM expiry dramatically more expensive than squaring off the option position before market close."
cta:
  heading: "Measuring post-cost alpha across equity, futures and options books?"
  body: "Goldfib models brokerage, April 2026 STT schedules, slippage, and tax-head drag across strategy backtests so PMS managers and family desks see true net IRR. Not tax or investment advice."
  subject: "Trading cost & tax-drag analysis"
sources:
  - title: "National Stock Exchange of India — STT & Statutory Charges"
    url: "https://www.nseindia.com"
  - title: "Press Information Bureau — Finance Act 2026 Proposals"
    url: "https://pib.gov.in"
  - title: "Income Tax Department — Income-tax Act, 2025"
    url: "https://incometaxindia.gov.in"
---

Gross P&L is a vanity metric in Indian markets. On **1 April 2026**, the **Finance Act, 2026** raised **Securities Transaction Tax (STT)** on equity futures by **150%** and on option sales by **50%**—turning statutory friction into the single largest hidden drag for active traders, arbitrage desks, and covered-call overlays.

Understanding every line item on your contract note helps separate genuine strategy alpha from turnover donated to the exchequer.

## Complete statutory cost table (effective 1 April 2026)

Every equity or derivatives trade executed on NSE/BSE triggers up to six separate levies: brokerage, STT, stamp duty, exchange transaction charge, SEBI turnover fee, and 18% GST (charged on brokerage, exchange fees, and SEBI fees—not on STT or stamp duty).

| Cost Line Item | Cash Delivery | Cash Intraday | Equity Futures | Equity Options (Premium) |
|---|---|---|---|---|
| **STT (effective 1 Apr 2026)** | 0.10% (buy + sell) | 0.025% (sell only) | **0.05%** (sell only; *was 0.02%*) | **0.15%** (sell only; *was 0.10%*) |
| **STT on ITM Exercise** | N/A | N/A | N/A | **0.15%** of intrinsic (*was 0.125%*) |
| **Stamp Duty** | 0.015% (buy) | 0.003% (buy) | 0.002% (buy) | 0.003% (buy) |
| **Exchange Txn Fee (NSE approx.)** | ~0.00297%–0.00307% | ~0.00297%–0.00307% | ~0.00173%–0.0019% | ~0.035%–0.0355% (on premium) |
| **SEBI Turnover Fee** | ₹10 / Cr (0.0001%) | ₹10 / Cr | ₹10 / Cr | ₹10 / Cr |
| **GST** | 18% on brok.+exch.+SEBI | 18% on brok.+exch.+SEBI | 18% on brok.+exch.+SEBI | 18% on brok.+exch.+SEBI |
| **DP Charge (demat sell)** | ~₹13–₹20 / scrip (CDSL/NSDL) | None | None | None |

*Note: Exchange transaction charges vary slightly over time between NSE/BSE true-to-label slabs; always check your broker's latest schedule.*

```viz
type: columns
title: "STT hike effective 1 April 2026 (bps, sell/exercise leg)"
data:
  - ["Futures (Old)", 2.0]
  - ["Futures (Apr 2026)", 5.0]
  - ["Options Sale (Old)", 10.0]
  - ["Options Sale (Apr 2026)", 15.0]
  - ["Option Exercise (Old)", 12.5]
  - ["Option Exercise (Apr 2026)", 15.0]
unit: " bps"
decimals: 1
highlight: ["Futures (Apr 2026)", "Options Sale (Apr 2026)", "Option Exercise (Apr 2026)"]
caption: "1 basis point (bps) = 0.01%. Equity futures STT rose 2.5× (from ₹2,000 to ₹5,000 per ₹1 Cr sell notional); options exercise hits full intrinsic value."
```

## Worked example: ₹1 crore round-trip futures cost (before vs after)

Arbitrageurs, quant desks, and delta-hedgers feel the 0.05% futures STT most acutely because it charges notional exposure—not margin posted.

::: example Illustrative worked example: 1 round-trip ₹1 Cr buy + ₹1 Cr sell in Equity Futures (zero brokerage assumed)
- **STT (0.05% on ₹1 Cr sell):** **₹5,000** *(was ₹2,000 pre-April 2026 — +₹3,000 jump!)*
- **Stamp duty (0.002% on ₹1 Cr buy):** **₹200**
- **Exchange txn fee (~0.00173% on ₹2 Cr total):** **₹346**
- **SEBI fee (₹10/Cr on ₹2 Cr total):** **₹20**
- **GST (18% on ₹346 + ₹20):** **₹66**
- **Total statutory round-trip cost:** **₹5,632** (≈ **5.63 bps** on notional—before brokerage or bid-ask slippage!).
- **Annual drag for a ₹1 Cr book turned 2×/month (24 round trips/year):** **₹1,35,168** = **1.35% p.a. pure friction**, even if gross return is zero.
:::

```viz
type: stacked
title: "Annual statutory cost drag on ₹1 Cr notional by turnover style (zero brokerage)"
series: ["STT", "Stamp Duty + Exch + SEBI + GST"]
rows:
  - label: "Delivery investor (1× turn/yr)"
    values: [20000, 2240]
  - label: "Active cash swing (6× turn/yr)"
    values: [120000, 13440]
  - label: "Futures roll (12×/yr, monthly)"
    values: [60000, 7584]
  - label: "Active futures (24×/yr)"
    values: [120000, 15168]
prefix: "₹"
label_width: 245
caption: "Illustrative only (zero brokerage and zero impact cost assumed). STT drives 89%–90% of total statutory trading friction across every active style."
```

## Tax deductibility rules: investor vs trader

Do not leave legitimate deductions on the table—or accidentally claim forbidden ones:

- **Capital Gains (cash equity investors):** Brokerage, exchange fees, stamp duty, SEBI fees, DP charges, and GST *reduce* net capital gains (treated as cost of transfer). **STT is strictly prohibited** as a deduction. See [equity LTCG and STCG rules](/blog/equity-ltcg-stcg-tax-rules-india-2026/).
- **Business Income (F&O / intraday traders):** **All** statutory charges—including STT, brokerage, GST, data feeds, and software subscriptions—are deductible business expenses against trading income.

::: warn Watch the ITM options exercise trap on expiry day
Holding a long ₹200-in-the-money stock option into expiry triggers **0.15% STT on the entire intrinsic value** (₹200 × lot size × 0.0015), which can wipe out hours or days of option gain. Squaring off in the market minutes before close triggers STT only on the option premium selling price—usually a tiny fraction of intrinsic value—provided spreads remain liquid.
:::

## How options STT works: square-off vs ITM expiry exercise

The single most expensive contract-note shock in Indian derivatives occurs when a buyer forgets to square off a deep in-the-money (ITM) call or put before 3:30 PM on expiry day.

::: example Illustrative options exercise trap: 1 lot Nifty / stock option expiring ₹150 ITM (notional spot ₹15L, lot size 1,000)
Suppose an option expires **₹150 in-the-money** with the underlying trading at ₹1,500 (intrinsic value = **₹1,50,000**):
- **If closed manually 5 minutes before expiry (at ₹150 premium):** STT = 0.15% × ₹1,50,000 = **₹225** (charged on seller leg).
- **If allowed to expire ITM:** For **cash-settled index options**, statutory exercise STT is 0.15% of intrinsic value (₹225 on ₹1.5L intrinsic; ₹750 on ₹5L intrinsic). For **physically settled stock options**, taking delivery triggers **0.10% delivery STT on the full settlement notional** (₹1,500 on ₹15L notional!), plus DP and physical-settlement brokerage. Always verify whether an ITM contract settles via intrinsic-value STT or physical-delivery STT.
:::

## Four habits that protect net return

1. **Price futures rolls explicitly.** Rolling a hedged cash-futures arbitrage book 12 times a year now costs ~5.63 bps *per month* in statutory charges alone (over **0.68% p.a.** just on the futures leg)—tightening net arbitrage fund spreads versus [debt mutual funds and listed bonds](/blog/debt-mutual-fund-bond-taxation-india-2026/).
2. **Track effective cost in bps per trade.** Never evaluate a strategy backtest without embedding April 2026 STT, realistic bid-ask slippage, impact cost, and [income-tax regime slabs](/blog/old-vs-new-tax-regime-hni-investors-2026/).
3. **Avoid excessive churn in equity cash.** Buying and selling delivery equity 6 times a year costs ~1.33% annually before slippage and 20% STCG tax.
4. **Close ITM options manually.** Set automated broker alerts 30–60 minutes before expiry to eliminate physical-delivery surprises, margin penalties, and punitive settlement charges.

## Reconciling contract notes with your annual tax filing

Keep a consolidated **turnover and statutory-charges summary** across every broker before July filing season. Remember **brokerage, exchange fees, stamp duty, SEBI fees, and GST** lower net profit under both heads (Capital Gains and Business Income), while **STT** is allowed *only* under Business Income. For capital-gains investors checking [AIS / Form 26AS reporting](/blog/ais-form-26as-capital-gains-india/), remember AIS displays *gross sale consideration*—not net proceeds after charges—so enter allowable transfer expenses cleanly inside Schedule CG.

Statutory levies change via Finance Acts and exchange circulars. Verify exact contract-note reconciliations and deductibility classification with your chartered accountant.
