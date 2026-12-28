---
slug: ebitda-vs-ebit-vs-pbt-which-metric-fits
title: "EBITDA vs EBIT vs PBT: Choosing the Right Earnings Metric for Indian Sectors"
seo_title: "EBITDA vs EBIT vs PBT: Which Profit Metric Fits India?"
short: "EBITDA vs EBIT vs PBT guide"
description: "Compare EBITDA, EBIT, and PBT with exact formulas, Ind AS maintenance capex nuances, and a ₹ crore Indian manufacturing vs IT sector worked example."
cluster: research
level: beginner
order: 66
date: '2026-12-23'
keywords:
  - EBITDA vs EBIT vs PBT
  - operating profit metric India
  - maintenance capex vs depreciation
  - Ind AS 116 EBITDA distortion
  - profit before tax valuation India
  - choosing valuation metric sector
answer: "EBITDA measures operating cash earnings before depreciation, amortisation, interest, and taxes; EBIT subtracts non-cash depreciation and amortisation to approximate capital intensity; and PBT subtracts finance costs and adds non-operating other income. Use EV/EBITDA for capital-light peers with similar asset lives, EV/EBIT where maintenance capex differs sharply, and P/PBT or P/E for banks and NBFCs."
takeaways:
  - "EBITDA ignores depreciation, making asset-heavy businesses with rising maintenance capex appear far more profitable than the cash they actually generate."
  - "EBIT accounts for asset wear and tear, so it outperforms EBITDA when comparing Indian manufacturers, airlines, or hospitals with different depreciation schedules."
  - "PBT includes both interest expense and treasury 'other income', making it the right anchor for financial lenders and cross-checks against uneven tax rates."
  - "Never quote standalone EBITDA multiples without checking free cash flow conversion (CFO minus maintenance capex) and Ind AS 116 lease classifications."
faq:
  - q: "What is the exact difference between EBITDA and EBIT?"
    a: "EBIT equals EBITDA minus depreciation and amortisation (D&A). Because D&A approximates the annual cost of replacing factories, machinery, or intangible software, EBIT treats capital consumption as a real economic expense, whereas EBITDA adds it back."
  - q: "Why should Indian banks and NBFCs never be valued on EBITDA?"
    a: "For lenders, interest expense is the raw-material cost of funding loans, not a discretionary capital-structure choice. Stripping out interest makes bank EBITDA meaningless. Institutional analysts evaluate Indian banks and NBFCs using net interest income, pre-provision operating profit (PPOP), PBT, PAT, and price-to-book."
  - q: "How does 'other income' affect PBT vs EBIT in India?"
    a: "Under Ind AS Schedule III, 'Other Income' typically holds FD interest, mutual fund MTM gains, dividend income, and FX gains. Pure operating EBIT excludes non-operating treasury income, while PBT includes it. Always verify whether a company's PBT growth came from core operations or surplus cash yields."
  - q: "When is EV/EBIT better than EV/EBITDA?"
    a: "EV/EBIT is superior whenever peer companies differ in capital intensity, outsource versus own manufacturing, or operate in industries where ongoing maintenance capex tracks depreciation closely—such as telecom towers, cement, auto ancillaries, or contract manufacturing."
cta:
  heading: "Need sector-normalized EBIT and FCF comps for Indian equities?"
  body: "Goldfib adjusts reported Ind AS EBITDA for lease distortions, treasury other income, and maintenance capex so peer comparisons reflect real economic earnings."
  subject: "Sector earnings metric enquiry"
sources:
  - title: "CFA Institute — Financial Statement Analysis: Income Statement Metrics"
    url: "https://www.cfainstitute.org/"
  - title: "ICAI — Ind AS 16 Property, Plant and Equipment Guidance"
    url: "https://www.icai.org/"
  - title: "MCA — Schedule III Division II Statement of Profit and Loss Format"
    url: "https://www.mca.gov.in/"
---

Investors often treat **EBITDA** as a shortcut for operating cash flow, yet the gap between EBITDA, EBIT, and Profit Before Tax (PBT) can erase half of a company's apparent value. Picking the right earnings line depends on capital intensity, financing structure, and how heavily non-operating treasury income contributes to the Indian Ind AS income statement.

## Exact definitions and Ind AS Schedule III bridge

On an Indian Ind AS Statement of Profit and Loss, analysts derive core operating metrics bottom-up or top-down from Revenue from Operations. **EBITDA** isolates cash operating spread before non-cash charges, **EBIT** charges the wear and tear of productive assets, and **PBT** reflects pre-tax profit after net financing and treasury items.

```text
EBITDA = Revenue from Operations − COGS − Employee Costs − Other Operating Expenses
EBIT   = EBITDA − Depreciation & Amortisation (D&A)
PBT    = EBIT − Finance Costs + Non-Operating Other Income
```

Notice that Indian portals sometimes mistakenly include **Other Income** inside EBIT or EBITDA. Always strip out interest on fixed deposits, mutual fund fair-value gains, and profit on asset sales before benchmarking core operating margins across peers.

## Worked ₹ crore comparison: asset-light vs capital-heavy

Consider two **illustrative** Indian companies that both report ₹2,000 crore of revenue and ₹400 crore of EBITDA (20% margin). **Company A** is an asset-light specialty software firm, while **Company B** is a heavy forging manufacturer operating on leveraged term loans and high ongoing replacement capex.

| Metric (₹ Cr) | Company A (Asset-Light) | Company B (Capital-Heavy) | Why It Diverges |
| --- | ---: | ---: | --- |
| Revenue from Operations | 2,000 | 2,000 | Identical top line |
| **EBITDA** (20.0% margin) | **400** | **400** | Identical optical profit |
| Less: Depreciation & Amortisation | (30) | (180) | Heavy plant wears out faster |
| **EBIT** | **370** | **220** | **Company A earns 68% more EBIT** |
| Less: Finance Costs | (10) | (95) | Term-loan debt service |
| Plus: Treasury Other Income | 40 | 15 | Net-cash yield vs minimal cash |
| **Profit Before Tax (PBT)** | **400** | **140** | **2.86× wider pre-tax cushion** |
| Less: Tax (25% effective rate) | (100) | (35) | Standard domestic corporate tax |
| **Profit After Tax (PAT)** | **300** | **105** | True residual equity earnings |

```viz
type: stacked
title: "Illustrative earnings erosion from EBITDA to PAT (₹ crore)"
unit: " Cr"
prefix: "₹"
decimals: 0
label_width: 170
series:
  - "PAT"
  - "Tax"
  - "Net Finance*"
  - "D&A"
rows:
  - label: "Company A (Asset-Light)"
    values: [300, 100, 0, 30]
  - label: "Company B (Capital-Heavy)"
    values: [105, 35, 80, 180]
caption: "Illustrative ₹2,000 Cr revenue comparison. *Company A carries net treasury income of ₹30 Cr (offsetting D&A visually), whereas Company B loses ₹180 Cr to depreciation and ₹80 Cr to net finance costs before tax."
```

:::example Why valuing Company B on 10× EBITDA misleads
If both businesses trade at ₹4,000 crore enterprise value, they both screen at **10.0× EV/EBITDA**. Yet on EV/EBIT, Company A trades at **10.8×** while Company B trades at **18.2×**—reflecting the ₹150 crore annual gap in capital consumption. Ignoring depreciation systematically overvalues capital-intensive businesses.
:::

## Mapping the right earnings metric to Indian sectors

No single profit metric works universally across the Nifty 500. A telecom tower operator with long-lived steel assets behaves completely differently from a private-sector bank funding mortgages with deposits, or a specialty pharma exporter carrying volatile tax incentives across overseas jurisdictions.

| Indian Sector | Best Primary Metric | Secondary Cross-Check | Key Ind AS Distortion to Watch |
| --- | --- | --- | --- |
| IT Services & SaaS | EV/EBIT or P/E | FCF Yield | Capitalised R&D / ESOP non-cash expenses |
| Cement, Metals, Telecom | EV/EBITDA | EV/Tonne or EV/EBIT | Maintenance capex vs D&A gap |
| Retail & Multiplexes | EV/EBITDAR or EV/EBIT | Pre-Ind AS 116 EBITDA | Lease rent shifted into D&A + interest |
| Pharma & Chemicals | EV/EBIT | P/E (normalised tax) | Expired SEZ tax holidays inflating PAT |
| Banks & NBFCs | P/B & P/PBT (PPOP) | RoA / RoE | Interest is operating COGS, not financing |

```viz
type: waterfall
title: "Illustrative Ind AS 116 lease shift on a ₹1,000 Cr retailer (₹ crore)"
unit: " Cr"
prefix: "₹"
decimals: 0
steps:
  - ["=Pre-116 EBITDA", 0]
  - ["Pre-116 EBITDA", 140]
  - ["Rent Reclass.", 60]
  - ["=Ind AS EBITDA", 0]
  - ["RoU Depr.", -48]
  - ["=Ind AS EBIT", 0]
caption: "Illustrative effect of Ind AS 116. Replacing ₹60 Cr of store rent with ₹48 Cr of right-of-use depreciation and ₹18 Cr of lease interest artificially boosts EBITDA by +43%, while EBIT shifts far less."
```

## Decision rules before you cite an earnings multiple

Before comparing two companies in the same sector, verify four diagnostic checks in sequence rather than defaulting blindly to the lowest headline multiple. First, align the valuation denominator with the earnings numerator using [enterprise value vs market cap adjustments](/blog/ev-vs-market-cap-debt-cash-adjustments/). Second, test **cash conversion**: compare cumulative three-year operating cash flow (CFO) minus maintenance capex against cumulative EBIT and EBITDA. Persistent shortfalls signal aggressive revenue recognition, capitalised operating costs, or bloated receivables—issues unpacked in our [working capital days analysis](/blog/working-capital-days-dso-dio-dpo-analysis/).

Third, strip out **non-recurring exceptional items** that Indian companies occasionally bury above EBITDA, including insurance claim receipts, government PLI subsidies accrued ahead of cash receipt, FX mark-to-market swings on unhedged payables, and inventory valuation reversals. Fourth, check whether reported **depreciation accurately reflects replacement cost**: in older cement, steel, or paper mills running fully depreciated plants, accounting depreciation may sit far below the true rupee capex required to sustain capacity, making even EV/EBIT look optically cheap.

:::warn Beware PBT boosts from temporary tax or treasury cycles
Companies with newly commissioned greenfield units sometimes show surging EBITDA while PBT stagnates under rising interest and depreciation. Conversely, mature cash-rich firms can post rising PBT from higher fixed-deposit yields even as core EBIT contracts. Always separate operating returns from financing leverage as outlined in [ROIC vs ROE DuPont decomposition](/blog/roic-vs-roe-dupont-decomposition-india/).
:::

Used together—EBITDA for short-term cash operating spread, EBIT for asset-intensity discipline, and PBT for full capital-structure and treasury accountability—these three metrics prevent costly sector mismatches when screening Indian equities.
