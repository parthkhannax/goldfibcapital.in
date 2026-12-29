---
slug: cash-secured-put-stock-options-india
title: "Cash-Secured Puts on NSE Stock Options: Entry Math, Margin Rules, and Delivery"
seo_title: "Cash-Secured Puts in India: Entry Math & NSE Margin Rules"
short: "Cash-Secured Puts on NSE Stocks"
description: "Use cash-secured puts on NSE F&O stocks to enter equities at a discount: illustrative rupee math, collateral yield, and physical delivery rules."
cluster: options-fno
level: beginner
order: 10
date: '2026-12-23'
keywords:
  - cash secured put india nse
  - stock option put selling entry strategy
  - wheel strategy indian equities
  - cash collateral margin put selling
  - physical delivery short put india
  - cash secured put vs limit order
answer: "A cash-secured put (CSP) sells an out-of-the-money monthly put option on a quality NSE F&O stock while keeping 100% of the potential assignment value parked in liquid T-bills, liquid ETFs, or cash. It earns option premium plus money-market yield while committing to buy one full F&O lot of shares at an effective discount if the stock finishes below the strike at expiry."
takeaways:
  - "Payoff-wise, a cash-secured put mirrors a covered call (same synthetic short-gamma/long-delta profile) while letting investors enter stocks via cash rather than existing equity inventory."
  - "Parking the full purchase notional in T-bills or liquid funds lets Indian investors stack cash-equivalent carry (~5–6%+ annualised illustrative) underneath monthly option premium."
  - "Effective entry price equals Strike minus Premium collected—yet if a stock gaps 25% below the strike, the seller still must absorb the full equity loss below breakeven."
  - "Because NSE physically settles ITM single-stock options, maintain full settlement cash ahead of the last-Tuesday expiry to avoid delivery margin penalties or forced square-off."
faq:
  - q: "What is the difference between a cash-secured put and a naked short put?"
    a: "In exchange margin terms, brokers charge the same initial SPAN + Exposure margin. The difference is portfolio discipline: a cash-secured put reserves 100% of the strike × lot-size cash value inside safe liquid instruments so you can willingly take delivery without leverage, whereas a naked put runs leveraged risk."
  - q: "How much cash do I need for a cash-secured put on an NSE stock?"
    a: "Multiply the chosen put strike price by the stock's exact F&O lot size. For example, a ₹950 put on an illustrative 500-share lot requires ₹4,75,000 in total earmarked cash/T-bills (covering both initial margin and full physical settlement obligation if assigned)."
  - q: "How is a cash-secured put taxed in India?"
    a: "If the put expires worthless or is bought back early, the gain/loss is taxed as F&O non-speculative business income (ITR-3). If the stock settles ITM and you take physical delivery, the option leg remains separate business income while the delivered shares establish a new equity cost basis for future capital gains."
  - q: "Is the cash-secured put better than simply placing a limit buy order?"
    a: "If the stock drifts sideways or rises mildly, the put beats a limit order because you collect option premium while waiting. If the stock rockets sharply higher without dipping, the put caps your gain at the modest premium collected—missing the multibagger rally."
cta:
  heading: "Designing disciplined equity-entry overlays for PMS or family offices?"
  body: "Goldfib Capital builds automated put-writing screeners tracking implied volatility rank, yield-on-cash, earnings calendars, and full-delivery capital buffers."
  subject: "Cash-secured put overlay enquiry"
sources:
  - title: "NSE India — Physical Settlement Rules for Single-Stock Derivatives"
    url: "https://www.nseindia.com/"
  - title: "Zerodha Varsity — Short Put & Synthetic Equity Payoffs"
    url: "https://zerodha.com/varsity/"
  - title: "RBI — Treasury Bill & Liquid Yield Reference"
    url: "https://www.rbi.org.in/"
---

Value-oriented funds and family offices often keep dry powder waiting for better entry prices in blue-chip NSE stocks. Instead of leaving limit buy orders sitting unpaid, institutional desks frequently sell **cash-secured puts (CSPs)**: getting paid **option premium** to commit to buying a stock below today's market price while earning money-market yield on the reserved cash. *Educational only; not investment advice or tax advice. All prices, lot sizes, yields, and rupee figures are illustrative.*

## Comparing a Cash-Secured Put to a Limit Buy Order

Suppose a fundamentally researched NSE F&O stock trades at **₹1,000** (illustrative lot size **500 shares**). You would happily own it at **₹950**. You compare placing a plain limit buy at ₹950 versus selling a 30-day **₹950 PE** for **₹20 per share** (`₹10,000` gross credit) while backing it with **₹4,75,000** in cash and T-bills.

| Scenario at Expiry (Last Tuesday) | Plain Limit Buy @ ₹950 | Cash-Secured Put (`950 PE` @ ₹20) |
| --- | --- | --- |
| Stock finishes at **₹1,050** | Unfilled; ₹0 profit (cash yield only) | Put expires worthless; **+₹10,000** premium kept (+cash yield) |
| Stock finishes at **₹960** | Unfilled; ₹0 profit | Put expires worthless; **+₹10,000** premium kept |
| Stock finishes at **₹950** | Uncertain partial/full fill | Assigned @ **₹930 effective** (`₹950 − ₹20` credit) |
| Stock plunges to **₹820** | Bought @ ₹950 (`-₹65,000` MTM) | Assigned @ ₹930 effective (`-₹55,000` net loss before charges) |

```viz
type: line
title: "Illustrative cash-secured put P&L vs pure stock purchase (₹ thousands, 500 shares)"
x: ["₹800", "₹850", "₹900", "₹950", "₹1,000", "₹1,050", "₹1,100"]
prefix: "₹"
unit: "k"
decimals: 0
series:
  - name: "Short 950 PE (CSP)"
    values: [-65, -40, -15, 10, 10, 10, 10]
  - name: "Buy Stock @ ₹1,000"
    values: [-100, -75, -50, -25, 0, 25, 50]
    dashed: true
caption: "Illustrative expiry payoff (pre-STT/tax). CSP outperforms below ₹1,020 and mirrors the flat-capped payoff shape of a covered call via put-call parity."
source: "Goldfib Capital illustrative cash-secured put calculation."
```

## Collateral Allocation: Never Leave Reserved Cash Idle

A disciplined CSP allocates **100% of the notional assignment value** (`₹950 × 500 = ₹4,75,000`) upfront—*not* merely the ~₹1.1 lakh exchange margin requirement. That avoids unintended leverage while complying smoothly with clearing-corporation collateral rules.

```viz
type: donut
title: "Illustrative ₹4.75 lakh CSP capital backing structure (no leverage)"
prefix: "₹"
unit: "L"
decimals: 2
center: "₹4.75L"
center_sub: "100% backed lot"
data:
  - ["Liquid Bees / T-Bills (Cash Eq.)", 2.60]
  - ["Free Cash (Settlement Buffer)", 1.15]
  - ["G-Sec / High-Grade Pledge", 1.00]
caption: "Splitting 100% notional backing across cash equivalents and free cash satisfies SEBI/NSE 50:50 collateral ratios while earning carry beneath option premiums."
source: "Illustrative institutional collateral allocation; check broker haircuts."
```

::: example Stacking Yield Responsibly (Illustrative 30-Day Cycle)
- **Option credit on ₹4.75L backing**: `₹10,000` gross (`2.1%` monthly raw yield) minus `0.15% STT` on option sale (`₹15`, eff. 1 Apr 2026) and fees/GST (`~₹90`).
- **Underlying T-bill/liquid-fund carry (~6% p.a. illustrative)**: `~₹2,375` per month.
- **Total gross carry**: `~₹12,270` (`~2.58%` for the month) *only if* the stock stays above ₹950—remembering that the trade carries full equity drawdown exposure below **₹930**.
:::

## Physical Settlement Mechanics and Trap Avoidance

Under NSE's **physical settlement** rules, a short put finishing even **₹0.50 in-the-money** on the month's last Tuesday obligates you to buy **500 shares at ₹950** (`₹4,75,000` debit) and pay delivery taxes/charges—plus **0.15% STT** on exercised intrinsic value if triggered under applicable exercise rules. Starting four trading days before expiry (`E-4`), **physical delivery margins** escalate sharply. See [physical settlement & ITM exercise traps](/blog/options-assignment-physical-settlement-india/).

::: warn Trap: "Leverage Creep" by Selling 4× More Puts Than Cash
Because broker SPAN margin covers only ~20–25% of notional stock value, undisciplined traders sell **four puts** with ₹4.75 lakh instead of one. Everything works quietly during bull drifts—until a sector correction assigns all four lots simultaneously, forcing catastrophic liquidation at market lows!
:::

## How Indian Investors Pair CSPs With Covered Calls ("The Wheel")

Some Indian investors alternate between CSPs and [covered calls](/blog/covered-call-strategy-indian-equities-tax/)—selling puts until assigned shares, then selling calls above cost basis until called away. Before running this loop systematically on NSE, respect three realities:

- **Only write puts on stocks you genuinely want to hold for 3–5 years**: Premiums look juiciest on falling-knife momentum names with bloated IV—yet getting assigned a deteriorating business locks up capital indefinitely.
- **Respect binary earnings risk**: Avoid selling puts directly into quarterly results unless strike selection embeds a steep margin of safety (e.g., 12–15% below spot).
- **Watch the split tax code**: Option premiums are taxed as F&O business income (ITR-3) while assigned equity gains follow STCG/LTCG rules—and always verify the stock stays outside the [95% MWPL F&O ban list](/blog/fno-ban-list-mwpl-95-percent-rules/).

## Selecting Strikes, Liquidity Filters, and Post-Assignment Plans

Not every NSE F&O stock qualifies as a sensible cash-secured put candidate. Many mid-cap derivative stocks exhibit thin option-chain liquidity beyond ATM strikes, turning bid-ask crossing into an invisible 0.5%–1.5% performance tax per roll. Institutional desks apply **four quantitative screening filters** before initiating any put-writing mandate:

- **Bid-ask spread discipline**: Restrict orders strictly to monthly expiries and liquid near-money strikes where the bid-ask spread stays under 2–3% of option premium; always place **limit orders** near midpoint rather than crossing market orders (aligning with Market Price Protection under [SEBI's 2026 algo API framework](/blog/sebi-retail-algo-trading-api-rules-2026/)).
- **Implied Volatility Rank (IVR)**: Write puts preferentially when stock IV sits in the upper half of its trailing 1-year range—avoiding low-volatility complacency where tiny option credits fail to compensate for equity downside risk.
- **Strike placement around fundamental fair value**: Anchor the chosen strike *at or below* your discounted valuation or multi-month support zone so assignment feels like a disciplined purchase, not an unwanted rescue mission.
- **Pre-committed post-assignment playbook**: Decide beforehand whether assigned shares transition into a multi-year buy-and-hold allocation, immediately receive a monthly covered-call overlay, or carry an explicit fundamental thesis stop.

Remember too how **statutory friction** stacks across cycles: effective **1 April 2026**, selling the put incurs **0.15% STT** on premium value—while rolling ITM puts early avoids physical settlement brokerage and **0.15% intrinsic-value exercise STT** if left unmonitored. Factoring every rupee of tax, spread, and opportunity cost keeps cash-secured puts grounded in realistic risk-adjusted expectations rather than inflated headline annualised yields. For family offices deploying across multiple counters, staggering strikes across 2–4 uncorrelated sectors (for example, one private bank, one IT leader, and one consumer staple) prevents simultaneous multi-lot assignments during single-sector sell-offs while keeping idle T-bill collateral productive throughout quiet consolidation months.

Used strictly on **100%-backed cash** for high-conviction equities, cash-secured puts turn patience into a disciplined, yield-generating acquisition engine.
