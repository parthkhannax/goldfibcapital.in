---
slug: indian-telecom-data-centre-arpu-capex
title: "Indian Telecom and Data Centre Economics: ARPU, Churn, Spectrum Debt and MW Capex"
seo_title: "Indian Telecom & Data Centres: ARPU, Debt & MW Capex"
short: "Telecom & Data Centres: ARPU"
description: "Analyse Indian telecom and data centres: TRAI ARPU, SIM churn, AGR and spectrum debt, EBITDAaL, capex inflection, and MW hyperscale capex economics."
cluster: sectors
level: intermediate
order: 13
date: '2026-12-23'
keywords:
  - indian telecom sector analysis arpu
  - data centre economics mw capex india
  - spectrum debt agr liability telecom
  - telecom free cash flow inflection india
  - power usage effectiveness pue data centre
  - digital infrastructure valuation india
answer: "Indian telecom analysis focuses on operating leverage as 5G capex cools: roughly 65% to 75% of every ₹10 monthly ARPU hike drops straight into EBITDA, unlocking cash flow to retire spectrum and AGR debt. For Indian data centres, analysts model operational IT MW capacity, USD/kW colocation yields, Power Usage Effectiveness (PUE), and upfront capex per MW against long-term hyperscale leases."
takeaways:
  - "With India's wireless market largely consolidated around three private/surviving major operators, tariff hikes and 2G-to-4G/5G plan upgrades directly drive high-increment EBITDA."
  - "Always inspect total economic debt in telecom: combine bank borrowings, Ind AS 116 tower lease liabilities, deferred spectrum payables, and Adjusted Gross Revenue (AGR) dues."
  - "Data centre unit economics are closer to contracted power-and-real-estate annuities than software: electricity pass-through and sub-1.4 PUE cooling decide net margins."
  - "Avoid comparing telecom operators on P/E; heavy non-cash spectrum amortisation and legacy deferred tax assets distort net profit, making EV/EBITDA (ex-lease) and FCF yield decisive."
faq:
  - q: "Why does ₹10 higher ARPU transform Indian telecom EBITDA and FCF so powerfully?"
    a: "Wireless networks carry predominantly fixed tower rentals, energy, fibre maintenance, and spectrum costs regardless of whether a subscriber pays ₹190 or ₹210 monthly. After deducting roughly 8% licence fee/spectrum usage charges and modest GST/dealer commissions, ~65% to 75% of incremental tariff-hike revenue drops directly to EBITDA, funding massive deleveraging."
  - q: "What is Ind AS 116 lease liability distortion in Indian telecom EV/EBITDA?"
    a: "Under Ind AS 116, long-term tower rental payments shift out of operating expenses into depreciation and finance cost, mechanically boosting reported EBITDA by 800 to 1,200 bps while adding large lease liabilities to net debt. Always compare operators on consistent EBITDA-after-Leases (EBITDAaL) and lease-adjusted net debt."
  - q: "How much does it cost to build 1 MW of hyperscale data centre capacity in India?"
    a: "Building Tier-III/IV hyperscale colocation data centre capacity (land, civil shell, redundant cooling, DG backup, UPS, and high-voltage substation feed) typically costs roughly ₹45 to ₹65 crore per IT MW (USD 5.5–7.5 million/MW), rising further for liquid-cooled high-density AI GPU racks. Typical stabilised yields on cost range between 11% and 14% EBITDA yield."
cta:
  heading: "Modelling ARPU flow-through or Indian hyperscale MW capex?"
  body: "Goldfib Capital builds telecom deleveraging waterfalls and data-centre unit-economic sheets covering TRAI ARPU tracks, spectrum instalment schedules, EBITDAaL, and MW lease ramps."
  subject: "Telecom and data centre research enquiry"
sources:
  - title: "Telecom Regulatory Authority of India (TRAI), Performance Indicator Reports (Sep 2026)"
    url: "https://www.trai.gov.in/"
  - title: "Press Information Bureau (PIB), Telecom Subscription & ARPU Releases"
    url: "https://pib.gov.in/"
  - title: "Ministry of Electronics and Information Technology (MeitY) Digital Infra Updates"
    url: "https://www.meity.gov.in/"
---

Indian digital infrastructure sits at an inflection point. Per TRAI's quarter-ending September 2026 Performance Indicator Report, India crossed **1,367.9 million telephone subscribers** and **1,107.7 million broadband subscribers**, while blended wireless **ARPU stood near ₹190.34/month** (data realisation ~₹6.95/GB)—still among the lowest globally. Simultaneously, cloud localisation, sovereign AI compute, and enterprise workloads are accelerating multi-gigawatt **data centre buildouts** across Mumbai, Chennai, Hyderabad, Noida, and Pune. Understanding both layers separates cash-flow compounders from perpetual capex sinks. Pair this guide with [power sector transmission analysis](/blog/india-power-generation-transmission-capex-guide/) and [free cash flow capex cycles](/blog/free-cash-flow-conversion-capex-cycles/).

## Telecom Unit Economics: ARPU, Churn, and Operating Leverage

Following decade-long consolidation, wireless telecom behaves as a **high-fixed-cost network utility**. Analysts monitor four core operational inputs every quarter:
- **Wireless ARPU & Postpaid Mix:** Postpaid, international roaming, and 5G Fixed Wireless Access (FWA) home broadband anchor sticky higher-ARPU tiers. Track whether ARPU gains stem from headline **tariff repair** or organic **2G-to-smartphone migration**.
- **Monthly Subscriber Churn:** High churn (above 2.5% to 3.0% monthly) wastes SIM acquisition costs and signals poor urban 5G indoor coverage.
- **Data Usage & Capex Intensity (Capex / Sales):** During heavy 4G or 5G rollout peaks, Capex/Sales spikes to 25% to 35%, absorbing all operating cash flow. Inflection arrives when radio capex normalises below **14% to 17% of revenue**, flipping FCF yield steeply positive.

```viz
type: line
title: "Illustrative Indian telecom transition: capex intensity vs FCF margin (% of sales)"
x: ["FY22", "FY23", "FY24", "FY25", "FY26E", "FY27E"]
series:
  - name: "Capex / Revenue (%)"
    values: [23.0, 29.5, 28.0, 19.5, 16.0, 14.2]
  - name: "FCF / Revenue (%)"
    values: [7.5, 3.2, 6.8, 15.4, 21.0, 24.8]
    dashed: true
unit: "%"
decimals: 1
caption: "Illustrative telecom capex cycle: As peak 5G radio rollout tapers toward maintenance levels, steady ARPU growth translates directly into surging free cash flow."
```

## Dissecting Economic Debt: Spectrum, AGR, and Lease Liabilities

The classic trap in telecom equity analysis is reading only **bank borrowings** on the balance sheet. Telecom operators carry four distinct liability layers:
1. **Bank & Bond Debt:** Conventional term loans and NCDs.
2. **Deferred Spectrum Liabilities:** Long-duration sovereign instalments owed to the Department of Telecommunications (DoT) for past spectrum auctions.
3. **AGR Dues:** Statutory Adjusted Gross Revenue obligations carrying government-defined interest accruals.
4. **Ind AS 116 Tower Lease Liabilities:** Present value of future tower tenancy payments to TowerCos.

```viz
type: waterfall
title: "Illustrative telecom ₹20 monthly ARPU hike flow-through per subscriber (₹)"
prefix: "₹"
unit: ""
decimals: 1
steps:
  - ["Gross Tariff Hike", 20.0]
  - ["GST Leakage (18% incl.)", -3.1]
  - ["Licence Fee (8% AGR)", -1.4]
  - ["Dealer / Churn Friction", -1.2]
  - ["=Incremental EBITDA", 14.3]
caption: "Illustrative per-subscriber economics: Over 70% of gross tariff hikes flow straight into incremental EBITDA, demonstrating massive fixed-network operating leverage."
```

## Data Centre Economics: MW Capacity, PUE, and Yield on Cost

Hyperscale data centres operate more like **specialised real estate + reliable power utilities** than tech startups. Cloud giants (hyperscalers) sign **5- to 10-year colocation leases** denominated per kilowatt of critical IT power load (`USD/kW/month`, typically USD 75 to USD 110/kW/month in Indian metros).

Three technical ratios determine sustainable returns:
- **IT Load MW (Operational vs Committed vs Pipeline):** Value operational leased megawatts differently from shell-ready power-awaiting land banks.
- **Power Usage Effectiveness (PUE):** Ratio of total facility energy drawn (including air-conditioning/cooling) divided by IT server power. Moving PUE from 1.65 down to **1.35** drastically improves sustainability and cost competitiveness; electricity itself is generally passed through at cost to hyperscale tenants.
- **Substation Power & Subsea Cable Access:** Reliable dual-grid power feeds (100+ MW substations) and landing-station proximity (especially Mumbai and Chennai) act as real physical moats against commoditised land speculators.

```viz
type: columns
title: "Illustrative Indian hyperscale data centre capex per IT MW (₹ Cr/MW)"
prefix: "₹"
unit: " Cr"
decimals: 1
data:
  - ["MEP / Cooling / UPS", 26.5]
  - ["Civil Shell & Land", 14.0]
  - ["HV Substation & Power", 9.5]
  - ["Fibre & Soft Costs", 5.0]
highlight: ["MEP / Cooling / UPS"]
caption: "Illustrative ₹55 Cr/MW Tier-III build cost: Mechanical, electrical, and cooling systems dominate capital expenditure—and determine depreciation and replacement cycles."
```

## Sector KPIs and Forensic Red Flags

| Metric | Healthy Institutional Benchmark | Forensic Red Flag | Analytical Check |
| :--- | :--- | :--- | :--- |
| **Telecom EBITDAaL Margin** | 38%–46% (India private leaders) | Quoting Ind AS EBITDA ignoring tower leases | Standardise lease-adjusted debt & cash flow |
| **Net Debt / EBITDAaL** | <2.2x (trending down via FCF) | >4.5x with impending AGR moratorium expiry | Check annual principal & DoT maturity wall |
| **Capex / Sales (Steady-State)** | 14%–17% (ex-new spectrum auctions) | Persistent >25% post-5G without ARPU jump | Test incremental RoIC on 5G monetisation |
| **DC Contracted Utilisation** | >80% pre-leased on Year-2 cohorts | Building speculative MW shells uncontracted | Check WALE (weighted avg lease expiry >6 yrs) |
| **DC EBITDA Margin (ex-power pass-thru)** | 65%–75% net rental basis | Comparing net vs gross-power inflated revenue | Strip electricity pass-through before EV/Sales |

::: warn Red flags to check first
Check three structural nuances before valuing telecom or data centre assets:

- **Spectrum renewal cliffs & 6G uncertainty:** Free cash flow looks permanently elevated only until the next major sovereign spectrum auction or hardware replacement wave forces fresh deferred liabilities onto the balance sheet.
- **Data centre revenue gross-up distortions:** Some operators include pass-through grid power inside top-line revenue while others report net colocation fees. Comparing EV/Revenue without adjusting for power distorts peer rankings completely.
- **Over-reliance on single hyperscaler anchors:** If one global cloud tenant holds 45%+ of campus MW capacity, lease renewal pricing leverage flips sharply toward the buyer after Year 7.
:::

## Valuation: EV/EBITDAaL, SOTP, and Replacement Yield

Value integrated telecom operators using **SOTP**—separating core domestic wireless (valued on **EV/EBITDAaL** of 8x to 12x or **DCF** explicit FCF trajectory), enterprise/home broadband, Africa/international subsidiaries, and tower/data-centre affiliates.

::: example Worked valuation: Hyperscale data centre campus economics (Illustrative)
Consider a **50 IT MW Tier-III campus** in Navi Mumbai built at ₹55 Cr/MW (**₹2,750 crore total capex**), leasing at USD 92/kW/month (~₹7,700/kW/month at ₹83.7/$) net of electricity pass-through once stabilised at 90% utilisation (45 MW billed).

- **Annual Net Colocation Revenue:** `45,000 kW × ₹7,700 × 12 = ₹415.8 crore`.
- **Operating Margin (net of staff/maintenance/security):** ~72%, generating **₹299.4 crore stabilised EBITDA**.
- **Unlevered Yield on Cost:** `₹299.4 Cr / ₹2,750 Cr = 10.9%`. At a 7.8% institutional digital-infra cap rate, stabilised asset value approximates **₹3,838 crore** (1.40x build cost), confirming value creation once power access and anchor leases lock in.
:::

For standalone data centres, compare **EV per Operational MW** and **Stabilised Yield on Cost (11%–14%)** against REIT cap rates (7%–8.5%) plus [debt-coverage stress tests](/blog/dcf-valuation-indian-companies/) and [annual report lease footnotes](/blog/reading-indian-annual-report-checklist/).
