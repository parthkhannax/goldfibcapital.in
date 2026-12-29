---
slug: fno-ban-list-mwpl-95-percent-rules
title: "F&O Ban List and MWPL 95% Rules on NSE: What Traders Must Know"
seo_title: "F&O Ban List & MWPL 95% Rules on NSE Explained"
short: "F&O Ban List & MWPL 95% Rules"
description: "Guide to NSE's F&O ban period, MWPL 95% entry trigger, 80% exit rule, penalty structure, and impact on hedged stock options and rollovers."
cluster: options-fno
level: beginner
order: 16
date: '2026-12-23'
keywords:
  - fno ban list nse rules
  - mwpl 95 percent threshold explained
  - fno ban exit rule 80 percent
  - fno ban penalty 1 percent
  - can i square off stock in fno ban
  - market wide position limit calculation
answer: "A stock enters NSE's F&O ban period on the next trading day whenever its aggregate futures and options open interest crosses 95% of its Market-Wide Position Limit (MWPL). While in ban, traders cannot open any new positions or roll contracts to the next expiry—only orders that reduce existing open interest are allowed—until aggregate OI drops back to 80% or lower."
takeaways:
  - "MWPL caps speculative crowding in single-stock derivatives—equal to 20% of non-promoter (free-float) share count (subject to exchange rules)."
  - "Ban triggers at >95% MWPL at end-of-day and lifts only when combined open interest across all expiries drops to ≤80% of MWPL—creating hysteresis that can trap stocks for days."
  - "Index derivatives (Nifty 50, Sensex, Bank Nifty) never enter the F&O ban list—only individual equity futures and options are subject to MWPL limits."
  - "Increasing positions during a ban triggers steep exchange penalties (1% of value of increased position, bounded by regulatory min/max slabs), plus blocked rolling of covered calls or spreads."
faq:
  - q: "Can I buy shares in the cash market when a stock is in the F&O ban list?"
    a: "Yes. The F&O ban restricts only derivative contracts (futures and options) on that stock. Normal cash-market equity buying, selling, and intraday cash trading continue unaffected."
  - q: "If I already hold a futures or option position, can I close it during the F&O ban?"
    a: "Yes—you are allowed and encouraged to execute trades that strictly decrease your existing open position (closing a long future by selling, closing a short put by buying back, etc.)."
  - q: "Why can't I roll my covered call or futures contract to next month during a ban?"
    a: "A rollover requires two trades: closing the current-month leg (permitted) and opening a next-month leg (prohibited while in ban). Because the second leg creates fresh open interest, exchanges block it—leaving you forced to exit outright or take physical settlement if ITM."
  - q: "When does a stock exit the F&O ban list?"
    a: "The ban stays in effect until end-of-day aggregate open interest across all futures and option expiries falls to 80% or below of its MWPL. It then resumes normal fresh-position trading the following session."
cta:
  heading: "Monitoring MWPL ban risk across your NSE stock F&O portfolio?"
  body: "Goldfib Capital builds automated pre-market dashboards flagging stocks above 75% MWPL, tracking delta-adjusted OI unwinds, and alerting desks before ban lockouts hit."
  subject: "MWPL & F&O positioning alerts enquiry"
sources:
  - title: "NSE India — Daily Security in Ban Period & MWPL Reports"
    url: "https://www.nseindia.com/"
  - title: "SEBI — Position Limits & Market-Wide Position Limit Framework"
    url: "https://www.sebi.gov.in/"
  - title: "Zerodha Support — F&O Ban Period Rules & Penalties"
    url: "https://support.zerodha.com/"
---

Every active Indian stock-options trader eventually hits a surprise broker rejection message: *"Security is under F&O ban period—only position-reducing orders allowed."* Understanding **Market-Wide Position Limit (MWPL)** and the **95% / 80% hysteresis rule** keeps you from getting locked inside a crowded trade right ahead of monthly expiry. *Educational only; not investment advice. All percentages, timelines, and stock scenarios below are illustrative.*

## What MWPL Measures and Why Exchanges Enforce It

**Market-Wide Position Limit (MWPL)** is the maximum aggregate open interest permitted across *all* market participants combined—spanning every futures and options expiry—in a single NSE F&O stock. Historically benchmarked at **20% of free-float (non-promoter) shares** (with exchange/regulatory refinements such as delta-equivalent calculations evolving under SEBI surveillance), MWPL prevents excessive derivative leverage from distorting underlying cash-market liquidity and settlement integrity.

| F&O Ban Rule Element | Trigger / Threshold | Operational Rule | Exception / Note |
| --- | --- | --- | --- |
| **Applies To** | Single-stock F&O only | Futures + Calls + Puts combined | **Indices (Nifty, Sensex) exempt** |
| **Ban Entry Trigger** | **> 95% of MWPL** (EOD) | Fresh positions banned *next day* | Checked daily post-market close |
| **Allowed Orders in Ban** | Position-reducing only | Square-offs & unwinds permitted | Net OI must not increase |
| **Rollovers in Ban** | Blocked (next-month leg) | Closing current month allowed | Opening next month is penalized |
| **Ban Exit Trigger** | **≤ 80% of MWPL** (EOD) | Normal trading resumes *next day* | Often takes multiple sessions |
| **Non-Compliance Penalty** | Any fresh OI increase | Penalty levied on position increase | Plus broker RMS auto-square-off |

## The 95% Entry / 80% Exit Hysteresis Cycle

Notice why stocks routinely sit inside the F&O ban list for **three to seven consecutive sessions**—not just one afternoon. Exchanges build a **15-percentage-point hysteresis buffer** between entering at **95%** and exiting at **80%** so stocks do not flicker in and out of ban every alternate morning.

```viz
type: line
title: "Illustrative stock MWPL utilisation (%) entering and exiting an F&O ban cycle"
x: ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5", "Day 6", "Day 7", "Day 8"]
ymin: 65
unit: "%"
series:
  - name: "Aggregate MWPL %"
    values: [84, 92, 97, 94, 89, 85, 79, 76]
  - name: "95% Ban Entry"
    values: [95, 95, 95, 95, 95, 95, 95, 95]
    dashed: true
  - name: "80% Ban Exit"
    values: [80, 80, 80, 80, 80, 80, 80, 80]
    dashed: true
caption: "Once MWPL crosses 95% on Day 3, the stock stays in ban through Days 4–6 even after dropping to 85%—exiting only on Day 8 after closing ≤80% on Day 7."
source: "Illustrative NSE F&O ban-period hysteresis cycle."
```

## Step-by-Step Mechanics: What Happens to Your Open Positions

Traders frequently panic when they see a held stock appear on NSE's morning ban circular. Knowing exactly what breaks—and what still works—eliminates costly mistakes.

```viz
type: flow
title: "Decision workflow when an open stock F&O position enters ban"
steps:
  - title: "Verify Existing Net Position Per Contract"
    tag: "CHECK"
    sub: "Confirm exact open quantity across each expiry and strike; note that ban checks apply at the combined client/PAN level."
  - title: "Halt All New Legs, Adjustments & Rolls"
    tag: "RESTRICT"
    sub: "Do not add hedges, sell new covered calls, or try rolling short futures to next month—any leg adding OI attracts penalty."
  - title: "Watch Multi-Leg Spreads & Physical Delivery"
    tag: "RISK"
    sub: "If closing one leg of a spread leaves the remaining leg exposed, assess physical delivery cash requirements immediately."
  - title: "Monitor Daily EOD MWPL Unwind"
    tag: "TRACK"
    sub: "Track NSE's post-market MWPL report; once aggregate utilisation falls to ≤80%, normal adjustments resume next session."
caption: "Because fresh hedges are blocked during a ban, managing risk beforehand (above 85% MWPL) is far safer than reacting inside ban."
source: "Goldfib Capital F&O risk-operations workflow."
```

::: warn Trap: Accidentally Increasing Position While "Hedging" in Ban
Suppose you hold a **long future** on a stock that drops sharply while in F&O ban. Buying a **protective put** or selling a **covered call** adds fresh derivative Open Interest—so both trades are **blocked (or penalised)**. The only compliant risk reduction is closing part or all of the long future itself (or hedging directionally in the unaffected **cash equity** market).
:::

## Subtle Traps for Option Writers and Multi-Leg Books

MWPL ban restrictions create indirect knock-on hazards across several common strategies:

- **Broken roll calendars on covered calls & CSPs**: Running monthly [covered calls](/blog/covered-call-strategy-indian-equities-tax/) or [cash-secured puts](/blog/cash-secured-put-stock-options-india/) into expiry week becomes tricky if the stock hits 95% MWPL on E-3—you cannot roll the ITM short option to next month, forcing either outright buyback or [physical settlement](/blog/options-assignment-physical-settlement-india/).
- **Volatility distortion & short squeezes**: When fresh shorting is halted inside a ban, positive news can ignite violent **short-covering spikes** because trapped bears cannot defend strikes with new writes—making ban lists a critical overlay alongside [Put-Call Ratio & OI buildup analysis](/blog/put-call-ratio-open-interest-analysis-nse/).
- **Watch early-warning band (80%–90%)**: Institutional desks start trimming stock-option inventory or executing rolls *early* whenever a stock crosses **85% MWPL**, keeping full flexibility before the 95% gate slams shut.
- **Check corporate-event weeks**: Heavy leveraged speculation before earnings, index inclusions, or M&A rumours frequently pushes mid-cap F&O names across 95% within two sessions.

## Calculating MWPL and Tracking Daily Unwinds Like a Desk

Rather than waiting passively for NSE's morning email circular, institutional risk teams pull NSE's daily **`fo_secban` and MWPL participant CSV files** automatically every evening after market close. Comparing raw aggregate Open Interest against exact MWPL gives you an objective **three-tier traffic-light alert system**:

- **Green (< 75% MWPL)**: Normal liquidity and adjustment flexibility across all monthly strikes; standard [SPAN + VaR margin rules](/blog/derivative-margin-optimization-span-var/) apply.
- **Amber (75%–90% MWPL)**: Elevated crowding zone—avoid opening brand-new multi-day short strangles or tight ratio spreads where future adjustments may be blocked; pull forward scheduled covered-call or CSP rolls.
- **Red (> 90% MWPL or active ban)**: High probability of imminent ban entry or multi-session lock-in—switch risk management strictly to position-reducing exits and cash-market delta hedges if necessary.

Remember too how **penalties work** if an automated script accidentally fires a fresh order during ban: brokers normally reject fresh OI-increasing orders upfront at the RMS gateway, yet if a race condition slips through (or multiple broker accounts aggregate above client-level limits across your PAN), exchanges levy a **1% penalty on the value of the increased position** (subject to regulatory floor/cap slabs) plus mandatory square-off instructions. Checking client-wide net position across *every* linked trading account—especially for family offices or entities holding multiple PMS/prop accounts—avoids unintentional cross-account breaches. Also note that NSE periodically adjusts individual stock **market lots and delta-equivalent MWPL computations**, so always read the official daily exchange CSV directly rather than hardcoding static share counts inside scripts.

Think of the F&O ban list as a **crowding circuit breaker**: monitor MWPL *before* it hits 90%, respect the 80% exit buffer, and never rely on rolling an expiring stock trade until the final afternoon.
