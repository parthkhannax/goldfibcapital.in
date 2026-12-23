---
slug: india-power-generation-transmission-capex-guide
title: "India Power Generation and Transmission Guide: PLF, Regulated RoE, TBCB and DISCOM Dues"
seo_title: "India Power Sector Guide: PLF, RoE, TBCB & DISCOMs"
short: "Power: PLF, RoE, TBCB & Dues"
description: "Institutional guide to Indian power generation and transmission stocks: thermal PLF, CERC regulated RoE, TBCB bidding returns, CWIP and DISCOM receivables."
cluster: sectors
level: intermediate
order: 6
date: '2026-12-23'
keywords:
  - india power sector analysis guide
  - thermal plant load factor plf india
  - regulated roe cerc power utilities
  - tbcb transmission bidding economics
  - discom dues receivable days power
  - power transmission capex valuation india
answer: "Analysing Indian power generation and transmission utilities starts with separating regulated cost-plus equity returns from competitive Tariff-Based Competitive Bidding (TBCB) and merchant power volatility. Institutional analysts track Plant Load Factor (PLF), Plant Availability Factor (PAF), Regulated Equity capitalisation, TBCB project IRRs, CWIP execution cycles, and State DISCOM receivable ageing before choosing between P/B and EV/EBITDA valuation."
takeaways:
  - "Regulated thermal generators and transmission utilities earn a fixed post-tax Return on Equity (typically 15.0% to 15.5% under CERC norms) on approved equity, turning CWIP capitalisation directly into earnings."
  - "Under two-part thermal PPAs, Plant Availability Factor (PAF) protects fixed-cost recovery even when grid demand dips, while Plant Load Factor (PLF) drives efficiency incentives."
  - "Transmission utilities face minimal fuel or demand risk, making execution speed and competitive TBCB tariff discipline the primary drivers of equity IRR."
  - "Always inspect State DISCOM overdue receivables and Late Payment Surcharge (LPS) scheme repayments alongside headline accrual EBITDA."
faq:
  - q: "What is the difference between PLF and PAF in Indian thermal power utilities?"
    a: "Plant Load Factor (PLF) measures actual electricity generated divided by theoretical maximum capacity. Plant Availability Factor (PAF) measures the share of hours a plant was mechanically ready to generate upon grid call. Under regulated two-part Power Purchase Agreements, full fixed costs and regulated RoE are recovered as long as PAF exceeds the normative threshold (usually 85%), insulating utilities from off-peak grid curtailment."
  - q: "How do CERC regulated RoE norms compare with TBCB transmission projects?"
    a: "Legacy cost-plus projects approved by CERC earn regulated RoE (typically 15.0% to 15.5% base plus operational incentives) on 30% normative equity, passing through debt interest and tax. TBCB projects are awarded on fixed 35-year levelised tariffs won via reverse auction; sponsors assume construction, interest-rate, and Right-of-Way cost risks in exchange for potential equity IRRs of 12% to 16% if executed cheaply."
  - q: "Why does India's renewable surge increase rather than eliminate thermal and transmission capex?"
    a: "Solar generation peaks between 10 am and 4 pm, leaving steep evening ramp-up deficits when household air-conditioning demand spikes after sunset. Until grid-scale storage scales economically, baseload thermal plants provide dispatchable night-time stability, while high-voltage transmission corridors (HVAC and HVDC) must expand rapidly to evacuate remote Rajasthan and Gujarat renewable energy to demand centres."
cta:
  heading: "Tracking Regulated Equity capitalisation across power utilities?"
  body: "Goldfib Capital builds asset-level power generation and transmission models linking TBCB win pipelines, CERC tariff orders, CWIP commissioning dates, and DISCOM cash collections."
  subject: "Power & transmission research enquiry"
sources:
  - title: "Central Electricity Authority (CEA), Monthly Installed Capacity Reports"
    url: "https://cea.nic.in/"
  - title: "Press Information Bureau (PIB), Ministry of Power FY2025-26 Capacity Updates"
    url: "https://pib.gov.in/"
  - title: "Central Electricity Regulatory Commission (CERC) Tariff Regulations"
    url: "https://cercind.gov.in/"
---

India's electricity sector has crossed a historic capacity milestone. Official FY 2025–26 Central Electricity Authority (CEA) and Ministry of Power updates place total installed generation capacity above 550 GW, with non-fossil sources crossing 300 GW (over 54% of installed capacity). Yet grid demand keeps climbing at 6% to 8% annually, forcing simultaneous investment in **peaking baseload thermal plants** and **high-voltage interstate transmission corridors**. Analysing these utilities demands a completely different toolkit from industrial cyclicals. Pair this guide with our [renewable energy and BESS economics primer](/blog/indian-renewable-energy-solar-bess-economics/) and [free cash flow conversion framework](/blog/free-cash-flow-conversion-capex-cycles/).

## India's Shifting Capacity Mix vs Dispatch Reality

Installed capacity shares exaggerate renewable generation contribution because solar and wind generate intermittently across the day. Understanding the difference between **installed gigawatts (GW)** and **dispatched gigawatt-hours (GWh)** prevents faulty thermal-decline forecasts. Coal-fired thermal capacity still carries over two-thirds of actual base electricity generation and evening peak ramps, keeping legacy fleet Plant Load Factors (PLFs) elevated near 65% to 75% across efficient pithead stations.

```viz
type: stacked
title: "Illustrative India power capacity mix vs peak-hour dispatch share (%)"
series: ["Thermal / Coal", "Solar & Wind", "Hydro, Nuclear & Other"]
rows:
  - label: "Installed Capacity (GW)"
    values: [43, 38, 19]
  - label: "Annual Energy Gen (BU)"
    values: [71, 16, 13]
  - label: "Evening Peak (8 PM)"
    values: [78, 4, 18]
unit: "%"
label_width: 190
caption: "Illustrative structural snapshot: While non-fossil capacity exceeds half of installed GW, evening peak reliability relies heavily on dispatchable thermal and hydro assets."
```

## Regulated Cost-Plus vs TBCB vs Merchant Power

Every listed Indian power company blends up to three distinct commercial contracts. Assigning a single EV/EBITDA multiple without mapping the contract mix hides dramatic risk differences:

1. **Regulated Cost-Plus (CERC / SERC):** Utilities recover fuel cost pass-throughs, O&M norms, depreciation, interest on debt, and a **fixed post-tax RoE (typically 15.0% for new generation/transmission, 15.5% for legacy)** on 30% normative equity. Earnings grow directly with **Regulated Equity capitalisation** as CWIP projects commission.
2. **Tariff-Based Competitive Bidding (TBCB):** Developers lock in a fixed 35-year annuity tariff via reverse auction (standard across interstate transmission lines). Returns depend entirely on avoiding construction delays, securing cheap refinancing post-commissioning, and clearing Right-of-Way (RoW) forest corridors smoothly.
3. **Merchant / Exchange Power:** Uncontracted capacity sold on IEX day-ahead or real-time markets captures huge upside during heatwave shortages (up to the ₹10/kWh regulatory cap) but faces sharp margin collapse during monsoon hydro surges or solar midday gluts.

```viz
type: flow
title: "How regulated equity capitalisation creates utility earnings growth"
steps:
  - title: "Project Approval & Financial Closure"
    sub: "70:30 normative debt-to-equity funding structure locked in; CWIP builds on balance sheet with zero P&L revenue recognition."
    tag: "CWIP Phase"
  - title: "Commercial Operation Date (COD)"
    sub: "Asset transfers from CWIP to Regulated Gross Block. Debt interest and depreciation begin hitting the P&L alongside full tariff billing."
    tag: "COD Milestone"
  - title: "Regulated RoE & Incentive Capture"
    sub: "Base 15.0%–15.5% post-tax RoE plus PAF availability bonuses and heat-rate efficiency savings compound steady cash flows."
    tag: "Cash Annuity"
caption: "Illustrative CERC regulatory loop: Earnings visibility locks in the moment approved CWIP transfers to commercial regulated equity."
```

## Utility KPIs, Balance Sheets, and Forensic Red Flags

Because power assets operate with 70% debt funding and 25-to-35-year lifespans, headline P/E ratios frequently mislead during heavy capex phases. Track the operational metrics and red flags below.

| KPI / Metric | Healthy Institutional Benchmark | Forensic Red Flag | Why It Matters |
| :--- | :--- | :--- | :--- |
| **Plant Availability Factor (PAF)** | >85% (normative fixed-cost floor) | Dropping <80% from coal or turbine outage | Triggers under-recovery of fixed costs & RoE |
| **Thermal PLF (Pithead vs Coastal)** | 70%–85% (pithead stations) | Falling PLF without coal supply explanation | Cuts efficiency & PLF incentive bonuses |
| **Transmission Availability** | >99.5% annual availability | Persistent tower collapse or RoW outages | Reduces incentive payouts & attracts penalties |
| **DISCOM Receivable Days** | <60–75 days (incl. LPS inflows) | Rising >120 days + unbilled regulatory assets | Signals accrual profits lacking cash backing |
| **Debt Cost vs Project IRR** | Spread >300 bps (TBCB post-COD) | High floating debt without refinancing lock | Interest spikes erode leveraged equity IRRs |
| **CWIP / Gross Block** | 25%–50% backed by signed PPAs | Heavy uncontracted CWIP without coal linkage | Risk of stranded assets & impairment |

```viz
type: bars
title: "Illustrative equity return profile across Indian power contract models (%)"
unit: "%"
label_width: 240
data:
  - ["Regulated Thermal (Base + Inc.)", 17.5, "Low demand risk"]
  - ["Regulated Transmission (Legacy)", 15.5, "Annuity cash flow"]
  - ["TBCB Transmission (Refinanced)", 14.2, "Execution sensitive"]
  - ["Peaking Gas / Pumped Hydro", 13.8, "Storage premium"]
  - ["Merchant Coal (Mid-Cycle)", 11.5, "High price variance"]
highlight: ["Regulated Thermal (Base + Inc.)", "TBCB Transmission (Refinanced)"]
caption: "Illustrative levered equity RoE bands: Regulated cost-plus utilities trade volatility for highly predictable compounding on capitalised equity."
```

::: warn Red flags to check first
Check three utility-specific accounting items before relying on reported net profit:

- **Regulatory Deferral Account Balances (Ind AS 114):** State utilities and integrated distribution licensees can park unapproved tariff hikes on the balance sheet as "regulatory assets", reporting paper profits while cash stays stuck awaiting future tariff orders.
- **Late Payment Surcharge (LPS) distortions:** Verify whether falling receivable days reflect genuine operational collection from State DISCOMs or merely government-mandated instalment plans masking structurally weak distribution finances (AT&C losses still above 15%).
- **Aggressive depreciation or maintenance deferral:** Extending plant useful lives lowers non-cash depreciation, artificially inflating RoE on ageing thermal fleets needing expensive Flue Gas Desulphurisation (FGD) retrofits.
:::

## Valuation: P/B on Regulated Equity vs SOTP

For legacy regulated generators and transmission monopolies, **Price-to-Regulated-Equity (P/B)** links directly to Gordon Growth economics: a utility compounding Regulated Equity at 10% annually while earning 17% RoE against an 11.5% Cost of Equity justifies trading at **1.8x to 2.2x regulated book value**. Never forget that listed power PSUs often hold fast-growing green subsidiaries or pumped-hydro platforms inside their consolidated accounts; strip those out using a **Sum-of-the-Parts (SOTP)** model alongside [DCF valuation principles](/blog/dcf-valuation-indian-companies/) and [NTPC Green renewable valuation checks](/blog/ntpc-green-energy-ipo-renewable-valuation/).

::: example Worked valuation: Regulated utility equity bridge (Illustrative)
Consider an illustrative transmission utility holding **₹40,000 crore of operational Regulated Equity**, **₹12,000 crore CWIP** (normative 30% equity slice = ₹3,600 crore commissioning over 24 months), and earning 16.5% sustainable post-tax RoE (15.0% base + 1.5% availability incentive).

- **Annual Core PAT** on operational equity: `₹40,000 Cr × 16.5% = ₹6,600 crore`.
- **Two-Year Incremental PAT** upon CWIP COD: `₹3,600 Cr × 15.5% = ₹558 crore` (+8.5% visible earnings step-up before new TBCB bids).
- Using justified P/B at 11.5% CoE and 6.0% nominal growth: `(16.5% − 6.0%) / (11.5% − 6.0%) = 1.91x` book on legacy regulated equity, valuing core equity near **₹76,400 crore** before assigning incremental NPV to future TBCB wins.
:::

Watch interest-rate sensitivity closely. Utilities act as **long-duration bond proxies**: a 100 bps rise in India's 10-year G-sec yield raises Cost of Equity directly, compressing justified P/B multiples even when operational availability holds above 99.5%.
