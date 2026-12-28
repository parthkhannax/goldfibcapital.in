---
slug: accruals-anomaly-earnings-quality-india
title: "The Accruals Anomaly in India: Measuring Earnings Quality via Sloan Ratios and NOA"
seo_title: "Accruals Anomaly in India: Sloan Ratio & Quality Test"
short: "Accruals anomaly & earnings quality"
description: "Measure Indian earnings quality using the Sloan Accruals Ratio, Balance-Sheet NOA growth, and cash persistence under Ind AS with a rupee example."
cluster: research
level: advanced
order: 54
date: '2026-12-23'
keywords:
  - accruals anomaly Indian equities
  - Sloan accrual ratio formula India
  - balance sheet accruals NOA India
  - earnings quality vs cash flow
  - cash flow vs accrual earnings persistence
  - Ind AS earnings quality forensic
answer: "The accruals anomaly—first documented by Richard Sloan (1996)—shows that companies whose earnings come heavily from non-cash accounting accruals systematically underperform peers whose profits convert into operating cash flow. In Indian equities, tracking both the cash-flow Sloan ratio `(PAT − CFO) / Avg. Assets` and Balance-Sheet Net Operating Assets growth flags fragile paper profits before mean reversion hits."
takeaways:
  - "Cash-backed earnings persist far longer than accrual-backed earnings; Indian stocks with Sloan ratios above +10% face elevated downgrade and derating risk."
  - "Compute accruals both ways—Cash-Flow method (`PAT − CFO`) and Balance-Sheet method (`ΔNOA / Avg. NOA`)—to catch acquisitions, write-offs, and classification tricks."
  - "High positive accruals are not automatically fraudulent; inspect whether rising NOA reflects profitable greenfield capacity expansion or deteriorating receivable ageing."
  - "Combine the Sloan ratio with Beneish M-Score and cumulative 3-year OCF/EBITDA conversion so single-year working-capital swings do not create false alarms."
faq:
  - q: "What is the exact formula for the Sloan Accruals Ratio?"
    a: "Under the Cash-Flow method, Sloan Ratio = (Net Income − Operating Cash Flow − Investing Cash Flow, or simplified PAT − CFO) / Average Total Assets. Institutional analysts often prefer the Balance-Sheet method: Total Accruals = (NOA_t − NOA_t-1) / Average NOA, where Net Operating Assets (NOA) = (Total Assets − Cash) − (Total Liabilities − Total Debt)."
  - q: "What Sloan Accrual Ratio indicates healthy earnings quality in India?"
    a: "Healthy mature Indian businesses typically print negative to near-zero cash-flow Sloan ratios (−10% to +3%), meaning Operating Cash Flow matches or exceeds PAT thanks to non-cash depreciation. Sustained readings above +10% (or > +15% on the balance-sheet NOA method) signal aggressively growing paper profits requiring forensic review."
  - q: "Why do high-accrual stocks underperform over the next 1 to 3 years?"
    a: "Investors routinely extrapolate headline EPS growth without distinguishing cash from receivables or inventory buildup. When uncollected sales eventually require bad-debt provisioning under Ind AS 109 or obsolete inventory write-downs under Ind AS 2, future earnings disappoint sharply and the valuation multiple compresses simultaneously."
  - q: "Does the accruals anomaly apply to Indian banks and NBFCs?"
    a: "No. Financial institutions' primary operating assets are loans and deposits, making traditional Net Operating Assets and CFO classifications meaningless. For Indian banks and NBFCs, assess earnings quality using Interest Collected vs Interest Accrued, Stage-2/Stage-3 slippage ratios, and net write-off trends instead."
cta:
  heading: "Want multi-year Sloan ratio & NOA bloat audits across your portfolio?"
  body: "Goldfib Capital screens Indian listed equities for cash-vs-accrual persistence, Schedule III ageing shifts, and Balance-Sheet Net Operating Asset bloat."
  subject: "Accruals anomaly screening enquiry"
sources:
  - title: "CFA Institute — Evaluating Quality of Financial Reports"
    url: "https://www.cfainstitute.org/"
  - title: "Ministry of Corporate Affairs — Ind AS 2 Inventories, 7 Cash Flows & 109"
    url: "https://www.mca.gov.in/"
  - title: "NSE India — Corporate Financial Results and Annual Reports"
    url: "https://www.nseindia.com/"
---

Two Indian companies can report the exact same ₹200 crore net profit while delivering radically different economic realities. One collects cash from customers before shipping goods; the other books optimistic revenue against stretched 180-day receivables, capitalises overheads into inventory, and reports near-zero operating cash flow.

In his landmark 1996 paper, **Richard Sloan** proved that equity markets chronically fail to discount that difference—creating the **accruals anomaly**, where high-accrual stocks consistently underperform high-cash-conversion peers as optimistic accruals reverse.

## Two ways to measure accruals: cash-flow and balance-sheet formulas

Institutional equity desks calculate **both** the cash-flow Sloan ratio and the Balance-Sheet Net Operating Assets (NOA) ratio. Cross-checking the two eliminates distortions from **Ind AS 7** cash-flow presentation choices (such as parking interest received inside operating cash flow).

- **Cash-Flow Accruals (Simplified):** `Accrual Ratio_CF = (PAT − CFO) / Avg. Total Assets`
- **Net Operating Assets (NOA):** `NOA = (Total Assets − Cash & Equivalents) − (Total Liabilities − Total Debt)`
- **Balance-Sheet Accruals:** `Accrual Ratio_BS = (NOA_t − NOA_t-1) / Avg. NOA`

| Accrual Band (CF Method) | Earnings Quality Verdict | Typical Indian Profile | Recommended Action |
| --- | --- | --- | --- |
| Below −5% | Very High (Cash-Rich) | FMCG, IT services, diagnostics | Reinvest / hold compounders |
| −5% to +3% | Healthy / Normal | Mature auto, pharma, specialty | Standard valuation multiples |
| +3% to +10% | Watch / Growth Build | Expanding B2B mfg., EPC | Verify capex vs receivable ageing |
| Above +10% | Red Flag (Low Quality) | Aggressive mid-caps, stressed EPC | Full forensic audit + haircut P/E |

Always read the Sloan ratio alongside our [OCF-to-EBITDA conversion guide](/blog/ocf-to-ebitda-conversion-quality-indian-stocks/) and check whether accrual spikes trip the [Beneish M-Score](/blog/beneish-m-score-earnings-manipulation-india/).

## Comparing cash vs accrual composition across four Indian archetypes

Breaking net profit into its **Cash Component** (`CFO`) and **Accrual Component** (`PAT − CFO`) exposes which Indian sectors naturally absorb working capital and which ones generate surplus cash ahead of accounting earnings.

```viz
type: columns
title: "Illustrative 3-year average Sloan Accrual Ratio by profile (% of avg. assets)"
unit: "%"
decimals: 1
highlight:
  - "Aggressive EPC Co."
  - "Branded FMCG"
data:
  - ["Branded FMCG", -7.5]
  - ["IT Exporter", -4.2]
  - ["Auto OEM", -1.8]
  - ["Growth B2B Mfg", 5.6]
  - ["Aggressive EPC Co.", 14.8]
caption: "Illustrative comparison of `(PAT − CFO) / Avg. Total Assets`. Negative values indicate operating cash flow exceeding reported PAT (strong quality); double-digit positive readings signal paper-heavy earnings."
```

:::example Illustrative rupee worked example: Balance-Sheet NOA vs CF Sloan Ratio
Consider an illustrative Indian listed infrastructure-equipment firm reporting FY26 **PAT of ₹300 crore**, **CFO of ₹60 crore**, and **Average Total Assets of ₹2,000 crore** (FY25: ₹1,700 crore; FY26: ₹2,300 crore). Its balance sheet shows Cash unchanged at ₹100 crore, Total Debt rising from ₹400 crore to ₹600 crore, and Total Liabilities rising from ₹750 crore to ₹1,050 crore.

- **Cash-Flow Accrual Ratio:** `(300 − 60) / 2,000 = +12.0%` *(Red-Flag zone)*
- **NOA Calculation:**
  - `FY25 NOA = (1,700 − 100) − (750 − 400) = 1,600 − 350 = ₹1,250 Cr`
  - `FY26 NOA = (2,300 − 100) − (1,050 − 600) = 2,200 − 450 = ₹1,750 Cr`
- **Balance-Sheet Accrual Ratio:** `(1,750 − 1,250) / 1,500 = +33.3%`

Even though headline EPS jumped 25%, **Net Operating Assets bloated by ₹500 crore** while only ₹60 crore arrived in the bank—a textbook precursor to bad-debt provisions or equity dilution.
:::

## How accrual persistence fades faster than cash persistence

Because accruals must mathematically reverse over time—every inflated receivable either turns into cash or gets written off—earnings driven by working-capital expansion decay sharply in subsequent fiscal years. High-cash-conversion companies compound more predictably.

```viz
type: line
title: "Illustrative forward ROE persistence: low-accrual vs high-accrual cohorts (%)"
x: ["Year 0", "Year 1", "Year 2", "Year 3", "Year 4"]
unit: "%"
decimals: 1
ymin: 6
series:
  - name: "Low-accrual (cash)"
    values: [18.5, 18.2, 18.0, 17.9, 17.8]
  - name: "High-accrual (paper)"
    values: [18.5, 15.1, 12.6, 10.4, 9.2]
    dashed: true
caption: "Illustrative cohort comparison starting at identical 18.5% ROE in Year 0. As stretched receivables and optimistic inventories unwind, the high-accrual cohort mean-reverts sharply toward single-digit ROE."
```

## Separating benign growth accruals from Indian Ind AS red flags

Not every positive accrual ratio signals manipulation. A rapidly scaling Indian electronics manufacturer commissioning a new factory genuinely needs extra raw-material inventory and normal 60-day receivables. Inspect four Indian **Schedule III** and **Ind AS** disclosures to tell legitimate expansion apart from paper profits:

1. **Trade receivables ageing (Companies Act Schedule III):** Flag growing balances in the `6 months–1 year` and `>1 year` buckets with minimal **Ind AS 109** Expected Credit Loss (ECL) allowance.
2. **Contract assets / unbilled revenue (Ind AS 115):** In IT, telecom, and EPC companies, unbilled revenue climbing faster than billed sales signals milestone delays or aggressive percentage-of-completion estimates.
3. **Inventory days vs gross margin (Ind AS 2):** Rising finished-goods inventory *accompanied by* surging gross margins often indicates fixed factory overheads being absorbed onto the balance sheet instead of expensed.
4. **Capitalisation into CWIP / Intangibles:** Cross-check `ΔNOA` against our [forensic accounting checklist](/blog/forensic-accounting-checklist-indian-equities/) and inspect **CARO 2020** inventory verification notes before dismissing high accruals as "temporary growth."

:::warn Red flag: rising accruals paired with promoter pledge or dilution
When positive Sloan ratios (> +10%) coincide with rising working-capital debt, preferential allotments, or promoter share pledging, the business is effectively borrowing cash to fund paper profits. Run a [debt-to-equity and interest coverage stress test](/blog/debt-to-equity-interest-coverage-stress-test/) immediately.
:::

## How institutional desks operationalise the accruals filter

Combining cash-flow accruals with balance-sheet NOA discipline converts Sloan's academic anomaly into a concrete risk-control overlay across Indian mid- and small-cap portfolios. Apply these four portfolio rules after every annual result season:

1. **Use 3-year rolling Sloan sums:** Single-year ratios flip noisily on late-March customer payments or supplier cutoff dates; cumulative three-year `(PAT − CFO) / Avg. Assets` removes timing luck and exposes chronic cash leakage.
2. **Compare peers within identical sub-sectors:** Benchmark a capital-goods firm against direct Indian industrial peers rather than FMCG giants whose negative working capital naturally pushes ratios below `−5%`.
3. **Flag wide gaps between CF and BS accruals:** Whenever Balance-Sheet NOA growth jumps far ahead of the Cash-Flow Sloan ratio (as in our worked example), check immediately for hidden non-cash acquisitions, reclassification games, or deferred tax movements.
4. **Demand valuation compensation:** Require a lower entry P/E or higher discount rate on sustained high-accrual growers, reversing only once receivables convert back into audited operating cash flow.
