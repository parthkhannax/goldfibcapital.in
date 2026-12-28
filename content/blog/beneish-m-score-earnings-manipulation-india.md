---
slug: beneish-m-score-earnings-manipulation-india
title: "Beneish M-Score in India: Detecting Earnings Manipulation Across All 8 Forensic Ratios"
seo_title: "Beneish M-Score in India: 8-Ratio Manipulation Check"
short: "Beneish M-Score manipulation check"
description: "Run the 8-variable Beneish M-Score on Indian listed companies to flag aggressive revenue, capex capitalisation, and accrual manipulation under Ind AS."
cluster: research
level: advanced
order: 51
date: '2026-12-23'
keywords:
  - Beneish M score Indian companies
  - earnings manipulation detection India
  - DSRI TATA SGI forensic ratios
  - Ind AS earnings quality screening
  - forensic accounting M score formula
  - manipulator threshold minus 1.78
answer: "The Beneish M-Score is a probabilistic forensic model combining eight year-on-year accounting ratios to detect earnings manipulation. A score above −1.78 flags a likely manipulator, whereas scores below −2.22 indicate cleaner reporting. In Indian equities, spikes in DSRI (receivables outpacing sales), TATA (total accruals exceeding cash), and AQI (asset-quality softness) catch aggressive Ind AS accounting years before auditor resignations."
takeaways:
  - "Use the exact eight-variable formula; compare the output directly against −1.78 (higher / less negative means higher manipulation probability)."
  - "In India, DSRI above 1.05 paired with falling gross margin (GMI > 1.04) frequently exposes channel stuffing or premature Ind AS 115 revenue booking."
  - "Never interpret a breached M-Score as proof of fraud—legitimate greenfield expansions, acquisitions, or FX swings can temporarily elevate AQI, SGI, and LVGI."
  - "Always inspect CARO 2020, related-party notes, and Ind AS 7 cash-flow reconciliations immediately after an M-Score flags above −1.78."
faq:
  - q: "What is the exact Beneish M-Score cutoff threshold?"
    a: "Professor Messod Beneish calibrated a critical cutoff of −1.78 for the 8-variable model (and −2.22 in stricter institutional screens). Because the score is negative for clean firms, a LESS negative score (such as −1.25 or +0.40) signals elevated manipulation risk, whereas −2.80 signals low probability."
  - q: "Which Beneish ratios matter most in Indian mid- and small-cap stocks?"
    a: "Three variables dominate real-world Indian cases: DSRI (Days Sales in Receivables Index) catches fake or premature credit sales; TATA (Total Accruals to Total Assets) catches paper profits not backed by operating cash flow; and AQI (Asset Quality Index) flags routine expenses capitalised into CWIP or miscellaneous intangible assets."
  - q: "Does the Beneish M-Score work for Indian banks and NBFCs?"
    a: "No. Financial institutions do not report traditional gross margins, receivables, PPE, or depreciation structures used in GMI, DSRI, AQI, and DEPI. For lenders, replace M-Score with Stage-2 slippage audits, RBI divergence disclosures, evergreening checks, and provisioning-coverage trends."
  - q: "What causes false positives in the Indian M-Score model?"
    a: "Fast-growing legitimate firms raising capex debt can trigger high SGI (Sales Growth Index) and LVGI (Leverage Index), while bolt-on acquisitions under Ind AS 103 temporarily bloat goodwill and push up AQI. Always separate structural M&A or greenfield launches from organic working-capital deterioration."
cta:
  heading: "Want automated Beneish M-Score red-flag scans on NSE stocks?"
  body: "Goldfib Capital runs multi-year 8-variable Beneish M-Score, accruals anomaly, and CARO 2020 audits across Indian mid-cap and small-cap portfolios."
  subject: "Beneish M-Score forensic screening enquiry"
sources:
  - title: "CFA Institute — Financial Reporting Quality and Detecting Manipulation"
    url: "https://www.cfainstitute.org/"
  - title: "Ministry of Corporate Affairs — Indian Accounting Standards (Ind AS)"
    url: "https://www.mca.gov.in/"
  - title: "Institute of Chartered Accountants of India — Auditing Standards & CARO"
    url: "https://www.icai.org/"
---

Headline Indian accounting blow-ups rarely appear out of thin air. Long before statutory auditors resign or SEBI issues interim orders, subtle cracks show up in year-on-year balance-sheet relationships: trade receivables expand faster than sales, operating cash flow diverges from PAT, and soft non-current assets swell without clear productive capacity.

Created by Professor Messod Beneish (1999), the **M-Score** compresses eight such forensic signals into one probabilistic index tuned to catch earnings inflation before market prices collapse.

## The 8-variable Beneish M-Score formula and Indian cues

The full eight-variable model compares current year (`t`) ratios against prior year (`t − 1`), weighting both *incentives* to manipulate (high sales growth expectations, margin pressure, rising leverage) and *symptoms* of manipulation (ballooning receivables, soft assets, slowed depreciation, non-cash accruals):

`M = −4.84 + 0.920(DSRI) + 0.528(GMI) + 0.404(AQI) + 0.892(SGI) + 0.115(DEPI) − 0.172(SGAI) + 4.679(TATA) − 0.327(LVGI)`

| Variable | Full Name | Clean Benchmark | Red-Flag Trigger | Typical Indian Ind AS Red Flag |
| --- | --- | --- | --- | --- |
| DSRI | Days Sales in Receivables Index | ~1.00 | > 1.05 | Channel stuffing / fake credit sales |
| GMI | Gross Margin Index | ≤ 1.00 | > 1.04 | Falling margins spurring manipulation |
| AQI | Asset Quality Index | ≤ 1.00 | > 1.04 | Routine costs parked in CWIP / intangibles |
| SGI | Sales Growth Index | ~1.00 | > 1.15 | Hyper-growth pressure to beat estimates |
| DEPI | Depreciation Index | ~1.00 | > 1.03 | Extending useful lives to cut D&A |
| SGAI | SG&A Expenses Index | ≤ 1.00 | > 1.04 | Rising overheads / weak cost control |
| TATA | Total Accruals to Total Assets | ~0.00 | > 0.03 | Paper PAT far ahead of operating cash |
| LVGI | Leverage Index | ≤ 1.00 | > 1.05 | Rising debt covenants raising risk |

Note the heavy `4.679` coefficient on **TATA**: `[(PAT from continuing ops − CFO) / Total Assets]`. Whenever accounting profits soar while cash stalls, M-Score jumps rapidly toward danger territory. Dive deeper into that exact dynamic in our [accruals anomaly guide](/blog/accruals-anomaly-earnings-quality-india/).

## Comparing clean vs aggressive Indian profiles across the 8 ratios

Visualising all eight indices simultaneously separates balanced growth from multi-vector manipulation. A clean Indian compounder clusters tightly around `1.0` on index ratios and near `0.0` on accruals; an aggressive reporter stretches outward across DSRI, AQI, SGI, and DEPI simultaneously.

```viz
type: radar
title: "Illustrative Beneish index profile: clean peer vs flagged mid-cap (ratio)"
max: 1.8
axes: ["DSRI", "GMI", "AQI", "SGI", "DEPI", "SGAI", "LVGI"]
series:
  - name: "Clean peer"
    values: [0.98, 0.99, 0.97, 1.12, 0.99, 0.98, 0.94]
  - name: "Flagged co."
    values: [1.46, 1.18, 1.38, 1.52, 1.19, 1.12, 1.31]
caption: "Illustrative comparison of the seven index variables (excluding TATA, measured separately). The flagged company pushes outward simultaneously on receivables (DSRI 1.46), soft assets (AQI 1.38), and growth (SGI 1.52)—a classic pre-restatement signature."
```

:::example Illustrative rupee worked example: calculating M-Score above −1.78
Consider an illustrative NSE mid-cap electrical manufacturer with **₹2,000 crore** Total Assets, **₹1,500 crore** FY26 revenue (up from ₹987 crore), **₹180 crore** reported PAT, and only **₹20 crore** Operating Cash Flow. Computing the eight variables:

- `DSRI = 1.46`, `GMI = 1.18`, `AQI = 1.38`, `SGI = 1.52`, `DEPI = 1.19`, `SGAI = 1.12`, `LVGI = 1.31`
- `TATA = (180 − 20) / 2,000 = +0.080`

Plugging into the equation:  
`M = −4.84 + 0.920(1.46) + 0.528(1.18) + 0.404(1.38) + 0.892(1.52) + 0.115(1.19) − 0.172(1.12) + 4.679(0.080) − 0.327(1.31)`  
`M = −4.84 + 1.34 + 0.62 + 0.56 + 1.36 + 0.14 − 0.19 + 0.37 − 0.43 = −1.07`

Because **−1.07 is well above −1.78**, the company trips the institutional manipulator alarm—even while reporting +52% headline revenue growth.
:::

## Tracking M-Score progression ahead of corporate disclosures

One-off breaches happen during major acquisitions or post-COVID supply shocks. What truly matters is **persistence**: two or more consecutive years printing M-Score above `−1.78` while receivables ageing deteriorates under **Companies Act 2013 Schedule III** disclosures.

```viz
type: columns
title: "Illustrative 5-year Beneish M-Score vs −1.78 threshold (less negative = worse)"
decimals: 2
highlight:
  - "FY25 (Flag)"
  - "FY26 (Flag)"
data:
  - ["FY22", -2.65]
  - ["FY23", -2.38]
  - ["FY24", -1.96]
  - ["FY25 (Flag)", -1.54]
  - ["FY26 (Flag)", -1.07]
caption: "Illustrative five-year deterioration. Crossing upward past −1.78 (from −2.65 toward −1.07) reflects compounding receivables, soft-asset buildup, and widening profit-to-cash divergence."
```

## False positives and mandatory follow-up checks in India

Under **SEBI (LODR)** regulations and **Ind AS**, mechanical M-Scores carry several documented Indian edge cases that trigger temporary false positives inside legitimate high-growth companies. Always verify business context, M&A disclosures, and contract billing norms qualitatively before marking a clean franchise as an aggressive earnings reporter.

- **Ind AS 103 acquisitions:** Purchasing a subsidiary swells Goodwill and Intangibles overnight, artificially spiking `AQI` in the merger year. Adjust the denominator using pro-forma combined balance sheets.
- **Ind AS 116 lease accounting:** Capitalising Right-of-Use assets shifts operating rent into depreciation and lease debt, distorting `DEPI` and `LVGI` during store-expansion waves.
- **High-growth government EPC / defence firms:** Milestone billing creates legitimate receivable lumpiness, lifting `DSRI` and `SGI` even for reputable PSU and private contractors.

:::warn Never rely on M-Score alone
Treat an M-Score above `−1.78` as **Step 1 of forensic triage**. Follow up immediately with our [forensic accounting checklist for Indian equities](/blog/forensic-accounting-checklist-indian-equities/), audit subsidiary/promoter flows via [related-party transaction checks](/blog/auditing-related-party-transactions-india/), and cross-check bankruptcy risk using the [Altman Z-Score model](/blog/altman-z-score-bankruptcy-model-india/).
:::

## Building a quarterly M-Score monitoring playbook for Indian portfolios

Most institutional blow-ups send warning flares four to eight quarters before stock prices collapse or statutory auditors resign. Embedding the eight Beneish ratios into a post-results annual and semi-annual workflow ensures analysts never overlook creeping receivables or slowing depreciation amid upbeat conference-call commentary.

1. **Flag dual breaches across two years:** Escalate any company breaching `−1.78` in consecutive annual reports—or jumping more than `+0.60` points in a single fiscal year—directly to the Investment Committee for deep-dive note review.
2. **Isolate the top two drivers:** Check whether `DSRI`, `AQI`, or `TATA` drove the breach. High `TATA` plus high `DSRI` indicates far higher manipulation probability than standalone `SGI` growth during an industry boom.
3. **Reconcile against statutory auditor reports:** Pull **CARO 2020** remarks, Key Audit Matters (KAMs) on revenue recognition, and any **SEBI LODR Regulation 30** disclosures regarding CFO resignations, tax raids, or restatements.
4. **Apply position caps immediately:** Reduce exposure or impose a 200–300 bps cost-of-equity valuation haircut until receivables age downward and operating cash flow catches up with reported PAT.
