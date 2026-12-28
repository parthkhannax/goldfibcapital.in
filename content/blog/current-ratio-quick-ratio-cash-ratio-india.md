---
slug: current-ratio-quick-ratio-cash-ratio-india
title: "Current Ratio, Quick Ratio, and Cash Ratio: Liquidity Analysis for Indian Firms"
seo_title: "Current, Quick & Cash Ratio: Liquidity Guide (India)"
short: "Current, quick & cash ratios"
description: "Exact formulas for current, quick, and cash ratios under Ind AS Schedule III, with ₹ crore Indian worked examples and working-capital liquidity traps."
cluster: research
level: beginner
order: 69
date: '2026-12-23'
keywords:
  - current ratio formula India
  - quick ratio acid test India
  - cash ratio liquidity analysis
  - short-term solvency Ind AS
  - liquidity ratio benchmarks India
  - Schedule III current liabilities
answer: "The current, quick, and cash ratios test whether an Indian company can pay obligations due within 12 months using progressively stricter definitions of liquid assets. Current ratio includes all current assets; quick ratio strips out inventory and prepaids; and cash ratio keeps only unrestricted cash and liquid marketable securities."
takeaways:
  - "Test all three liquidity ratios together: a healthy current ratio paired with a weak quick ratio exposes over-reliance on slow-moving inventory."
  - "Under Ind AS Schedule III, exclude restricted deposits, pledged bank guarantees, and related-party advances from liquid asset numerators."
  - "Asset-light FMCG and QSR businesses can operate safely below a 1.0× current ratio because fast cash collections fund predictable supplier payables."
  - "Always cross-check balance-sheet ratios against undrawn bank cash-credit limits, commercial paper rollover exposure, and CARO 2020 Clause (xix)."
faq:
  - q: "What is considered a safe current ratio for Indian manufacturing firms?"
    a: "Historically lenders looked for 1.33× to 2.0× under traditional Tandon committee norms, though modern working-capital management allows strong companies to run comfortably around 1.2×–1.6×. A ratio above 3.0× often signals idle cash, bloated inventory, or stale receivables rather than superior safety."
  - q: "Why is inventory excluded from the quick (acid-test) ratio?"
    a: "Inventory is the least liquid current asset. During an industry downturn, finished goods and work-in-progress often require steep discounts to sell quickly, and raw materials cannot immediately settle a bank loan or GST payment. Removing inventory tests immediate survival capacity."
  - q: "Can a company have a current ratio under 1.0× and still be financially strong?"
    a: "Yes. Dominant consumer brands, telecom carriers, and supermarkets collect cash daily from customers while paying suppliers on 45–90 day credit terms. Their low current ratio reflects superior bargaining power and negative working capital, provided operating cash flow remains steady."
  - q: "What does CARO 2020 Clause (xix) say about liquidity ratios?"
    a: "Under CARO 2020 Clause (xix), statutory auditors must explicitly evaluate financial ratios, ageing schedules, and expected realisation dates of financial assets to report whether any material uncertainty exists regarding the company's ability to meet liabilities falling due within one year."
cta:
  heading: "Want automated Ind AS liquidity and solvency stress testing?"
  body: "Goldfib monitors current, quick, and cash ratios alongside CARO Clause (xix) warnings, undrawn credit lines, and 12-month debt maturities for Indian equities."
  subject: "Liquidity screening enquiry"
sources:
  - title: "CFA Institute — Analysis of Financial Liquidity Ratios"
    url: "https://www.cfainstitute.org/"
  - title: "MCA — Companies (Auditor's Report) Order, 2020 Clause (xix)"
    url: "https://www.mca.gov.in/"
  - title: "ICAI — Ind AS 1 Presentation of Financial Statements"
    url: "https://www.icai.org/"
---

A profitable business rarely collapses because it lacks long-term earnings—it collapses because it runs out of **cash on Friday to pay Tuesday's statutory dues, salaries, and debt maturities**. Liquidity ratios test that 12-month survival margin by stripping away progressively less liquid layers of current assets.

## Exact formulas: three progressively stricter tests

Each liquidity ratio uses the exact same denominator (**Current Liabilities**, due within 12 months under Ind AS 1) while tightening the numerator to items that can realistically settle bills without fire-sale discounts.

```text
Current Ratio = Current Assets / Current Liabilities
Quick Ratio   = (Cash + Liquid Current Investments + Trade Receivables) / Current Liabilities
Cash Ratio    = (Unrestricted Cash & Equivalents + Liquid Investments) / Current Liabilities
```

Under **Ind AS Schedule III**, always verify that `Current Liabilities` includes **current maturities of long-term debt**, **current lease liabilities**, and **unpaid statutory dues**. On the asset side, strip out **prepaid expenses**, **GST input credits stuck in disputes**, and **margin-money deposits** pledged to lenders.

## Worked ₹ crore illustrative example: peeling back the layers

Consider an **illustrative** Indian specialty apparel company with **₹500 crore** of current liabilities falling due within 12 months. At first glance, a **1.80× current ratio** looks rock-solid—until you inspect how much value sits inside unsold seasonal inventory and advances.

| Balance Sheet Layer (₹ Cr) | Amount | Included In Ratio | Liquidation Friction |
| --- | ---: | --- | --- |
| Unrestricted cash & liquid MFs | 60 | Current, Quick, Cash | Immediate (T+0 / T+1) |
| Trade receivables (<90 days) | 190 | Current, Quick | Moderate (30–90 days) |
| Inventories (finished + WIP) | 470 | Current only | High (seasonal markdown risk) |
| Prepaids & other current assets | 180 | Current only | Very high (non-cash claims) |
| **Total Current Assets** | **900** | **1.80× Current** | **Headline cushion** |
| **Current Liabilities** | **500** | Denominator | Due within 12 months |

```viz
type: funnel
title: "Illustrative asset attrition from current assets to cash (₹ crore)"
unit: " Cr"
prefix: "₹"
decimals: 0
stages:
  - ["Total Current Assets", 900, "1.80× Current Ratio"]
  - ["Quick Assets (excl. Inv. & Prepaids)", 250, "0.50× Quick Ratio"]
  - ["Unrestricted Cash & Liquid MFs", 60, "0.12× Cash Ratio"]
caption: "Illustrative ₹500 Cr current-liability test. Removing ₹470 Cr of inventory and ₹180 Cr of prepaids cuts coverage from a reassuring 1.80× current ratio down to a fragile 0.50× quick ratio and 0.12× cash ratio."
```

:::example Why lenders focus on quick ratio during slowdowns
If consumer demand stalls for two quarters and apparel inventory turns slowly, the company still owes ₹500 crore to suppliers, banks, and landlords within 12 months—yet holds only **₹250 crore** of quick assets (`0.50×`). Forced discounting to raise cash compresses gross margins right when refinancing gets hardest.
:::

## Comparing liquidity profiles across Indian sectors

Liquidity ratios are meaningless in isolation. Compare them against **business-model cash conversion**: an FMCG distributor turning stock in 20 days needs far less balance-sheet liquidity than an EPC contractor waiting 180 days on municipal certification.

```viz
type: bars
title: "Illustrative healthy ratios by Indian sector (Quick Ratio, ×)"
unit: "×"
decimals: 2
highlight:
  - "IT Services (net cash)"
  - "FMCG (negative working capital)"
data:
  - ["IT Services (net cash)", 2.15]
  - ["Specialty Chemicals", 1.18]
  - ["Auto Ancillaries", 0.95]
  - ["FMCG (negative working capital)", 0.72]
  - ["Apparel Retail (inventory-heavy)", 0.50]
caption: "Illustrative cross-sector quick ratios. FMCG runs safely at 0.72× because cash collects rapidly; an inventory-heavy retailer at 0.50× faces far higher markdown and refinancing risk."
```

## Five liquidity adjustments beyond textbook formulas

Standard stock screeners pull `Current Assets` and `Current Liabilities` verbatim from the balance sheet, leaving real solvency blind spots during credit-tightening cycles. Before relying on any ratio in an investment memo, apply five practical Ind AS checks directly from the Notes to Accounts and cash-flow statement.

- **Deduct Pledged Cash & Margin Money**: fixed deposits locked as collateral for bank guarantees, letters of credit, or debt service reserve accounts (DSRA) cannot pay salaries or bond coupons; verify the restricted cash note inside Cash and Bank Balances.
- **Inspect Undrawn Bank Facilities**: a company reporting a `0.15×` cash ratio may still maintain rock-solid liquidity if it holds ₹400 crore of **undrawn committed working-capital lines** from Tier-1 banks with clean covenant headroom.
- **Check Commercial Paper & Short-Term Debt Rollover**: heavy reliance on 90-day commercial paper to fund long-duration assets creates acute refinancing risk whenever money-market spreads widen, even when headline current ratio stays above 1.2×.
- **Scrub Related-Party Current Advances**: short-term loans or inter-corporate deposits (ICDs) extended to promoter-group entities technically sit inside current assets, yet rarely convert to cash quickly during stress—exclude them from quick assets.
- **Cross-Check Statutory Arrears & Auditor Notes**: rising undisputed GST, PF, or TDS dues in **CARO 2020 Clause (vii)** combined with material-uncertainty flags under **Clause (xix)** confirm real cash distress far faster than year-end balance-sheet snapshots.

:::warn Static snapshots miss committed credit lines and statutory arrears
A company with a 0.15× cash ratio may still enjoy rock-solid liquidity if it holds ₹400 crore of **undrawn committed bank lines** from Tier-1 lenders. Conversely, a 1.50× current ratio hides distress if **overdue PF/GST dues** appear inside CARO 2020 Clause (vii) or auditor doubts emerge under Clause (xix).
:::

Additionally, remember **Indian seasonality**: festive consumer retailers, agrochemical manufacturers, and sugar mills show wildly different balance-sheet liquidity on **31 March** versus **30 September**. Always compare current, quick, and cash ratios year-over-year against the *same quarter* and against multi-year operating cash conversion.

## Reading sector liquidity side by side

Before labelling any balance sheet "tight" or "safe", benchmark its three liquidity ratios against typical Indian sector ranges rather than textbook 2:1 rules of thumb. Working-capital structures vary dramatically across manufacturing, distribution, services, and retail.

| Indian Sector | Typical Current Ratio | Typical Quick Ratio | Key Cash Cushion |
| --- | ---: | ---: | --- |
| IT Services & Engineering | 2.2×–3.8× | 2.0×–3.5× | Large treasury cash & MFs |
| FMCG Staples | 0.9×–1.4× | 0.6×–1.0× | Fast distributor collections |
| Specialty Chemicals | 1.4×–2.1× | 0.9×–1.4× | Balanced inventory & debt |
| Auto Ancillaries | 1.2×–1.7× | 0.8×–1.2× | Undrawn bank CC limits |
| Apparel / Footwear Retail | 1.3×–1.9× | 0.4×–0.7× | Seasonal inventory liquidation |

Always verify liquidity dynamically via **operating cash flow coverage** (`CFO ÷ Current Liabilities`): a business converting earnings cleanly into cash every quarter absorbs seasonal working-capital swings without tapping emergency short-term loans.

Pair liquidity ratios with dynamic turnover analysis in [working capital days (DSO, DIO, DPO)](/blog/working-capital-days-dso-dio-dpo-analysis/) and read our full [CARO 2020 forensic checklist](/blog/auditor-caro-report-red-flags-checklist-india/) before trusting balance-sheet solvency.
