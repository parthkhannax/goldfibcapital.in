---
slug: protective-put-collar-portfolio-hedging
title: "Protective Puts and Zero-Cost Collars for Indian Equity Portfolios"
seo_title: "Protective Puts & Zero-Cost Collars: Portfolio Hedging"
short: "Protective Puts & Collars Guide"
description: "How promoters, family offices, and PMS desks hedge Indian equity portfolios using protective puts, put spreads, and zero-cost collars on NSE."
cluster: options-fno
level: intermediate
order: 13
date: '2026-12-23'
keywords:
  - protective put portfolio hedging india
  - zero cost collar indian equities
  - hedging concentrated stock position nse
  - beta adjusted nifty put hedge
  - costless collar promoter shares india
  - put spread vs protective put cost
answer: "A protective put pairs long equity shares with a purchased put option to lock in a hard downside floor while keeping upside unlimited—at the cost of ongoing premium drag. A zero-cost collar adds a short out-of-the-money call option to pay for the protective put, eliminating upfront cash outlay while capping upside participation above the call strike."
takeaways:
  - "Because Indian equity indices display steep negative put skew, continuously buying outright OTM protective puts erodes multi-year compounding unless timed selectively."
  - "A zero-cost collar neutralises upfront premium drag by selling upside calls—making it ideal for promoters, founders, or family offices protecting wealth without triggering equity sales and LTCG tax."
  - "For diversified portfolios of non-F&O mid- or small-caps, desks construct beta-adjusted Nifty put hedges—monitoring basis risk when small-caps sell off faster than the Nifty 50."
  - "Collar short calls on single stocks remain subject to NSE physical settlement if finished ITM and separate F&O business-income tax treatment, requiring disciplined pre-expiry rolls."
faq:
  - q: "What is a zero-cost collar in Indian options trading?"
    a: "A zero-cost collar buys an out-of-the-money put (setting a downside floor) and simultaneously sells an out-of-the-money call (setting an upside cap) whose premium roughly offsets the put's cost—resulting in minimal or zero net upfront premium outlay."
  - q: "Why do family offices prefer collars over simply selling shares?"
    a: "Selling low-cost equity holdings triggers immediate capital gains tax (LTCG/STCG), relinquishes voting rights and dividends, and can hurt market liquidity for large stakes. A collar temporarily floors downside risk while keeping the underlying shares intact."
  - q: "Can I hedge a small-cap portfolio using Nifty 50 puts?"
    a: "Yes, via beta-adjusted sizing: Hedge Notional = Portfolio Value × Beta to Nifty 50. However, basis risk remains significant—during acute domestic liquidity shocks, small-caps can fall much harder than large-cap Nifty 50 constituents."
  - q: "Does a zero-cost collar really carry zero risk or cost?"
    a: "It removes upfront net option debit, not risk or friction. You still absorb any equity drop down to the put strike, surrender upside above the call strike, face 0.15% STT on the short call sale (eff. 1 Apr 2026), and must fund SPAN margin on the short call leg."
cta:
  heading: "Structuring tail-risk or concentrated-equity hedges for your portfolio?"
  body: "Goldfib Capital builds beta-adjusted Nifty hedge calculators, skew-aware collar optimisers, and post-tax cost comparisons for family offices and PMS books."
  subject: "Portfolio hedging & collar advisory enquiry"
sources:
  - title: "NSE India — Index & Single-Stock Options Specifications"
    url: "https://www.nseindia.com/"
  - title: "Zerodha Varsity — Hedging Portfolios Using Options"
    url: "https://zerodha.com/varsity/"
  - title: "SEBI — Equity Derivatives Margin & Collateral Guidelines"
    url: "https://www.sebi.gov.in/"
---

Every equity investor wants crash protection *after* a 15% drawdown—yet the cheapest time to hedge is always **when markets feel calm**. For concentrated Indian shareholders, ESOP holders, and family offices, **protective puts** and **zero-cost collars** lock in enforceable downside floors without triggering taxable equity sales. *Educational only; not investment advice or tax advice. All prices, lot sizes, betas, and rupee figures below are illustrative.*

## Comparing Three Institutional Hedging Blueprints

Because Indian index and stock chains carry a pronounced downward [volatility skew](/blog/volatility-skew-smile-nifty-options/)—where OTM puts trade richer than OTM calls—pure put buying behaves differently from funded hedges:

| Hedge Structure | Upfront Option Cost | Downside Floor | Upside Potential | Best-Fit Scenario |
| --- | --- | --- | --- | --- |
| **Protective Put** (Long PE) | High (continuous drag) | Hard floor below put strike | Unlimited | Binary event risk; low VIX (<13) |
| **Put Debit Spread** (+PE, -lower PE) | Moderate (40–60% cheaper) | Limited corridor cushion | Unlimited | Normal pullbacks (5–12% correction) |
| **Zero-Cost Collar** (+PE, -CE) | ~Zero net debit | Hard floor below put strike | Capped above call strike | Concentrated stock; steep put skew |

## Worked Illustrative Rupee Payoff (₹10 Lakh Equity Holding)

Assume a portfolio holds **1,000 shares** of an illustrative NSE F&O stock at **₹1,000** (`₹10,00,000` value; two illustrative 500-share lots). To guard against a quarterly earnings or macro shock, compare:
- **Protective Put**: Buy 90-day `₹950 PE` @ **₹28** (`₹28,000` cost, or **2.8% quarterly** drag). Unlimited upside minus ₹28k; hard floor at **₹922 effective** (`-7.8%` max loss).
- **Zero-Cost Collar**: Buy `₹950 PE` @ **₹28** + Sell `₹1,085 CE` @ **₹28** (**₹0 net debit**!). Downside floored strictly at **₹950** (`-5.0%` max loss); upside capped at **₹1,085** (`+8.5%` max gain).

```viz
type: line
title: "Illustrative 90-day hedged portfolio value (₹ lakhs, starting ₹10.0L equity)"
x: ["₹800", "₹850", "₹900", "₹950", "₹1,000", "₹1,050", "₹1,100", "₹1,150"]
ymin: 7.5
prefix: "₹"
unit: "L"
decimals: 2
series:
  - name: "Zero-Cost Collar"
    values: [9.50, 9.50, 9.50, 9.50, 10.00, 10.50, 10.85, 10.85]
  - name: "Protective Put"
    values: [9.22, 9.22, 9.22, 9.22, 9.72, 10.22, 10.72, 11.22]
    dashed: true
caption: "Illustrative payoff (pre-STT/tax). Both hedges stop the bleeding below ₹950; the collar saves ₹28k upfront and wins everywhere below ₹1,113."
source: "Goldfib Capital illustrative portfolio-hedging model."
```

Observe the hidden advantage of Indian **skew** inside a collar: when downside put skew is steep, you may have to place the short call *closer* (e.g., `+8.5%` upside) than the put (`-5%` downside) to achieve zero debit—yet it still preserves **zero cash drag** during flat or choppy quarters!

## Annualised Drag & Beta-Adjusted Index Hedging

Running a protective put *every single quarter* regardless of [India VIX](/blog/india-vix-options-implied-volatility-guide/) destroys long-run compounding. Look at the illustrative annualised insurance cost across structures:

```viz
type: bars
title: "Illustrative annualised hedge cost (% of portfolio value) under normal VIX (~14)"
unit: "%"
decimals: 1
label_width: 210
highlight: ["Outright 5% OTM Put", "Zero-Cost Collar"]
data:
  - ["ATM Monthly Put (always-on)", 9.5]
  - ["Outright 5% OTM Put", 5.8, "heavy drag"]
  - ["5%-to-15% Put Spread", 2.9]
  - ["Zero-Cost Collar", 0.2, "STT + fees only"]
caption: "Illustrative gross annualised premium drag assuming normal Nifty volatility (~14). Always-on outright puts require exceptional timing to beat buy-and-hold."
source: "Illustrative Indian equity hedging cost estimates (excl. opportunity cost of capped upside)."
```

::: example Beta-Adjusted Nifty Hedge for a ₹5 Crore Portfolio
Suppose a family office holds a **₹5 crore** diversified basket of large- and mid-cap stocks (no single-stock options on half the names) with a portfolio **beta of 1.15** to the Nifty 50:
- **Required Nifty hedge notional**: `₹5.0 Cr × 1.15 = ₹5.75 Cr`.
- **At Nifty = 24,000** (illustrative 75 units/lot → `₹18.0 lakh` notional per lot): `₹5.75 Cr ÷ ₹18.0 L ≈ 32 lots` of Nifty puts (or put spreads).
- **Basis risk check**: Confirm how your mid-caps actually behaved during past Nifty -10% pullbacks—upside beta is rarely equal to crash beta!
:::

## Physical Settlement, Margin, and 2026 Cost Rules

When overlaying collars onto **single-stock** holdings rather than Nifty, never overlook NSE's operational mechanics:

- **Physical settlement on short calls**: If your stock rallies past the collar's short call strike by the last-Tuesday expiry, you face mandatory share delivery and escalating **E-4 delivery margin**—potentially crystallising unwanted LTCG tax! Plan to roll ahead of expiry ([physical settlement traps](/blog/options-assignment-physical-settlement-india/)).
- **F&O tax silo**: Profits/losses on protective puts and collar calls report as non-speculative **business income (ITR-3)**, independent of underlying equity capital gains—just like [covered calls](/blog/covered-call-strategy-indian-equities-tax/).
- **2026 STT friction**: Selling the short call leg attracts **0.15% STT** on premium (eff. 1 Apr 2026), and exercising an ITM long put triggers **0.15% STT** on intrinsic value—always square off ITM hedges before expiry bell where spreads permit ([2026 trading cost guide](/blog/stt-stamp-duty-gst-trading-cost-india-2026/)).
- **Margin efficiency**: Pledge underlying shares (up to 50% non-cash collateral after haircut) against the short call leg under [SPAN + VaR margin rules](/blog/derivative-margin-optimization-span-var/).

## Dynamic Roll Rules and Monetising Hedges During Drawdowns

Buying a protective put or collar solves only *half* the institutional problem. The harder half is **monetising protection before panic fades**. During sharp sell-offs, [India VIX](/blog/india-vix-options-implied-volatility-guide/) spikes rapidly alongside put skew—giving your long put substantial **Vega profit** even if spot stops dropping. If you hold that hedge passively all the way through the rebound, IV crush and Theta drain give back most of the insurance payout.

Professional portfolio committees pre-commit to **two mechanical monetisation rules**:
- **Tiered profit-harvesting on sharp drops**: Close or roll down half the put position once Nifty drops 8–10% or VIX crosses pre-agreed stress thresholds (e.g., 24–28+), locking in real cash liquidity precisely when high-quality equities trade at discounted valuations.
- **Rolling collars upward in strong trends**: If a core holding rallies steadily toward the collar's short call strike weeks before expiry, roll the collar *up and out* (higher put floor, higher call cap, next quarterly expiry) rather than letting shares get called away into an unwanted LTCG tax event.

Combining disciplined strike selection with pre-written monetisation rules converts hedging from a perpetual return drag into an **anti-fragile portfolio reserve**. Always track hedge effectiveness *at the total portfolio level*—measuring drawdown reduction, Sharpe improvement, and post-tax cash preservation across full cycles rather than judging an unused quarterly put in isolation as "wasted money" after a calm rally.

Think of portfolio hedging like structural fire insurance: **keep protective puts tactical for acute macro risk, and use collars or put spreads when you need sustainable multi-quarter protection.**
