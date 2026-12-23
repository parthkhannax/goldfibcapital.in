---
slug: automated-shareholding-pattern-diff-tracker
title: "Tracking Quarterly Shareholding Pattern Diffs Automatically Across NSE and BSE"
seo_title: "Automated Shareholding Pattern Diff Tracker (India)"
short: "Shareholding pattern diff tracker"
description: "Build an automated NSE and BSE shareholding pattern diff tracker in Python and SQL to detect promoter, FII, DII, MF, and retail shifts every quarter."
cluster: automation
level: intermediate
order: 30
date: '2026-12-23'
keywords: [shareholding pattern diff tracker python, nse bse shareholding xbrl, track fii dii promoter holding india, sebi lodr regulation 31 automation, quarterly ownership change alert, mutual fund holding tracker sql]
answer: "An automated shareholding pattern diff tracker ingests NSE and BSE Regulation 31 XBRL filings within 21 days of quarter end, normalises promoter, FPI, DII, mutual fund, and >1% public shareholder buckets, and computes quarter-on-quarter and year-on-year percentage-point deltas. Flagging silent stake shifts catches institutional accumulation, promoter selling, and crowding risks weeks before price charts react."
takeaways:
  - "Regulation 31 XBRL filings are far cleaner than scraped PDF tables and expose exact share counts alongside voting rights and pledged shares."
  - "Always track absolute share counts alongside percentage holdings to separate genuine buying from buybacks, QIPs, or ESOP dilution."
  - "Reconciling >1% public shareholders across quarters requires fuzzy PAN-free entity mapping because custodians occasionally rename sub-accounts."
  - "Combining quarterly SHP snapshots with real-time pledge and bulk-deal alerts closes the 21-day blind spot between quarters."
faq:
  - q: "When are Indian listed companies required to file shareholding patterns?"
    a: "Under SEBI LODR Regulation 31, listed companies must file quarterly shareholding patterns within 21 days from the end of each quarter, plus event-driven revisions whenever share capital changes exceed 2% due to allotments, demergers, or capital reductions."
  - q: "What is the difference between FPI Category I/II holdings and named >1% shareholders?"
    a: "Table III summarises total holdings by category (such as Mutual Funds, Insurance, FPI Cat I, FPI Cat II, and Retail up to ₹2 lakh). Detailed named shareholder tables reveal only entities holding 1% or more of total equity, which means sub-1% funds aggregate silently inside the category line."
  - q: "Why can promoter percentage drop even when promoters did not sell a single share?"
    a: "Preferential allotments, QIPs, warrant conversions, and ESOP exercises expand the denominator (`total_shares_outstanding`). A reliable diff tracker calculates both share-count delta (`delta_shares`) and percentage-point delta (`delta_pct`) and labels dilution events separately from secondary market sales."
  - q: "How do teams avoid false alerts on custodian name changes among FIIs or MFs?"
    a: "Build a canonical entity alias table mapping variants like `HDFC Trustee Co Ltd A/C HDFC Mid-Cap` and `HDFC Mutual Fund - Mid-Cap Opportunities` to a single parent AMC/FPI group before computing entity-level quarter-on-quarter diffs."
cta:
  heading: "Want automated ownership-shift memos every quarter?"
  body: "Goldfib Capital builds automated Regulation 31 shareholding trackers, smart-money accumulation screens, and pledge alerts for Indian investment desks."
  subject: "Shareholding diff tracker enquiry"
sources:
  - title: "SEBI — LODR Regulation 31 Shareholding Pattern Framework"
    url: "https://www.sebi.gov.in/legal/regulations/aug-2023/securities-and-exchange-board-of-india-listing-obligations-and-disclosure-requirements-regulations-2015-last-amended-on-august-16-2023-_75425.html"
  - title: "NSE India — Shareholding Pattern Corporate Filings"
    url: "https://www.nseindia.com/companies-listing/corporate-filings-shareholding-pattern"
  - title: "PostgreSQL Documentation — Window Functions (LAG)"
    url: "https://www.postgresql.org/docs/current/functions-window.html"
---

Price moves reflect what happened yesterday; **shareholding pattern (SHP) diffs** reveal who moved quietly underneath the surface. When domestic mutual funds absorb 4% of a mid-cap's float over two quarters—or when retail shareholder count triples while promoters trim stakes—the institutional thesis changes long before the next annual report.

Because SEBI LODR Regulation 31 requires **structured XBRL filings** within 21 days of quarter end, ownership tracking is one of the highest-ROI automations any Indian research desk can build. Pair this quarterly engine with our [NSE & BSE XBRL parser architecture](/blog/nse-bse-xbrl-filing-parser-python-guide/) and event-driven [promoter pledge & bulk deal alert bot](/blog/promoter-pledge-bulk-block-deal-alert-bot/).

## Pipeline architecture: from Regulation 31 XBRL to diff digest

A production tracker compares every fresh quarter not just against `Q-1`, but against `Q-4` (trailing 12 months) and rolling 4-quarter share-count trends, separating true buying from equity dilution.

```viz
type: flow
title: "Automated quarterly shareholding diff workflow"
steps:
  - title: "Reg 31 XBRL Ingestion"
    sub: "Collect quarterly and event-driven (>2% capital change) SHP XBRL files within the 21-day SEBI filing window; hash raw XML immutably."
    tag: "Day 1–21"
  - title: "Category & Pledge Normaliser"
    sub: "Extract Table I–IV totals: Promoter, Encumbered/Pledged, MF, Banks/Insurance, AIF, FPI Cat I/II, Retail (<= ₹2L), and >1% named holders."
    tag: "Python"
  - title: "Entity Resolution Layer"
    sub: "Normalise AMC, sovereign wealth fund, and FPI scheme names via regex + alias lookup table to prevent false 'new entrant' noise."
    tag: "Alias DB"
  - title: "SQL Window Diff Engine"
    sub: "Compute delta_pct, delta_shares, and retail holder count growth using PostgreSQL LAG() while flagging dilution/split denominator shifts."
    tag: "Postgres"
  - title: "Signal Scoring & Digest"
    sub: "Rank watchlist and NSE 500 names by conviction signals (e.g., DII+FPI > +150 bps, Promoter pledge spike) and push Slack/CSV digest."
    tag: "Alert"
caption: "Five-stage ownership tracker separating raw Reg 31 XBRL filings from resolved institutional diffs and dilution-adjusted signals."
```

## Key ownership buckets and signal thresholds

Raw SHP files contain dozens of sub-categories. Distilling them into eight standardised buckets keeps cross-company comparisons crisp and prevents taxonomy renaming from breaking historical charts.

| Bucket | Reg 31 XML group | High-signal alert rule | Common false positive to guard |
|---|---|---|---|
| Promoter & Group | Table II (`A1` + `A2`) | Drop > 50 bps QoQ (excluding QIP) | Fresh equity issuance / ESOP dilution |
| Promoter Pledge | Table II (`Encumbered`) | Any new pledge or jump > 200 bps | Share-price drop causing margin top-up |
| Domestic Mutual Funds | Table III (`B1a`) | Increase > 100 bps QoQ or 2+ new >1% schemes | Scheme merger inside the same AMC |
| FPI (Cat I & II) | Table III (`B2`) | Net swing > ±150 bps QoQ | Reclassification between Cat I and Cat II |
| Insurance / AIF / DII | Table III (`B1b–B1e`) | Combined DII rise > 150 bps while price flat | LIC/PSU bank rebalancing across indices |
| Retail (Nominal ≤ ₹2L) | Table III (`B4g`) | Shareholder count surge > 25% QoQ | Post-split or bonus share lowering face value |

```viz
type: stacked
title: "Illustrative: tracking float rotation over four quarters (₹5,000 Cr mid-cap)"
series: ["Promoter", "DII / Mutual Funds", "FPI", "Retail & HNI / Others"]
rows:
  - label: "Q4 FY26"
    values: [58.0, 12.4, 14.1, 15.5]
  - label: "Q1 FY27"
    values: [57.8, 14.6, 13.8, 13.8]
  - label: "Q2 FY27"
    values: [57.5, 17.1, 14.2, 11.2]
  - label: "Q3 FY27"
    values: [57.5, 19.4, 15.0, 8.1]
unit: "%"
caption: "Illustrative ownership rotation example showing weak retail float migrating cleanly into domestic mutual funds and FPIs—often missed on daily price screens."
```

## Computing dilution-safe diffs in PostgreSQL

Use `LAG()` window functions directly inside SQL to inspect both percentage-point swings and raw share-count changes side by side. If `total_shares` moved by more than 0.5% quarter-on-quarter, tag the row `dilution_adjusted = true` so analysts know whether to check a QIP, warrant conversion, or split.

    WITH ordered AS (
      SELECT
        isin, period_end, bucket_code, shares_held, pct_holding, total_shares,
        LAG(shares_held)  OVER (PARTITION BY isin, bucket_code ORDER BY period_end) AS prev_shares,
        LAG(pct_holding)  OVER (PARTITION BY isin, bucket_code ORDER BY period_end) AS prev_pct,
        LAG(total_shares) OVER (PARTITION BY isin, bucket_code ORDER BY period_end) AS prev_total
      FROM shp_bucket_facts
    )
    SELECT
      isin, period_end, bucket_code,
      ROUND(pct_holding - prev_pct, 2) AS delta_pct_bps_pts,
      (shares_held - prev_shares) AS delta_shares,
      ABS(total_shares - prev_total) * 100.0 / NULLIF(prev_total, 0) > 0.5 AS capital_event_flag
    FROM ordered
    WHERE prev_pct IS NOT NULL
      AND ABS(pct_holding - prev_pct) >= 0.50;

::: note Catch sub-1% exits that look like "100% liquidation"
When an institution trims from `1.08%` down to `0.94%`, it disappears completely from the named >1% shareholder schedule. Always compare disappearing names against aggregate category flows (`B1a` for MFs, `B2` for FPIs) before alerting a full exit—label these drops `FELL_BELOW_1PCT_DISCLOSURE` instead of `EXITED`.
:::

## Entity resolution for Indian institutional holders

One of the sharpest frustrations in building ownership trackers is duplicate investor rows. Across consecutive quarters, a single domestic fund house may appear as *HDFC Trustee Company Limited A/C HDFC Flexi Cap Fund*, *HDFC Mutual Fund – Flexi Cap*, or *HDFC Trustee Co. Ltd.* depending on which custodian prepared the Regulation 31 utility upload.

Solve this cleanly with a two-tier `holder_aliases` lookup table. First apply deterministic regex normalisation (stripping punctuation, `A/C`, `LTD`, `LIMITED`, `PRIVATE`, and extra whitespace) and check exact matches against known parent AMC, sovereign-wealth, insurance, and FPI group IDs. Unmatched names exceeding 1% stake route into a tiny weekly review queue where an analyst maps the alias once; every subsequent quarter inherits the clean parent rollup automatically. Over time, your desk builds accurate group-level buying and selling tracks across India's largest domestic institutions without manual spreadsheet cleanups.

## Putting the quarterly tracker to work

Once backfilled across 12–16 quarters, the SHP table becomes a versatile alpha and risk-monitoring primitive: screen for *stealth accumulation* (DII/FPI up 3 straight quarters while retail shareholder count contracts), monitor *institutional crowding* (combined MF + FPI exceeding 45% of free float), and flag governance shifts early before committing fresh capital.

Extend the workflow by pairing quarterly snapshots with live price-volume behaviour. For example, stocks where domestic mutual funds added over 200 bps while the share price traded sideways for two quarters often warrant priority primary research—whereas sharp retail shareholder surges above 40% QoQ during vertical rallies historically warn of crowded distribution phases. Combine this table with daily [promoter pledge & bulk deal alerts](/blog/promoter-pledge-bulk-block-deal-alert-bot/) and broader [corporate action adjustment tables](/blog/corporate-action-split-bonus-price-adjuster/) for seamless share-count continuity across splits and bonuses.
