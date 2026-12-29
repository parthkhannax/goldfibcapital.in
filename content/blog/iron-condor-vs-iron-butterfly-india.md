---
slug: iron-condor-vs-iron-butterfly-india
title: "Iron Condor vs Iron Butterfly: Defined-Risk Options Structures on NSE"
seo_title: "Iron Condor vs Iron Butterfly on NSE: Payoff & Margin Guide"
short: "Iron Condor vs Iron Butterfly"
description: "Compare iron condors and iron butterflies on Nifty and Sensex: payoff shapes, breakevens, SPAN margin benefits, Greeks, and 2026 STT trade-offs."
cluster: options-fno
level: intermediate
order: 4
date: '2026-12-23'
keywords:
  - iron condor vs iron butterfly india
  - iron condor nifty payoff example
  - iron butterfly adjustment strategy nse
  - defined risk options strategies india
  - hedged options margin benefit span
  - four leg options stt cost 2026
answer: "An iron condor wraps a short strangle with further out-of-the-money protective wings, producing a wide flat profit zone and moderate credit. An iron butterfly wraps a short straddle with protective wings, collecting a much larger upfront credit with a narrower peak and lower risk-to-reward ratio. Both strictly cap maximum loss and sharply reduce NSE SPAN margin requirements."
takeaways:
  - "Both structures are four-leg, defined-risk credit trades: buying outer wings eliminates overnight gap ruin and slashes clearing-corporation margin requirements."
  - "Iron condors prioritise probability of profit (wide flat zone); iron butterflies prioritise payout ratio (high credit relative to wing width)."
  - "Order execution sequencing matters: place protective long wings before short legs to unlock immediate NSE SPAN margin benefits and avoid peak-margin shortfalls."
  - "With 0.15% STT on option sales effective 1 April 2026 and four legs to open/close, desks avoid ultra-narrow wings where transaction drag erodes net edge."
faq:
  - q: "How do I calculate maximum loss on an iron condor or iron butterfly?"
    a: "For a symmetric structure, maximum loss equals the wing width (distance between short and long strike on one side) minus the net credit received per unit, multiplied by lot size. For example, a 400-point wing minus ₹120 credit caps max loss at 280 points per unit before charges."
  - q: "Which order leg should be bought first when placing an iron condor on NSE?"
    a: "Buy the outer protective call and put wings first, then execute the inner short legs. Under SEBI peak-margin rules, initiating short legs before protective hedges temporarily spikes required margin and can cause order rejections or shortfall penalties."
  - q: "When is an iron butterfly better than an iron condor?"
    a: "An iron butterfly excels when implied volatility is unusually high, you expect spot to stay tightly anchored around a known pivot or expiry pin, and you want a tight risk-to-reward ratio where maximum profit can exceed maximum loss."
  - q: "Are iron condors completely immune to losses during an RBI or Budget shock?"
    a: "No. They cap maximum loss at the width of the wings minus credit received—so they prevent catastrophic ruin—yet a violent breakout that blows past the long wing still produces the full defined maximum loss."
cta:
  heading: "Optimising defined-risk option structures across Nifty & Sensex?"
  body: "Goldfib Capital builds wing-width optimisers, SPAN margin estimators, and post-STT expected-value engines for institutional Indian options desks."
  subject: "Defined-risk options analytics enquiry"
sources:
  - title: "NSE Clearing — Hedged Positions & SPAN Margin Benefit"
    url: "https://www.nseclearing.in/"
  - title: "Zerodha Varsity — Iron Condor & Iron Butterfly Strategies"
    url: "https://zerodha.com/varsity/"
  - title: "NSE India — Equity Derivatives Specifications"
    url: "https://www.nseindia.com/"
---

Institutional mandates and risk-conscious family offices rarely sell naked index options into overnight sessions. Converting undefined-risk positions into **four-leg defined-risk structures**—buying outer wings around a [short straddle or strangle](/blog/short-straddle-vs-short-strangle-nifty/)—caps worst-case loss and dramatically improves **SPAN margin efficiency**. The two flagship choices are the **iron condor** and the **iron butterfly**. *Educational only; not investment advice. All prices, strikes, and rupee payoffs below are illustrative.*

## Structural Comparison: Wide Plateau vs High Peak

An **iron condor** consists of selling an OTM put spread and an OTM call spread simultaneously (four distinct strikes). An **iron butterfly** collapses both short strikes onto the **same ATM strike** (three distinct strikes, four legs total).

| Feature | Iron Condor | Iron Butterfly |
| --- | --- | --- |
| Inner Short Strikes | Distinct OTM (`23,600 PE`, `24,400 CE`) | Identical ATM (`24,000 PE`, `24,000 CE`) |
| Outer Long Wings | Further OTM (`23,200 PE`, `24,800 CE`) | Equidistant OTM (`23,600 PE`, `24,400 CE`) |
| Max Profit Zone | Wide plateau (`23,600`–`24,400`) | Sharp tent peak (`24,000`) |
| Net Credit vs Wing Width | Low–moderate (typically 20–35% of width) | High (typically 50–70% of width) |
| Max Risk-to-Reward | Often ~2.5:1 to 4:1 | Often ~0.5:1 to 1:1 |
| Probability of Profit | Higher | Lower |
| Sensitivity to Mid-Life VIX | Lower Vega/Gamma | Higher early Vega/Gamma |

Because the wings act as guaranteed reinsurance above the upper wing and below the lower wing, NSE Clearing grants substantial **margin offsets** relative to naked shorts. Always inspect exact capital usage alongside [derivative margin optimization rules](/blog/derivative-margin-optimization-span-var/).

## Worked Illustrative Rupee Example (Nifty = 24,000)

Assume Nifty trades at **24,000** ahead of **Tuesday expiry**, using an illustrative contract multiplier of **75 units/lot** and **400-point symmetric wings** on both structures:

- **Iron Condor** (`23,200 PE / 23,600 PE / 24,400 CE / 24,800 CE`): Net credit **₹85** (`₹6,375` max gross profit/lot). Max loss = `(400 - 85) × 75` = **₹23,625** per lot. Breakevens: **23,515** and **24,485**.
- **Iron Butterfly** (`23,600 PE / 24,000 PE / 24,000 CE / 24,400 CE`): Net credit **₹230** (`₹17,250` max gross profit/lot). Max loss = `(400 - 230) × 75` = **₹12,750** per lot. Breakevens: **23,770** and **24,230**.

```viz
type: line
title: "Illustrative expiry P&L per lot (₹): 400-pt Iron Condor vs Iron Butterfly"
x: ["23,200", "23,400", "23,600", "23,800", "24,000", "24,200", "24,400", "24,600", "24,800"]
prefix: "₹"
decimals: 0
series:
  - name: "Iron Condor"
    values: [-23625, -8625, 6375, 6375, 6375, 6375, 6375, -8625, -23625]
  - name: "Iron Butterfly"
    values: [-12750, -12750, -12750, 2250, 17250, 2250, -12750, -12750, -12750]
caption: "Illustrative payoff (75 units/lot, pre-charges). Iron butterfly caps max loss at ₹12,750 vs ₹23,625 for the condor, but loses fast beyond ±230 pts."
source: "Goldfib Capital illustrative payoff schedule."
```

Notice the striking contrast: **at the same 400-point wing width**, the iron butterfly puts less capital at risk (`₹12,750` vs `₹23,625`) while offering nearly **2.7× the peak profit**—yet the iron condor stays profitable all the way to **23,515** or **24,485**, absorbing more than double the index move without losing a rupee.

```viz
type: radar
title: "Relative profile across five institutional criteria (10 = best)"
max: 10
axes: ["Margin Efficiency", "Tail-Risk Cap", "Probability of Profit", "Peak Risk/Reward", "Low Adjustment Need"]
series:
  - name: "Iron Condor"
    values: [8.5, 9, 8.5, 4.5, 8]
  - name: "Iron Butterfly"
    values: [9.5, 9, 5, 8.5, 4.5]
caption: "Comparative institutional scorecard highlighting the classic trade-off: probability of profit (condor) vs payoff ratio (butterfly)."
source: "Goldfib Capital qualitative strategy comparison (illustrative)."
```

## Execution Sequencing and 2026 Cost Friction

Four-leg trades introduce real execution nuances that backtests routinely gloss over. Under **SEBI's peak-margin framework**, executing short legs *before* long wings triggers a transient naked-short margin calculation that can reject the order or trigger margin shortfall penalties.

::: example Four-Leg Execution & Cost Checklist
1. **Buy protective wings first** (using limit orders with **Market Price Protection** under SEBI's April 2026 retail algo rules—never blind market orders on illiquid far-OTM strikes).
2. **Sell short legs second**, confirming filled hedge quantities match exactly.
3. **Budget 2026 statutory charges**: Effective **1 April 2026**, **0.15% STT** applies to the two short option sales (and to any long wings sold early when closing). Combined brokerage, GST, and bid-ask crossing across 4 legs × 2 sides (8 executions total) can eat **15–25%** of gross profit on overly tight 100-point wings.
4. **Watch closing expiry trap**: If a short leg expires ITM alongside its protective wing, square off both before close rather than risking [intrinsic-value exercise STT](/blog/stt-stamp-duty-gst-trading-cost-india-2026/) mismatches.
:::

## Choosing Wings and Managing Winners Professionally

Institutional desks treat outer wings as **structural catastrophe insurance** rather than static decorations. How you select wing width determines whether the trade behaves like a calm theta harvester or a high-gamma directional bet.

- **Avoid ultra-tight wings**: 50- or 100-point Nifty wings keep net credit tiny after paying for expensive near-money hedges—and turn statutory friction into an overwhelming drag. Wider wings (300–500 points on Nifty, 1,000+ on Sensex) let short theta bleed meaningfully faster than long wing decay.
- **Take profits early, not greedily**: Many systematic desks close iron condors at **50–65% of max credit** and iron butterflies at **25–40% of max credit**—avoiding the final two Tuesday sessions when Gamma spikes and remaining upside barely compensates for reversal risk.
- **Match regime via India VIX**: When [India VIX](/blog/india-vix-options-implied-volatility-guide/) sits elevated ahead of an RBI policy or Budget week and you expect IV crush inside a bounded corridor, the iron butterfly captures the crush far more efficiently than a wide condor.
- **Align wing liquidity**: Pick liquid round-number strikes (multiples of 100 on Nifty) rather than odd 50-point strikes where wide bid-ask spreads silently tax every entry, adjustment, and exit.

## Managing Tested Sides Without Doubling Risk

Because outer wings already cap absolute worst-case loss, managing an iron condor or iron butterfly under pressure requires **lighter touches** than managing naked strangles. Over-adjusting four-leg trades silently multiplies slippage and **0.15% sale STT** until fees exceed the original credit!

- **Roll the untested credit spread inward**: If Nifty rallies toward the short call strike of an iron condor, shift the untouched put spread closer to spot to harvest additional credit—narrowing upside breakeven drag without increasing maximum loss (since only one side can finish ITM at expiry).
- **Accept defined loss rather than removing wings**: Never sell off a profitable outer protective wing early to "squeeze a little extra profit" while leaving the short leg naked—that single temptation destroys the entire risk-defined architecture right when markets move violently.
- **Scale tenor to the catalyst**: Weekly iron butterflies work best for calm range compression on **Nifty Tuesdays** and **Sensex Thursdays**; 21-to-35-day iron condors offer smoother Vega decay and lower turnover drag for part-time managers or family-office sleeves seeking institutional consistency.

Neither structure eliminates directional risk entirely—both simply make risk **honest, pre-defined, and margin-efficient**, allowing institutional portfolios to survive surprises and compound steadily over full volatility cycles.
