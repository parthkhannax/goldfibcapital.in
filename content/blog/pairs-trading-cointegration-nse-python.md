---
slug: pairs-trading-cointegration-nse-python
title: "Pairs Trading and Cointegration on NSE Stocks in Python"
seo_title: "Pairs Trading & Cointegration on NSE in Python"
short: "Pairs Trading & Cointegration"
description: "Build a statistically rigorous NSE pairs-trading pipeline in Python using Engle-Granger cointegration, hedge-ratio estimation, z-score bands, and 2026 STT."
cluster: options-fno
level: advanced
order: 23
date: '2026-12-23'
keywords:
  - pairs trading python nse india
  - cointegration engle granger stocks
  - z score mean reversion trading
  - statsmodels coint hedge ratio
  - stock futures pairs trading stt 2026
  - half life ornstein uhlenbeck
answer: "Pairs trading takes offsetting long and short positions in two economically linked NSE stocks—typically via stock futures—when their cointegrated price spread diverges past a historical z-score threshold. Unlike simple correlation, Engle-Granger cointegration tests whether the spread itself stays stationary over time, allowing systematic entry and exit while accounting for April 2026 futures-sell STT of 0.05% and lot-size rounding."
takeaways:
  - "Correlation measures short-term co-movement in returns, not whether two stock prices stay tethered; cointegration tests stationarity of the price spread itself."
  - "Using dynamic OLS hedge ratios and computing half-life via an Ornstein-Uhlenbeck fit filters out sluggish spreads that tie up margin for months."
  - "NSE pairs must trade in matched integer stock-futures lot multiples—imperfect rupee neutrality injects unwanted single-stock or sector beta risk."
  - "High-turnover z-score switching loses edge rapidly once April 2026 futures-sell STT (0.05%), bid-ask crossing, and roll slippage are deducted."
faq:
  - q: "Why is cointegration preferred over correlation for pairs trading?"
    a: "Two stocks can exhibit 0.90 daily return correlation while steadily drifting apart over six months due to earnings divergence. Cointegration directly tests whether a linear combination of their log prices reverts reliably around a stable long-run equilibrium."
  - q: "How do I short one leg of a pair on NSE?"
    a: "Institutional and retail desks execute both legs using NSE single-stock futures rather than cash shares, eliminating intraday short-selling restrictions and Securities Lending & Borrowing (SLB) friction—though both legs must belong to the F&O universe and avoid the MWPL 95% ban list."
  - q: "What z-score thresholds are typical for systematic pairs?"
    a: "Common research baselines enter at ±2.0 standard deviations, exit at 0.0 (mean) or ±0.5, and impose a structural stop-loss at ±3.5 to ±4.0 standard deviations to cap regime-break losses when fundamental divergence breaks the pair."
  - q: "Should hedge ratios be computed on raw prices or log prices?"
    a: "Log prices are standard because regression residuals map cleanly to percentage-return spreads and compound consistently over multi-year histories. Ensure splits, bonuses, and large special dividends are fully adjusted before running tests."
cta:
  heading: "Researching cointegrated equity pairs on NSE?"
  body: "Goldfib Capital builds clean corporate-action-adjusted Python pipelines for Engle-Granger testing, Kalman-filter hedge ratios, and cost-aware futures backtests."
  subject: "Pairs-trading pipeline enquiry"
sources:
  - title: "Statsmodels Documentation — Cointegration & Unit Root Tests (coint / adfuller)"
    url: "https://www.statsmodels.org/stable/tsa.html"
  - title: "NSE India — Single-Stock Futures List & Lot Sizes"
    url: "https://www.nseindia.com/products-services/equity-derivatives"
  - title: "Python Documentation — Scientific & Numeric Workflows"
    url: "https://docs.python.org/3/"
---

**Pairs trading** is one of the cleanest entry points into market-neutral quantitative finance: buy the temporarily lagging stock, short the temporarily stretched peer, and harvest convergence while staying insulated from broad Nifty swings. Yet naive correlation-based pairs fail brutally during earnings regime shifts. **Cointegration testing** separates genuine equilibrium spreads from dangerous drifts. *Educational guide; not investment advice. All spreads, z-scores, and metrics below are illustrative.*

## Correlation vs Cointegration: Choosing Pairs That Actually Revert

Two Indian banks can post **+0.85 return correlation** for years simply because both react to RBI rate moves—yet one franchise quietly gains deposit share while the other suffers asset-quality erosion. Shorting the winner against the loser on return correlation alone creates a slow bleed rather than mean reversion.

**Cointegration** asks a stricter question: does a stationary linear combination `Spread = log(Y) − β × log(X)` stay bounded around a stable mean? Analysts test candidate NSE sector peers (e.g., private banks, IT exporters, oil refiners, cement majors) using the **Engle-Granger two-step test** or **Johansen test** inside `statsmodels`, filtering for ADF p-values below **0.05** alongside a sensible **economic rationale** and **short half-life**.

| Diagnostic Metric | Weak / Spurious Pair | Institutional Candidate | Why It Matters |
| --- | --- | --- | --- |
| **ADF Test p-value** | > 0.10 | **< 0.05** (ideally < 0.01) | Rejects random-walk spread drift |
| **Economic Link** | Unrelated sectors | Same industry, macro drivers | Cuts false-positive mining |
| **Half-Life of Reversion** | > 60 trading days | **5 to 25 trading days** | Matches monthly futures roll cycle |
| **Hurst Exponent** | ≥ 0.50 (trending) | **< 0.40** (mean-reverting) | Confirms anti-persistent spread |

```viz
type: line
title: "Illustrative cointegrated spread z-score with ±2σ entry and ±3.5σ stop bands"
decimals: 1
ymin: -4.0
x: ["D1", "D10", "D20", "D30", "D40", "D50", "D60", "D70", "D80"]
series:
  - name: "Z-Score"
    values: [0.3, 1.4, 2.3, 1.1, -0.2, -1.7, -2.5, -0.8, 0.1]
  - name: "+2σ Entry"
    values: [2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0]
    dashed: true
  - name: "-2σ Entry"
    values: [-2.0, -2.0, -2.0, -2.0, -2.0, -2.0, -2.0, -2.0, -2.0]
    dashed: true
caption: "Illustrative rolling z-score oscillating between ±2σ entry thresholds and reverting cleanly toward equilibrium mean 0.0."
source: "Goldfib Capital illustrative statistical-arbitrage chart."
```

## Working Python Cointegration & Half-Life Pipeline

Rather than peeking across the entire sample—a classic [look-ahead bias trap](/blog/survivorship-bias-lookahead-bias-nse-data/)—desks fit the hedge ratio `β` strictly on a **training window** (such as 252 trading days) and trade the resulting spread out-of-sample.

    import numpy as np
    import statsmodels.api as sm
    from statsmodels.tsa.stattools import coint

    def analyse_pair(log_y, log_x):
        """Run Engle-Granger test, OLS hedge ratio, and OU half-life."""
        _, pvalue, _ = coint(log_y, log_x)
        x_const = sm.add_constant(log_x)
        model = sm.OLS(log_y, x_const).fit()
        beta = model.params[1]
        spread = log_y - (model.params[0] + beta * log_x)
        # Ornstein-Uhlenbeck half-life approximation
        lag = spread.shift(1).dropna()
        delta = spread.diff().dropna()
        lam = sm.OLS(delta, sm.add_constant(lag)).fit().params[1]
        half_life = -np.log(2) / lam if lam < 0 else np.inf
        return round(pvalue, 4), round(beta, 3), round(half_life, 1)

On a 50-stock F&O sector screen, testing all `1,225` pairs invites **multiple-testing bias**—at a 5% p-value threshold, ~61 random unrelated pairs look cointegrated purely by luck! Always apply **Benjamini-Hochberg false-discovery control** and verify fundamental business overlap before accepting any pair.

## Indian Execution Realities: Lot Rounding, F&O Bans, and 2026 STT

Academic papers assume infinitely divisible cash shorting at zero tax. Live Indian pairs trading runs almost exclusively on **single-stock futures**, introducing three practical constraints:

1. **Discrete futures lot rounding**: If stock Y's lot notional is ₹8.5 lakh and stock X's lot notional is ₹6.2 lakh, matching an exact `β = 1.05` hedge ratio leaves residual unhedged rupees—requiring multi-lot scaling (`3 lots vs 4 lots`) just to reduce beta drift.
2. **Turnover drag under April 2026 STT**: Opening and closing a paired round-trip sells *one* futures leg on entry and *one* on exit, incurring **0.05% futures-sell STT on each leg** (`~₹1,000` combined STT on a ₹10 lakh-per-side illustrative pair, before brokerage, GST, stamp duty, and two bid-ask spreads!).
3. **Corporate actions and F&O ban risk**: If either stock crosses **95% MWPL** into the F&O ban list, desks cannot open fresh paired entries—or add to hedges during squeezes.

```viz
type: bars
title: "Illustrative round-trip cost drag on a ₹20L notional pair (₹10L/leg, bps)"
unit: " bps"
decimals: 1
label_width: 210
highlight: ["Total Round-Trip Friction"]
data:
  - ["Futures-Sell STT (0.05% × 2 legs)", 5.0]
  - ["Bid-Ask Spread (4 leg crossings)", 12.0]
  - ["Exchange Fees, GST & Stamp", 2.8]
  - ["Brokerage & Roll Drag (Est.)", 3.2]
  - ["Total Round-Trip Friction", 23.0, "per pair trade"]
caption: "Illustrative friction budget on a ₹10L long / ₹10L short stock-futures pair: total cost consumes ~23 bps of combined notional before a single rupee of alpha."
source: "Goldfib Capital illustrative NSE execution cost model."
```

::: warn Trap: Holding Through Fundamental Regime Breaks
The biggest threat to any pairs portfolio is **mean-reversion ruin**—adding to a widening `-3.5σ` spread right after one company announces a surprise fraud allegation, merger swap ratio, or guidance cut. Never trade pairs blind to news calendars, and automate hard z-score stops plus event blackouts around quarterly earnings.
:::

## Scaling From One Pair to a Portfolio

Real statistical-arbitrage desks never bet the house on a single bank pair. They spread risk across **10–25 uncorrelated sector pairs** with [volatility-targeted sizing](/blog/position-sizing-kelly-criterion-volatility-targeting/), dynamic **Kalman-filter hedge ratios** that adapt gradually to shifting betas, and strict [limits on statistical arbitrage in India](/blog/statistical-arbitrage-indian-equities-limits/). Pair clean Python signal tests with a realistic [custom NSE backtesting engine](/blog/custom-backtesting-engine-python-nse/) that models exact historical lot sizes and monthly expiry rolls before putting real margin to work.
