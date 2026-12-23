---
slug: roic-vs-roe-dupont-decomposition-india
title: "RoIC vs RoE and 5-Factor DuPont Decomposition for Indian Equities"
seo_title: "RoIC vs RoE & 5-Factor DuPont Analysis for Indian Stocks"
short: "RoIC vs RoE & DuPont analysis"
description: "Separate genuine compounders from leveraged illusions in Indian stocks using RoIC vs RoE and a worked 5-factor DuPont decomposition with rupee examples."
cluster: research
level: intermediate
order: 26
date: '2026-12-23'
keywords:
  - RoIC vs RoE Indian stocks
  - 5 factor DuPont decomposition India
  - return on invested capital formula India
  - NOPAT invested capital calculation
  - financial leverage ROE trap India
  - capital efficiency Indian equities
answer: "Return on Equity (RoE) measures returns to shareholders after debt financing, which allows heavy borrowing or tax breaks to mask weak core operations. Return on Invested Capital (RoIC) strips out capital structure by comparing post-tax operating profit (NOPAT) against total operating equity and debt. Pairing RoIC with a 5-factor DuPont breakdown reveals whether returns come from pricing power, asset turns, or leverage."
takeaways:
  - "RoE rises automatically whenever debt increases above the point where borrowing cost is lower than operating return, even if core business quality is unchanged."
  - "Compute RoIC with operating cash excluded and CWIP separated so excess treasury cash or uncommissioned plants do not distort core capital efficiency."
  - "A 5-factor DuPont model splits RoE into tax burden, interest burden, EBIT margin, asset turnover, and equity multiplier to isolate the exact return driver."
  - "Sustained value creation requires incremental RoIC (ROIIC) exceeding rupee WACC—typically 11% to 14% for established Indian companies."
faq:
  - q: "Why is RoIC preferred over RoE for non-financial Indian companies?"
    a: "Because RoE depends on how management funds the balance sheet. A company earning a mediocre 9% operating return can manufacture a 20% RoE by piling on bank debt. RoIC evaluates the business before financing choices, making peer comparisons valid across debt-free and leveraged competitors."
  - q: "Should RoIC or RoE be used for Indian banks and NBFCs?"
    a: "Use RoA (Return on Assets) and RoE for banks, NBFCs, and insurers. For lenders, debt is the raw material of the business rather than a financing overlay, so separating operating invested capital from financial debt is neither meaningful nor reliable."
  - q: "How should excess cash and CWIP be treated in Indian RoIC calculations?"
    a: "Deduct surplus cash and liquid mutual fund investments not needed for day-to-day operations from invested capital so cash-rich IT and FMCG companies are not penalized. For companies mid-capex, inspect RoIC both including and excluding Capital Work-in-Progress (CWIP) to separate future capacity from active assets."
  - q: "What is incremental RoIC (ROIIC) and why do institutional investors track it?"
    a: "Incremental RoIC measures the change in NOPAT divided by the change in invested capital over a three- to five-year window. A high historical RoIC built on depreciated old plants matters less than the return earned on every new rupee management reinvests today."
cta:
  heading: "Need a multi-year RoIC and DuPont teardown across a sector?"
  body: "Goldfib Capital decomposes 10-year RoIC, ROIIC, and 5-factor DuPont drivers directly from NSE/BSE XBRL filings so investment committees see what actually compounds."
  subject: "RoIC and DuPont analysis enquiry"
sources:
  - title: "ICAI — Compendium of Indian Accounting Standards (Ind AS)"
    url: "https://www.icai.org/"
  - title: "Ministry of Corporate Affairs — Schedule III Financial Statement Disclosures"
    url: "https://www.mca.gov.in/"
  - title: "NSE India — Listed Company Financial Disclosures"
    url: "https://www.nseindia.com/"
---

Screeners love high Return on Equity (RoE), yet buying India's highest-RoE stocks blindly regularly sweeps in heavily leveraged cyclicals, tax-holiday beneficiaries, and companies starving their balance sheets of reinvestment. To tell a genuine franchise from financial engineering, institutional analysts compare **RoIC** against **RoE** and dismantle RoE using a **5-factor DuPont decomposition**.

## RoIC vs RoE: operating truth versus levered optics

RoE compares Net Profit (PAT) to Shareholders' Equity. That single ratio blends two separate things: how good the business is at turning assets into operating profit, and how aggressively the CFO borrows money to amplify shareholder returns.

RoIC strips financing out of both numerator and denominator:

`RoIC = NOPAT ÷ Invested Capital`

where `NOPAT = EBIT × (1 − effective tax rate)` and `Invested Capital = Total Debt + Lease Liabilities + Total Equity − Excess Cash − Non-Operating Investments`.

| Metric | Numerator | Denominator | Capital Structure Neutral? | Best Used For |
| --- | --- | --- | --- | --- |
| **RoE** | Net Profit (PAT) | Average Equity | No — inflated by leverage | Banks, NBFCs, insurers |
| **RoIC** | NOPAT | Avg. Invested Capital | Yes — debt-neutral | Manufacturing, IT, FMCG, pharma |
| **RoCE** | EBIT | Capital Employed | Yes — pre-tax | Quick cross-tax-regime comparisons |
| **ROIIC** | Δ NOPAT (3–5 yr) | Δ Invested Capital | Yes — marginal return | Judging promoter capital allocation |

Comparing two companies side by side shows why RoIC changes capital-allocation decisions. In our [promoter capital allocation guide](/blog/promoter-capital-allocation-track-record/), businesses that combine high RoIC with long reinvestment runways consistently outcompound high-RoE firms running on peak leverage.

## Worked ₹ example: identical 22% RoE, opposite quality

Suppose two illustrative Indian industrial peers—**Company A (Net Cash Specialist)** and **Company B (Leveraged Assembler)**—both print **22.0% RoE** on ₹1,000 crore of equity (₹220 crore PAT).

- **Company A** carries zero bank debt, holds ₹100 crore of excess treasury cash (meaning ₹900 crore of invested capital), pays a 25% effective tax rate, and earns ₹293 crore of EBIT with 18% margins.
- **Company B** carries ₹1,100 crore of debt at 9% interest (₹99 crore interest cost), holds zero surplus cash (₹2,100 crore of invested capital), pays a 25% tax rate, and earns ₹392 crore of EBIT on lower 8% margins.

```viz
type: columns
title: "Illustrative comparison: same 22% RoE, sharply different RoIC (%)"
unit: "%"
decimals: 1
highlight:
  - "Co. A: RoIC"
data:
  - ["Co. A: RoE", 22.0]
  - ["Co. A: RoIC", 24.4]
  - ["Co. B: RoE", 22.0]
  - ["Co. B: RoIC", 14.0]
  - ["Illustrative WACC", 12.0]
caption: "Illustrative Indian industrial peers. Company A earns a 12.4 percentage point spread above a 12% rupee WACC without debt. Company B earns only a 2.0 percentage point spread and relies on 2.1x debt-plus-equity leverage to hit 22% RoE."
```

When interest rates rise by 150 bps or demand softens by 10%, Company B's RoE collapses far faster than Company A's because financial leverage magnifies downside identically to upside. For how rupee WACC benchmarks are built, see [DCF valuation for Indian companies](/blog/dcf-valuation-indian-companies/).

## Decomposing RoE with the 5-factor DuPont framework

A 5-factor DuPont model expands RoE into five multiplicative drivers so you can trace every basis point of year-on-year movement back to the income statement or balance sheet:

`RoE = Tax Burden × Interest Burden × EBIT Margin × Asset Turnover × Equity Multiplier`

1. **Tax Burden (`PAT ÷ EBT`):** Measures how much pre-tax profit shareholders keep. Spikes often come from expiring SEZ/PLI tax incentives or one-off deferred tax credits rather than business strength.
2. **Interest Burden (`EBT ÷ EBIT`):** Captures debt drag. A ratio near 1.0 indicates a clean balance sheet; below 0.70 flags heavy interest absorption.
3. **EBIT Margin (`EBIT ÷ Revenue`):** Reflects pricing power, gross margin structure, and operating leverage.
4. **Asset Turnover (`Revenue ÷ Avg. Total Assets`):** Measures capital velocity—how many rupees of sales each rupee of assets generates.
5. **Equity Multiplier (`Avg. Total Assets ÷ Avg. Equity`):** Tracks financial leverage. Any RoE gain driven primarily here adds solvency risk.

```viz
type: stacked
title: "Illustrative 5-year RoE trend attribution: what drove the +600 bps jump?"
unit: "%"
decimals: 1
label_width: 170
series:
  - "Margin expansion"
  - "Asset turnover"
  - "Leverage / tax"
rows:
  - label: "Quality Compounder"
    values: [3.8, 1.9, 0.3]
  - label: "Leveraged Cyclical"
    values: [1.1, 0.4, 4.5]
caption: "Illustrative decomposition of a +6.0% RoE improvement over five years. Both stocks look like turnaround stories on a headline screen, yet 75% of the cyclical's gain came from leverage and lower effective tax rates."
```

:::note Check asset turnover against goodwill and CWIP
Two balance-sheet items depress Indian asset turnover temporarily or permanently. Heavy **goodwill** from aggressive acquisitions swells assets and weighs on RoIC with goodwill included—always test RoIC *both* with and without goodwill (see [goodwill impairment and M&A forensics](/blog/goodwill-impairment-acquisition-forensics-india/)). Heavy **CWIP** ahead of a plant launch suppresses turnover until commercial commissioning; separate uncommissioned assets when sizing normalized returns.
:::

## Tracking incremental RoIC (ROIIC) in practice

Trailing RoIC tells you about yesterday's competitive moat; **incremental RoIC (ROIIC)** tells you whether today's capex is building or destroying wealth. Calculate it over rolling three-year windows to smooth commissioning lag:

`ROIIC = (NOPAT_t − NOPAT_{t−3}) ÷ (Invested Capital_t − Invested Capital_{t−3})`

An Indian consumer or specialty chemical leader earning 28% trailing RoIC but only 9% ROIIC on new diversification capex will gradually drift toward a lower valuation multiple. Pairing a 5-factor DuPont table with rolling ROIIC prevents paying compounder multiples for businesses entering lower-return reinvestment cycles.

:::warn Red flag: high RoE with falling cash conversion
Never evaluate RoE or RoIC in isolation from cash flows. If EBIT margins climb in a DuPont table while receivable days lengthen, reported profits may be accrual-heavy rather than banked cash. Cross-check every margin surge against [OCF-to-EBITDA conversion quality](/blog/ocf-to-ebitda-conversion-quality-indian-stocks/) and [working capital cycle traps](/blog/working-capital-cycle-cash-conversion-trap/).
:::

## Applying DuPont and RoIC to sector selection in India

Different Indian sectors naturally generate their RoIC through completely different economic engines—margin-heavy franchises versus velocity-driven asset turners. Understanding which lever sustains a company's return protects you from misreading temporary cycle peaks as structural moats.

- **Consumer staples and retail grocers** run thin-to-moderate operating margins yet achieve 25%+ RoIC through rapid inventory turnover and negative working capital (supplier credit financing shelf stock).
- **Specialty chemicals and diagnostics** operate on higher EBIT margins (18–28%) paired with moderate 1.0x–1.5x asset turnover; watching pricing spreads and capacity utilization tells you far more than quarterly sales headlines.
- **Asset-heavy cement, steel, and power utilities** earn low baseline asset turnover (0.4x–0.7x). Because capital intensity caps structural RoIC near the cost of capital across full cycles, discipline on debt levels and timing expansion capex separates survivors from chronic diluters.

Whenever a company tries to jump from one quadrant to another—say a cash-rich FMCG firm diversifying into capital-heavy manufacturing or an EPC contractor chasing asset-ownership HAM projects—rerun the 5-factor DuPont table on the new segment separately before extrapolating historical RoE into perpetuity. Use [SOTP valuation](/blog/sotp-valuation-conglomerates-india-guide/) whenever two return profiles share one ticker.
