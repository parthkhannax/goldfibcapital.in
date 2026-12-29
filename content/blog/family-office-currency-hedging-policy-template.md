---
slug: family-office-currency-hedging-policy-template
title: 'Family Office Currency Hedging Policy Template'
seo_title: 'Currency Hedging Policy Template for Family Offices'
short: Currency Hedging Policy Template
description: Practical FX hedging policy template for Indian family offices covering USD/INR forwards, collars, FEMA rules, and hedge ratios.
cluster: family-office
level: intermediate
order: 84
date: '2026-12-23'
keywords:
- currency hedging policy family office
- usd inr hedging strategy india
- family office fx risk template
- offshore portfolio currency hedge
- fema hedging guidelines rbi
- forward vs options fx hedge
answer: A family office currency hedging policy defines which foreign-currency assets and liabilities are hedged, approved instruments, hedge ratio bands, and counterparty credit limits. Rather than speculating on USD/INR direction, Indian desks typically leave long-term dollar growth equities unhedged for natural INR depreciation protection while hedging near-term capital calls and fixed-income cash flows.
takeaways:
- "Currency risk behaves differently across asset classes: dollar cash flows fund global diversification, whereas mismatched short-term liabilities create sharp funding shocks."
- Separating structural currency exposure (long-term USD assets) from transactional risk (known 12-month tuition or capital calls) prevents costly over-hedging.
- Hedging USD/INR via forward contracts locks certainty but incurs the interest-rate differential cost, which erodes bond yields if mismanaged.
- Every domestic hedge must comply with RBI FEMA underlying-exposure rules and be routed through Authorized Dealer (AD) Category-I banks.
faq:
- q: Should Indian family offices hedge long-term US equity holdings back into INR?
  a: Generally no. Over multi-year horizons, the rupee has historically depreciated against the US dollar by roughly 3% to 4% annually, making unhedged USD equities a natural purchasing-power hedge rather than an unwanted risk.
- q: When is active currency hedging essential?
  a: Hedge transactional exposures with fixed dates inside 12 to 24 months—such as foreign real estate instalments, university tuition commitments, offshore fund capital calls, or USD debt servicing obligations.
- q: What instruments are allowed for onshore FX hedging in India?
  a: Resident entities hedge documented underlying foreign-exchange exposures through Authorized Dealer banks using forwards, currency swaps, or plain-vanilla options within RBI FEMA regulations. Pure speculative currency bets without underlying exposure are prohibited.
- q: Who should approve changes to the FX hedge ratio?
  a: The Investment Committee sets target bands in the policy, while the CFO executes routine hedges inside those bands and reports mark-to-market positions, counterparty limits, and rollover costs quarterly.
cta:
  heading: Formalizing an institutional FX hedging policy?
  body: Goldfib Capital drafts FEMA-compliant currency policies, hedge-ratio bands, and counterparty tracking schedules for Indian family offices.
  subject: Currency hedging policy enquiry
sources:
- title: Reserve Bank of India — FEMA Foreign Exchange Hedging Master Direction
  url: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx
- title: IFSCA Banking and Foreign Exchange Framework (GIFT City)
  url: https://ifsca.gov.in/Legal/Regulations
- title: Cyril Amarchand Mangaldas — Cross-Border & FEMA Updates
  url: https://www.cyrilamarchandblogs.com/
---

When Indian family offices build offshore portfolios, educate next-generation heirs abroad, or sign USD fund commitments, exchange-rate swings stop being an abstract macro headline and become a direct balance-sheet risk. A formal **currency hedging policy** eliminates emotional FX guessing by setting clear rules on what to hedge, how much to lock in, and which instruments are permitted.

```viz
type: quadrant
title: "FX hedging decision matrix by exposure type"
x_label: "Time Horizon Certainty"
y_label: "Materiality to Liquidity"
quadrants:
  - "MONITOR"
  - "HEDGE 75%–100%"
  - "LEAVE UNHEDGED"
  - "PARTIAL / COLLAR"
points:
  - label: "12M Offshore Fund Calls"
    x: 0.85
    y: 0.88
    hl: true
  - label: "Overseas Tuition (Next 2Y)"
    x: 0.82
    y: 0.68
    hl: true
  - label: "Short-Term USD Debt"
    x: 0.78
    y: 0.56
  - label: "Long-Term US Equities"
    x: 0.22
    y: 0.24
  - label: "10Y Global PE Funds"
    x: 0.18
    y: 0.42
  - label: "Foreign Property Equity"
    x: 0.28
    y: 0.72
caption: "Policy framework separating short-dated, fixed-amount liabilities (hedge aggressively) from multi-year growth assets (retain natural USD hedge)."
```

## Core Policy Table: Target Hedge Ratios by Exposure

The centerpiece of any hedging policy is an unambiguous table linking each foreign-currency exposure to a permitted hedge band. That keeps the treasury desk disciplined when sudden rupee volatility tempts committees to chase spot prices.

| Exposure Category | Horizon | Target Hedge Ratio | Approved Instruments | Review Cadence |
| :--- | :--- | :--- | :--- | :--- |
| **Committed offshore calls** | 0–12 months | 75%–100% | FX forwards, matched USD cash | Monthly |
| **Lifestyle / tuition outlays** | 0–24 months | 75%–100% | Matched USD T-bills / forwards | Quarterly |
| **USD fixed-income sleeve** | 1–5 years | 0%–25% (policy choice) | Plain-vanilla swaps / forwards | Quarterly |
| **Global public equities** | 5+ years | 0% (unhedged core) | Natural INR depreciation hedge | Annual |
| **Long-term PE/VC NAV** | 7–10 years | 0% (unhedged) | None (avoid cash margin squeeze) | Annual |

### Understanding Forward Premium Mechanics

The cost of hedging USD/INR through a forward contract is **not** a bank guess about where the rupee will trade next year—it is dictated mechanically by **covered interest-rate parity**, essentially the short-term interest-rate gap between India and the United States. When Indian treasury yields sit materially higher than US treasury yields, selling USD forward allows an exporter to earn a premium, whereas an Indian family buying USD forward pays that spread on top of spot.

When US rates climb closer to Indian rates, forward-hedge costs compress dramatically—making short-term liability hedging remarkably cheap. Policy bands allow your CFO to evaluate those carry spreads objectively every quarter rather than relying on market commentary or headlines.

## Choosing Between Forwards, Natural Cash, and Options

Every hedge carries either an explicit premium or an opportunity cost. Holding matched USD liquidity in a GIFT City or offshore account avoids derivative margin calls altogether, whereas forward contracts lock a known INR rate without upfront option premiums.

```viz
type: bars
title: "Illustrative annual hedging cost / carry drag (%)"
unit: "%"
label_width: 230
highlight:
  - "Matched USD Cash Reserve"
  - "Zero-Cost Collar (Wide)"
data:
  - ["FX Forward (USD/INR Spread)", 2.1]
  - ["ATM Put Option (Protection)", 2.8]
  - ["Zero-Cost Collar (Wide)", 0.4, "Caps extreme upside"]
  - ["Matched USD Cash Reserve", 0.0, "Zero derivative friction"]
caption: "Illustrative annualized friction comparison; actual forward premiums fluctuate with US-India short-term interest-rate differentials."
```

::: example Illustrative Transactional Hedge
Suppose an Indian family office has a **USD 500,000** (Illustrative) offshore fund instalment due in 9 months. At an illustrative spot rate of ₹84/USD, the obligation equals **₹4.20 Cr**. Rather than hoping INR stays stable, the CFO buys a 9-month forward or parks matched dollars in a short-term USD deposit. If INR drops 5% before payment day, the hedge protects roughly **₹21 lakh** of unbudgeted cash leakage—preserving liquidity inside the [Commitment Liquidity Model](/blog/family-office-commitment-liquidity-modelling/).
:::

## Policy Template: Five Mandatory Sections

To turn these principles into a board-approved charter, embed five short clauses inside your [Investment Policy Statement](/blog/family-office-investment-policy-statement-ips/):
1. **Objective**: State explicitly that hedging exists strictly for risk reduction and cash-flow certainty—never for speculative FX trading profit.
2. **Permitted Entities & Instruments**: Restrict execution to approved AD Category-I banks and plain-vanilla forwards, swaps, or purchased options backed by documented underlying exposure under RBI FEMA guidelines.
3. **Counterparty Limits**: Cap total derivative exposure with any single banking counterparty (e.g., maximum 40% of gross notional) and require minimum domestic AAA / investment-grade credit ratings.
4. **Prohibited Structures**: Ban exotic knock-out/knock-in structures, leveraged accumulators, and naked option writing that generate unlimited downside during sharp currency shocks.
5. **Reporting & Reconciliation**: Mandate a quarterly FX dashboard showing gross unhedged exposure, hedged notional, mark-to-market profit/loss, and rollover costs across all entities.

### Layering Operational Controls Across Entities

Indian family offices often hold domestic assets under resident trusts while funding offshore allocations through LRS remittances, GIFT City IFSC vehicles, or overseas subsidiaries. Never aggregate FX hedges loosely in one email thread. Document every trade against its exact **legal entity, underlying invoice or capital-call notice, bank trade confirmation, and maturity date** so internal auditors can confirm strict FEMA compliance and prevent unauthorized rollover bets.

Require **dual authorization** (CFO maker plus Principal or Trustee checker) on every forward or option ticket exceeding preset notional thresholds, and maintain a live mark-to-market collateral buffer at your AD Category-I bank to absorb interim FX swings smoothly.

<p>CTA</p>

## Avoiding the Over-Hedging Trap

Many desks accidentally turn a prudent risk policy into a cash drain by locking multi-year equity holdings with rolling 12-month forwards. When the rupee depreciates sharply, the underlying US equity gains remain unrealized on paper—while the maturing short-term FX forward demands **immediate INR cash settlement** on the bank account.

Consider a second common mistake: **chasing spot rates after a sudden move**. Committees frequently ignore unhedged exposures during calm months and rush to lock forwards right after a sharp 5% rupee drop—locking in panic pricing just before conditions stabilize. Written policy bands replace reactive timing with calm, scheduled execution.

::: warn Match Hedge Maturity to Cash Realization
Never hedge illiquid private equity or real estate values with short-term cash-settled derivatives. Reserve active FX derivatives strictly for dated cash obligations, and coordinate long-term dollar weights through your [Asset Allocation Framework](/blog/family-office-asset-allocation-india/) and [Governance Constitution](/blog/family-office-governance-constitution/).
:::

## Annual Policy Review Checklist

Review the hedging charter every 12 months whenever interest-rate spreads, LRS rules, or offshore allocation targets shift materially. Confirm that every active forward or option carries a live underlying liability invoice, verify AD bank credit ratings and exposure limits, compare realized forward carry costs against unhedged spot outcomes across the past four quarters, and re-confirm whether next-generation education or offshore real estate instalments have moved inside the mandatory 24-month hedging window.
