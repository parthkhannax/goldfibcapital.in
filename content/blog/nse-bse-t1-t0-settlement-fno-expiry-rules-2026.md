---
slug: nse-bse-t1-t0-settlement-fno-expiry-rules-2026
title: "NSE & BSE T+1 vs Optional T+0 Settlement and 2026 F&O Expiry & STT Rules"
seo_title: "NSE & BSE T+1, T+0 Settlement & 2026 F&O Expiry Rules"
short: "T+1 vs T+0 & 2026 F&O Rules"
description: "Complete 2026 guide to mandatory T+1 and optional T+0 cash settlement on NSE/BSE, Tuesday Nifty vs Thursday Sensex expiries, and April 2026 STT rates."
cluster: markets
level: beginner
order: 25
date: '2026-12-23'
keywords:
  - nse bse t0 settlement stocks 2026
  - t+1 vs t+0 settlement india
  - nifty tuesday expiry rules 2026
  - sensex thursday expiry
  - stt rates april 2026 futures options
  - sebi fno expiry changes
answer: "As of December 2026, NSE and BSE run mandatory T+1 rolling settlement for cash equities alongside an optional same-day T+0 settlement cycle covering up to the top 500 stocks by market capitalisation. In derivatives, Nifty weekly and monthly expiries shifted to Tuesdays in 2025 while Sensex operates on Thursdays, and revised STT rates took effect on 1 April 2026."
takeaways:
  - "T+1 remains India's default mandatory cash-equity settlement cycle, carrying deepest institutional liquidity, securities lending, and netting efficiency."
  - "Optional T+0 settles shares and cash on the same trade date across up to the top 500 listed stocks, but runs as a separate liquidity pool without full netting against T+1."
  - "Exchange-level F&O expiry alignment places NSE Nifty weekly and monthly expiries on Tuesdays and BSE Sensex derivatives on Thursdays."
  - "From 1 April 2026, statutory STT is 0.05% on futures sales, 0.15% on options sale premium, and 0.15% of intrinsic value on exercised options."
faq:
  - q: "Is T+0 settlement mandatory for Indian stock investors in 2026?"
    a: "No. T+1 remains the mandatory default settlement cycle for all Indian cash equities. T+0 operates strictly as an optional, parallel same-day settlement cycle expanded across up to the top 500 stocks by market capitalisation for investors, brokers, and custodians who explicitly opt in."
  - q: "Why hasn't institutional volume migrated fully from T+1 to T+0?"
    a: "Global Foreign Portfolio Investors (FPIs) operate across multiple time zones (US, Europe) and rely on next-day FX conversion, securities lending, and custodian matching workflows built around T+1. Splitting orders into a separate T+0 book also risks wider bid-ask spreads and loss of intra-day cross-cycle netting."
  - q: "Which days do Nifty and Sensex F&O contracts expire in 2026?"
    a: "In 2025, NSE moved Nifty weekly and monthly derivatives expiries from Thursdays to Tuesdays, separating major index expiry days across exchanges. BSE Sensex weekly and monthly derivatives continue to operate on Thursdays (or the previous trading day if the expiry falls on an exchange holiday)."
  - q: "What is the biggest cost trap in the April 2026 STT revision for options traders?"
    a: "Letting an in-the-money (ITM) option expire unclosed triggers STT of 0.15% on its entire **intrinsic value** (not just the premium paid)—whereas selling to close just before expiry charges 0.15% only on the **option premium** received. On deeply ITM contracts, forgetting to square off can destroy profits."
cta:
  heading: "Need automated execution-cost, STT, and expiry-risk auditing?"
  body: "Goldfib Capital builds contract-note parsers, pre-trade STT and expiry calculators, and margin-efficiency tools tailored for Indian trading desks, PMS teams, and family offices."
  subject: "Settlement, F&O expiry & STT analytics enquiry"
sources:
  - title: "SEBI — Optional T+0 Settlement Framework & Derivatives Circulars"
    url: "https://www.sebi.gov.in/"
  - title: "NSE India — Settlement Cycles, F&O Contract Specs & Expiry Calendar"
    url: "https://www.nseindia.com/"
  - title: "BSE India — Derivatives Segment & Settlement Schedules"
    url: "https://www.bseindia.com/"
---

India operates one of the world's fastest capital-market settlement architectures, yet operational mistakes still cost active desks real money. Knowing how **mandatory T+1** coexists with **optional T+0** (expanded across up to the **top 500 stocks** by market cap), how **Tuesday Nifty** vs **Thursday Sensex** F&O expiries reshape weekly gamma flows, and how the **April 2026 STT rates** hit trade economics is essential hygiene for every Indian market participant.

## How Indian Market Structure Evolved Through 2026

Between 2023 and 2026, SEBI, NSE, and BSE compressed settlement risk, split single-exchange expiry congestion, and raised statutory transaction taxes on high-turnover derivatives.

```viz
type: timeline
title: "Evolution of Indian equity settlement & F&O rules (2023–2026)"
events:
  - when: "Jan 2023"
    title: "Full Mandatory T+1 Migration Completed"
    sub: "India completes phased rollout from T+2 to T+1 across all cash equities, halving clearinghouse settlement exposure."
  - when: "Mar 2024"
    title: "Optional T+0 Beta Launch (Top 25 Stocks)"
    sub: "Parallel same-day settlement launches for a select pilot basket, followed by staged SEBI expansion toward the top 500 stocks by market cap."
  - when: "2025"
    title: "Nifty F&O Expiry Shifts to Tuesday"
    sub: "NSE transitions Nifty weekly and monthly derivatives expiries from Thursday to Tuesday, while BSE Sensex retains Thursday expiries."
    hl: true
  - when: "1 Apr 2026"
    title: "Revised Derivatives STT Takes Effect"
    sub: "Statutory STT updates to 0.05% on futures sell, 0.15% on options sale premium, and 0.15% of intrinsic value on exercised options."
    hl: true
caption: "Key market-structure milestones governing settlement cycles, weekly index expiry days, and statutory derivatives taxes in 2026."
```

## Mandatory T+1 vs Optional T+0 Cash Settlement

Both settlement cycles trade live on NSE and BSE simultaneously under separate series/order books. Because a share bought in T+0 cannot automatically net against a sale placed in T+1 during the same day, **liquidity depth** remains heavily anchored in T+1—especially for institutional block orders and FPI rebalancing trades.

| Feature | Mandatory T+1 Cycle | Optional T+0 Cycle |
| --- | --- | --- |
| Status | Default & mandatory for all equities | Optional parallel cycle |
| Stock Coverage | All listed cash equities | Expanded up to top 500 stocks by market cap |
| Cash & Share Payout | Next business day (T+1) | Same day (T+0, tighter cut-off session) |
| Price Band / Liquidity | Deepest institutional order book | Separate pool; tighter depth in mid-tiers |
| FPI / Custodian Adoption | Universal (matches global FX cycles) | Selective (time-zone & funding friction) |
| Primary Benefit | Best execution & seamless cross-netting | Instant capital reuse & lower overnight risk |

For passive index trackers executing massive closing-auction trades—described in our guide to [Nifty 50 and Nifty 500 rebalancing flows](/blog/nifty-50-nifty-500-rebalancing-passive-flows/)—T+1 remains non-negotiable because domestic mutual funds and global ETFs require unified liquidity and standard custodian affirmation windows.

## The 2026 F&O Expiry Calendar: Tuesday vs Thursday

Shifting **NSE Nifty** weekly and monthly expiries to **Tuesdays** (from Thursdays) in 2025 separated India's two largest index-option liquidity hubs. **BSE Sensex** continues expiring on **Thursdays**. For traders and risk desks, this reshapes the weekly rhythm of **gamma**, **theta decay**, and **intraday hedging**:

- **Monday–Tuesday (NSE focus)**: Peak pin risk, opening-gap sensitivity, and short-dated implied volatility compression concentrate in Nifty options (read how desks monitor expected moves via [India VIX and implied volatility](/blog/india-vix-options-implied-volatility-guide/)).
- **Wednesday–Thursday (BSE focus)**: Event-hedging volume rotates into Sensex contracts, offering a staggered expiry calendar without forcing simultaneous exchange-level margin peaks on a single afternoon.
- **Holiday adjustment**: Whenever Tuesday or Thursday is an exchange holiday, expiry moves automatically to the preceding trading day.

## Revised STT Rates Effective 1 April 2026

Statutory Securities Transaction Tax (**STT**) is charged directly on contract notes regardless of whether a trade profits or loses. Effective **1 April 2026**, equity derivatives STT stands at:

```viz
type: bars
title: "Statutory STT rates on Indian equity derivatives (effective 1 April 2026, in bps)"
unit: " bps"
label_width: 220
highlight: ["Options Sale (on premium)", "Options Exercised (intrinsic)"]
data:
  - ["Futures Sell (on turnover)", 5, "0.05%"]
  - ["Options Sale (on premium)", 15, "0.15%"]
  - ["Options Exercised (intrinsic)", 15, "0.15%"]
caption: "1 bp = 0.01%. Note the base difference: futures charge 0.05% on total notional value, while options charge 0.15% on premium (or intrinsic value if exercised)."
source: "Statutory Indian STT schedule effective 1 April 2026."
```

::: example Illustrative 2026 STT Cost Comparison on Nifty Trades
Assume **Nifty spot = 24,000**, notional contract size = **₹18,00,000** (illustrative lot value for math clarity):
- **Selling 1 Nifty Futures contract**: `₹18,00,000 × 0.05% = ₹900` STT on the sell leg alone (plus brokerage, exchange fees, GST, and stamp duty on buy).
- **Selling 1 Nifty Option at ₹120 premium**: Premium value = `75 × ₹120 = ₹9,000`. STT = `₹9,000 × 0.15% = ₹13.50`.
- **Exercising a deep ITM Call (500 pts ITM) at expiry**: Intrinsic value = `75 × ₹500 = ₹37,500`. STT = `₹37,500 × 0.15% = ₹56.25`—and crucially, if the option expired only **10 points ITM** with a larger multi-lot institutional notional (say 100 lots = ₹1.8 crore equivalent intrinsic swing), intrinsic-value STT applies to the **entire intrinsic payoff**, turning marginal expiry fills negative.
:::

::: warn Two Operational Mistakes to Eliminate Immediately
1. **Unclosed ITM long options at expiry**: Forcing physical/cash exercise hits STT on the full **intrinsic value**, which historically shocks desks accustomed to small premium-based STT charges. Set automated RMS alerts 30–60 minutes before expiry close on both Tuesdays (Nifty) and Thursdays (Sensex).
2. **Splitting large cash orders blindly into T+0**: Without verifying live T+0 depth, an urgent exit can suffer wider slippage than waiting one day for T+1 settlement—especially outside the top 50 mega-cap stocks.
:::

## Operational Checklist for Active Desks and Family Offices

Because settlement rules, expiry schedules, and tax levies interact directly with order routing and post-trade reconciliation, institutional compliance desks enforce a short pre-trade and expiry-day routine across every equity and F&O account:

- **Confirm series flag before routing cash orders**: Verify broker APIs and OMS defaults point explicitly to the T+1 rolling series unless the treasury team deliberately opts into T+0 for same-day cash reuse inside a liquid top-tier stock.
- **Re-map expiry calendars across venues**: Ensure automated roll rules, risk-limit resets, and calendar-spread scripts distinguish **NSE Tuesday expiries** (Nifty) from **BSE Thursday expiries** (Sensex) and automatically pull forward when exchange holidays intervene.
- **Audit full round-trip contract notes**: Reconcile not just brokerage, but **April 2026 STT**, exchange transaction charges, SEBI turnover fees, GST, and stamp duty—especially for high-turnover intraday or delta-hedging portfolios where statutory levies often dwarf broker commissions.
- **Pre-fund peak expiry margins**: Clearing corporations enforce tighter extreme-loss and physical-settlement margins on single-stock F&O contracts entering expiry week, preventing last-minute margin-penalty debits.
- **Track T+0 cut-off timestamps and corporate actions**: Same-day settlement runs on compressed intraday matching windows, and securities undergoing record-date actions (dividends, splits, bonuses) require explicit verification across T+0 and T+1 ex-dates so entitlement tracking never falls out of sync.
- **Keep contract-multiplier and freeze-quantity tables current**: Both NSE and BSE periodically revise F&O lot sizes and order freeze limits, so risk engines should pull live exchange contract master files rather than hardcoding static notional multipliers.

Whether you run discretionary equity portfolios, institutional derivatives hedges, or systematic strategies tracking [SPAN and VaR margin efficiency](/blog/derivative-margin-optimization-span-var/) and [FII vs DII liquidity flows](/blog/fii-vs-dii-liquidity-flow-dynamics/), baking exact **T+1/T+0 liquidity checks**, **Tuesday/Thursday expiry calendars**, and **April 2026 STT** directly into pre-trade models eliminates hidden drag before the first order reaches the exchange.
