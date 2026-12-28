---
slug: family-office-loan-against-shares-margin-call-math
title: 'Loan Against Shares Margin Call Math Explained'
seo_title: 'LAS Margin Call Math: LTV, Drawdowns & Buffers'
short: LAS Margin Call Math
description: Master the exact formulas for Loan Against Shares LTV ratios, margin-call trigger prices, cash top-up requirements, and forced-sale cascades in India.
cluster: family-office
level: intermediate
order: 87
date: '2026-12-23'
keywords:
- loan against shares margin call math
- las ltv calculation formula
- pledged share margin call india
- forced liquidation cascade formula
- equity collateral buffer calculation
- family office leverage stress test
answer: A Loan Against Shares (LAS) margin call triggers whenever falling stock prices push your Loan-to-Value (LTV) ratio above the lender's maximum threshold—typically 50% on Indian equities. To survive a 40% market drawdown without forced liquidation, family offices cap starting LTV at 25% to 30% and hold unencumbered cash or liquid debt ready for immediate top-up.
takeaways:
- Current LTV equals Outstanding Loan divided by Current Collateral Value; a 30% stock drop raises a 35% starting LTV directly to 50%.
- "Margin calls hit asymmetrically: selling pledged shares during a crash shrinks collateral value permanently and locks in trough prices."
- Lenders grant only 24 to 72 hours (T+1 to T+3) to restore security cover before exercising contractual forced-sale rights.
- Maintaining a 20% starting LTV buffer absorbs severe equity bear markets without forcing desperate asset sales.
faq:
- q: What is the exact formula for a margin-call trigger price?
  a: Trigger Portfolio Value = Loan Amount ÷ Maximum Allowed LTV. For example, a ₹5 Cr loan with a 50% max LTV triggers a margin call the moment pledged equity value falls below ₹10 Cr.
- q: How much cash top-up is required to cure an LTV breach?
  a: Required Cash Repayment = Loan Amount − (Current Collateral Value × Target LTV), or you may pledge additional unencumbered approved securities equal to (Loan Amount ÷ Target LTV) − Current Collateral Value.
- q: Why is paying cash better than pledging extra stocks during a sell-off?
  a: Repaying cash permanently lowers the loan denominator and ends compounding margin stress. Pledging extra equities leaves total leverage intact and exposes even more portfolio wealth if markets drop another 15%.
- q: What is a healthy starting LTV for a family office?
  a: Conservative desks cap starting LTV at 20% to 30% on diversified large-cap baskets, leaving enough cushion to absorb a 40% to 50% drawdown before any margin call is triggered.
cta:
  heading: Stress-testing your pledged share exposure?
  body: Goldfib Capital models multi-scenario equity drawdowns, LTV breach triggers, and unencumbered cash buffers for Indian family offices.
  subject: LAS margin call stress test enquiry
sources:
- title: Reserve Bank of India — Capital Market Exposure & LAS Guidelines
  url: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx
- title: SEBI Pledge Mechanism & Margin Reporting Circulars
  url: https://www.sebi.gov.in/legal/circulars/
- title: Cyril Amarchand Mangaldas — Enforcement of Share Pledges in India
  url: https://www.cyrilamarchandblogs.com/
---

Every family office CFO who signs a **Loan Against Shares (LAS)** agreement should know the exact arithmetic behind a margin call before borrowing a single rupee. Lenders monitor collateral daily, and the relationship between equity drops and Loan-to-Value (LTV) spikes is dangerously **non-linear**.

```viz
type: line
title: "How LTV climbs as pledged equity falls (Illustrative ₹10 Cr loan)"
unit: "%"
ymin: 20
x: ["0%", "-10%", "-20%", "-30%", "-40%", "-50%", "-60%"]
series:
  - name: "Start 30% LTV"
    values: [30, 33.3, 37.5, 42.9, 50.0, 60.0, 75.0]
    color: "#1a2f4a"
  - name: "Start 45% LTV"
    values: [45, 50.0, 56.3, 64.3, 75.0, 90.0, 112.5]
    color: "#dc2626"
    dashed: true
caption: "Illustrative sensitivity: a 45% starting LTV breaches the 50% limit after just a 10% dip, whereas a 30% starting LTV survives a 40% bear market."
```

## The Three Formulas Every Desk Must Memorize

Margin-call arithmetic uses just three equations. Run all three on your entire pledged basket—not just individual positions—once every quarter and whenever benchmark indices fall more than 5% in a week.

1. **Current LTV** = `Loan Drawn ÷ Current Market Value of Pledged Shares`
2. **Margin-Call Trigger Value** = `Loan Drawn ÷ Lender Max LTV`
3. **Cash Needed to Restore Target LTV** = `Loan Drawn − (Current Collateral Value × Target LTV)`

| Starting LTV | Drawdown to Hit 50% LTV | Drawdown to Hit 65% Liquidation | Cash Top-Up on -35% Drop (₹10 Cr Loan) |
| :--- | :--- | :--- | :--- |
| **20%** | -60.0% | -69.2% | ₹0 (LTV is 30.8%) |
| **25%** | -50.0% | -61.5% | ₹0 (LTV is 38.5%) |
| **30%** | -40.0% | -53.8% | ₹0 (LTV is 46.2%) |
| **40%** | -20.0% | -38.5% | ₹1.88 Cr (to restore 50%) |
| **45%** | -10.0% | -30.8% | ₹2.78 Cr (to restore 50%) |

### Why Interest Accrual Quietly Pushes LTV Higher

Many borrowers forget that on revolving overdrafts, unpaid **monthly interest capitalizes into the loan balance**—quietly inflating the numerator even when stock prices move sideways. At a 10% annual borrowing rate, leaving ₹10 Cr untouched for 12 months raises the loan balance to roughly ₹11.05 Cr. If the pledged shares stay flat, effective LTV creeps upward by over 10%, silently shrinking your drawdown buffer right when volatility rises. Always pay LAS interest monthly from operating cash flow rather than letting it compound inside the facility.

## Anatomy of a Margin-Call Cure Waterfall

When a sharp mid-cap correction hits, brokers issue electronic margin notices giving 24 to 72 hours to bring LTV back under the contractual ceiling. Notice how **repaying cash** works dramatically harder per rupee than pledging extra shares.

```viz
type: waterfall
title: "Illustrative -35% equity crash: collateral value bridge (₹ Cr)"
prefix: "₹"
unit: " Cr"
steps:
  - ["Start Collateral", 25]
  - ["Market Drop (-35%)", -8.75]
  - ["=Post-Drop Value", 16.25]
  - ["Extra Share Pledge", 3.75]
  - ["=Restored Value", 20]
caption: "Illustrative ₹10 Cr loan initially backed by ₹25 Cr shares (40% LTV). After a 35% drop to ₹16.25 Cr (61.5% LTV), curing back to 50% requires either ₹3.75 Cr of extra shares OR just ₹1.88 Cr in cash."
```

::: example Illustrative Worked Math: Cash vs Extra Shares
In the example above (**Illustrative**), the family drew **₹10 Cr** against **₹25 Cr** in listed shares (40% LTV). A **35% sell-off** drops collateral to **₹16.25 Cr**, lifting LTV to **61.5%**. To restore the 50% maximum LTV:
- **Option A (Repay Cash)**: `10 − (16.25 × 0.50)` = **₹1.875 Cr** cash reduces the loan to ₹8.125 Cr (50% LTV).
- **Option B (Pledge Extra Shares)**: `(10 ÷ 0.50) − 16.25` = **₹3.75 Cr** of additional unencumbered shares lifts collateral to ₹20 Cr (50% LTV)—requiring **double the rupee value** of cash!
:::

## How Forced Liquidation Cascades Accelerate Losses

If the borrower misses the cure deadline, lenders liquidate pledged holdings directly into open markets using market orders. In mid-cap or concentrated promoter stocks, selling itself pushes prices down further—creating a self-reinforcing spiral where remaining collateral drops faster than the loan shrinks.

Worse still, **lender-driven liquidation disregards tax efficiency**. Brokers sell the most liquid positions first regardless of holding period, often triggering heavy short-term capital gains taxes alongside depressed execution prices. Family offices that pre-plan voluntary partial trims retain complete control over tax lots, limit orders, and timing.

### Stress-Testing Single-Stock vs Diversified Baskets

A basket of 20 diversified Nifty 50 compounders carries far lower gap-down risk than two high-beta mid-cap stocks. During sharp earnings shocks, individual mid-caps can hit consecutive lower circuits—making it physically impossible for the lender or family to exit cleanly at screen prices. Apply an extra **15% to 20% internal haircut** on top of lender valuation limits whenever pledged baskets hold fewer than ten stocks or tilt heavily toward one cyclical sector.

Review broader facility structures and legal covenants in [LAS vs LAP Credit Risks](/blog/family-office-credit-facility-las-lap-risks/), and ensure dedicated unencumbered T-bills cover potential top-ups inside your [Cash Ladder and Liquidity Buckets](/blog/family-office-cash-ladder-liquidity-buckets/).

<p>CTA</p>

## Three Operational Controls to Prevent Margin Calls

1. **Automated LTV Alerts**: Configure two early-warning thresholds—**Alert 1 at 35% LTV** (CFO prepares cash) and **Alert 2 at 42% LTV** (mandatory partial repayment before any lender notice arrives).
2. **Pre-Designated Cure Reserve**: Hold unencumbered T-bills or overnight funds outside the pledged demat account equal to at least 20% of total drawn LAS debt.
3. **Haircut Audits**: Re-verify lender-approved scrip lists quarterly; lenders frequently cut approved valuations on volatile mid-cap stocks right before downturns deepen.

Run a live **margin-breach tabletop drill** twice a year so every authorized bank signatory knows which account funds an urgent T+1 cash cure if equity indices drop 8% in a single week.

## Multi-Lender Collateral Consolidation Risk

Family offices managing ₹100 Cr+ portfolios frequently maintain LAS overdrafts across two or three private banks simultaneously. Reviewing each bank line in isolation hides **correlated stress**: if Nifty falls 30%, every single lender issues cash-cure notices on the **same business morning**. Consolidate all drawn debt, pledged collateral values, approved scrip haircuts, and unencumbered cure cash into one unified weekly tracker so total family-wide LTV stays clear at a glance.

When unwinding leverage after volatility subsides, prioritize paying down the **highest-rate, tightest-LTV facility first**—releasing pledged blue-chip securities back into unencumbered demat custody so long-term compounding wealth stays permanently insulated from sudden margin shocks.

::: warn Never Assume Lenders Will Wait
Even long-standing private-banking relationships operate under automated risk-committee triggers during systemic crashes. Contractual liquidation clauses supersede verbal assurances every time—so engineer buffers into the math upfront rather than negotiating inside a falling market.
:::
