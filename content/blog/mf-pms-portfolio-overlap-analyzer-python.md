---
slug: mf-pms-portfolio-overlap-analyzer-python
title: "Building a Mutual Fund and PMS Portfolio Overlap Analyser in Python"
seo_title: "MF & PMS Portfolio Overlap Analyser in Python"
short: "MF & PMS overlap analyser in Python"
description: "Build a Python portfolio overlap analyser across Indian mutual funds, PMS, and direct equities using ISIN look-through weights and fees."
cluster: automation
level: intermediate
order: 33
date: '2026-12-23'
keywords: [mutual fund overlap calculator python, pms portfolio overlap india, look through exposure analyzer, family office portfolio consolidation python, amfi portfolio disclosure parser, equity factor concentration python]
answer: "A mutual fund and PMS portfolio overlap analyser in Python flattens direct stock holdings, monthly mutual fund disclosures, and PMS/AIF equity books into a single ISIN-level look-through table. It then computes pairwise weighted overlap, effective single-stock exposure, sector concentration, and hidden duplication across managers so family offices avoid paying active fees for the same core index stocks."
takeaways:
  - "Holding five diversified Indian equity funds often produces 40–55% pairwise stock overlap, creating a high-fee closet index."
  - "Always join portfolios on 12-character ISIN—never ticker names or free-text company strings—to prevent silent double-counting mismatches."
  - "Monthly MF disclosures carry a lag relative to live PMS/direct demat books; always stamp each sleeve's `as_of_date` on consolidated reports."
  - "Beyond pairwise stock overlap, expose look-through sector, market-cap, and top-10 single-stock concentrations across the entire balance sheet."
faq:
  - q: "How is weighted portfolio overlap calculated mathematically?"
    a: "For any two portfolios A and B containing ISINs `i`, weighted overlap is `sum(min(weight_A[i], weight_B[i]))` across all common holdings. The metric ranges from 0% (completely disjoint portfolios) to 100% (identical constituent weights) and avoids inflating overlap for tiny 0.05% tail positions."
  - q: "Where do you get Indian mutual fund constituent holdings data?"
    a: "Under SEBI regulations, Asset Management Companies (AMCs) publish full month-end portfolio disclosures in Excel/PDF format within 10 days of month end on their websites and through AMFI aggregator portals. Licensed Indian wealth-tech APIs also supply normalised ISIN-level tables for automated ingestion."
  - q: "Why should family offices run overlap checks across direct stocks AND PMS/MF?"
    a: "Many Indian promoters and UHNI families hold concentrated direct stakes in banks, IT, or autos alongside three flexi-cap funds and a PMS—unknowingly pushing effective exposure to a single Nifty heavyweight above 12% of liquid net worth while paying active management fees on duplicate alpha bets."
  - q: "How do you handle unlisted shares, REITs, cash, and derivatives in overlap math?"
    a: "Keep gross portfolio weights summing to 100% by mapping TREPS/cash, G-Secs, InvITs/REITs, and equity futures deltas into distinct asset-class buckets. Compute equity overlap specifically over normalised equity slices, while reporting cash drag separately."
cta:
  heading: "Paying active fees for overlapping Indian funds?"
  body: "Goldfib Capital builds automated look-through portfolio consolidation, overlap diagnostics, and fee-drag analysers for Indian family offices and RIAs."
  subject: "Portfolio overlap analyser enquiry"
sources:
  - title: "AMFI India — Portfolio Disclosure Portal"
    url: "https://www.amfiindia.com/research-information/other-data/scheme-details"
  - title: "SEBI — Monthly Portfolio Disclosures Requirement"
    url: "https://www.sebi.gov.in/"
  - title: "Python Documentation — pandas / Data Analysis Ecosystem"
    url: "https://docs.python.org/3/library/index.html"
---

Indian family offices and HNI portfolios accumulate strategies over years: two flexi-cap mutual funds, a mid-cap fund, a PMS sleeve, a long-only AIF, and a personal direct-equity demat account. Every manager pitches *high-conviction alpha*. Yet once flattened into a single **ISIN look-through table**, many families discover they own nearly identical top-15 Nifty stocks five times over—while paying blended fees of 1.2%–2.0% for closet indexing.

## Standardising inputs into one ISIN look-through table

Each sleeve reports holdings differently: AMC spreadsheets use inconsistent header rows, brokers export symbol strings (`HDFCBANK-EQ`), and PMS monthly factsheets occasionally arrive as PDF tables. Normalise everything into one canonical schema before computing any overlap metric: `(sleeve_id, as_of_date, isin, asset_class, sector, mv_inr, weight_pct)`.

| Sleeve type | Typical format | Refresh lag | Normalisation gotcha |
|---|---|---|---|
| Direct Demat (CDSL/NSDL) | CAS PDF / broker holdings CSV | T+0 / Daily | Corporate action adjustments & pledged stock flags |
| Mutual Funds | AMC Excel (`Monthly Portfolio`) | 10 days post month-end | Varying header rows; separate Debt/TREPS/REIT rows |
| PMS Accounts | Custodian / PMS portal CSV or PDF | Monthly / T+1 | Cash equivalents and pending dividend receivables |
| AIF Category III | Administrator factsheet | Monthly | Derivative notional vs delta-adjusted exposure |

```viz
type: waterfall
title: "Illustrative: effective HDFC Bank exposure across a ₹100 Cr family portfolio"
steps:
  - ["Direct Demat", 2.8]
  - ["Flexi-Cap MF #1", 2.1]
  - ["Flexi-Cap MF #2", 1.9]
  - ["Large-Cap PMS", 2.4]
  - ["Tax-Saver ELSS", 0.9]
  - ["=Total Exposure", 0]
prefix: "₹"
unit: " Cr"
decimals: 1
caption: "Illustrative ₹100 Cr portfolio showing how modest allocations inside five sleeves silently accumulate into a ₹10.1 Cr (10.1%) single-stock bet."
```

## Computing pairwise overlap and look-through weights in Python

Pairwise overlap uses the sum of minimum weights across matching ISINs. Because `weight_a` and `weight_b` are normalised within each sleeve's equity allocation (summing to `1.0`), `overlap(A, B)` cleanly returns a percentage between `0%` and `100%`.

    import pandas as pd
    import numpy as np

    def pairwise_overlap_matrix(holdings: pd.DataFrame) -> pd.DataFrame:
        # holdings columns: sleeve_id, isin, eq_weight (sums to 1.0 per sleeve)
        piv = holdings.pivot_table(
            index="isin", columns="sleeve_id", values="eq_weight", aggfunc="sum", fill_value=0.0
        )
        sleeves = list(piv.columns)
        mat = pd.DataFrame(np.zeros((len(sleeves), len(sleeves))), index=sleeves, columns=sleeves)
        for i, a in enumerate(sleeves):
            for j, b in enumerate(sleeves):
                mat.iat[i, j] = float(np.minimum(piv[a].values, piv[b].values).sum()) * 100.0
        return mat.round(1)

    def lookthrough_stock_table(holdings: pd.DataFrame) -> pd.DataFrame:
        # holdings also includes sleeve_nav_inr and mv_inr
        total_nav = holdings[["sleeve_id", "sleeve_nav_inr"]].drop_duplicates()["sleeve_nav_inr"].sum()
        agg = (
            holdings.groupby(["isin", "security_name", "sector"], as_index=False)
            .agg(total_mv=("mv_inr", "sum"), sleeve_count=("sleeve_id", "nunique"))
        )
        agg["portfolio_weight_pct"] = (agg["total_mv"] * 100.0 / total_nav).round(2)
        return agg.sort_values("portfolio_weight_pct", ascending=False)

```viz
type: bars
title: "Illustrative: pairwise equity overlap against Flexi-Cap Fund A"
data:
  - ["Flexi-Cap Fund B", 58]
  - ["Large & Mid-Cap PMS", 49]
  - ["Tax-Saver ELSS Fund", 44]
  - ["Direct Equity Demat", 31]
  - ["Small-Cap Fund C", 9]
  - ["Global Tech Feeder", 0]
highlight: ["Flexi-Cap Fund B", "Large & Mid-Cap PMS"]
unit: "%"
caption: "Illustrative overlap scores relative to a core Flexi-Cap mandate. Scores above 40% usually warrant fee-vs-active-share review."
```

::: example Spotting hidden fee drag on duplicate holdings
Suppose a family holds ₹5 Cr in Flexi-Cap A (0.65% direct TER) and ₹5 Cr in a PMS (2.0% fixed fee) with **52% overlap** in the exact same liquid Nifty 50 stocks. Roughly ₹2.6 Cr of the PMS sleeve is merely replicating the mutual fund's core book—paying an extra 135 bps per year (`₹3.5 lakh/year` illustrative drag) for zero incremental diversification.
:::

## Handling AMC spreadsheet quirks and look-through gaps

Anyone who has parsed monthly Indian mutual fund disclosures knows the hardest step is rarely the overlap math—it is standardising 40+ slightly different AMC Excel formats. Some AMCs place headers on row 4, others on row 9; several insert blank subtotal rows for *Listed Equity*, *Unlisted*, *TREPS*, and *Reverse Repo*, or append footnotes inside the ISIN column.

Write a declarative per-AMC parser config storing the header-detection keyword (`"ISIN"` + `"Market/Fair Value"`), unit multiplier (some AMCs report ₹ lakh, others ₹ crore or exact rupees), and regex validation checking `^IN[A-Z0-9]{10}$` to strip subtotal and cash rows reliably. Immediately reconcile the summed equity market value plus debt/cash lines against the fund's published scheme AUM within a 0.5% tolerance. Any discrepancy alerts ops before bad weights contaminate family-office CIO reports.

Because mutual fund disclosures publish roughly 10 days after month-end while direct demat and PMS books update daily, stamp every report header with a visible freshness badge (e.g., *Direct Demat: T-0 | MF Look-through: 30 Nov 2026*). Never hide asynchronous valuation lags inside a blended portfolio table—label derivative futures and cash-arbitrage funds separately so index-hedge legs do not masquerade as directional equity crowding during sharp sell-offs.

## Going beyond raw stock count: sector, style, and fee drag

Zero ticker overlap can still hide identical macro bets—for instance, holding ICICI Bank in one fund, HDFC Bank in another, and Axis Bank in a PMS yields low ISIN overlap yet massive **banking-sector correlation**. Enrich your master ISIN table with AMFI/NSE industry classification codes (Level 1 to Level 4), market-cap buckets (Large / Mid / Small), and promoter-group tags (such as major conglomerate exposures) to surface true economic concentration.

Pair concentration metrics with a **weighted active-fee efficiency check**. Multiply each sleeve's total expense ratio or PMS fee against its *unique* (non-overlapping) active weight versus a low-cost Nifty 500 index fund. When two funds show 55%+ pairwise overlap, consolidating duplicate exposure into direct-plan index or genuinely differentiated small/mid-cap mandates often recaptures 50–100 bps of net annual compounding without increasing underlying market risk.

Feed automated broker holdings via our [multi-broker trade book reconciliation engine](/blog/broker-api-trade-book-reconciliation-engine/) and keep share prices and corporate actions consistent using our [split, bonus & demerger price adjuster](/blog/corporate-action-split-bonus-price-adjuster/).
