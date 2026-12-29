---
slug: circuit-breakers-price-bands-nse-bse-rules
title: 'Circuit Breakers and Price Bands on NSE & BSE: Trading Rules Guide'
seo_title: 'NSE & BSE Circuit Breakers and Price Bands Guide'
short: NSE & BSE Circuit Breaker Rules
description: 'How SEBI’s market-wide circuit breakers (10%, 15%, 20%) and stock-specific price bands work on NSE and BSE to halt panic selling and limit volatility.'
cluster: markets
level: beginner
order: 49
date: '2026-12-23'
keywords:
- circuit breaker nse bse india
- sebi market wide circuit breaker 10 15 20
- upper lower price band stock india
- dynamic price band fno stocks nse
- trading halt cooling off period india
- stock hit lower circuit what happens
answer: Market-wide circuit breakers on NSE and BSE are SEBI-mandated automatic trading halts triggered when the Sensex or Nifty 50 moves 10%, 15%, or 20% in either direction relative to the prior close. Individual stocks without F&O contracts face fixed daily price bands (2%, 5%, 10%, or 20%), while F&O stocks use dynamic operating ranges that flex after brief cooling-off periods.
takeaways:
- Market-wide halts apply across both equity cash and equity derivatives segments simultaneously, synchronized across NSE and BSE.
- Halt duration depends on both the percentage trigger (10%, 15%, 20%) and the time of day—with a 20% move halting trading for the remainder of the day.
- After every temporary halt, exchanges conduct a 15-minute pre-open call auction to let orders re-balance calmly before continuous trading resumes.
- Non-F&O stocks carry hard daily price bands (2%–20%); F&O-eligible stocks have no hard cap but use flexing 10% dynamic operating ranges.
faq:
- q: What happens if a stock hits the lower circuit and you want to sell?
  a: You can still place a sell order at the lower circuit price, but it will execute only if a buyer enters a matching buy order at that exact price. When panic triggers heavy selling with zero buyers, sell orders queue up unfilled until the next trading session or until demand reappears.
- q: Do F&O stocks like Nifty 50 constituents have fixed upper or lower circuit limits?
  a: No hard daily cap applies to stocks traded in the Futures & Options (F&O) segment. Instead, exchanges apply a dynamic price band (typically 10% initially). If the stock hits that band, trading cools briefly and exchanges flex the band outward in 5% increments to allow orderly price discovery.
- q: Which index triggers the market-wide circuit breaker—Nifty 50 or Sensex?
  a: Either one. SEBI's rule applies to whichever benchmark—the BSE Sensex or the Nifty 50—crosses the 10%, 15%, or 20% threshold first. Once triggered, trading halts simultaneously across all equity and equity derivative markets nationwide.
- q: Can a market-wide circuit breaker trigger on the upside as well as the downside?
  a: Yes. Circuit breakers are symmetric—they halt runaway upward euphoria just as readily as panic crashes, giving institutional desks and retail investors time to verify news, assess valuations, and restore orderly liquidity.
cta:
  heading: Building risk-aware execution and volatility controls?
  body: Goldfib Capital advises family offices and active portfolios on drawdown liquidity planning, order-execution hygiene, and market-microstructure risks in India.
  subject: Execution and risk-control enquiry
sources:
- title: SEBI — Index-Based Market-Wide Circuit Breaker Framework
  url: https://www.sebi.gov.in/
- title: NSE India — Price Bands & Market-Wide Circuit Breaker Rules
  url: https://www.nseindia.com/
- title: NSE Indices — Nifty 50 Benchmark Methodology
  url: https://www.niftyindices.com/
---

Extreme volatility breaks price discovery. During sudden macroeconomic shocks, flash crashes, or unexpected election and policy headlines, panic orders can drain market-maker liquidity in seconds. To prevent cascading errors, the Securities and Exchange Board of India (SEBI) enforces two distinct safeguards across NSE and BSE: **market-wide index circuit breakers** and **individual stock price bands**.

Understanding these mechanical rules is essential for every Indian investor—not just traders. Whether you are rebalancing during a macro shock, reacting to a sharp RBI surprise (such as a calibrated tightening move like December 2026's **+50 bps** hike to **6.00%**), or holding illiquid smallcaps during a sell-off, circuit limits directly dictate whether you can actually execute an order.

## Market-Wide Circuit Breaker Escalation Tiers

SEBI's market-wide circuit breaker monitors both the **Nifty 50** and **BSE Sensex** continuously. The moment *either* index moves **10%, 15%, or 20%** up or down from its previous closing level, trading stops across all equity cash and equity derivatives segments on all Indian exchanges simultaneously.

```viz
type: flow
title: "SEBI Market-Wide Circuit Breaker Protocol (Nifty 50 / Sensex)"
steps:
  - title: "10% Index Move — Tier 1 Cooling-Off Halt"
    sub: "Before 1:00 PM: 45-minute halt. 1:00 PM to 2:30 PM: 15-minute halt. At or after 2:30 PM: No halt; trading continues."
    tag: "Tier 1"
  - title: "15% Index Move — Tier 2 Extended Halt"
    sub: "Before 1:00 PM: 1 hour 45-minute halt. 1:00 PM to 2:00 PM: 45-minute halt. At or after 2:00 PM: Market closes for the day."
    tag: "Tier 2"
  - title: "20% Index Move — Tier 3 Full-Day Shutdown"
    sub: "Triggered at any time during the session: Trading halts immediately for the remainder of the trading day."
    tag: "Tier 3"
  - title: "15-Minute Pre-Open Call Auction (Resumption)"
    sub: "After any Tier 1 or Tier 2 halt, a 15-minute pre-open call auction matches orders calmly before continuous trading restarts."
    tag: "Re-Open"
caption: "Three-tier SEBI market-wide circuit breaker escalation showing automatic trading halts and mandatory pre-open call auction resumption across NSE and BSE."
```

## Exact Halt Duration Matrix by Time of Day

The exact pause depends on *when* the threshold is crossed. Early-day shocks get longer cooling periods so global cues and official clarifications can circulate; late-day severe drops simply shut the session early rather than resuming into frantic final minutes.

| Trigger Threshold | Before 1:00 PM | 1:00 PM – 2:00 PM / 2:30 PM | Late Session Cutoff |
|---|---|---|---|
| **10% Move (↑ or ↓)** | 45 min halt (+15 min pre-open) | 15 min halt (+15 min pre-open) *(1:00–2:30 PM)* | No halt at or after 2:30 PM |
| **15% Move (↑ or ↓)** | 1 hr 45 min halt (+15 min pre-open) | 45 min halt (+15 min pre-open) *(1:00–2:00 PM)* | Remainder of day *(≥2:00 PM)* |
| **20% Move (↑ or ↓)** | Remainder of day | Remainder of day | Remainder of day |

## Individual Stock Price Bands (Cash vs F&O)

While index circuit breakers arrest systemic panics, stock-specific price bands prevent sudden single-stock manipulation or fat-finger errors. Exchanges assign every non-F&O listed security a hard daily band of **2%, 5%, 10%, or 20%** based on historical volatility and surveillance criteria.

```viz
type: funnel
title: "Illustrative Share of NSE Equity Universe by Price-Band Flexibility"
unit: "%"
stages:
  - ["All Actively Traded Stocks", 100, "Covered by exchange surveillance limits"]
  - ["Stocks with Hard Daily Bands (2–20%)", 91, "Non-F&O cash segment: firm ceiling & floor"]
  - ["Liquid Mid/Largecaps (10–20% Band)", 42, "Broader room for earnings & news reactions"]
  - ["F&O-Eligible Stocks (Dynamic Flexing)", 9, "No hard cap; 10% band flexes by 5% increments"]
caption: "Illustrative structural breakdown of how SEBI/NSE divide listed equities between hard daily price bands (most cash-segment stocks) and dynamic flexing bands (F&O-eligible stocks)."
```

::: note
**Hard Band vs Dynamic Band:** If a smallcap stock on a **5% lower circuit** reports a severe earnings miss, it simply locks at −5% with zero buyers until the next day—and can lock for multiple consecutive sessions. By contrast, an F&O-eligible Nifty 50 stock hitting its initial **10% dynamic band** pauses briefly and flexes outward in **5% increments**, preserving real-time price discovery.
:::

## Practical Risk Lessons for Long-Term Investors

Circuit limits are designed to protect market integrity—not guarantee you an exit price. Knowing how they interact with liquidity helps avoid painful traps during [bear markets in India](/blog/bear-market-india/) and sharp [smallcap vs largecap valuation resets](/blog/nifty-smallcap-vs-largecap-valuation-cycles/):

- **Respect Surveillance Bands:** Stocks pushed down to **2% or 5%** daily bands (often under NSE/BSE surveillance frameworks like ASM or GSM) signal elevated volatility or governance risk—size positions conservatively.
- **Avoid Blind Market Orders at Re-Open:** When trading resumes after a circuit halt, use **limit orders** so sudden bid-ask gaps do not fill far worse than intended.
- **Keep Emergency Cash Liquid:** Never treat smallcap equities as emergency liquidity; a multi-day lower circuit freezes capital exactly when cash is needed most. Park short-term reserves in [Treasury bills or liquid funds](/blog/sovereign-treasury-bills-tbills-vs-liquid-funds/) instead.

### Why Upper Circuits Can Be Equally Dangerous

Retail investors often celebrate consecutive **upper-circuit** rallies in microcap stocks as effortless wealth creation. In reality, upper circuits share the exact same microstructure flaw as lower circuits: **price discovery stops**. When a thinly traded stock locks at +5% for ten sessions on minimal volume, retail buyers chase the queue without any institutional valuation anchor. The moment a single large holder sells into that thin book, buyers vanish and the stock can reverse into a string of unfilled lower circuits—trapping late entrants with no exit door.

### How Index Pre-Open Rebalancing Restores Order

The **15-minute pre-open call auction** after a Tier 1 or Tier 2 halt is specifically engineered to stop panic cascades. During the first eight minutes, brokers may enter, modify, or cancel buy and sell orders freely without executing trades. Exchanges compute a single **equilibrium opening price** that maximizes matched volume—clearing pent-up market imbalances transparently rather than rewarding whoever has the fastest algorithmic connection at the exact second continuous trading restarts.

### Operational Readiness for Volatility Days

During major macro events—such as Union Budgets, national election results, or unexpected RBI policy surprises—institutional desks double-check margin buffers, keep dry powder in liquid overnight or money-market instruments, and avoid leveraged intraday positions that can trigger forced broker auto-square-offs during a sudden halt. ### Quick Reference: Checking a Stock's Daily Band

Before entering any position—especially in mid-cap, small-cap, or recently listed securities—check the live **Upper Price Band** and **Lower Price Band** displayed on NSE or BSE quote pages. Exchanges revise individual bands periodically based on volatility reviews, corporate actions, or surveillance alerts. Knowing upfront whether a stock carries a **20% band**, a tight **5% band**, or **no hard cap (F&O dynamic range)** prevents unpleasant surprises during earnings announcements and helps size positions proportionally to realistic worst-case exit liquidity.

Understanding exchange mechanics beforehand turns rare volatility days from panic triggers into calm, disciplined execution opportunities.
