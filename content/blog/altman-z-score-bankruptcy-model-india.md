---
slug: altman-z-score-bankruptcy-model-india
title: "Altman Z-Score for Indian Companies: Predicting Distress, Formula Variants and Limitations"
seo_title: "Altman Z-Score in India: Bankruptcy Model & Thresholds"
short: "Altman Z-Score distress model in India"
description: "Apply Altman Z-Score and Z''-Score to Indian companies to flag IBC insolvency risk early. Includes formulas, rupee worked example, and Ind AS red flags."
cluster: research
level: intermediate
order: 50
date: '2026-12-23'
keywords:
  - Altman Z score Indian companies
  - bankruptcy prediction model India IBC
  - Altman Z prime double prime formula
  - corporate distress screening NSE BSE
  - working capital insolvency red flag
  - Altman Z score limits Indian equities
answer: "The Altman Z-Score combines five weighted balance-sheet, profitability, and market-leverage ratios to quantify corporate bankruptcy risk over a two-year horizon. For listed Indian manufacturers, Z above 2.99 signals safety, 1.81 to 2.99 marks the grey zone, and below 1.81 flags distress. Non-manufacturers and service firms must use the four-factor Z''-Score variant instead."
takeaways:
  - "Never apply the original 1968 Z-Score to banks, NBFCs, IT exporters, or retail chains—asset-light balance sheets distort asset turnover and equity ratios."
  - "Monitor the trajectory of Z-Score over three consecutive years; a drop from 3.4 to 1.9 often warns of credit downgrades well before IBC filings."
  - "In India, retained earnings under Ind AS exclude revaluation reserves for economic accuracy—strip land revaluations before computing X2."
  - "Pair Z-Score with interest-coverage stress tests and Beneish M-Score because manipulated receivables and profits artificially inflate X1, X3, and X5."
faq:
  - q: "What are the three Altman Z-Score formulas and which suits India best?"
    a: "Original Z-Score (1968) targets publicly listed manufacturing firms using market value of equity and sales-to-assets. Z'-Score adapts weights for private firms using book equity. Z''-Score (emerging market / non-manufacturing variant) drops asset turnover (X5) and replaces market cap with book equity, making it best for Indian infrastructure, services, and holding companies."
  - q: "What does an Altman Z-Score below 1.81 mean for an NSE-listed stock?"
    a: "A score below 1.81 places a listed manufacturer in the Distress Zone, historically associated with heightened default, debt restructuring, or Insolvency and Bankruptcy Code (IBC) referral probability within 24 months. It is a forensic triage trigger—not an automatic short signal—requiring immediate inspection of debt maturities and promoter support."
  - q: "Can high market cap mask a weak balance sheet in the Altman Z-Score?"
    a: "Yes. Because component X4 equals Market Cap divided by Total Liabilities with a 0.6x weight, an overhyped Indian bull-market stock trading at 60x earnings can print a comfortable Z-Score above 3.0 even while liquidity and EBIT deteriorate. Checking the Z''-Score using book equity neutralises bull-market distortion."
  - q: "Why does Altman Z-Score fail for Indian banks and NBFCs?"
    a: "Financial institutions treat deposits and borrowings as raw inventory rather than industrial leverage, naturally carrying very high Total Liabilities relative to Equity and negative traditional working capital. Use Capital Adequacy Ratio (CRAR), Stage-3 Gross/Net NPAs, and provisioning coverage ratios instead of Z-Score for lenders."
cta:
  heading: "Need automated distress screening across your credit or equity universe?"
  body: "Goldfib Capital runs multi-year Altman Z-Score, Z''-Score, and covenant stress-test monitors on NSE/BSE filings to catch deteriorating balance sheets early."
  subject: "Altman Z-Score screening enquiry"
sources:
  - title: "Ministry of Corporate Affairs — Insolvency and Bankruptcy Code (IBC) & Ind AS"
    url: "https://www.mca.gov.in/"
  - title: "CFA Institute — Credit Analysis and Distress Prediction Models"
    url: "https://www.cfainstitute.org/"
  - title: "BSE India — Corporate Debt and Credit Rating Disclosures"
    url: "https://www.bseindia.com/"
---

Since India enacted the Insolvency and Bankruptcy Code (IBC) in 2016, corporate distress has moved from indefinite evergreening to real equity wipeouts inside NCLT tribunals. Catching balance-sheet deterioration two years before rating downgrades or covenant breaches preserves significant institutional capital.

Edward Altman's **Z-Score** remains the classic quantitative early-warning tool for non-financial corporates—provided analysts pick the right formula variant, adjust for Ind AS quirks, and recognise when bull-market share prices mask underlying insolvency risk.

## The three Altman Z-Score formulas and zone thresholds

The original **Z-Score** weights five liquidity, cumulative profitability, operating return, leverage, and turnover ratios. Because capital intensity varies dramatically across sectors, Altman developed the **Z''-Score** (dropping asset turnover and substituting book equity) specifically for non-manufacturers and emerging markets.

- **Original Z (listed manufacturers):** `Z = 1.2(X1) + 1.4(X2) + 3.3(X3) + 0.6(X4) + 1.0(X5)`
- **Z'' (services / emerging markets):** `Z'' = 6.56(X1) + 3.26(X2) + 6.72(X3) + 1.05(X4_book)`

Where `X1 = Working Capital / Total Assets`, `X2 = Retained Earnings / Total Assets`, `X3 = EBIT / Total Assets`, `X4 = Market Cap / Total Liabilities` (or `Book Equity / Total Liabilities` for `Z''`), and `X5 = Revenue / Total Assets`.

| Variant | Best Indian Sector Fit | Safe Zone | Grey Zone | Distress Zone |
| --- | --- | --- | --- | --- |
| Original Z (1968) | Listed steel, cement, auto, textiles, chemicals | > 2.99 | 1.81 – 2.99 | < 1.81 |
| Z''-Score (non-mfg) | Infra EPC, hospitals, retail, IT, logistics | > 2.60 | 1.10 – 2.60 | < 1.10 |
| Banks / NBFCs | Do not use Z-Score | Use CRAR & NPA | Use Stage-2 slip. | Use PCR & LCR |

For an operational cash-flow check alongside distress ratios, review our [debt-to-equity and interest coverage stress test](/blog/debt-to-equity-interest-coverage-stress-test/).

## Illustrative rupee worked example: safe peer vs distressed manufacturer

Notice how `X3` (EBIT / Total Assets) carries the heaviest weight (`3.3x`) in the original formula: deteriorating asset profitability erodes solvency twice as fast as moderate working-capital tightness. Compare two illustrative listed Indian manufacturers, each holding **₹2,000 crore** in Total Assets:

:::example Illustrative rupee worked example: distressed manufacturer below 1.81
- **Healthy Auto Ancillary (₹2,000 Cr Assets):** Working Capital ₹400 Cr (`X1=0.20`), Retained Earnings ₹700 Cr (`X2=0.35`), EBIT ₹320 Cr (`X3=0.16`), Market Cap ₹3,200 Cr vs Total Liabilities ₹800 Cr (`X4=4.00`), Revenue ₹2,200 Cr (`X5=1.10`).  
  **`Z = 1.2(0.20) + 1.4(0.35) + 3.3(0.16) + 0.6(4.00) + 1.0(1.10) = 0.24 + 0.49 + 0.53 + 2.40 + 1.10 = 4.76` (Safe Zone).**
- **Stressed Textile Exporter (₹2,000 Cr Assets):** Working Capital −₹100 Cr (`X1=-0.05`), Retained Earnings ₹100 Cr (`X2=0.05`), EBIT ₹80 Cr (`X3=0.04`), Market Cap ₹450 Cr vs Total Liabilities ₹1,500 Cr (`X4=0.30`), Revenue ₹1,400 Cr (`X5=0.70`).  
  **`Z = 1.2(-0.05) + 1.4(0.05) + 3.3(0.04) + 0.6(0.30) + 1.0(0.70) = -0.06 + 0.07 + 0.13 + 0.18 + 0.70 = 1.02` (Distress Zone).**
:::

```viz
type: stacked
title: "Illustrative Altman Z-Score component contribution by company"
decimals: 2
label_width: 155
series: ["X1 WC", "X2 RE", "X3 EBIT", "X4 Mcap", "X5 Sales"]
rows:
  - label: "Healthy Auto Co."
    values: [0.24, 0.49, 0.53, 2.40, 1.10]
  - label: "Grey-Zone Chem"
    values: [0.14, 0.31, 0.26, 0.90, 0.85]
caption: "Illustrative breakdown of positive-component Z-Scores. Notice how X4 (Market Cap / Total Liabilities) contributes half of the healthy company's cushion—explaining why bull-market equity bubbles temporarily mask balance-sheet risk."
```

## Tracking Z-Score degradation and Indian Ind AS distortions

A single snapshot rarely catches a slow-motion collapse. What predicts real Indian defaults is **multi-year Z-Score velocity**: falling from 3.8 to 2.5 to 1.6 as receivables lengthen, short-term debt rolls over, and interest consumes operating profit.

```viz
type: bars
title: "Illustrative 5-year Z-Score trajectory ahead of debt restructuring"
decimals: 2
highlight:
  - "FY25 (Distress)"
  - "FY26 (IBC notice)"
data:
  - ["FY22 (Safe)", 3.45, "normal cycle"]
  - ["FY23 (Grey)", 2.68, "capex debt"]
  - ["FY24 (Grey)", 1.94, "WC stretch"]
  - ["FY25 (Distress)", 1.42, "rating cut"]
  - ["FY26 (IBC notice)", 0.98, "coupon miss"]
caption: "Illustrative pre-default trajectory of an Indian leveraged mid-cap. Crossing below the 2.99 and 1.81 thresholds gives 12–24 months of early warning ahead of formal default disclosures under SEBI LODR."
```

## Four Indian adjustments before trusting any Z-Score

Standard spreadsheet templates miss critical accounting nuances buried inside Indian **Companies Act 2013**, **Ind AS**, and **Schedule III** filings. Reconciling those four balance-sheet adjustments converts a blunt U.S. academic ratio into a reliable institutional early-warning tool tailored for Indian mid-cap lenders and equity committees.

1. **Strip revaluation reserves from Retained Earnings (`X2`):** Under Ind AS 16, land revaluations inflate Other Equity without creating real accumulated profit. Use only free retained earnings attributable to the parent.
2. **Audit receivable quality inside Working Capital (`X1`):** Uncollectible government dues or related-party advances parked inside Current Assets artificially raise `X1`. Deduct stale receivables aged over 180–365 days (from Schedule III ageing schedules).
3. **Include Ind AS 116 lease liabilities and guarantees in Total Liabilities:** Off-balance-sheet corporate guarantees disclosed in Contingent Liabilities under Ind AS 37 should be added to sensitivity runs.
4. **Watch for earnings-manipulation masks:** Aggressive revenue recognition inflates both EBIT (`X3`) and Sales (`X5`). Always screen low-margin, fast-growing firms concurrently with the [Beneish M-Score manipulation model](/blog/beneish-m-score-earnings-manipulation-india/) and [related-party ICD forensic checks](/blog/related-party-loans-icds-forensic-check/).

:::note Check statutory filings alongside the score
Under **SEBI (LODR) Regulation 30** and **CARO 2020**, listed firms must promptly report loan defaults, rating downgrades, and statutory-dues arrears (PF, GST, TDS). Pair any sub-1.81 Z-Score directly with auditor emphasis-of-matter notes and promoter pledge ratios.
:::

## How to run a Z-Score triage playbook when a stock breaches 1.81

Crossing into the Distress Zone does not guarantee bankruptcy, but it demands immediate structured verification before averaging down on a falling share price. Run a four-step credit triage within 48 hours of any downgrade or earnings miss to distinguish recoverable cyclical troughs from genuine equity wipeouts.

- **Map the 12-month liquidity wall:** Compare unrestricted cash plus undrawn committed bank lines against principal maturities, coupon payments, and trade payables falling due within one year inside the **Ind AS 107** maturity note.
- **Inspect IBC and CARO 2020 warning clauses:** Check Clause (ix) for defaults in loan repayments to banks or debenture holders, and Clause (vii) for overdue statutory liabilities like provident fund, ESI, and GST.
- **Evaluate promoter staying power:** Verify whether the promoter group holds unencumbered assets capable of infusing emergency equity—or whether high share pledges trigger forced margin selling inside falling markets.
- **Re-run Z''-Score ex-market cap:** Strip out temporary equity-price optimism by calculating book-based `Z''-Score` to confirm whether tangible net worth still buffers unsecured creditors and minority shareholders.
