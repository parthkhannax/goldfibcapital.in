---
slug: gamma-scalping-realised-vs-implied-volatility
title: "Gamma Scalping: Realised vs Implied Volatility Trading on Nifty"
seo_title: "Gamma Scalping: Realised vs Implied Volatility (NSE)"
short: "Gamma Scalping & RV vs IV"
description: "How long-gamma desks scalp Nifty volatility, compare realised vs implied moves, break even against Theta decay, and overcome 2026 futures STT drag."
cluster: options-fno
level: advanced
order: 21
date: '2026-12-23'
keywords:
  - gamma scalping nifty india
  - realised vs implied volatility trading
  - long gamma theta breakeven formula
  - variance risk premium india vix
  - volatility trading python backtest
  - long straddle delta hedging nse
answer: "Gamma scalping is a market-neutral volatility strategy that holds a long-gamma options position—such as an ATM Nifty straddle—and repeatedly trades underlying futures against price swings to stay delta-neutral. The trade profits when realised volatility exceeds the implied volatility paid at entry by enough to cover daily Theta decay, bid-ask slippage, and April 2026 futures-sell STT of 0.05%."
takeaways:
  - "Long Gamma generates positive convexity: every delta rebalance mechanically buys Nifty futures lower after drops and sells them higher after rallies."
  - "Daily P&L follows the classic quadratic approximation: 0.5 × Gamma × (ΔS)² − Theta, turning profitable only when squared moves beat time decay."
  - "Indian index options frequently trade with implied volatility slightly above average realised volatility, creating a persistent headwind for unselective long-gamma buyers."
  - "April 2026 futures-sell STT (0.05%) raises the daily move threshold required to break even, making quiet-day scalping far harder than it looks on paper."
faq:
  - q: "What is the breakeven daily move formula for gamma scalping?"
    a: "Ignoring transaction costs and Vega moves, the approximate daily breakeven spot move is sqrt(2 × |Theta| / Gamma), which simplifies under Black-Scholes to roughly Spot × (Annualised IV / sqrt(252)). At 15% IV and 24,000 Nifty, the rough breakeven is ~227 points."
  - q: "Why can a gamma scalper lose money even during a volatile week?"
    a: "If Nifty trends smoothly up in small steps without intraday mean reversion, Vega contraction or elevated entry IV can erase gains. Worse, overly frequent futures re-hedging burns edge via bid-ask slippage and 0.05% futures-sell STT."
  - q: "Is gamma scalping better on Tuesday weekly or monthly expiries?"
    a: "Weekly options deliver higher Gamma per rupee of premium, magnifying scalp payoffs on sharp event days, but accelerate Theta decay aggressively. Monthly expiries decay more gently and carry lower turnover sensitivity to intraday flat stretches."
  - q: "How does Vega interact with a long-gamma scalp?"
    a: "When realised volatility spikes, implied volatility usually jumps simultaneously, adding mark-to-market Vega profit on top of realised scalp P&L. Conversely, post-event IV crush—such as after RBI policy or earnings—can overwhelm intraday scalp profits."
cta:
  heading: "Tracking realised-vs-implied volatility spreads on NSE?"
  body: "Goldfib Capital builds automated RV-IV dashboards, cone monitors, and delta-hedged gamma-scalping simulators tuned for Indian statutory costs."
  subject: "RV vs IV analytics enquiry"
sources:
  - title: "NSE India — India VIX & Index Option Chain Data"
    url: "https://www.nseindia.com/"
  - title: "CFA Institute — Option Greeks & Volatility Trading"
    url: "https://www.cfainstitute.org/"
  - title: "NSE Clearing — Margin & Settlement Framework"
    url: "https://www.nseclearing.in/"
---

Most retail traders treat options as leveraged directional lottery tickets. Institutional volatility desks view them very differently: as **contracts exchanging uncertain future movement for known daily rent**. **Gamma scalping** buys that movement—holding positive curvature and monetising swings via systematic futures hedging. *Educational guide; not investment advice. All prices, Greeks, and P&L simulations below are illustrative.*

## The Core Equation: Gamma Profit Versus Daily Theta Rent

Every long-gamma position runs a daily race between **realised price convexity** and **guaranteed time decay**. Holding Delta neutral and ignoring Vega changes over a short window, instantaneous P&L equals half of Gamma times the squared underlying move minus daily Theta burn (`0.5 × Γ × ΔS² − |Θ|`).

Notice the **squared term (`ΔS²`)**. Small 40-point drifts barely earn back Theta, while a single 320-point intraday shock produces four times the Gamma gain of a 160-point move. Because a trader holding a **long ATM straddle** gains positive Delta on rallies and negative Delta on sell-offs, re-hedging back to zero using [delta hedging mechanics](/blog/delta-hedging-basics-market-makers-india/) systematically locks in **sell-high, buy-low** cash flows.

| Market Regime | Implied Vol (IV) | Realised Vol (RV) | Net Gamma vs Theta | Typical Desk Bias |
| --- | --- | --- | --- | --- |
| **Calm Compression** | 14.0% | 9.5% | Negative carry (-4.5 vol pts) | Avoid unhedged long gamma |
| **Fair / Balanced** | 14.0% | 14.0% | Roughly flat *before costs* | Loses slightly after STT/slippage |
| **Shock / Event Break** | 14.0% | 22.0% | Strong positive convexity (+8 pts) | Ideal gamma-scalp window |
| **Post-Event Crush** | 21.0% → 13.0% | 15.0% | Vega loss crushes scalp profit | Exit long straddles pre-event |

```viz
type: columns
title: "Illustrative daily gross scalp P&L vs flat ₹18,000 Theta burn (₹ per move)"
prefix: "₹"
decimals: 0
highlight: ["250 pts", "350 pts"]
data:
  - ["50 pts", -16800]
  - ["100 pts", -13200]
  - ["150 pts", -7200]
  - ["200 pts", 1200]
  - ["250 pts", 12000]
  - ["350 pts", 40800]
caption: "Illustrative net P&L (Gamma gain minus ₹18,000 daily Theta, pre-costs) for a long ATM Nifty straddle book with aggregate Gamma = 0.96 delta units/pt."
source: "Goldfib Capital illustrative convexity payoff model."
```

## Measuring Realised vs Implied Volatility Honestly

Because you pay **implied volatility (IV)** upfront, profitability hinges on buying when forecast **realised volatility (RV)** exceeds IV net of hedging drag. Institutional desks rarely rely on simple close-to-close standard deviation alone, because intraday swings matter just as much as closing prints when scalping gamma.

Smart volatility desks compute at least three complementary RV estimators alongside [India VIX](/blog/india-vix-options-implied-volatility-guide/):

- **Close-to-close RV**: Standard log-return volatility—clean for overnight gaps, blind to huge intraday V-shaped reversals that settle unchanged.
- **Parkinson / Garman-Klass RV**: Incorporates high, low, open, and close prices, capturing intrabar range expansion ignored by daily closes.
- **Intraday realised variance (5-minute bars)**: Summing squared 5-minute log returns reflects the exact choppiness available to an automated delta-hedging script—provided noise from wide bid-ask bounce is filtered out.

Comparing entry IV against **historical volatility cones** across 5-day, 20-day, and 60-day horizons helps avoid paying rich crisis premiums right before markets revert to calm ranges.

## Worked Nifty Straddle Scalp: Accounting for 2026 STT Drag

Theoretical gamma-scalping tutorials look effortless until Indian transaction costs enter the ledger. Suppose an illustrative desk buys **10 lots** of a monthly ATM Nifty straddle (`750` units total, spot **24,000**, IV **14.0%**, daily Theta **-₹18,000**). Each full round-trip swing hedged with futures sells **one side in futures**—incurring **April 2026 futures-sell STT of 0.05%** (`~₹900` per 75-unit lot at 24,000), plus exchange turnover fees, GST, stamp duty, and bid-ask crossing.

```viz
type: waterfall
title: "Illustrative 5-day gamma-scalp P&L bridge (10 lots Nifty ATM straddle, ₹)"
prefix: "₹"
decimals: 0
steps:
  - ["Gross Gamma Scalps", 142000]
  - ["5-Day Theta Decay", -90000]
  - ["Vega Shift (+0.4%)", 14500]
  - ["Futures STT (0.05%)", -16200]
  - ["Slippage & Fees", -11800]
  - ["=Net Desk P&L", 0]
caption: "Illustrative high-volatility week: gross convexity easily beats Theta, yet statutory STT and slippage consume over 40% of the net theoretical spread."
source: "Goldfib Capital illustrative Indian options desk ledger."
```

::: warn Trap: Ignoring Event-Day IV Crush and Option-Sale STT
Holding a long straddle straight through an RBI MPC announcement or election tally rarely works unless realised gap size blows past the implied move. Even when closing the winning option leg, remember the **0.15% April 2026 STT on option-sale premium**—on an intrinsic ₹400 winning leg, selling deducts ₹45 per lot in STT alone before brokerage.
:::

## Quick Python Breakeven Estimator

Before opening a long-gamma book, quantify the **minimum daily Nifty move** needed purely to cover Theta *before* adding slippage or STT buffers:

    import math

    def gamma_breakeven_move(spot, annual_iv, theta_per_day, gamma_units):
        """Return rough BS daily point move and explicit Greek breakeven."""
        bs_move = spot * (annual_iv / math.sqrt(252))
        greek_move = math.sqrt(2 * abs(theta_per_day) / gamma_units)
        return round(bs_move, 1), round(greek_move, 1)

    bs_pts, exact_pts = gamma_breakeven_move(24000, 0.14, -18000, 0.96)
    print(f"BS rule-of-thumb: {bs_pts} pts | Book breakeven: {exact_pts} pts")

Comparing `exact_pts` against median intraday High–Low ranges—plus a **15–25% friction buffer**—immediately flags whether options are genuinely cheap or merely optically tempting.

## When Institutional Desks Prefer Long Gamma Over Short Carry

Systematic volatility funds hold structural **variance risk premium** exposure on the *short* side most months—collecting steady Theta while guarding tail risks. They flip selectively into **gamma-scalping long books** only during specific catalysts: multi-week volatility compression below the 15th percentile of [IV Rank](/blog/implied-volatility-rank-vs-iv-percentile/), regime shifts when dealers slide into [negative GEX](/blog/gamma-exposure-gex-dealer-hedging-india/), or cheap wing protection ahead of macro shocks.

Rather than paying full ATM Theta every morning, advanced desks also build **gamma-positive calendar or ratio structures**—financing long near-dated convexity partly by shorting richer medium-term Vega. Pair any live scalping prototype with realistic quote fills and [custom Python backtesting](/blog/custom-backtesting-engine-python-nse/) so that hidden futures-sell STT never masquerades as repeatable volatility alpha.
