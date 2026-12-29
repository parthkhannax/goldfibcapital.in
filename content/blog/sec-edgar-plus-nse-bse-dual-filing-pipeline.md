---
slug: sec-edgar-plus-nse-bse-dual-filing-pipeline
title: "Unified SEC EDGAR and NSE/BSE Dual-Filing Pipeline in Python"
seo_title: "SEC EDGAR + NSE/BSE Dual-Filing Pipeline Guide"
short: "SEC EDGAR & NSE/BSE filing pipeline"
description: "Build a unified Python pipeline ingesting US SEC EDGAR (10-K/10-Q/8-K) and Indian NSE/BSE filings into one canonical financial schema."
cluster: automation
level: advanced
order: 46
date: '2026-12-23'
keywords: [SEC EDGAR NSE BSE pipeline, cross-border filing ingestion python, dual listed equity data schema, EDGAR XBRL Ind AS mapping, global family office data pipeline, CIK ISIN entity resolution]
answer: "A unified SEC EDGAR and NSE/BSE filing pipeline normalises two incompatible regulatory feeds—US GAAP XBRL/JSON keyed by CIK and Indian Ind AS filings keyed by ISIN and scrip code—into one PostgreSQL schema. Key requirements include fiscal-calendar alignment (March 31 versus December 31), FX conversion snapshots, strict User-Agent throttling for SEC, and explicit taxonomy mapping tables."
takeaways:
  - "Maintain a master security table mapping internal `entity_id` to ISIN, NSE symbol, BSE scrip code, SEC CIK, and ticker aliases."
  - "Never average raw USD and INR metrics or compare US Q1 (Mar) directly to Indian Q1 (Jun) without calendar-quarter normalisation."
  - "Respect SEC EDGAR fair-access headers and rate limits (max 10 requests per second) with local hash-based response caching."
  - "Keep original reported GAAP/Ind AS line items immutable alongside mapped canonical lines for instant auditability."
faq:
  - q: "How do you compare Infosys or ICICI Bank US ADR filings with Indian filings?"
    a: "Link the ADR CUSIP/CIK and Indian ISIN to the same `parent_entity_id` while retaining separate `listing_id` rows. Store share-ratio metadata (for example, 1 ADR = 1 or 2 ordinary shares) and reconcile Form 20-F IFRS numbers separately from Indian LODR filings."
  - q: "What is the hardest accounting difference between SEC US GAAP and Ind AS?"
    a: "Operating lease classification (ASC 842 vs Ind AS 116), R&D capitalisation, revenue disaggregation, and EBITDA definitions differ materially. Keep a versioned `concept_map` table recording every GAAP/Ind AS tag mapped to canonical lines like `revenue_total` or `lease_liabilities`."
  - q: "Does SEC EDGAR require a paid API key?"
    a: "No. SEC provides free JSON APIs (`data.sec.gov/submissions` and `companyfacts`), provided callers include a descriptive `User-Agent` header containing organisation name and contact email and stay within published fair-access rate limits."
  - q: "How should FX translation work for cross-border peer comparisons?"
    a: "Translate income-statement flows (revenue, EBITDA, PAT) at the period-average FX rate and balance-sheet stocks (debt, cash, equity) at the period-end spot rate. Store the exact FX rate ID and date alongside every converted figure."
cta:
  heading: "Tracking Indian and global equities side by side?"
  body: "Goldfib Capital builds cross-border ingestion pipelines linking SEC EDGAR, NSE/BSE XBRL, and FX normalisation into one clean PostgreSQL warehouse."
  subject: "Dual-filing pipeline architecture"
sources:
  - title: "U.S. SEC — Accessing EDGAR Data & Fair Access Policy"
    url: "https://www.sec.gov/os/accessing-edgar-data"
  - title: "U.S. SEC — EDGAR Application Programming Interfaces"
    url: "https://www.sec.gov/search-filings/edgar-application-programming-interfaces"
  - title: "ICAI — Indian Accounting Standards (Ind AS)"
    url: "https://www.icai.org/post/indian-accounting-standards-indas"
---

Indian family offices, global long-only funds, and GIFT City desks increasingly compare Indian leaders directly against US or global peers—TCS against Accenture, Sun Pharma against Teva, or Trent against TJX. Pulling **SEC EDGAR** and **NSE/BSE** filings separately creates mismatched spreadsheets, broken fiscal quarters, and silent unit errors. One canonical ingestion pipeline eliminates that manual reconciliation overhead.

## Canonical schema reconciling CIK, ISIN, and fiscal calendars

Both regulators use different primary identifiers, document formats, and year-end conventions. The backbone of a dual-filing warehouse is a clean entity-resolution hierarchy separating the **economic parent** from its exchange listings and filing taxonomies.

```viz
type: tree
title: "Canonical entity and filing hierarchy across US and Indian feeds"
node_width: 158
col_gap: 36
root:
  label: "parent_entity_id (e.g. Global Peer Group)"
  hl: true
  children:
    - label: "US SEC EDGAR Feed"
      children:
        - label: "CIK (10-digit zero-padded)"
        - label: "10-K / 10-Q / 8-K / 20-F"
        - label: "us-gaap / ifrs-full XBRL"
    - label: "India NSE/BSE Feed"
      children:
        - label: "ISIN + NSE Symbol / BSE Code"
        - label: "LODR Reg 33 / Annual Report"
        - label: "in-bse-fin Ind AS XBRL"
    - label: "Canonical Fact Layer"
      hl: true
      children:
        - label: "fiscal_period + calendar_qtr"
        - label: "Native currency + FX rate_id"
        - label: "Mapped concept_id + raw_tag"
caption: "Every canonical fact preserves its original filing source, raw taxonomy tag, and FX conversion snapshot."
```

Aligning reporting periods prevents the most common cross-border analytical bug: comparing an Indian company's Q1 FY27 (quarter ending June 30) against a US company's Q1 CY26 (quarter ending March 31). Store **both** `fiscal_period` (for management commentary alignment) and `period_end_date` mapped to a common `calendar_quarter` bucket (`2026Q2`).

## Key ingestion differences side by side

Treating both exchange feeds identically breaks immediately on throttling, formatting, and currency conventions.

| Dimension | SEC EDGAR (US) | NSE / BSE (India) | Canonical normalisation rule |
|---|---|---|---|
| Entity identifier | 10-digit CIK | ISIN + NSE symbol / BSE scrip | Internal UUID `parent_entity_id` |
| Structured API | `data.sec.gov/api/xbrl/companyfacts` JSON | Exchange XBRL XML + PDF filings | Unified `raw_facts` + `canonical_facts` |
| Primary GAAP | `us-gaap` (or `ifrs-full` for FPIs) | Ind AS (`in-bse-fin` taxonomy) | Versioned `taxonomy_map` SQL table |
| Fiscal year end | Typically Dec 31 (some retail Jan/Jun) | Almost always Mar 31 | Map every row to `calendar_quarter` |
| Default units | Exact USD (sometimes thousands/millions) | INR Lakhs or Crores | Convert strictly to exact base units |
| Access throttle | Max 10 req/s + email `User-Agent` | Session/vendor API limits | Token-bucket limiter + immutable cache |

```viz
type: bars
title: "Illustrative: median ingestion-to-warehouse latency by filing source"
data:
  - ["SEC 10-Q/10-K JSON (companyfacts)", 12, "cached delta poll"]
  - ["SEC 8-K press release (HTML)", 24, "section parser"]
  - ["NSE/BSE Reg 33 XBRL XML", 38, "taxonomy normaliser"]
  - ["NSE/BSE PDF-only board outcome", 145, "table OCR + verify"]
  - ["Indian Annual Report (350+ pp)", 290, "chunk + audit check"]
unit: " s"
highlight: ["SEC 10-Q/10-K JSON (companyfacts)", "NSE/BSE Reg 33 XBRL XML"]
caption: "Illustrative end-to-end processing times per single filing on a modest worker node, excluding human approval queue wait."
```

## Minimal compliant SEC EDGAR fetcher in Python

SEC blocks generic HTTP clients missing a contact email in `User-Agent`. Pair descriptive headers with exponential backoff and local byte-hash storage so unchanged filings are never downloaded twice.

    import hashlib, json, time, urllib.request
    from pathlib import Path

    SEC_HEADERS = {
        "User-Agent": "GoldfibResearchBot/1.0 (ops@example-desk.in)",
        "Accept-Encoding": "gzip, deflate",
    }

    def fetch_sec_companyfacts(cik: str, cache_dir: Path) -> dict:
        padded = str(cik).zfill(10)
        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{padded}.json"
        req = urllib.request.Request(url, headers=SEC_HEADERS)
        time.sleep(0.15)  # stay comfortably under 10 req/sec fair-access limit
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
        digest = hashlib.sha256(raw).hexdigest()[:16]
        out = cache_dir / f"sec_{padded}_{digest}.json"
        if not out.exists():
            out.write_bytes(raw)
        return json.loads(raw.decode("utf-8"))

## Normalising Ind AS and US GAAP concepts safely

Taxonomy mapping should live in a human-reviewed CSV or database table, never buried inside fragile Python `if/else` chains. Multiple tags map to one canonical line with an explicit `priority` column—for example, `RevenueFromContractWithCustomerExcludingAssessedTax` (priority 1) and `Revenues` (priority 2) for US filers, versus `RevenueFromOperations` for Ind AS filers.

::: note Preserve raw tags and basis labels forever
Never overwrite a company's original `RevenueFromOperations` tag or drop whether a figure came from a restated comparative period. Whenever a US firm issues a restatement or an Indian firm files a demerger reclassification, comparing `filed_date` snapshots lets analysts reconstruct **point-in-time** financials without look-ahead bias in backtests.
:::

Also handle **currency translation explicitly**: store `fx_avg_rate` for income-statement and cash-flow items, `fx_close_rate` for balance-sheet items, and reject automated ratios that divide an INR market cap by a USD trailing-twelve-month EPS. Automated unit assertions catch currency mismatches instantaneously before they reach a peer comps sheet.

## Operational integration across the desk

Pair the Indian branch of this loader with our detailed [NSE/BSE XBRL filing parser](/blog/nse-bse-xbrl-filing-parser-python-guide/) and run automated checks using [dbt financial data-quality tests](/blog/data-quality-testing-dbt-financial-pipelines/). Downstream, normalised facts feed directly into an [automated peer comps sheet builder](/blog/automated-peer-comps-sheet-builder-python/) and consistent cross-border valuation sensitivity tables.
