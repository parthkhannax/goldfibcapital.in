---
slug: corporate-action-split-bonus-price-adjuster
title: "Adjusting Indian Equity Prices for Splits, Bonuses, Rights, and Demergers in SQL and Python"
seo_title: "Indian Equity Split, Bonus & Demerger Price Adjuster"
short: "Adjust Indian prices for corporate actions"
description: "Compute exact backward-adjusted Indian stock prices and volumes for splits, bonuses, rights issues, and demergers in SQL and Python."
cluster: automation
level: intermediate
order: 35
date: '2026-12-23'
keywords: [corporate action price adjustment python, split bonus adjustment sql, indian demerger cost ratio adjustment, rights issue adjustment factor india, adjusted ohlcv nse bse, backtest data survivorship bias india]
answer: "Adjusting Indian equity prices accurately stores unadjusted raw OHLCV series separately from a cumulative corporate-action factor table, applying backward multiplicative adjustments on each ex-date. Splits, bonuses, rights issues, and NCLT-approved demergers each follow distinct exchange adjustment formulas so backtests, per-share EPS histories, and long-term return charts remain mathematically continuous."
takeaways:
  - "Never overwrite raw exchange OHLCV prices; keep `raw_price` immutable and compute `adj_price = raw_price * cum_factor` dynamically or in a versioned view."
  - "Adjust volumes by dividing by the same price factor (`adj_vol = raw_vol / cum_factor`) so historical turnover (`price * volume`) stays invariant."
  - "Rights issues require the Theoretical Ex-Rights Price (TERP) using the prior cum-rights closing price—ignoring this creates fake drawdowns in backtests."
  - "Indian demergers cannot be derived from face-value ratios alone; capture the official exchange cost-of-acquisition ratio filed post-record date."
faq:
  - q: "Should historical prices be adjusted backward or forward?"
    a: "Research charts and factor backtests almost universally adjust *backward* (keeping today's live market price equal to its real quoted value and scaling older history downward). Portfolio accounting and tax ledgers, by contrast, must preserve actual unadjusted execution prices and adjust *share quantities* forward on the ex-date."
  - q: "How do you adjust prices for a combined bonus-plus-split on the same ex-date?"
    a: "Compute each factor independently and multiply them together: if a stock splits 10-to-2 (`5:1`) and issues a `1:1` bonus simultaneously, the total share multiplier is `5 * 2 = 10`, so historical prices multiply by `0.10` and historical volumes multiply by `10`."
  - q: "How should Indian demergers like Reliance–Jio Financial or ITC–ITC Hotels be adjusted?"
    a: "Use the NSE/BSE special pre-open price discovery on ex-date to compute `factor = ex_date_discovered_price / prev_cum_demerger_close`, and separately log the company's Income-tax Act Section 49(2C)/(2D) cost-of-acquisition apportionment percentages for tax-lot accounting."
  - q: "Should ordinary dividends be adjusted in price series?"
    a: "Maintain *two* adjusted series: a **Capital-Action-Adjusted** series (splits, bonuses, rights, demergers—used for P/E, EPS, and charting) and a **Total-Return-Adjusted** series (additionally including ordinary and special dividends—used for performance benchmarking)."
cta:
  heading: "Broken charts or fake backtest drawdowns on NSE data?"
  body: "Goldfib Capital builds clean, corporate-action-adjusted price databases, tax-lot engines, and research warehouses for Indian equity teams."
  subject: "Corporate action price adjuster enquiry"
sources:
  - title: "NSE India — Corporate Actions Disclosures"
    url: "https://www.nseindia.com/companies-listing/corporate-filings-actions"
  - title: "BSE India — Corporate Actions Database"
    url: "https://www.bseindia.com/corporates/corporate_act.aspx"
  - title: "PostgreSQL Documentation — Aggregate & Window Functions"
    url: "https://www.postgresql.org/docs/current/tutorial-window.html"
---

A single unadjusted `1:1` bonus or `10:2` stock split silently injects an artificial **-50% or -80% overnight crash** into your momentum signals, volatility estimates, moving averages, and historical EPS tables. Across 10 years of NSE and BSE history, hundreds of corporate actions make raw exchange bhavcopies unusable for quantitative research without a rigorous **backward price adjuster**.

For the operational handling of corporate payouts and demerger entitlements inside live fund books, read our companion guide on [automating corporate actions, demergers, and dividends](/blog/corporate-actions-automation-demergers-dividends/).

## Corporate action adjustment formulas

Every corporate action creates a dimensionless **price adjustment multiplier `f` (< 1 for dilutive actions)** applied strictly to all dates *prior to* the `ex_date`.

| Action type | Example | Formula for factor `f` (applied to dates `< ex_date`) | Volume adjustment |
|---|---|---|---|
| Stock Split | FV ₹10 → FV ₹2 (`5:1`) | `new_fv / old_fv` = `2 / 10` = `0.20` | `raw_vol / f` (`×5`) |
| Bonus Issue | `1:1` (1 new per 1 held) | `old_shares / (old_shares + bonus_shares)` = `1 / 2` = `0.50` | `raw_vol / f` (`×2`) |
| Rights Issue | `1:4` at ₹200 (prior close `P=₹400`) | `TERP / P`, where `TERP = (4×400 + 1×200) / 5 = ₹360` → `0.90` | Unchanged or `TERP`-scaled |
| Special Dividend (`>5%` mcap) | `₹80` dividend on `₹800` stock | `(P_prev - Div) / P_prev` = `720 / 800` = `0.90` | Unchanged |
| Demerger (Spin-off) | Parent ex-date price discovery `P_ex` | `P_ex / P_prev` (or `1 - spin_ratio` via cost basis note) | Unchanged |

```viz
type: timeline
title: "Key dates around an Indian corporate action"
events:
  - when: "Board Meeting"
    title: "Announcement date"
    sub: "Ratio declared (e.g., 1:1 bonus). Log event as PENDING; never adjust live prices yet."
  - when: "T - 1 Close"
    title: "Cum-date closing price"
    sub: "Capture final cum-action close (P_prev) required for Rights TERP, special dividend, and demerger ratios."
    hl: true
  - when: "Ex-Date (T)"
    title: "Price & series adjustment flips"
    sub: "Under T+1 settlement, ex-date equals record date. Compute factor f and re-index all dates < ex_date."
    hl: true
  - when: "T + 1 to T + 30"
    title: "Cost-of-acquisition filing"
    sub: "For demergers, ingest the official tax apportionment notice (e.g., 68.5% / 31.5%) into tax-lot tables."
caption: "Aligning factor calculation strictly to ex-date ensures both live execution pricing and historical charts remain coherent."
```

## Computing cumulative adjustment factors cleanly in Python

Because multiple actions compound multiplicatively over time (a stock might issue a `1:1` bonus in 2019, split `5:1` in 2022, and run a `1:5` rights issue in 2025), compute a **reverse cumulative product** starting from the most recent `ex_date` backwards.

    import pandas as pd

    def build_adjusted_ohlcv(prices: pd.DataFrame, actions: pd.DataFrame) -> pd.DataFrame:
        # prices: trade_date, open, high, low, close, volume (sorted ascending)
        # actions: ex_date, factor (e.g. 0.5 for 1:1 bonus)
        merged = prices.sort_values("trade_date").copy()
        act_by_date = (
            actions.groupby("ex_date")["factor"].prod().reset_index()
            .rename(columns={"ex_date": "trade_date"})
        )
        merged = merged.merge(act_by_date, on="trade_date", how="left")
        merged["factor"] = merged["factor"].fillna(1.0)

        # Multiply all future ex-date factors onto every earlier bar (exclusive of same-day bar)
        rev_cum = merged["factor"].iloc[::-1].cumprod().iloc[::-1]
        merged["cum_adj_factor"] = rev_cum.shift(-1).fillna(1.0)

        for col in ("open", "high", "low", "close"):
            merged[f"adj_{col}"] = (merged[col] * merged["cum_adj_factor"]).round(4)
        merged["adj_volume"] = (merged["volume"] / merged["cum_adj_factor"]).round(0)
        return merged

Notice `rev_cum.shift(-1).fillna(1.0)`—the critical line that ensures a `1:1` bonus taking effect *on* Tuesday multiplies **Monday and earlier** by `0.5`, leaving Tuesday's actual traded price completely untouched.

## Verifying continuity after every corporate action

Automated adjustment bugs are easy to catch right on `ex_date` because an error creates an absurd jump compared to market reality.

```viz
type: columns
title: "Illustrative: single-day return jump before vs after factor adjustment (1:1 bonus + 10:2 split)"
unit: "%"
data:
  - ["Raw close jump", -90]
  - ["Adjusted close jump", 2]
  - ["Raw volume jump", 880]
  - ["Adjusted volume jump", -12]
highlight: ["Adjusted close jump", "Adjusted volume jump"]
caption: "Illustrative check on an ex-date combining a 1:1 bonus and 5:1 split. Proper factors collapse artificial -90% crashes back into ordinary daily noise."
```

::: warn Watch ISIN changes during face-value splits and demergers
On Indian exchanges, **stock splits assign a brand-new ISIN** (for example, changing the face-value code inside the 12-character identifier). If your price table keys purely on `isin` instead of linking historical ISINs through a `security_id` master table, your time series silently splits into two disconnected stocks right on the ex-date!
:::

## Handling SQL queries, total returns, and survivorship bias

Storing unadjusted daily OHLCV in one table (`raw_eod_prices`) and individual events in another (`corporate_actions`) lets SQL serve *both* price-adjusted and total-return series dynamically without duplicating gigabytes of historical ticks whenever a company declares a split.

Maintain two separate cumulative multipliers inside a nightly materialised view keyed by `(security_id, trade_date)`: `capital_factor` (splits, bonuses, rights, demergers—used for technical indicators, charting, and per-share EPS consistency) and `total_return_factor` (additionally compounding ordinary and special dividends assuming ex-date reinvestment). For institutional factor backtests, also persist delisted tickers, merged entities, and historical NSE/BSE trading symbols inside the same `security_id` master table. Dropping delisted or merged Indian stocks quietly inflates simulated small-cap CAGR by 1.5%–3% per year (illustrative survivorship bias).

## Operational verification and reconciliation checklist

Before publishing an adjusted price bar to research models or risk systems, execute three automated post-close checks on every corporate-action `ex_date`. First, verify that **market capitalisation remains continuous** across the boundary: `raw_close * total_shares` on `T-1` should align closely with `T` unless a demerger explicitly carved out subsidiary value. Second, verify that **daily traded rupee turnover** (`raw_close * raw_volume`) matches `adj_close * adj_volume` within rounding precision. Third, cross-check `ex_date` factor calculations against official NSE/BSE corporate-action adjustment notices for all active F&O underlyings, where clearing corporations publish exact lot-size and strike adjustment factors automatically.

Store a `security_identifier_history` table mapping old and new ISINs to one persistent internal `security_id`. Run an overnight sanity check flagging any corporate-action `ex_date` where `ABS(adj_close / prev_adj_close - 1) > 15%`. Combine clean adjusted prices with our [quarterly shareholding diff tracker](/blog/automated-shareholding-pattern-diff-tracker/) and [shadow NAV SQL schema](/blog/shadow-nav-reconciliation-sql-schema/) for a unified research-and-operations data core.
