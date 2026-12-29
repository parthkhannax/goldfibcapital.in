---
slug: working-capital-days-dso-dio-dpo-analysis
title: "Working Capital Days Explained: DSO, DIO, DPO, and the Cash Conversion Cycle"
seo_title: "Working Capital Days: DSO, DIO, DPO & CCC Formula Guide"
short: "DSO, DIO, DPO & CCC guide"
description: "Calculate DSO, DIO, DPO, and the Cash Conversion Cycle for Indian equities with exact formulas, average-balance rules, and a ₹ crore worked example."
cluster: research
level: beginner
order: 68
date: '2026-12-23'
keywords:
  - working capital days formula
  - DSO DIO DPO calculation India
  - cash conversion cycle analysis
  - inventory days COGS formula
  - receivable days red flags India
  - trade payables days benchmark
answer: "Working capital days measure how long cash stays tied up in daily operations using three ratios: Days Sales Outstanding (DSO), Days Inventory Outstanding (DIO), and Days Payable Outstanding (DPO). Combine them into the Cash Conversion Cycle (CCC = DSO + DIO − DPO) using average balance-sheet balances to evaluate cash efficiency and earnings quality."
takeaways:
  - "Always pair balance-sheet stocks with matching income-statement flows: receivables against revenue, and inventory and payables against cost of goods sold (COGS)."
  - "Use average opening-and-closing balances rather than year-end snapshots to prevent seasonal Indian festive spikes from distorting turnover days."
  - "A widening Cash Conversion Cycle consumes cash faster than reported profit grows, forcing companies into higher working-capital debt."
  - "A sudden jump in DPO alongside rising finance costs often signals liquidity stress or hidden reverse factoring rather than bargaining power."
faq:
  - q: "Should DIO and DPO use revenue or cost of goods sold (COGS)?"
    a: "Use COGS (cost of materials consumed plus changes in inventory plus purchases of stock-in-trade). Because inventory and trade payables are recorded at cost on the balance sheet rather than selling price, dividing by revenue systematically understates true holding and payable days."
  - q: "Why can a negative Cash Conversion Cycle be healthy?"
    a: "Consumer staples, QSR chains, and marketplaces often collect cash immediately from customers (low DSO), turn inventory fast (low DIO), and pay suppliers 45–90 days later (high DPO). That negative CCC effectively gives the business interest-free supplier float to fund expansion."
  - q: "What causes DSO to rise suddenly in an Indian company?"
    a: "Rising DSO can reflect genuine sector slowdowns, shifts toward government/EPC contracts with delayed payments, or aggressive channel stuffing where revenue is booked before dealers actually sell the stock. Cross-check against the Ind AS Trade Receivables ageing schedule."
  - q: "Why use average balances instead of ending balances for working capital days?"
    a: "Revenue and COGS accumulate across 365 days, while receivables, inventory, and payables are point-in-time snapshots on 31 March. Averaging opening and closing balances aligns the numerator and denominator temporally and reduces year-end window-dressing bias."
cta:
  heading: "Want multi-year CCC and ageing diagnostics across Indian peers?"
  body: "Goldfib automates 10-year DSO, DIO, DPO, and Trade Receivable ageing (>180 days) screens from Ind AS annual reports to flag working-capital cash leaks early."
  subject: "Working capital analysis enquiry"
sources:
  - title: "CFA Institute — Working Capital Management and Liquidity Ratios"
    url: "https://www.cfainstitute.org/"
  - title: "MCA — Schedule III Trade Receivables and Payables Ageing Disclosures"
    url: "https://www.mca.gov.in/"
  - title: "ICAI — Ind AS 2 Inventories Valuation Standard"
    url: "https://www.icai.org/"
---

Two Indian companies can post identical 20% net profit growth while producing completely opposite cash flows. The culprit almost always sits inside **working capital**—the cash locked inside unpaid customer invoices, unsold inventory, and supplier credit terms. Measuring **DSO, DIO, and DPO** turns those balance-sheet lines into a plain-English timeline of cash velocity.

## Exact formulas for DSO, DIO, DPO, and CCC

Every turnover ratio pairs a balance-sheet stock (averaged between opening and closing dates) with a matching 365-day income-statement flow. Mixing **revenue** into inventory or payable calculations is a common beginner mistake that understates holding periods by the gross margin.

```text
DSO (Receivable Days) = (Average Trade Receivables / Revenue from Operations) × 365
DIO (Inventory Days)  = (Average Inventory / Cost of Goods Sold) × 365
DPO (Payable Days)    = (Average Trade Payables / Cost of Goods Sold) × 365
Cash Conversion Cycle = DSO + DIO − DPO
```

```viz
type: flow
title: "How cash flows through the Cash Conversion Cycle (CCC)"
steps:
  - title: "Day 0 — Raw Material Purchased"
    sub: "Supplier delivers stock on credit; Trade Payables rise. No cash leaves yet until the DPO window closes."
    tag: "DPO clock starts"
  - title: "Days 0 to DIO — Manufacturing & Storage"
    sub: "Materials convert into finished goods waiting to ship. Slow-moving SKUs bloat DIO and risk obsolescence."
    tag: "+DIO days"
  - title: "Sale Booked — Inventory Becomes Receivable"
    sub: "Invoice issued under Ind AS 115 revenue rules. Accounting profit appears immediately, before cash arrives."
    tag: "DSO clock starts"
  - title: "Cash Collected — Cycle Completes"
    sub: "CCC = DSO + DIO − DPO measures exact days of external working-capital financing required."
    tag: "Net cash days"
caption: "Operational cash timeline linking balance-sheet accounts to funding needs. Shortening DSO or DIO releases cash immediately; lengthening DPO delays cash outflow."
```

## Worked ₹ crore illustrative example: tracking cash drift

Consider an **illustrative** Indian auto-ancillary supplier scaling revenue from ₹1,000 crore to ₹1,200 crore (+20% YoY) with a constant **60% COGS ratio** (COGS rises from ₹600 crore to ₹720 crore). Visually the business looks booming, yet working-capital days stretch across every leg.

| Metric | FY25 (₹ Cr / Days) | FY26 (₹ Cr / Days) | YoY Change |
| --- | ---: | ---: | ---: |
| Revenue from Operations | 1,000 | 1,200 | +₹200 Cr (+20%) |
| Cost of Goods Sold (60%) | 600 | 720 | +₹120 Cr (+20%) |
| Average Trade Receivables | 164 | 263 | +₹99 Cr (+60%) |
| Average Inventory | 99 | 158 | +₹59 Cr (+60%) |
| Average Trade Payables | 99 | 108 | +₹9 Cr (+9%) |
| **DSO (Receivable Days)** | **60 days** | **80 days** | **+20 days slower** |
| **DIO (Inventory Days)** | **60 days** | **80 days** | **+20 days slower** |
| **DPO (Payable Days)** | **60 days** | **55 days** | **−5 days faster paid** |
| **Cash Conversion Cycle (CCC)** | **60 days** | **105 days** | **+45 days worse** |

```viz
type: columns
title: "Illustrative working-capital stretch: FY25 vs FY26 (days)"
unit: " d"
decimals: 0
highlight:
  - "FY26 CCC"
data:
  - ["FY25 DSO", 60]
  - ["FY26 DSO", 80]
  - ["FY25 DIO", 60]
  - ["FY26 DIO", 80]
  - ["FY25 CCC", 60]
  - ["FY26 CCC", 105]
caption: "Illustrative ₹1,200 Cr supplier example. Even with 20% top-line growth, a 20-day slip in both collections and inventory turnover plus 5 days faster supplier payment stretches the Cash Conversion Cycle by +75% (from 60 to 105 days)."
```

Calculate the **cash cost of that 45-day stretch**. Net working capital jumped by `(99 + 59 − 9) = ₹149 crore` on only ₹200 crore of incremental sales—absorbing **74.5%** of incremental revenue in cash. That explains how a growing company posts strong PAT while exhausting its bank overdraft limit.

:::example Always inspect the Schedule III ageing footnote
Under revised MCA Schedule III rules, Indian companies must publish an **ageing schedule** for Trade Receivables and Trade Payables (`<6 months`, `6m–1yr`, `1–2yr`, `2–3yr`, `>3yr`). If DSO stretches because `>6 months` disputed balances jumped sharply, expected credit loss (ECL) provisions may be dangerously understated.
:::

## Interpreting cross-sector benchmarks cleanly

Working-capital days only carry meaning relative to **business model peers**. FMCG leaders routinely operate at **negative 10 to negative 30 days** CCC, funded by distributors paying upfront. Capital goods and government EPC contractors often carry **120 to 200+ days** due to milestone retention money, slow municipal billing cycles, and long manufacturing lead times.

| Indian Sector | Typical DSO | Typical DIO | Typical DPO | Expected CCC |
| --- | ---: | ---: | ---: | ---: |
| FMCG Staples & QSR | 10–25 d | 25–45 d | 55–85 d | **−30 to +10 d** |
| IT Services & Staffing | 55–80 d | 0 d | 15–30 d | **+35 to +60 d** |
| Auto Ancillaries | 50–70 d | 45–70 d | 55–75 d | **+40 to +65 d** |
| Specialty Chemicals / APIs | 65–95 d | 80–120 d | 55–80 d | **+90 to +135 d** |
| EPC / Infrastructure | 110–180 d | 45–90 d | 85–130 d | **+90 to +160 d** |

## Four forensic checks when working capital days shift

Whenever a company's Cash Conversion Cycle moves by more than **15 days year-over-year**, resist accepting management's one-line explanation about "year-end timing" until you verify four concrete Balance Sheet and Notes indicators. Early detection protects investors from holding a company whose profits look healthy while cash silently evaporates.

1. **Check Trade Receivables vs Revenue Growth**: if receivables expand 2× faster than revenue for two consecutive quarters, calculate unbilled revenue and contract assets separately—aggressive Ind AS 115 revenue booking frequently hides inside unbilled balances.
2. **Audit `>180 days` Ageing Buckets**: under revised Schedule III disclosures, track whether overdue balances above six months are rising faster than **Expected Credit Loss (ECL)** provisions. Under-provisioned bad debts overstate both EBIT and book equity.
3. **Separate Raw Material vs Finished Goods DIO**: rising raw-material inventory before peak season can reflect smart procurement, whereas piling **finished goods** alongside flat sales signals weakening end-demand and imminent gross-margin discounting.
4. **Compare DPO Against MSMED Act Disclosures**: verify the annual-report MSME overdue footnote and check whether vendor credit is actually bank-funded reverse factoring disguised inside Trade Payables.

:::warn Watch for artificial DPO stretching
A falling CCC driven strictly by **higher DPO** deserves skepticism. If a company delays payments to MSME vendors beyond **45 days** under India's MSMED Act (Section 43B(h) tax disallowance rules) or shifts suppliers into bank bill-discounting programmes, that "free float" disappears rapidly during a credit squeeze.
:::

To connect working-capital drift directly to cash-flow health and short-term solvency, read our companion guides on the [working capital cash conversion trap](/blog/working-capital-cycle-cash-conversion-trap/) and [current, quick, and cash ratios in India](/blog/current-ratio-quick-ratio-cash-ratio-india/).
