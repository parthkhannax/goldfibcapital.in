---
slug: family-office-commitment-liquidity-modelling
title: 'Commitment Liquidity Modelling for Family Offices'
seo_title: 'Commitment Liquidity Modelling: Family Office Guide'
short: Commitment Liquidity Modelling
description: Stress-test unfunded AIF, PE, and VC capital calls using liquidity coverage ratios, drawdown velocity shocks, and rolling treasury reserve buckets.
cluster: family-office
level: advanced
order: 82
date: '2026-12-23'
keywords:
- commitment liquidity model family office
- unfunded capital call stress test
- aif drawdown modeling india
- liquidity coverage ratio family office
- private markets cash forecasting
- family office treasury stress test
answer: Commitment liquidity modelling forecasts how unfunded private equity, venture, and private credit commitments convert into cash outflows under both base and stressed market regimes. Family offices maintain a rolling Liquidity Coverage Ratio (LCR) above 1.25x against 18 to 24 months of stressed capital calls, backed by treasury bills, liquid funds, and pre-arranged credit lines.
takeaways:
- Unfunded commitments represent legal obligations to wire cash within 10 to 15 business days, regardless of public market drawdowns.
- Base-case cash forecasts mislead desks when exit distributions freeze simultaneously with accelerated GP capital calls during credit crunches.
- Stress testing should combine 1.5x call acceleration, 50% distribution delay, and a 25% listed-equity haircut before confirming safe commitment capacity.
- Pre-funded T-bill and arbitrage reserves keep the family office from liquidating high-conviction equities or taking expensive margin loans.
faq:
- q: How many months of capital calls should a family office keep in liquid reserves?
  a: Institutional family offices typically hold 18 to 24 months of projected base-case capital calls (or 12 months of stressed calls) in sovereign T-bills, overnight funds, and arbitrage strategies.
- q: What is the difference between a base case and a stress case liquidity model?
  a: A base case assumes historical call pacing and expected distributions from maturing funds. A stress case assumes accelerated capital calls for rescue financings, near-zero exit distributions for four to six quarters, and reduced collateral value across liquid assets.
- q: How do default penalties work if a family office misses an AIF capital call?
  a: Fund agreements enforce severe remedies including penal interest, forfeiture of part or all of prior paid-in capital, forced secondary sale at steep discounts, and loss of voting rights or future co-investment access.
- q: Can a loan-against-shares line replace dedicated cash reserves?
  a: No. Credit lines are useful tactical bridges for short timing gaps, but relying on them during equity sell-offs creates compounding margin-call risk when collateral prices fall alongside halted PE distributions.
cta:
  heading: Need a stress-tested liquidity model for your desk?
  body: Goldfib Capital builds automated unfunded-commitment trackers, LCR dashboards, and downside cash-flow models for multi-asset family offices.
  subject: Commitment liquidity modelling enquiry
sources:
- title: Reserve Bank of India — Liquidity Risk Management Guidelines
  url: https://www.rbi.org.in/Scripts/NotificationUser.aspx
- title: SEBI Alternative Investment Funds (AIF) Regulations
  url: https://www.sebi.gov.in/legal/regulations/
- title: Cyril Amarchand Mangaldas — Fund Governance & Default Clauses
  url: https://www.cyrilamarchandblogs.com/
---

An unfunded commitment to an AIF, venture fund, or global buyout vehicle is an irrevocable legal call on family cash—usually payable within 10 to 15 business days. Without a formal liquidity model, family offices look cash-rich during bull markets and suddenly scramble for funding the moment IPO windows close and distributions dry up.

```viz
type: stacked
title: "Illustrative 24-month liquidity coverage under stress (₹ Cr)"
prefix: "₹"
unit: " Cr"
label_width: 195
series:
  - "Tier 1 Cash & T-Bills"
  - "Arbitrage / Short Debt"
  - "Committed Credit Buffer"
rows:
  - label: "Available Sources"
    values: [14, 10, 6]
  - label: "Base 24M Net Calls"
    values: [18, 0, 0]
  - label: "Stress 24M Calls*"
    values: [26, 0, 0]
caption: "Illustrative comparison showing 1.67x coverage against base net calls but only 1.15x coverage under a severe stress scenario (*accelerated calls, delayed exits)."
```

## Core Inputs of the Liquidity Coverage Model

Building a reliable model starts with consolidating every signed contribution agreement across domestic trusts, LLPs, corporate holdcos, and offshore entities into one central register. Tracking only paid-in capital misses the forward cash obligations already signed.

| Model Input | Base Regime | Stress Regime | Primary Data Source |
| :--- | :--- | :--- | :--- |
| **Capital call velocity** | 25% of unfunded / yr | 40% of unfunded / yr | GP pacing memos & historical calls |
| **Distribution inflow** | 100% of GP forecast | 35% of GP forecast | Quarterly fund letters & DPI trend |
| **Lifestyle & tax outflows** | Budgeted annual burn | +15% contingency | CFO treasury ledger |
| **Listed equity haircut** | 0% (mark-to-market) | -25% to -35% | Custodian statements |
| **FX buffer (USD calls)** | Spot exchange rate | +8% INR depreciation | FX policy hedge schedule |

Pair this register directly with your [Private Equity J-Curve Pacing](/blog/family-office-private-equity-j-curve-pacing/) schedule so new approvals automatically update forward quarterly cash needs.

### Accounting for Strategy-Specific Call Speed

Not all private market commitments draw down at the same tempo. Venture capital funds often deploy over 3.5 to 4.5 years with reserve capital held back for Series B/C follow-ons, leaving long tails of uncalled capital. By contrast, performing private credit AIFs and special-situations funds can call 70% to 90% of committed capital inside the first 12 to 18 months—and then return coupons steadily each quarter. Modelling every fund with a generic flat 25% annual drawdown assumption systematically underestimates near-term credit calls while overestimating late-stage VC obligations.

Assign each commitment a distinct **drawdown curve archetype** (Fast Credit, Standard Buyout, Long-Tail Venture, Co-Investment Immediate) and recalibrate projected call timing every quarter as GPs issue deployment guidance letters.

## Four-Step Cash-Flow Stress Workflow

Every quarterly Investment Committee meeting should run the same four-step stress test before approving any fresh private market ticket or co-investment.

```viz
type: flow
title: "Quarterly commitment liquidity stress-testing process"
steps:
  - title: "Aggregate Unfunded Obligations"
    tag: "Step 01"
    sub: "Pull remaining commitment balances, extension years, and recallable distribution clauses across all entities and currencies."
  - title: "Apply Shock Multipliers"
    tag: "Step 02"
    sub: "Layer +50% faster drawdown pacing, -65% distribution haircut, and +8% USD/INR move onto offshore calls."
  - title: "Compute Stressed LCR"
    tag: "Step 03"
    sub: "Divide Tier-1 liquid assets (T-bills, overnight funds, arbitrage) by 18-month stressed net cash outflows."
  - title: "Trigger Governance Action"
    tag: "Step 04"
    sub: "If LCR drops below 1.25x, pause new illiquid commitments and replenish cash from trimmed liquid equity gains."
caption: "Repeatable quarterly workflow ensuring no single deal pushes the family balance sheet into forced-sale territory."
```

::: note Illustrative LCR Example
Consider a family office holding **₹30 Cr** (Illustrative) in unfunded private market commitments alongside **₹4 Cr** in annual operating and tax expenses. In a calm year, expected distributions of ₹6 Cr offset ₹9 Cr of capital calls, producing a net outflow of ₹7 Cr. Under stress, distributions drop to ₹2 Cr while calls surge to ₹14 Cr—lifting net outflows to **₹16 Cr**. Holding **₹22 Cr** in liquid Tier-1 reserves keeps the stressed LCR at **1.38x**, well above the 1.25x floor.
:::

## Managing Recallable Distributions and FX Exposure

Two hidden clauses frequently trip up otherwise careful CFOs:
1. **Recallable Distributions**: Some funds distribute early exit proceeds but retain the right to recall that same cash for future follow-ons. Treat recallable amounts as active unfunded liabilities until the fund formally waives recall rights.
2. **Offshore Currency Mismatch**: USD or EUR commitments funded from an INR treasury carry sudden cash-need spikes when the rupee weakens rapidly. Align offshore reserves with your [Currency Hedging Policy Template](/blog/family-office-currency-hedging-policy-template/) or hold matched dollar liquidity directly in GIFT City or foreign bank accounts.

### Building an Early-Warning Dashboard

Rather than waiting for a crisis to run spreadsheets manually, maintain a single-page monthly treasury snapshot tracking four ratios:
- **Unfunded-to-Liquid Ratio**: Total remaining unfunded commitments divided by liquid marketable securities (target below 20%–25%).
- **12M Net Call Burn**: Expected next-12-month calls minus conservative distributions as a percentage of Tier-1 cash.
- **Lender Undrawn Headroom**: Committed standby credit lines available within 48 hours without triggering equity covenants (treated strictly as secondary backup, never primary reserves).
- **Concentration of Call Dates**: Flag months where two or more large AIFs simultaneously enter heavy deployment windows so treasury T-bill maturities line up ahead of notice dates.

<p>CTA</p>

## Hard Limits Inside the Investment Policy Statement

Liquidity models only protect wealth when linked to enforceable decision gates. Codify three bright-line rules inside your [Investment Policy Statement](/blog/family-office-investment-policy-statement-ips/):
- **Minimum Tier-1 Floor**: Never allow T-bill and overnight balances to fall below 12 months of stressed outflows.
- **Unfunded Cap**: Cap total unfunded commitments at 15% to 20% of liquid net worth so private obligations never overwhelm liquid assets.
- **Pause Trigger**: Automatically freeze discretionary VC/PE approvals whenever the stressed LCR prints below 1.25x for two consecutive months.

Finally, document exactly **who can pause capital commitments** and which liquid assets are tapped first if a severe global shock compresses the LCR below 1.0x. Defining a pre-approved liquidation waterfall—overnight funds first, followed by arbitrage funds, short-duration sovereigns, and lastly broad equity ETFs—eliminates hesitation when fast capital calls arrive during volatile market weeks.

By enforcing quantitative coverage thresholds ahead of downturns, the family office preserves optionality to fund bargains while peers face distressed secondary exits.

## Practical Pitfalls to Audit Every Quarter

Even well-built liquidity spreadsheets drift away from reality when teams overlook three recurring blind spots during busy reporting cycles. First, **secondary commitments and direct co-investments** are frequently tracked in separate deal emails instead of the central unfunded register—causing sudden unbudgeted ₹5 Cr–₹10 Cr calls inside 15 business days. Second, **bank fixed deposits carrying lien marks** against credit cards, letters of credit, or standby overdrafts cannot be counted as free Tier-1 cash. Third, **capital-call notices sent to outdated trustee emails** trigger accidental late-payment penalty interest under fund contribution agreements. Reconcile every GP portal statement against signed bank mandates quarterly so liquidity coverage figures reflect cash that is truly free, unencumbered, and deployable on notice.
