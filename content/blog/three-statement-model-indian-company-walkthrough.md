---
slug: three-statement-model-indian-company-walkthrough
title: "Three-Statement Model Walkthrough for an Indian Company (Ind AS Format)"
seo_title: "Three-Statement Model Walkthrough India (Ind AS)"
short: "3-statement model (Ind AS)"
description: "Step-by-step walkthrough for building a linked, reconciling three-statement financial model for an Indian listed company under Ind AS rules."
cluster: talent
level: intermediate
order: 23
date: '2026-12-23'
keywords:
  - three statement model Indian company
  - Ind AS financial modelling walkthrough
  - how to link 3 statements Excel India
  - balance sheet balancing check India
  - Ind AS 116 lease modelling
  - equity research financial model structure
answer: "Building a three-statement model for an Indian listed company requires extracting five years of Ind AS consolidated filings, separating operating drivers from financing items, modelling working capital days and fixed-asset schedules, handling Ind AS 116 lease liabilities consistently, and linking closing cash from the cash flow statement back to the balance sheet so Assets minus Liabilities and Equity equals zero in every year."
takeaways:
  - "Use consolidated Ind AS numbers by default unless a specific standalone entity drives holding-company valuation."
  - "Model revenue from volume, price, or capacity drivers—never blindly extend a flat percentage growth line."
  - "Ind AS 116 puts lease liabilities inside debt and depreciation; double-counting rent in both EBITDA and cash flow is a classic error."
  - "Build automated Balance Sheet, Cash Flow, and Non-Controlling Interest checks at the top of the model tab."
faq:
  - q: "Should I model standalone or consolidated statements for Indian stocks?"
    a: "Model consolidated statements for almost all listed operating companies, because market capitalization reflects group earnings and group debt. Use standalone statements alongside subsidiaries only when building a sum-of-the-parts (SOTP) model."
  - q: "How should Ind AS 116 right-of-use assets and lease liabilities be handled?"
    a: "Keep lease liabilities in total debt, forecast depreciation on right-of-use (ROU) assets alongside PP&E, and record lease principal repayments under cash flow from financing. Ensure you compare EV/EBITDA multiples on a consistent pre- or post-Ind AS 116 basis across peers."
  - q: "What causes an Indian company balance sheet not to balance in Excel?"
    a: "Common culprits include mismatched deferred tax changes, missing other comprehensive income (OCI) reserves, unlinked non-controlling interests, ignoring capital work-in-progress (CWIP) additions, or sign flips on working-capital movements."
  - q: "How many historical years should a three-statement model include?"
    a: "Five full annual years provide enough cycle context for margin, working-capital, and return-on-capital analysis, plus trailing twelve months (TTM) or the latest two quarters when intra-year inflection matters."
cta:
  heading: "Need analysts who build clean, reconciling Ind AS models?"
  body: "Goldfib analysts deliver audited, driver-based three-statement models built straight from BSE/NSE filings with documented assumption tabs and zero hardcode leaks."
  subject: "Ind AS modelling / analyst support"
sources:
  - title: "Ministry of Corporate Affairs (MCA) — Indian Accounting Standards (Ind AS)"
    url: "https://www.mca.gov.in"
  - title: "Institute of Chartered Accountants of India (ICAI) — Ind AS Technical Resources"
    url: "https://www.icai.org"
  - title: "National Stock Exchange of India — Financial Results XBRL Filings"
    url: "https://www.nseindia.com"
---

A valuation is only as reliable as the underlying three-statement model. In India, **Ind AS** presentation nuances—other comprehensive income, capital work-in-progress (CWIP), lease liabilities under Ind AS 116, and non-controlling interests—trip up junior analysts who rely on generic US GAAP templates.

## Architecture of a clean Ind AS model workbook

Before typing a single historical figure into Excel, map clearly how your schedules link across tabs. Separating raw assumptions, supporting schedules, core financial statements, and automated checks prevents brittle formula spaghetti and lets any senior reviewer audit your complete forecast logic inside two minutes.

```viz
type: tree
title: "Logical architecture of an Indian 3-statement model"
node_width: 165
col_gap: 38
root:
  label: "Integrated Ind AS Model"
  hl: true
  children:
    - label: "Inputs & Assumptions"
      children:
        - label: "Segment volume & price"
        - label: "Cost & margin drivers"
    - label: "Supporting Schedules"
      children:
        - label: "PP&E, CWIP & Intangibles"
        - label: "Working Capital Days"
        - label: "Debt & Ind AS 116 Leases"
    - label: "Core Statements"
      hl: true
      children:
        - label: "P&L (+ OCI note)"
        - label: "Balance Sheet (Check = 0)"
        - label: "Cash Flow (Indirect)"
    - label: "Outputs & Valuation"
      children:
        - label: "ROIC / DuPont / FCF"
        - label: "DCF & Peer Multiples"
caption: "Standard institutional layout linking raw operating assumptions through dedicated schedules into the three financial statements and valuation outputs."
```

Put your balance sheet check (`Total Assets − Total Equity & Liabilities`) and cash reconciliation check on row 3 of every core tab. Any non-zero variance should turn red automatically through conditional formatting.

## Key Ind AS line-item adjustments to watch

Standardizing raw Indian annual-report PDFs into clean, comparable model lines requires disciplined judgement around several statutory items. Always document every reclassification inside an adjacent source column referencing the exact annual-report note number, fiscal year, and standalone-versus-consolidated reporting basis used in that column.

| Ind AS Line Item | Model Treatment | Common Junior Analyst Mistake |
| --- | --- | --- |
| Other Income | Split into core operating vs treasury/FX gains | Leaving interest income inside operating EBITDA |
| CWIP (Capital Work-in-Progress) | Track additions, transfers to gross block, and interest | Depreciating CWIP before asset capitalization |
| Ind AS 116 Lease Liabilities | Separate current and non-current; link to CFF | Double-counting rent inside Opex and depreciation |
| Non-Controlling Interest (NCI) | Split PAT and Equity between parent and minority | Calculating P/E on total PAT including minority share |
| Deferred Tax Assets / Liabilities | Link change via effective tax rate vs cash tax paid | Assuming P&L tax expense equals cash tax outflow |
| Other Comprehensive Income (OCI) | Flow FX/actuarial gains directly into Other Equity | Forgetting OCI, causing historical BS mismatch |

Keep colour coding strict: **blue** for hardcoded historical inputs and assumptions, **black** for same-sheet formulas, and **green** for cross-sheet links. Reviewers should never hunt through a black font cell to find a hidden override.

::: warn
**Avoid circular references in early drafts:** Linking interest expense to *average* debt (`(Opening + Closing) / 2`) creates a circular loop when closing cash depends on net income. Either use *opening* debt balance for interest forecasting or wrap iterative interest inside a documented `CIRC` toggle switch set to `0` during debugging.
:::

## Illustrative EBITDA-to-cash-flow bridge check

Even when a balance sheet balances to zero, errors hide inside cash flow classification. Below is an **illustrative** FY26 cash bridge for a fictional Indian industrial manufacturer (`₹ Cr`), demonstrating how working-capital expansion and CWIP capex reduce free cash flow relative to headline EBITDA.

```viz
type: waterfall
title: "Illustrative: EBITDA to Free Cash Flow bridge (₹ Cr)"
steps:
  - ["=EBITDA", 420]
  - ["Cash Tax", -88]
  - ["Working Cap", -54]
  - ["Maint. Capex", -65]
  - ["Growth / CWIP", -125]
  - ["Lease Pmt", -18]
  - ["=FCFF (Post-Lease)", 70]
prefix: "₹"
unit: " Cr"
caption: "Illustrative bridge for a fictional Indian mid-cap manufacturer. Notice how a ₹420 Cr EBITDA business converts only ₹70 Cr into post-lease free cash flow during a growth-capex year."
```

That conversion ratio (`70 / 420 = 16.7%`) is exactly the insight a portfolio manager needs. Headline profit growth means far less if receivables stretch or capital intensity absorbs every rupee of operating cash.

## Building working-capital and debt schedules correctly

On Indian industrial, consumer, and manufacturing models, working capital drives far more cash-flow variance than analysts expect. Anchor **trade receivables, inventory, and trade payables** strictly on *days* formulas rather than arbitrary percentage-of-sales guesses: calculate `Receivable Days = (Closing Debtors ÷ Revenue) × 365` and `Inventory/Payable Days` off COGS (or Cost of Materials Consumed).

For **borrowings and Ind AS 116 leases**, separate long-term term loans, short-term working-capital facilities, and lease liabilities into distinct rows. Track opening balance, scheduled repayments, new drawdowns, and closing balance cleanly. Remember that *repayment of principal* hits Cash Flow from Financing (CFF), while *interest expense* flows through the P&L and gets adjusted on the indirect cash-flow statement so cash interest paid aligns with disclosures in the notes to accounts.

::: example
**Illustrative CWIP capitalization check:** Suppose a fictional company reports opening CWIP of `₹100 Cr`, spends `₹140 Cr` on plant additions, and capitalizes `₹180 Cr` into Gross PP&E upon commissioning. Closing CWIP equals `₹60 Cr` (`100 + 140 − 180`). Depreciation begins *only* on the `₹180 Cr` once commissioned—never on the remaining `₹60 Cr` still under construction.
:::

## Five-minute reconciliation audit before sending

Run a structured five-point reconciliation check every time you save a new model version. First, confirm historical FY totals match audited filings to the nearest `₹0.1 Cr`. Second, verify `Opening Cash + CFO + CFI + CFF = Closing Cash` in every historical and forecast column.

Third, check that the change in retained earnings matches `PAT attributable to parent − Dividends ± OCI`. Fourth, stress-test one operating driver—raise revenue growth by `5%` or debtor days by `10`—and confirm the balance sheet check stays strictly at `0.00`. Fifth, verify that forecast tax rates align with historical cash taxes paid rather than ignoring expiring SEZ or 80-IA exemptions.

Once every automated check reads green, keep one printed summary tab displaying five historical years plus three forecast years of Revenue, EBITDA, Margin, PAT, CFO, FCFF, Net Debt, and ROIC. Senior reviewers check that single output page first before auditing formulas. Cross-check your completed valuation tab against the pitfalls covered in [common DCF model mistakes](/blog/dcf-model-common-mistakes-junior-analysts/) and sharpen your build speed using [financial modelling keyboard shortcuts and habits](/blog/financial-modelling-keyboard-shortcuts-habits/).
