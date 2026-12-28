---
slug: automated-peer-comps-sheet-builder-python
title: "Automated Peer Comps Sheet Builder in Python for Indian Equities"
seo_title: "Automated Peer Comps Sheet Builder in Python"
short: "Automated peer comps in Python"
description: "Build a Python engine generating live Excel peer-comparison sheets with TTM/NTM multiples, calendarised quarters, and Excel formula links."
cluster: automation
level: intermediate
order: 50
date: '2026-12-23'
keywords: [automated peer comps python, trading comps sheet builder India, EV EBITDA Excel automation openpyxl, calendarised multiples NSE BSE, buy side comparable companies tool, financial modelling automation python]
answer: "An automated peer comps sheet builder in Python pulls normalised financial statements, live market prices, diluted share counts, and consensus forward estimates from a database, computes trailing-twelve-month (TTM) and calendarised enterprise-value multiples deterministically, and outputs a formula-linked Excel workbook using `openpyxl` so investment committees can audit and override every assumption directly."
takeaways:
  - "Export live Excel formulas (`=(MktCap+Debt-Cash)/EBITDA`) instead of hardcoded values so committee members can tweak EV or consensus assumptions."
  - "Always separate EV bridge components (gross debt, lease liabilities, cash, minority interest, investments) cleanly to avoid double-counting."
  - "Calendarise mixed fiscal year-ends (March vs December) before computing median peer EV/EBITDA or P/E multiples."
  - "Apply Ind AS 116 consistency across every peer: never compare pre-Ind AS EBITDA of one firm against post-Ind AS lease-inflated EBITDA of another."
faq:
  - q: "Why write Excel formulas from Python instead of static numbers?"
    a: "Portfolio managers and MDs expect to inspect cells and run quick what-if overrides (such as swapping a peer's net debt after an acquisition announcement). Writing dynamic `openpyxl` formulas preserves complete spreadsheet transparency while eliminating manual data entry."
  - q: "How should negative or near-zero earnings be handled in median comps?"
    a: "Replace nonsensical multiples (P/E < 0, P/E > 150x, or negative EV/EBITDA) with `NM` (Not Meaningful) before computing peer medians and quartiles. Otherwise a single distressed turnaround skews the mean wildly."
  - q: "Should lease liabilities be included inside Enterprise Value?"
    a: "If you use reported post-Ind AS 116 EBITDA (where rent is removed from opex into depreciation and finance cost), you must add lease liabilities to EV to keep numerator and denominator consistent. Alternatively, strip lease amortisation and interest for a pre-Ind AS view."
  - q: "How frequently should a desk rebuild its sector comps books?"
    a: "Market-cap and price-dependent multiples can refresh daily via an end-of-day price load, while fundamental balance-sheet debt, minority interest, and cash items refresh automatically after each quarterly XBRL or annual report filing."
cta:
  heading: "Still rebuilding peer comps sheets by hand every quarter?"
  body: "Goldfib Capital builds formula-linked Python-to-Excel comps engines synced to your NSE/BSE database and internal analyst estimates."
  subject: "Automated peer comps builder enquiry"
sources:
  - title: "ICAI — Ind AS 116 Leases Accounting Standard"
    url: "https://www.icai.org/post/indian-accounting-standards-indas"
  - title: "NSE India — Corporate Filings & Financial Results"
    url: "https://www.nseindia.com/companies-listing/corporate-filings-announcements"
  - title: "Python Documentation — Decimal Fixed Point Arithmetic"
    url: "https://docs.python.org/3/library/decimal.html"
---

Every Monday IC meeting starts with the same spreadsheet chore: pulling updated share prices, adjusting net debt for a fresh NCD issue, re-calculating TTM EBITDA, and fixing broken `VLOOKUP` links across 12 Indian and global peers. An **automated peer comps sheet builder in Python** replaces manual assembly with reproducible, formula-linked Excel books generated in seconds.

## Pipeline from raw database facts to Excel committee book

A reliable comps generator separates market data refreshes from fundamental accounting snapshots and hands Excel clean formulas rather than pasted blobs. Every peer row links back to an auditable SQL `snapshot_id` so analysts can reconstruct the exact comps table presented at last quarter's investment committee.

```viz
type: flow
title: "Automated peer comparable-companies workbook pipeline"
steps:
  - title: "Peer-group config & identifiers"
    sub: "Reads YAML/SQL sector definition listing NSE/BSE ISINs, optional global tickers, reporting currency, and sector template (non-fin vs bank)."
    tag: "Config"
  - title: "Fundamental & EV bridge pull"
    sub: "Queries latest balance-sheet debt, Ind AS 116 leases, cash, investments, minority interest, and TTM/FY27E/FY28E P&L lines."
    tag: "PostgreSQL"
  - title: "Market price & diluted shares"
    sub: "Fetches closing prices, latest shareholding diluted count, and FX spot rate to compute INR/USD market capitalisation."
    tag: "Daily feed"
  - title: "Calendarisation & outlier guards"
    sub: "Blends mixed Dec/Mar year-ends; tags negative or extreme multiples as NM before computing sector mean, median, and IQR."
    tag: "Python rules"
  - title: "Formula-linked Excel render"
    sub: "Writes styled `openpyxl` workbook with Inputs tab, Live Comps tab (Excel formulas only), and Sources audit sheet."
    tag: "Deliverable"
caption: "Clean separation of inputs, formula cells, and audit trail turns a fragile weekly spreadsheet into a durable desk asset."
```

## Where analysts save the most time every quarter

Across a typical 15-company sector coverage book (such as Indian specialty chemicals, hospitals, or IT services), manual updates cluster heavily around debt reconciliation and formatting rather than valuation judgement.

```viz
type: stacked
title: "Illustrative: minutes to refresh a 15-peer sector comps book"
series: ["Price & share update", "TTM / debt / lease bridge", "Formatting & chart paste", "Outlier & sanity check"]
rows:
  - label: "Manual Excel refresh"
    values: [18, 52, 25, 15]
  - label: "Python + openpyxl builder"
    values: [1, 2, 1, 15]
unit: "m"
caption: "Illustrative turnaround time per sector sheet. Sanity checks remain human-led while mechanical data assembly shrinks from 95 minutes to four."
```

| Comps metric | Numerator consistency rule | Denominator source | Edge-case guard |
|---|---|---|---|
| `EV / EBITDA` | MktCap + Debt + Leases − Cash + MI | Post-Ind AS 116 TTM / NTM EBITDA | Tag `NM` if EBITDA ≤ 0 or > 80x |
| `EV / Sales` | Same Enterprise Value bridge | Consolidated Revenue ex-other income | Flag trading/pass-through firms |
| `P / E` | Closing Share Price (split-adjusted) | Diluted EPS (excl. exceptionals) | Tag `NM` if EPS ≤ 0 or > 150x |
| `P / B` (Banks/NBFCs) | Market Capitalisation | Book Value ex-revaluation reserve | Pair with RoE / RoA column |
| `FCF Yield` | Operating CF − Maintenance Capex | Market Cap (or EV for unlevered) | Show 3Y avg for cyclical firms |

## Writing auditable Excel formulas with `openpyxl`

Never compute multiples solely inside pandas and dump static floats into `.xlsx`. Instead, write input columns explicitly and emit native Excel formula strings referencing those exact cells—allowing MDs to click any number and trace the live EV bridge immediately.

    from openpyxl import Workbook

    def write_comps_row(ws, row: int, peer: dict) -> None:
        ws.cell(row, 1, peer["ticker"])
        ws.cell(row, 2, peer["price"])
        ws.cell(row, 3, peer["diluted_shares_cr"])
        ws.cell(row, 4, f"=B{row}*C{row}")             # Market Cap (Cr)
        ws.cell(row, 5, peer["net_debt_incl_lease"])
        ws.cell(row, 6, peer["minority_interest"])
        ws.cell(row, 7, f"=D{row}+E{row}+F{row}")      # Enterprise Value
        ws.cell(row, 8, peer["ttm_ebitda"])
        # Guard negative/zero EBITDA directly inside Excel formula
        ws.cell(row, 9, f'=IF(H{row}<=0,"NM",G{row}/H{row})')
        for col in (4, 7):
            ws.cell(row, col).number_format = "#,##0.0"
        ws.cell(row, 9).number_format = '0.0"x"'

::: warn Watch cross-holding investments and restricted cash
Indian conglomerates often hold listed subsidiary stakes or pledged margin FDs inside balance-sheet cash. Subtracting encumbered cash or double-counting consolidated subsidiary value distorts EV wildly—tag holding-company adjustments inside a dedicated override column rather than patching formulas silently.
:::

## Integrating calendarisation and downstream valuation

For global peer sets mixing US December fiscal ends with Indian March ends, blend two adjacent fiscal periods proportionally (`0.75 * FY27 + 0.25 * FY28`) using our [unified SEC EDGAR and NSE/BSE pipeline](/blog/sec-edgar-plus-nse-bse-dual-filing-pipeline/). Pull authoritative quarterly balance-sheet components from an [NSE/BSE XBRL parser](/blog/nse-bse-xbrl-filing-parser-python-guide/), then feed benchmark sector multiples directly into your [automated DCF sensitivity matrix generator](/blog/automated-dcf-sensitivity-matrix-generator/) for committee sanity checks.
