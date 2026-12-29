---
slug: gamma-exposure-gex-dealer-hedging-india
title: "Gamma Exposure (GEX) and Dealer Hedging Flows on Nifty Expiry Day"
seo_title: "Gamma Exposure (GEX) & Dealer Hedging on Nifty Expiry"
short: "Gamma Exposure (GEX) & Hedging"
description: "How institutional desks model Nifty dealer gamma exposure (GEX), the zero-gamma flip level, expiry-day pinning, and short-gamma squeeze mechanics on NSE."
cluster: options-fno
level: advanced
order: 7
date: '2026-12-23'
keywords:
  - gamma exposure gex nifty india
  - dealer hedging flows expiry day
  - zero gamma flip level options
  - options pinning tuesday expiry nse
  - short gamma squeeze volatility
  - gex calculation open interest india
answer: "Gamma Exposure (GEX) estimates the total rupee value of Nifty futures or index equities that options market makers must buy or sell to stay delta-neutral when the index moves by 1%. In positive-GEX regimes, dealer hedging dampens volatility and pins price near major strikes; in negative-GEX regimes, dealer hedging amplifies trends and triggers sharp Tuesday expiry-day swings."
takeaways:
  - "Options dealers hedge Delta dynamically—not directionally—meaning their aggregate Gamma sign dictates whether hedging flows suppress or accelerate Nifty moves."
  - "Positive GEX creates a mean-reverting 'volatility damper' where dealers sell rallies and buy dips; negative GEX creates a trend-amplifying 'volatility accelerator'."
  - "Because Indian public OI data lacks dealer-versus-client direction tags, institutional desks adjust naive GEX formulas carefully rather than blindly copying US equity heuristics."
  - "Gamma concentration peaks dramatically on NSE's Tuesday Nifty expiry (and BSE's Thursday Sensex expiry), making the zero-gamma flip level a vital intraday risk marker."
faq:
  - q: "What happens when Nifty trades in a positive GEX regime?"
    a: "When dealers are net long gamma (positive GEX), a rally raises their net Delta so they must sell futures to stay hedged, while a drop lowers their Delta so they buy futures. This mechanical counter-trend hedging absorbs shocks and tends to keep Nifty pinned inside tight ranges."
  - q: "Why does volatility explode below the zero-gamma flip level?"
    a: "Below the zero-gamma level, dealers turn net short gamma (often from heavy put buying by institutions). When spot drops, short-put deltas grow more negative, forcing dealers to sell futures into a falling market—feeding a self-reinforcing volatility loop."
  - q: "Is raw NSE Open Interest GEX completely accurate?"
    a: "No. NSE publishes total open interest per strike without disclosing whether market makers are net long or short each contract. Unlike markets dominated purely by customer call selling and put buying, Indian retail and prop desks actively sell both calls and puts—so raw GEX is strictly a probabilistic flow model."
  - q: "How does GEX differ from Max Pain?"
    a: "Max Pain is a static expiry-settlement calculation minimising aggregate option payout value. GEX models continuous dynamic Delta hedging across spot levels before expiry, directly explaining intraday volatility clustering and acceleration."
cta:
  heading: "Building dealer-flow and gamma-regime monitors for NSE/BSE?"
  body: "Goldfib Capital develops automated option-chain ingestion pipelines computing strike-level GEX profiles, zero-gamma levels, and expiry-day volatility monitors."
  subject: "GEX & dealer-flow analytics enquiry"
sources:
  - title: "NSE India — Option Chain Open Interest & Contract Data"
    url: "https://www.nseindia.com/"
  - title: "Cboe / Academic Literature — Market Maker Gamma & Volatility Feedback"
    url: "https://www.cboe.com/"
  - title: "NSE Clearing — Intraday Index Derivatives Volume & Settlement"
    url: "https://www.nseclearing.in/"
---

On quiet **Tuesday Nifty expiries**, the index spends six hours trapped inside a 40-point corridor—then suddenly rockets 180 points in the final hour without a single news headline. Those abrupt regime shifts are rarely fundamental. They are often driven by **dealer gamma hedging**, quantified by institutional desks through **Gamma Exposure (GEX)**. *Educational only; not investment advice. All GEX levels, open-interest figures, and strike values are illustrative.*

## How Dealer Delta Hedging Moves Spot Markets

Market makers and liquidity desks do not earn returns by guessing Nifty direction; they earn the bid-ask spread and carry while keeping net **Delta near zero**. Whenever spot shifts, an option's Delta changes by **Gamma (`ΔDelta = Γ × ΔS`)**. Dealers immediately buy or sell Nifty futures to re-neutralise that Delta drift.

| Dealer Positioning | Spot Moves Up (+1%) | Spot Moves Down (-1%) | Market Effect | Typical Volatility Regime |
| --- | --- | --- | --- | --- |
| **Net Long Gamma (+GEX)** | Dealer sells futures | Dealer buys futures | Counter-trend damper | Low vol, sticky range, pinning |
| **Net Short Gamma (-GEX)** | Dealer buys futures | Dealer sells futures | Pro-trend accelerator | High vol, gaps, squeezes |
| **Zero-Gamma Flip** | Regime flips to +GEX | Regime flips to -GEX | Transition threshold | Sharp intraday whipsaws |

```viz
type: flow
title: "Self-reinforcing feedback loop in a negative-GEX (short-gamma) regime"
steps:
  - title: "Catalyst Pushes Spot Through Key Strike"
    tag: "TRIGGER"
    sub: "Nifty breaks below a crowded put wall and drops beneath the estimated zero-gamma flip level."
  - title: "Dealer Short-Put Delta Becomes More Negative"
    tag: "GREEKS"
    sub: "Accelerating Gamma near Tuesday expiry rapidly enlarges dealers' unhedged long directional exposure."
  - title: "Mechanical Futures Selling Hits the Tape"
    tag: "HEDGING"
    sub: "To return Delta to zero, hedging algorithms sell Nifty futures directly into already thinning bid books."
  - title: "Rising Realised Vol Pulls Up India VIX"
    tag: "VOLATILITY"
    sub: "Higher intraday velocity forces secondary short-straddle stop-losses, intensifying directional momentum."
caption: "In negative-GEX regimes, risk-management hedging acts like momentum fuel rather than a shock absorber."
source: "Goldfib Capital market-microstructure framework."
```

## Reading a Strike-by-Strike GEX Profile

To estimate GEX at each strike, desks multiply **Option Gamma × Open Interest × Lot Size × Spot² × 0.01** (converting raw sensitivity into rupee hedging notional per 1% spot move). Standard convention treats call OI as positive dealer gamma (assuming clients sell calls or dealers absorb calls) and put OI as negative dealer gamma—though Indian desks refine this carefully as noted below.

```viz
type: columns
title: "Illustrative Nifty net GEX by strike (₹ crore per 1% move; Nifty spot = 24,000)"
prefix: "₹"
unit: " Cr"
decimals: 0
highlight: ["24,000", "24,200"]
data:
  - ["23,400", -420]
  - ["23,600", -680]
  - ["23,800", -190]
  - ["24,000", 540]
  - ["24,200", 890]
  - ["24,400", 460]
  - ["24,600", 210]
caption: "Illustrative strike profile showing negative GEX concentrated below 23,800 and a positive-GEX call wall at 24,200 that resists upside breaks."
source: "Illustrative institutional GEX modelling (not live NSE positioning)."
```

Looking at the chart above:
- **Above 23,900** (estimated zero-gamma flip): Net GEX turns positive, peaking at the **24,200 call wall** (`+₹890 Cr`). Rallies into 24,200 encounter persistent dealer futures selling unless overwhelming cash buying forces a call-covering unwind.
- **Below 23,800**: Negative GEX deepens sharply around **23,600** (`-₹680 Cr`). A decisive break under 23,800 invites mechanical selling pressure—matching the violent downside acceleration tracked by [India VIX](/blog/india-vix-options-implied-volatility-guide/) and steepened [volatility skew](/blog/volatility-skew-smile-nifty-options/).

## Why Indian GEX Differs Critically From US Equity Models

Naive retail dashboards copy US dealer-positioning assumptions straight onto NSE option chains—creating dangerous false confidence. Two structural differences define Indian derivatives microstructure:

1. **Public OI hides trade direction**: NSE reports aggregate Open Interest per strike, *not* who is long versus short or whether volume came from a retail buyer, a domestic fund, or an FPI proprietary desk. While NSE publishes end-of-day participant-wise OI aggregates (Client, DII, FII, Pro), **strike-level direction remains unobservable** to outside observers.
2. **Heavy retail & prop short-volatility supply**: Unlike US markets where customers historically dominated covered-call selling and put buying, Indian weekly options attract massive **two-sided straddle and strangle selling** by retail and systematic prop desks. That means dealers can actually sit *long* ATM puts or calls bought cheaply from systematic sellers—inverting the textbook US GEX sign on crowded expiries!

::: warn Trap: Treating Raw GEX as a Mechanical Support/Resistance Line
A large open-interest bar does **not** guarantee price bounces at that strike. If a major breakout forces short-straddle writers to cover aggressively, a former "resistance wall" flips instantaneously into a **short-squeeze magnet** as covered calls and stop-loss futures buy orders stack on top of each other.
:::

## Practical Ways Desks Integrate GEX Into Risk Control

Professional Indian desks pair GEX estimates with **real-time intraday OI change, futures basis, and realised-vs-implied volatility** rather than using GEX alone to pick entries:

- **Volatility regime sizing**: Scale down naked short-gamma exposure in [short straddles or strangles](/blog/short-straddle-vs-short-strangle-nifty/) whenever Nifty slips below the estimated zero-gamma level or when intraday range exceeds implied daily move.
- **Expiry-day pin vs break awareness**: On NSE **Tuesdays** (and Sensex **Thursdays**), track the **1:30–3:15 PM IST window** closely; Gamma swells inversely with remaining hours, making even modest institutional index-rebalancing baskets trigger outsized futures hedges.
- **Combine with OI buildup**: Pair strike-level GEX with [Put-Call Ratio & OI buildup analysis](/blog/put-call-ratio-open-interest-analysis-nse/) to distinguish fresh short strangle writing from panicky long-call/put liquidation.
- **Model dealer flow honestly in research**: Always verify hypotheses on clean tick or 1-minute option-chain archives—not static end-of-day snapshots—respecting [custom NSE backtesting methodology](/blog/custom-backtesting-engine-python-nse/).

## Multi-Expiry Gamma Weighting and Sensex Cross-Venue Effects

Single-expiry GEX maps miss an important layer of institutional flow: **aggregate cross-expiry exposure**. Because Nifty monthly contracts and next-week contracts hold substantial Open Interest simultaneously with the expiring Tuesday series, desks compute GEX separately across each expiry and sum the weighted rupee delta-hedging demand at every strike grid point. When the expiring weekly series vanishes after 3:30 PM on **Tuesday**, a previously stable positive-GEX wall can disappear instantaneously overnight—leaving **Wednesday morning's open** exposed to a completely different zero-gamma threshold!

A second modern Indian nuance comes from **cross-venue liquidity** between NSE Nifty (Tuesday expiry) and BSE Sensex (Thursday expiry). Large systematic desks and market makers often run offsetting Vega or Gamma books across both indices simultaneously—meaning violent dealer hedging on a **Thursday Sensex expiry** can spill straight into Nifty futures order books through correlated index-arbitrage baskets. Tracking both indices' implied volatility levels, rolling OI velocity, and intraday futures basis together yields a far cleaner picture of whether calm markets are genuinely tranquil or merely temporarily pinned behind heavy expiring dealer Gamma.

Used with intellectual honesty, GEX replaces vague "operator manipulation" folklore with a concrete **liquidity and hedging-flow map** of how Indian index expiries actually move.
