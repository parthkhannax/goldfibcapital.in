---
slug: market-making-inventory-risk-order-book
title: "Market Making and Inventory Risk on Limit Order Books"
seo_title: "Market Making & Inventory Risk on Order Books"
short: "Market Making & Inventory Risk"
description: "How electronic market makers price bid-ask quotes on NSE limit order books, control inventory risk via Avellaneda-Stoikov skewing, and manage adverse selection."
cluster: options-fno
level: advanced
order: 27
date: '2026-12-23'
keywords:
  - market making inventory risk india
  - avellaneda stoikov quote skewing
  - limit order book adverse selection
  - bid ask spread decomposition nse
  - toxic order flow market maker
  - electronic liquidity provision india
answer: "Market makers continuously quote simultaneous buy (bid) and sell (ask) limit orders to earn the bid-ask spread while absorbing temporary order-flow imbalances. Their central threat is inventory risk combined with adverse selection—getting filled right before informed traders move the price. Quantitative desks control exposure using reservation-price skewing (Avellaneda-Stoikov), dynamic spread widening, and rapid delta offsets."
takeaways:
  - "Gross spread earned is not profit: market makers must subtract adverse selection loss to informed flow, inventory drift, and April 2026 statutory STT drag."
  - "Quote skewing shifts both bid and ask slightly lower when inventory turns too long—encouraging buyers to lift offers and discouraging fresh seller fills."
  - "Order-book imbalance and sudden microprice jumps warn of 'toxic' informed order flow before mid-price visibly moves."
  - "Co-located institutional desks dominate millisecond queue priority on NSE, forcing smaller automated participants onto slower structural quotes or options dispersion."
faq:
  - q: "What is adverse selection in market making?"
    a: "Adverse selection occurs when informed traders systematically lift your ask right before price rallies or hit your bid right before price drops. Unlike random retail flow, informed flow turns passive limit fills into immediate mark-to-market losses."
  - q: "How does the Avellaneda-Stoikov reservation price manage inventory?"
    a: "It shifts a market maker's internal fair value down linearly with positive inventory (and up with negative inventory), scaled by risk aversion, asset variance, and time remaining. Quotes then straddle that skewed reservation price instead of the raw mid-price."
  - q: "Can individual retail API traders profitably market-make Nifty futures?"
    a: "Rarely via high-frequency passive quoting. Retail APIs face latency disadvantages against co-located exchange servers, the 10 OPS non-registered threshold, and April 2026 futures-sell STT (0.05%) that consumes narrow 1–2 tick spreads quickly."
  - q: "How do market makers handle end-of-day inventory?"
    a: "As closing time approaches (remaining horizon T − t → 0), inventory penalty ramps sharply or desks switch from passive quoting to aggressive TWAP/VWAP flattening so overnight gap shocks cannot erase weeks of spread capture."
cta:
  heading: "Modelling order-book liquidity or quote-skewing algorithms?"
  body: "Goldfib Capital builds Python microstructure simulators, queue-priority backtests, and adverse-selection monitors for Indian derivatives desks."
  subject: "Market-making research enquiry"
sources:
  - title: "NSE India — Limit Order Book & Price-Time Priority Matching"
    url: "https://www.nseindia.com/"
  - title: "SEBI — Co-Location, Algo Trading & Market Integrity Circulars"
    url: "https://www.sebi.gov.in/"
  - title: "CFA Institute — Market Microstructure & Liquidity Provision"
    url: "https://www.cfainstitute.org/"
---

Every smooth trade on NSE feels effortless precisely because someone stands ready on the opposite side posting bids and offers across thousands of ticks. **Electronic market makers** sell immediacy—earning fractions of a tick per round-trip while wrestling continuously against two silent killers: **inventory risk** and **adverse selection**. *Educational guide; not investment advice. All spreads, quotes, and inventory numbers below are illustrative.*

## The Market Maker's Core Dilemma: Spread vs Toxic Flow

If every buyer and seller arrived randomly, collecting the bid-ask spread would look like an ATM machine. In reality, **order flow splits** between uninformed liquidity traders and fast, informed participants reacting to breaking news, macro futures ticks, or institutional sweeps.

| Flow / Risk Factor | Market Maker Impact | Classic Observable Symptom | Primary Defence |
| --- | --- | --- | --- |
| **Uninformed Retail / Two-Way Flow** | Captures full round-trip spread | Mean-reverting fill signs | Tighten quotes, maximise fill rate |
| **Adverse Selection (Toxic Flow)** | Immediate markout loss after fill | Negative 5s/30s post-fill PnL | Widen spreads, cancel stale quotes |
| **Inventory Accumulation** | Directional beta exposure builds | Skewed net long/short units | **Reservation-price skewing** |
| **Latency Arbitrage** | Stale resting quote gets sniped | Picked off during index spikes | Fast feed + volatility-scaled quotes |

```viz
type: quadrant
title: "Market-making landscape: Spread capture vs adverse-selection risk"
quadrants: ["Niche Structural Edge", "Dangerous Toxic Zone", "Co-Lo Race (Ultra-Tight)", "Avoid / Low Yield"]
x_label: "Adverse Selection / Informed Flow"
y_label: "Bid-Ask Spread Width"
points:
  - label: "Nifty ATM Futures"
    x: 0.72
    y: 0.16
  - label: "Liquid Weekly Nifty Options"
    x: 0.58
    y: 0.44
    hl: true
  - label: "Illiquid Far-OTM Stock Options"
    x: 0.76
    y: 0.86
  - label: "Quiet Large-Cap Cash Pairs"
    x: 0.30
    y: 0.38
    hl: true
  - label: "Pre-Earnings Single Stock"
    x: 0.88
    y: 0.72
caption: "Institutional desks target instruments where wide spreads compensate for toxicity, avoiding ultra-tight co-location races or toxic earnings books."
source: "Goldfib Capital market-microstructure positioning map."
```

## Quote Skewing: The Avellaneda-Stoikov Intuition

When a market maker gets hit repeatedly on the bid, accumulating unwanted **long inventory**, sitting symmetrically around the mid-price invites ruin if price slides further. **Avellaneda-Stoikov quoting** shifts the desk's internal *reservation price* away from inventory:

    def skewed_quotes(mid, inventory, gamma_risk, sigma, time_left, half_spread):
        """Compute inventory-skewed bid/ask using Avellaneda-Stoikov intuition."""
        reservation = mid - inventory * gamma_risk * (sigma ** 2) * time_left
        bid = reservation - half_spread
        ask = reservation + half_spread
        return round(reservation, 2), round(bid, 2), round(ask, 2)

    # Illustrative: long +5 lots, mid 24,000, higher inventory pushes both quotes down
    print(skewed_quotes(24000.0, +5, 0.08, 12.0, 0.5, 1.5))

Notice the elegance: **zero desperate market orders** required! Lowering the ask slightly invites impatient buyers to clear your excess long lots while simultaneously collecting half the spread, and lowering the bid stops fresh sellers from piling onto your stack.

## Order-Book Imbalance and Toxic-Flow Signals

Modern liquidity desks constantly measure **depth imbalance** (`(BidQty − AskQty) / (BidQty + AskQty)`) across the top five price levels alongside **markout curves**—tracking average profit 1 second, 10 seconds, and 60 seconds *after* each fill. If average 10-second markouts turn persistently negative, the desk knows informed flow is chewing straight through its resting quotes and widens spreads immediately.

```viz
type: line
title: "Illustrative 60-second post-fill markout: Benign vs toxic order flow (bps)"
decimals: 1
ymin: -4.0
x: ["Fill", "1s", "5s", "15s", "30s", "60s"]
series:
  - name: "Benign Flow"
    values: [1.5, 1.3, 1.2, 1.1, 1.0, 1.0]
  - name: "Toxic Flow"
    values: [1.5, -0.4, -1.6, -2.5, -3.1, -3.4]
    dashed: true
caption: "Illustrative markout curve: both fills initially earn +1.5 bps half-spread, yet toxic flow immediately pushes price adversely past breakeven."
source: "Goldfib Capital illustrative limit-order-book diagnostic."
```

::: warn Trap: Statutory Taxes Crush Tight Spreads on Non-Prop Desks
On an illustrative ₹18 lakh Nifty futures lot, **April 2026 futures-sell STT (0.05%)** equals **₹900 per sold lot**—roughly **12 index points** on a 75-unit lot! Only registered high-efficiency desks netting offsetting intraday spreads or pairing options/futures hedges survive that friction hurdle; casual passive futures scalping bleeds out strictly through tax drag.
:::

## Lessons for Directional Traders and Option Strategists

Even if you never quote two-sided markets professionally, thinking like a market maker sharpens every trade you place. First, **respect passive limit priority** rather than casually firing market orders inside thin midday books—as detailed in [execution slippage and VWAP/TWAP algos](/blog/execution-slippage-vwap-twap-algos-india/). Second, recognise that sudden widenings in bid-ask spreads right before RBI announcements or macro prints reflect rational **adverse-selection defence**, not broker glitches.

Finally, remember that **options market makers** manage *both* order-book inventory *and* portfolio Greeks simultaneously—layering [delta hedging](/blog/delta-hedging-basics-market-makers-india/) over dynamic quote skewing. When you understand why liquidity pulls back during violent moves, you stop chasing freak fills and start sizing trades around realistic book depth.
