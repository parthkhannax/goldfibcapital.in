---
slug: nifty-options-greeks-delta-gamma-theta-vega
title: "Nifty Options Greeks Explained: Delta, Gamma, Theta, and Vega With Rupee Examples"
seo_title: "Nifty Options Greeks: Delta, Gamma, Theta & Vega Guide"
short: "Nifty Options Greeks (₹ Examples)"
description: "Guide to Nifty options Greeks—Delta, Gamma, Theta, and Vega—with illustrative rupee P&L math, Tuesday expiry gamma traps, and hedging intuition."
cluster: options-fno
level: beginner
order: 2
date: '2026-12-23'
keywords:
  - nifty options greeks explained
  - delta gamma theta vega india
  - options greeks rupee calculation example
  - expiry day gamma risk nifty
  - vega impact india vix options
  - theta decay nifty tuesday expiry
answer: "Options Greeks measure how a Nifty option's rupee price responds to changes in spot price (Delta), Delta's own rate of change (Gamma), elapsed calendar time (Theta), and implied volatility (Vega). Institutional desks aggregate Greeks across every strike and expiry into one portfolio vector to manage directional risk, Tuesday expiry gamma spikes, and India VIX swings."
takeaways:
  - "Delta approximates both the rupee move per 1-point Nifty shift and a rough probability of finishing in-the-money at expiry."
  - "Gamma peaks at-the-money right before Nifty's Tuesday expiry, turning tiny index swings into large directional P&L jolts for short sellers."
  - "Theta is not linear: an ATM option sheds a disproportionate share of its extrinsic value during the final 3–5 trading days."
  - "Vega dominates longer-dated options; a 2-point drop in India VIX after an RBI event can erase gains on a long option even if Nifty barely moves."
faq:
  - q: "What is the most important Greek on Nifty Tuesday expiry day?"
    a: "Gamma dominates on expiry day for at-the-money strikes. Because very little time remains, Delta whips violently between 0 and 1 (or -1) whenever Nifty crosses a strike, causing abrupt mark-to-market swings that can overwhelm remaining Theta credit."
  - q: "Why does an option lose money even when Nifty moves in my favour?"
    a: "Two competing Greeks explain this: Theta (time decay) and Vega (implied volatility contraction). If implied volatility falls sharply after a news event, negative Vega losses can outweigh positive Delta gains on a long call or put."
  - q: "Is Delta strictly equal to the probability of an option expiring in-the-money?"
    a: "It is a practical approximation, not an exact forecast. Black-Scholes uses risk-neutral pricing assumptions that ignore real-world drift, dividend shifts, and volatility skew, so desks treat Delta primarily as a hedge ratio."
  - q: "Which options have the highest Vega?"
    a: "At-the-money options with longer time to expiry carry the highest Vega. Weekly options expiring in one or two days have tiny Vega compared with monthly or quarterly contracts, making them driven mainly by Delta and Gamma."
cta:
  heading: "Want live portfolio-level Greeks across all Nifty & stock expiries?"
  body: "Goldfib Capital builds automated risk dashboards aggregating net Delta, Gamma, Theta, Vega, and stress-scenario P&L matrices for Indian F&O desks."
  subject: "Options Greeks & risk analytics enquiry"
sources:
  - title: "Zerodha Varsity — Options Theory & Greeks"
    url: "https://zerodha.com/varsity/"
  - title: "NSE India — Equity Derivatives Option Chain & Contract Specs"
    url: "https://www.nseindia.com/"
  - title: "SEBI — Investor Education on Derivatives Risks"
    url: "https://www.sebi.gov.in/"
---

Every option price embeds four simultaneous bets: direction, convexity, passage of time, and future volatility. **Options Greeks** decompose a Nifty premium into partial derivatives so risk managers can measure—and hedge—each exposure independently rather than guessing why P&L moved. *This article is educational only and not investment advice; all prices, lot sizes, and rupee figures below are strictly illustrative.*

## The Four First- and Second-Order Greeks at a Glance

Under the Black-Scholes-Merton framework (adapted for European index options), four primary Greeks govern day-to-day P&L attribution. **Delta** and **Gamma** track spot movement; **Theta** tracks calendar decay; **Vega** tracks sensitivity to implied volatility shifts proxied by [India VIX](/blog/india-vix-options-implied-volatility-guide/).

| Greek | Measures Sensitivity To | Long Call Sign | Long Put Sign | Short Option Sign | Peak Location |
| --- | --- | --- | --- | --- | --- |
| Delta (Δ) | +1 point move in Nifty spot | +0.01 to +1.00 | -1.00 to -0.01 | Opposite of long | Deep ITM (±1.0) |
| Gamma (Γ) | Change in Delta per +1 pt spot | Positive (+) | Positive (+) | Negative (-) | ATM near expiry |
| Theta (Θ) | 1 calendar day passing | Negative (-) | Negative (-) | Positive (+) | ATM near expiry |
| Vega (ν) | +1% pt move in implied vol | Positive (+) | Positive (+) | Negative (-) | ATM longer-dated |

Institutional desks rarely examine a single contract's Greeks in isolation. Instead, they sum **position-weighted Greeks** across the entire book—expressing net Delta in Nifty-equivalent futures contracts and net Vega in rupees gained or lost per 1-point India VIX move.

## Worked Illustrative Rupee Example: Nifty 24,000 CE

Suppose Nifty spot trades at **24,000** with 7 calendar days left to **Tuesday expiry**. Assume an illustrative contract multiplier of **75 units per lot**, and an ATM **24,000 CE** priced at **₹190** (`₹14,250` per lot). Let its Greeks be: **Delta = 0.52**, **Gamma = 0.0012**, **Theta = -14.0** per day, **Vega = 9.5** per 1% IV point.

::: example Illustrative P&L Attribution on a +100-Point Nifty Move
Using a second-order Taylor approximation (`ΔPrice ≈ Δ·ΔS + 0.5·Γ·ΔS² + Θ·Δt + ν·ΔIV`), evaluate one day passing with Nifty jumping **+100 points** to 24,100 while IV drops **-1.5 points**:
- **Delta gain**: `0.52 × 100 = +52.0 pts` (`+₹3,900` per lot)
- **Gamma convexity bonus**: `0.5 × 0.0012 × 100² = +6.0 pts` (`+₹450` per lot)
- **Theta decay (1 day)**: `-14.0 × 1 = -14.0 pts` (`-₹1,050` per lot)
- **Vega hit (-1.5% IV)**: `9.5 × (-1.5) = -14.25 pts` (`-₹1,069` per lot)
- **Estimated new option price**: `190 + 52.0 + 6.0 - 14.0 - 14.25 = ₹219.75` (net `+₹29.75 pts`, or **+₹2,231 per lot** before STT/brokerage).
:::

Notice the crucial insight for beginners: although Nifty rallied 100 points, the combined drag of **Theta and IV crush** erased nearly **49%** of the gross Delta+Gamma gain. Had Nifty rallied only +40 points with the same 1.5-point IV drop, this long call buyer would have **lost money despite predicting direction accurately**.

```viz
type: bars
title: "Illustrative per-lot P&L decomposition: Nifty 24,000 CE (+100 pt rally, 1 day, -1.5% IV)"
prefix: "₹"
decimals: 0
label_width: 210
highlight: ["Net Estimated P&L"]
data:
  - ["Delta (+100 pts)", 3900]
  - ["Gamma (Convexity)", 450]
  - ["Theta (1-day decay)", -1050]
  - ["Vega (-1.5% IV drop)", -1069]
  - ["Net Estimated P&L", 2231, "before charges"]
caption: "Illustrative Taylor approximation assuming 75 units/lot, Delta 0.52, Gamma 0.0012, Theta -14, Vega 9.5."
source: "Goldfib Capital illustrative options-pricing calculation."
```

## Theta Decay and Tuesday Expiry Gamma Risk

Time decay behaves differently across moneyness and expiry horizon. An **at-the-money (ATM)** option holds pure time value, so its decay accelerates steeply inside the final week before NSE's **Tuesday expiry**. Conversely, out-of-the-money (OTM) options can drop slowly early in the week and collapse rapidly once the probability of finishing ITM fades.

```viz
type: line
title: "Illustrative remaining extrinsic value of an ATM Nifty option vs days to expiry (%)"
x: ["D-30", "D-21", "D-14", "D-7", "D-4", "D-2", "D-1", "D-0"]
ymin: 0
unit: "%"
series:
  - name: "ATM Option Value"
    values: [100, 84, 68, 48, 36, 25, 18, 0]
  - name: "Linear Benchmark"
    values: [100, 70, 47, 23, 13, 7, 3, 0]
    dashed: true
caption: "Time value decays roughly proportional to the square root of time remaining (√T). The final 7 days erase nearly half of a 30-day option's extrinsic value."
source: "Illustrative Black-Scholes square-root-of-time decay curve."
```

That accelerating Theta tempts traders to sell short-dated ATM options—yet **Gamma is the exact mirror image of Theta**. You cannot harvest high positive Theta without taking large negative Gamma. If Nifty gaps 250 points overnight or trends aggressively intraday on Tuesday, a short option's Delta snaps toward ±1.0, multiplying losses nonlinearly. Institutional desks map these dealer hedging cascades explicitly using [gamma exposure (GEX) analytics](/blog/gamma-exposure-gex-dealer-hedging-india/).

::: warn Never Compare Theta Across Expiries Without Checking Gamma
A weekly option selling ₹15 of daily Theta looks far more lucrative than a monthly option selling ₹5 of daily Theta. However, the weekly carries several times the Gamma and far higher turnover costs—including **0.15% STT** on every option sale effective 1 April 2026—meaning a single whipsaw session can wipe out a month of collected decay.
:::

## How Institutional Desks Manage Net Book Greeks

Professional portfolios never leave Greeks unmonitored against margin buffers or statutory costs. A desk running a [short straddle or strangle](/blog/short-straddle-vs-short-strangle-nifty/) typically targets **near-zero initial Delta** and enforces mechanical adjustment bands before Gamma risk breaches capital limits.

- **Delta-neutral hedging**: Rebalance with Nifty futures or opposing options whenever portfolio net Delta drifts past a preset threshold (e.g., ±0.15 Delta per lot equivalent).
- **Gamma caps on expiry day**: Shift short-gamma structures out of the expiring Tuesday contract or convert naked wings into [iron condors or butterflies](/blog/iron-condor-vs-iron-butterfly-india/) ahead of binary events.
- **Vega budgeting**: Track how a sudden +5-point India VIX spike affects both P&L and [SPAN + Exposure margin](/blog/derivative-margin-optimization-span-var/) simultaneously—drawdowns hurt twice when margin jumps at the bottom.
- **Rho and interest-rate drift**: Though minor for weekly options, **Rho** and financing rates matter meaningfully for deep-ITM monthly options and synthetic futures, where India's repo rate sets forward carry.

## Putting Greeks Together: Second-Order Traps and Portfolio Scenarios

In live trading, Greeks never move one at a time. **Cross-Greeks**—relationships between spot price, volatility, and time—explain why desks stress-test entire shock matrices rather than trusting single-variable sensitivities on calm mornings. Two second-order interactions hit Indian options books hardest around weekly **Tuesday** expiries:

- **Vanna (Delta's sensitivity to implied volatility)**: On an out-of-the-money put, a rising India VIX pushes Delta sharply more negative *even if Nifty stops falling*. That means a sudden macro scare turns a "safe" 0.15-Delta short put into a 0.30-Delta directional risk before spot even breaks key support. Conversely, falling IV after an RBI policy announcement drains Delta out of far-OTM calls and puts simultaneously.
- **Charm (Delta's decay over time)**: As expiry nears without a big move, OTM option Deltas decay steadily toward zero while ITM option Deltas drift toward ±1.0. Portfolio hedgers holding long OTM puts as equity insurance watch their effective hedge ratio shrink silently every quiet afternoon—requiring periodic strikes rolls to maintain protection.

When sizing trades, institutional managers translate every Greek into **rupee risk per standard shock**: *How many rupees does the portfolio lose if Nifty drops 2% AND India VIX jumps +3 points overnight?* Running that simple two-variable stress test before clicking submit exposes hidden gamma/vega concentration long before margin calls hit your terminal.

Mastering Greeks turns options from lottery tickets into transparent engineering tools: every trade immediately reveals what you are being paid to hold, and what market scenario will hurt you most.
