---
slug: indian-semiconductor-osat-economics-india
title: "Semiconductor Fab & OSAT Economics in India: Capex Subsidies, Yields and Depreciation"
seo_title: "Indian Semiconductor & OSAT Economics: Capex & Yields"
short: "Semiconductors: OSAT & Fab Math"
description: "Analyse Indian semiconductor fab and OSAT projects: capex subsidies, wafer yields, depreciation drag, utility intensity, and payback economics."
cluster: sectors
level: advanced
order: 22
date: '2026-12-23'
keywords:
  - indian semiconductor osat economics
  - atmp vs wafer fab capex india
  - india semiconductor mission subsidy
  - semiconductor yield depreciation drag
  - mature node wafer fab economics
  - semiconductor packaging analysis india
answer: "Indian semiconductor economics hinge on distinguishing wafer fabrication (high capex, multi-year yield ramps, extreme utility intensity) from OSAT/ATMP packaging and testing (lower capex, faster commissioning, thin conversion margins). Analysts evaluate projects strictly after central and state capex subsidies, modelling depreciation schedules, wafer-start utilisation, first-pass yield curves, ultra-pure water and power tariffs, and binding customer offtake agreements."
takeaways:
  - "Capital subsidies of up to 50% central plus state matching lower net invested capital dramatically, lifting equity IRRs even on mature-node fabs and OSAT lines."
  - "Depreciation dominates semiconductor unit costs; running a mature fab below 75% wafer-start utilisation makes fixed-cost recovery virtually impossible."
  - "Yield curves determine profitability: moving packaging or wafer yields from 88% to 97% drops unit cost sharply without adding incremental capex."
  - "Ultra-pure water, uninterrupted power, specialty gases, and cleanroom supply ecosystems matter as much to operating costs as land grants and tax holidays."
faq:
  - q: "What is the economic difference between a wafer fab and an OSAT facility?"
    a: "A wafer fab transforms raw silicon wafers into patterned integrated circuits using photolithography and etching—requiring multibillion-dollar capex and 3 to 4 years to stabilise yields. An OSAT (Outsourced Semiconductor Assembly and Test) or ATMP plant cuts, packages, and tests finished dies, needing roughly one-tenth the capex and reaching commercial runs far faster."
  - q: "How do capital subsidies alter depreciation in financial statements?"
    a: "Under Indian accounting standards (Ind AS 20), capital grants are either deducted from the carrying value of fixed assets—directly reducing annual depreciation expense—or deferred on the balance sheet and amortised to income over the asset's useful life. Always standardise both methods when comparing peer EBITDA and EBIT."
  - q: "Why do Indian fabs focus on mature nodes (28nm to 110nm) instead of leading edge?"
    a: "Leading-edge nodes (below 7nm) require extreme ultraviolet (EUV) lithography, massive ecosystem depth, and capex exceeding USD 15–20 billion per fab. Mature nodes serve automotive microcontrollers, power management ICs, display drivers, and industrial chips with stable lifecycles, far lower capex, and proven technology-licensing partners."
cta:
  heading: "Underwriting India's emerging semiconductor value chain?"
  body: "Goldfib Capital builds project-level models across fab and OSAT capex tranches, Ind AS 20 grant accounting, yield ramps, and captive ecosystem revenue pools."
  subject: "Semiconductor economics research enquiry"
sources:
  - title: "India Semiconductor Mission (ISM), Ministry of Electronics and Information Technology"
    url: "https://www.meity.gov.in/"
  - title: "Press Information Bureau (PIB), Semiconductor Fab and ATMP Approvals"
    url: "https://pib.gov.in/"
  - title: "India Brand Equity Foundation (IBEF), Semiconductors Sector Overview"
    url: "https://www.ibef.org/"
---

India's semiconductor push—anchored by the India Semiconductor Mission (ISM)—has catalysed domestic wafer fabrication, Outsourced Semiconductor Assembly and Test (OSAT), and compound semiconductor projects. For institutional equity and credit analysts, these assets behave more like heavy capital-intensive infrastructure combined with precision manufacturing than asset-light electronics assembly. Compare downstream assembly dynamics in our [EMS manufacturing KPIs guide](/blog/indian-ems-electronics-manufacturing-kpis/) and capital-cycle discipline in [free-cash-flow conversion during capex cycles](/blog/free-cash-flow-conversion-capex-cycles/).

## Fab vs OSAT Capital Intensity and Value Chain

The semiconductor manufacturing flow divides sharply between front-end wafer fabrication and back-end assembly, testing, marking, and packaging (ATMP/OSAT). Front-end fabs demand extreme capital intensity, ultra-cleanrooms, and multi-year tooling installation timelines, whereas back-end OSAT facilities require lower upfront capital, modular expansion tranches, and shorter qualification windows.

Because fixed depreciation consumes a dominant share of total unit cost in front-end fabs, **EBITDA margins appear artificially high** (often 35% to 50% at scale) while net EBIT and free cash flow remain thin until assets approach peak wafer-start utilisation. Evaluating semiconductor plants on EV/EBITDA without auditing maintenance capex and tool-replacement cycles materially misprices economic cash generation.

```viz
type: flow
title: "Semiconductor manufacturing lifecycle: capex concentration & cash-flow drag"
steps:
  - title: "Design & IP Licensing"
    tag: "Asset-Light"
    sub: "Chip architecture, EDA tools, and mask sets; high gross margins and zero cleanroom depreciation."
  - title: "Front-End Wafer Fab (28nm–110nm)"
    tag: "Peak Capex"
    sub: "Photolithography, deposition, etching; 3–4 year build, massive depreciation and utility load."
  - title: "Probe & Wafer Sort"
    tag: "Quality Gate"
    sub: "Electrical testing of individual dies on wafer prior to dicing; flags yield leaks early."
  - title: "OSAT / ATMP Packaging & Final Test"
    tag: "Modular Scale"
    sub: "Dicing, wire-bonding or flip-chip, moulding, thermal test; faster payback and lower capex."
  - title: "Module / PCB Integration"
    tag: "EMS Downstream"
    sub: "Mounted onto boards for automotive, telecom, industrial, and consumer OEM box-builds."
caption: "Illustrative value-chain sequence: Capital intensity and execution lag peak at front-end wafer fabrication before stepping down sharply at back-end packaging."
```

## Yield Ramps, Utilisation, and Operating Leverage

Two operational ratios govern unit economics inside both fabs and OSAT plants: **capacity utilisation** (actual wafers or units started versus rated tool capacity) and **first-pass yield** (percentage of dies or packages passing electrical and reliability tests without rework or scrap).

During initial commercial runs, customer qualification lots consume cleanroom capacity while producing minimal sellable revenue. Moving yield from 82% to 96% spreads nearly identical depreciation, specialty-gas, power, and labour costs across 17% more good units—dropping cash cost per chip sharply. Analysts must model explicit 8- to 16-quarter ramp curves rather than inserting steady-state peer margins from Year 1.

```viz
type: columns
title: "Illustrative OSAT/ATMP unit cost index by plant utilisation (%) — 85% = 100"
unit: ""
data:
  - ["30% Util.", 172]
  - ["45% Util.", 138]
  - ["60% Util.", 118]
  - ["75% Util.", 106]
  - ["85% Util.", 100]
  - ["92% Util.", 95]
highlight: ["85% Util.", "92% Util."]
caption: "Illustrative index: Fixed cleanroom depreciation and base utilities push per-unit costs up sharply whenever throughput drops below 70% capacity."
```

## Subsidy Accounting, Utility Tariffs, and Offtake Risk

Fiscal support fundamentally reshapes Indian semiconductor project returns across both mature-node wafer fabrication and back-end packaging plants. Central capital subsidies paired with state matching grants frequently reduce a sponsor's net project equity burden substantially, though the exact timing of **milestone-linked disbursement** determines bridge-debt interest costs throughout the multi-year cleanroom construction window.

Check **Ind AS 20** accounting treatment carefully. Deducting capital grants directly from gross block reduces annual depreciation and boosts EBIT, whereas deferring grants onto the balance sheet keeps depreciation higher while feeding offsetting income each year. Beyond subsidies, scrutinise dedicated **ultra-pure water (UPW)** supply, dual-feed power reliability (a millisecond voltage dip can ruin millions in mid-process wafers), and binding **take-or-pay offtake contracts** with parent or JV technology partners.

## Sector KPIs and Forensic Red Flags

Evaluating capital-heavy semiconductor entrants requires tracking project execution, grant cash receipts, tool-utilisation curves, and ongoing maintenance capex alongside yield progression. The benchmarks below highlight the primary operational and accounting disclosures separating bankable fabs and OSAT plants from under-utilised cleanroom assets burdened by fixed depreciation and utility overheads.

| Metric | Institutional Benchmark | Forensic Red Flag | Why It Matters |
| :--- | :--- | :--- | :--- |
| **Net Project Cost (Post-Grant)** | 25%–35% sponsor-funded share | Delayed state tranche disbursements | Inflates bridge debt and IDC burden |
| **Wafer-Start / Line Utilisation** | 80%–90% mature steady-state | <60% past Year 3 post-commission | Fixed depreciation traps EBIT negative |
| **First-Pass Yield** | >95% (OSAT), >90% (mature fab) | Undisclosed scrap / test failure spikes | Directly multiplies effective cost per die |
| **Maintenance Capex / Sales** | 8%–12% (OSAT), 15%–25% (fab) | Modelling <3% maintenance spend | Overstates sustainable free cash flow |
| **Captive / JV Offtake Mix** | >50% contracted anchor volume | 100% merchant spot exposure | High cyclicality during global chip gluts |
| **Grant Receivable Ageing** | Disbursed per milestone audits | Unreconciled milestone disputes | Creates sudden liquidity shortfalls |

::: note Check adjacent chemical & gas beneficiaries too
Semiconductor fabs and OSAT plants generate durable domestic pull-through for electronic-grade specialty gases, hydrofluoric acid, ultra-pure solvents, photomasks, lead frames, and epoxy moulding compounds. Audit purity qualification timelines carefully—suppliers often spend 12 to 24 months clearing fab audits before recurring revenue ramps. Cross-check purity moats with our [specialty chemicals analysis framework](/blog/specialty-chemicals-china-plus-one-india-kpis/).
:::

## Valuation: Separating Project NPV from Speculative Optionality

Traditional trailing P/E ratios break down completely during multi-year semiconductor buildouts dominated by pre-operative expenses and cleanroom depreciation ramps. Analysts instead value listed entrants via risk-adjusted project NPV and capital-subsidy-adjusted EV/Invested Capital, explicitly discounting projected cash flows for construction delays, yield learning curves, and global silicon pricing cycles.

When benchmarking Indian projects against global peers in Taiwan, Malaysia, or Vietnam, always adjust enterprise values for **upfront government grants** and **lower domestic engineering wages** while penalising higher logistics friction for imported specialty chemicals, wafers, and photomasks. Track **tool-warranty expiry timelines** and spare-parts servicing agreements inside joint-venture disclosures, as reliance on foreign technology partners creates ongoing royalty outflows that reduce steady-state EBITDA margins throughout the asset's economic life.

::: example Worked check: Ind AS 20 grant impact on EBIT (Illustrative)
Assume an OSAT plant costs **₹3,000 crore** gross with a **₹1,500 crore** capital grant and a 10-year useful life. If management nets the grant off gross block, annual depreciation is **₹150 crore**. If management instead keeps gross block at ₹3,000 crore and amortises the deferred grant separately, depreciation shows **₹300 crore** offset by **₹150 crore** of other income. Economic cash flow is identical—but unadjusted EBIT, EBITDA, and asset-turnover comparisons diverge sharply unless normalised.
:::

When assessing conglomerates announcing fab or OSAT joint ventures, ring-fence parent cash-flow pledges and contingent guarantees by pairing this framework with our [power and transmission capex guide](/blog/india-power-generation-transmission-capex-guide/).
