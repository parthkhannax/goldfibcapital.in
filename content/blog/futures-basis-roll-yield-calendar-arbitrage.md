---
slug: futures-basis-roll-yield-calendar-arbitrage
title: Futures Basis, Roll Yield, and Calendar Spread Arbitrage on NSE
seo_title: Futures Basis, Roll Yield & Calendar Arbitrage on NSE
short: Futures Basis & Calendar Arbitrage
description: Understand NSE futures cost-of-carry basis, monthly roll yields, dividend impacts, and Apr 2026 STT friction in cash-futures and calendar arbitrage.
cluster: options-fno
level: intermediate
order: 29
date: '2026-12-23'
keywords:
- nse futures basis roll yield
- calendar spread arbitrage india
- cash futures arbitrage stt 2026
- cost of carry formula nse futures
- nifty rollover percentage analysis
- futures premium discount dividend india
answer: Futures basis measures the gap between a futures contract price and the underlying spot price, driven primarily by funding rates (cost of carry) minus expected dividends until expiry. On NSE, institutional desks monitor annualized basis and monthly roll yields to execute cash-futures arbitrage or calendar spreads—adjusting carefully for April 2026 futures sell STT of 0.05%.
takeaways:
- Fair-value futures equal Spot compounded at the risk-free funding rate over days to expiry, minus the present value of expected dividends.
- Positive annualized basis signals contango (normal in India due to ~6–7% rupee funding rates); negative basis (backwardation) reflects heavy dividends or short positioning.
- Arbitrage funds capture the roll yield between spot and near-month futures, treating the spread like a liquid short-term fixed-income return.
- Under April 2026 STT (0.05% on futures sales), gross annualized basis must clear both funding costs and statutory round-trip friction to stay profitable.
faq:
- q: Why do Nifty futures usually trade at a premium to spot?
  a: Holding physical Nifty stocks ties up capital that could otherwise earn short-term rupee interest rates (typically T-bill or MIBOR rates). Buying futures requires only margin collateral while the trader keeps surplus cash earning interest. The futures premium compensates for that financing advantage minus any expected dividends going ex-date before expiry.
- q: What causes NSE stock futures to trade at a discount (backwardation)?
  a: "Deep backwardation happens primarily for two reasons: large upcoming dividends going ex-date before contract expiry, or aggressive institutional shorting and hedging demand pushing futures below fair value when stock-lending liquidity is tight."
- q: How does April 2026 STT affect cash-futures arbitrage returns?
  a: With futures sell STT at 0.05% of turnover (₹500 per ₹10 lakh notional), every monthly rollover absorbs 5 bps on the sell leg before adding brokerage, stamp duty, exchange fees, and impact cost. Arbitrage desks demand wider annualized basis spreads before deploying capital compared to earlier lower-STT regimes.
cta:
  heading: Analyzing derivatives basis and roll-yield opportunities?
  body: Goldfib Capital models NSE cost-of-carry curves, dividend-adjusted fair values, and net-of-STT arbitrage execution for treasuries, AIFs, and active desks.
  subject: Futures basis & arbitrage enquiry
sources:
- title: NSE India — Equity Futures Contract Specifications & Rollover Data
  url: https://www.nseindia.com
- title: CFA Institute — Pricing and Valuation of Forward Commitments
  url: https://www.cfainstitute.org
- title: SEBI — Mutual Fund Arbitrage & Derivatives Position Limits
  url: https://www.sebi.gov.in
---

Every NSE trader sees the gap between Nifty spot and the near-month futures price, yet few dissect what that spread actually prices. Known as the **futures basis**, this gap embeds India's short-term rupee interest rate, upcoming corporate dividends, institutional positioning pressure, and statutory friction. Institutional arbitrage desks translate basis spreads into annualized roll yields—turning equity derivatives into a disciplined cash-management instrument.

## Cost-of-Carry Math Behind NSE Futures Basis

Under no-arbitrage pricing, buying spot equities and holding them until expiry must yield the same economic outcome as buying futures and parking excess cash in risk-free treasury bills. Expressed continuously:

    F_fair = S × e^((r − q) × T) − PV(Dividends)

Here `S` is spot price, `r` is the annualized rupee risk-free/funding rate, `q` is continuous dividend yield (or subtract discrete rupee dividends going ex-date before expiry), and `T` is calendar days to expiry divided by 365. When actual futures (`F_mkt`) exceed `F_fair`, cash-and-carry arbitrageurs buy spot and sell futures; when `F_mkt` falls well below `F_fair`, reverse arbitrage becomes attractive if stock lending allows.

```viz
type: waterfall
title: "Illustrative Nifty futures basis decomposition (points, 30 days to expiry)"
unit: " pts"
steps:
  - ["Spot Nifty (Ref)", 24000]
  - ["+30d Funding (~6.8%)", 134]
  - ["-Expected Divs", -18]
  - ["+Demand Squeeze", 24]
  - ["=Near Futures Price", 24140]
caption: "Illustrative bridge on a 24,000 Nifty spot level with 30 days to expiry showing how funding carry, dividends, and positioning combine into a +140 pt futures premium."
```

Notice how even a temporary spike in institutional long demand adds 24 basis-equivalent points above theoretical fair value—pushing annualized basis sharply above short-term T-bill yields and attracting arbitrage capital.

## Annualized Roll Yield and Calendar Spread Mechanics

Comparing a 30-day spread of ₹140 against a 60-day spread of ₹265 tells traders nothing unless normalized to an annualized percentage. Roll yield measures the implied return earned by shorting the richer expiry and rolling into the next contract once convergence eliminates the spread.

| Strategy Leg | Cash Flow / Exposure | Main Return Driver | Key Execution Risk |
| :--- | :--- | :--- | :--- |
| Cash-Futures Arb | Long Spot + Short Near Future | Positive annualized basis | STT, slippage, basis widening intraday |
| Near-to-Next Calendar | Short Near + Long Next Future | Roll-yield term slope | Unexpected dividend or squeeze |
| Reverse Arb | Short Spot (SLB) + Long Future | Deep futures discount | Recall risk & SLB borrowing fees |

For single-stock dividend adjustments inside options and futures, read our companion guide on [dividend pricing in NSE options and futures](/blog/dividend-pricing-options-futures-nse/).

## Computing Net-of-STT Arbitrage Spreads in Python

Gross annualized basis frequently seduces newcomers who forget statutory costs on monthly rolls. Under the **April 2026 STT schedule**, selling equity futures incurs **0.05%** STT on notional turnover (₹500 per ₹10 lakh leg), alongside exchange fees, SEBI turnover charges, stamp duty, and bid-ask slippage.

    def annualized_basis_net(spot, fut, days, sell_stt=0.0005, other_cost=0.0003):
        """Illustrative net-of-friction annualized futures carry."""
        gross_spread = (fut - spot) / spot
        # Subtract one-way sell STT (0.05% Apr 2026) plus other round-trip costs
        net_spread = gross_spread - sell_stt - other_cost
        ann_net = net_spread * (365.0 / days) * 100.0
        return round(gross_spread * (365.0 / days) * 100.0, 2), round(ann_net, 2)

    print(annualized_basis_net(24000, 24140, 30))  # Illustrative (7.10% gross, 6.12% net)

That 8-basis-point monthly friction (`0.05%` STT + `0.03%` illustrative charges) drags annualized returns down by nearly **1.0% per year** on 30-day rolls! Running this check automatically prevents desks from locking up capital whenever net basis falls below liquid treasury yields.

```viz
type: line
title: "Illustrative Nifty near-month annualized basis: Gross vs Net of friction (%)"
x: ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"]
ymin: 3
unit: "%"
decimals: 1
series:
  - name: "Gross Basis"
    values: [7.6, 8.2, 6.9, 6.1, 7.4, 8.8, 7.2, 6.5]
  - name: "Net of STT+Fees"
    values: [6.6, 7.2, 5.9, 5.1, 6.4, 7.8, 6.2, 5.5]
    dashed: true
caption: "Illustrative 8-week series comparing gross annualized Nifty roll basis against net yield after April 2026 futures sell STT (0.05%) and illustrative execution charges."
```

::: warn Watch expiry-week liquidity traps
Calendar spreads widen sharply in the final two sessions before monthly expiry as leveraged traders scramble to roll positions. Always stagger rollover execution across multiple VWAP windows or verify bid-ask depth before sending large lots, and cross-check slippage assumptions inside your [custom Python backtesting engine for NSE](/blog/custom-backtesting-engine-python-nse/).
:::

## How Institutional Desks Read Basis as a Sentiment Gauge

Beyond pure arbitrage, tracking futures basis helps directional and options traders diagnose crowd positioning. Sustained expansion in annualized basis well above 1-month MIBOR suggests aggressive leveraged buying; conversely, abrupt collapse toward zero or negative territory—after stripping out scheduled dividends—warns of institutional hedging pressure or heavy short buildup. Pairing basis curves with [implied volatility rank and percentile](/blog/implied-volatility-rank-vs-iv-percentile/) gives desks a clean two-dimensional readout of both funding stress and fear across NSE derivatives.

## Execution Playbook for Monthly Arbitrage Rollovers

Capturing basis spread cleanly on paper is straightforward; protecting it during live NSE expiry weeks demands disciplined execution mechanics. Arbitrage funds and proprietary desks typically begin evaluating roll spreads five to seven trading sessions before monthly expiry rather than waiting for the chaotic final afternoon.

- **Split large orders across VWAP windows**: Dropping 50+ Nifty or bank futures lots simultaneously crosses bid-ask spreads unnecessarily and erases 4 to 8 basis points of net annualized yield in instant impact cost.
- **Track margin utilization alongside return on capital**: Cash-futures spreads look attractive on gross notional, yet exchange initial margins and mark-to-market cash buffers dictate *true* return on equity (ROE)—especially during sharp single-day index rallies when short futures require intraday cash top-ups.
- **Monitor near-month liquidity rotation**: On rollover day, watch when open interest and order-book depth migrate cleanly into next month; switching early avoids thin late-session quotes where wide spreads distort calendar pricing.

Systematizing these checks alongside real-time April 2026 STT accounting keeps annualized carry calculations grounded in achievable post-cost returns rather than theoretical mid-market prints. For institutional treasuries comparing arbitrage funds against liquid treasury bills, tracking *realized* monthly roll capture over trailing twelve months reveals far more than any single expiry snapshot—highlighting both execution discipline and how efficiently cash collateral works during quiet versus volatile index phases.
