---
slug: nse-bse-xbrl-filing-parser-python-guide
title: "Parsing NSE and BSE XBRL Quarterly Filings with Python: Architecture and Taxonomy Quirks"
seo_title: "NSE & BSE XBRL Filing Parser in Python: Full Guide"
short: "Parse NSE/BSE XBRL filings in Python"
description: "Guide to parsing NSE and BSE XBRL quarterly filings in Python: XML instance anatomy, taxonomy quirks, Ind AS checks, and PostgreSQL storage."
cluster: automation
level: advanced
order: 25
date: '2026-12-23'
keywords: [nse bse xbrl parser python, parse indian xbrl filings, sebi lodr xbrl taxonomy, ind as xbrl extraction python, quarterly results xbrl database, bse xbrl xml python]
answer: "Parsing NSE and BSE XBRL quarterly filings in Python converts exchange-submitted XML instance documents into clean, normalised relational tables without PDF OCR errors. A production parser resolves taxonomy version namespaces, separates standalone and consolidated contexts, normalises unit scale attributes, tracks dimensional segment axes, and validates Ind AS arithmetic identities before committing rows to PostgreSQL."
takeaways:
  - "XBRL eliminates OCR noise but introduces structural traps around context durations, dimensional axes, and shifting taxonomy versions across financial years."
  - "Store every raw XML instance file immutably with its SHA-256 hash so restatements and parser upgrades never destroy historical provenance."
  - "Always distinguish Ind AS commercial/manufacturing taxonomies from banking, NBFC, and insurance schemas before mapping tags to database columns."
  - "Cross-checking extracted XBRL totals against PDF cover-page tables catches mis-tagged units and sign-flip errors before data hits valuation models."
faq:
  - q: "Why not just use BeautifulSoup or ElementTree instead of a dedicated XBRL processor?"
    a: "Standard XML parsers such as lxml or xml.etree.ElementTree handle flat quarterly filings quickly once you write context and unit resolvers. However, dedicated XBRL libraries like Arelle become essential when you need full linkbase validation, calculation-tree checks, and automated schema resolution across multiple SEBI taxonomy releases."
  - q: "Do Indian banks and NBFCs use the same XBRL taxonomy as manufacturing companies?"
    a: "No. Listed commercial and industrial companies report under the Ind AS General Corporate taxonomy, whereas banks report under a separate Banking Regulation taxonomy (typically IGAAP/Schedule III variants until Ind AS adoption timelines shift), and NBFCs follow Division III Ind AS templates. Mapping rules must dispatch by industry schema URI."
  - q: "How should a parser handle restated prior-year quarters in XBRL filings?"
    a: "Never overwrite an existing period row. Key every extracted fact by `(isin, period_end, duration_months, basis, filing_id)` and maintain a curated `as_reported` versus `latest_restated` view in SQL so analysts can inspect both historical snapshots and restated comparables."
  - q: "Where do NSE and BSE publish official XBRL taxonomies and filing formats?"
    a: "Both NSE and BSE publish downloadable Excel-to-XBRL utilities, schema definitions, and taxonomy circulars on their corporate compliance portals aligned with SEBI LODR Regulation 33 requirements. Teams should version-pin taxonomy reference files locally rather than fetching remote schemas on every parse job."
cta:
  heading: "Need a production NSE and BSE XBRL pipeline?"
  body: "Goldfib Capital builds and operates audited XBRL ingestion, normalisation, and verification engines for Indian family offices, PMS desks, and Category 3 AIFs."
  subject: "XBRL filing parser enquiry"
sources:
  - title: "XBRL International — XBRL 2.1 Specification"
    url: "https://www.xbrl.org/Specification/XBRL-2.1/REC-2003-12-31/XBRL-2.1-REC-2003-12-31+corrected-errata-2013-02-20.html"
  - title: "NSE India — Integrated Filing & XBRL Utilities"
    url: "https://www.nseindia.com/companies-listing/corporate-filings-application"
  - title: "Python Documentation — xml.etree.ElementTree"
    url: "https://docs.python.org/3/library/xml.etree.elementtree.html"
---

PDF quarterly results look polished to human analysts, yet they remain notoriously brittle for machines. Under SEBI LODR Regulation 33, Indian listed entities also submit structured **eXtensible Business Reporting Language (XBRL)** instance documents to NSE and BSE. Used properly, XBRL eliminates layout drift and OCR hallucinations—provided your parser respects how Indian taxonomies actually behave in the wild.

If you are designing the broader ingestion layer, read our foundational blueprint on [building a research data pipeline from NSE and BSE filings](/blog/nse-bse-filings-research-data-pipeline/) first.

## Anatomy of an Indian XBRL instance document

An Indian quarterly XBRL filing is an XML document pairing numeric and narrative *facts* with three metadata blocks: `context`, `unit`, and taxonomy namespace references. Understanding those references prevents silent period mix-ups, because a single XML file routinely mixes three-month, year-to-date, and prior-year comparative figures alongside both standalone and consolidated snapshots.

```viz
type: flow
title: "Production Python XBRL parsing architecture"
steps:
  - title: "Immutable Raw Archive"
    sub: "Store original XML bytes in object storage keyed by SHA-256 hash, exchange symbol, filing timestamp, and taxonomy URI."
    tag: "S3 / GCS"
  - title: "Schema & Taxonomy Dispatcher"
    sub: "Inspect the schemaRef href and NatureOfReportStandaloneConsolidated tag to route Ind AS Corporate, NBFC, Banking, or Insurance mappers."
    tag: "lxml"
  - title: "Context & Unit Resolver"
    sub: "Parse instant vs duration contexts, compute exact month spans (3M, 6M, 9M, 12M), resolve INR scale multipliers, and hash dimensional axis tuples."
    tag: "Resolver"
  - title: "Canonical Fact Mapping"
    sub: "Map vendor/taxonomy QNames through a versioned YAML dictionary into normalised line-item codes while retaining raw tag names for auditability."
    tag: "YAML Map"
  - title: "Validation & Dual-Write"
    sub: "Execute P&L, balance sheet, and segment-sum identity checks before inserting versioned rows into PostgreSQL with filing provenance."
    tag: "Postgres"
caption: "Five-stage ingestion design. Separating raw archival, taxonomy dispatch, and validation stops a single bad filing from corrupting downstream valuation models."
```

Each numeric XML element references a `contextRef` (defining the entity, date range, and optional segment axis) and a `unitRef` (typically `INR` or `shares`). The `decimals` attribute signals rounding precision (`-5` for lakhs, `-7` for crores) rather than a multiplier; actual numeric values in exchange XMLs are usually expressed in absolute rupees, though occasional legacy or vendor-exported files break that expectation.

## Parsing contexts and facts cleanly in Python

A minimal, deterministic `lxml` parser avoids loading full linkbase graphs when you only need speed across hundreds of filings during peak results week. By indexing `context` elements into Python dataclasses first, every fact lookup becomes O(1) while preserving exact start dates, end dates, and explicit segment dimensions.

    from dataclasses import dataclass
    from datetime import date
    from lxml import etree

    NS = {
        "xbrli": "http://www.xbrl.org/2003/instance",
        "xbrldi": "http://xbrl.org/2006/xbrldi",
    }

    @dataclass(frozen=True)
    class Context:
        ctx_id: str
        start: date | None
        end: date
        dims: tuple[tuple[str, str], ...]

    def parse_contexts(root) -> dict[str, Context]:
        out = {}
        for el in root.findall("xbrli:context", NS):
            cid = el.get("id")
            period = el.find("xbrli:period", NS)
            instant = period.find("xbrli:instant", NS)
            if instant is not None:
                start, end = None, date.fromisoformat(instant.text.strip())
            else:
                start = date.fromisoformat(period.find("xbrli:startDate", NS).text.strip())
                end = date.fromisoformat(period.find("xbrli:endDate", NS).text.strip())
            dims = tuple(sorted(
                (m.get("dimension").split(":")[-1], m.text.strip())
                for m in el.findall(".//xbrldi:explicitMember", NS)
            ))
            out[cid] = Context(cid, start, end, dims)
        return out

Keep `dims` empty-checked when extracting top-line totals. Otherwise, a loop iterating over `in-bse-fin:RevenueFromOperations` will silently overwrite the consolidated total with the revenue of the final reporting segment in the XML file.

## Six taxonomy quirks that break naive parsers

Most production failures in Indian XBRL pipelines stem from taxonomy conventions rather than XML syntax errors. Below are the six recurring quirks that research desks hit when scaling across the NSE 500 and small-cap universe.

| Quirk | What happens in the raw XML | Mitigation rule |
|---|---|---|
| Segment member leakage | Totals and segment slices share identical tag names, separated only by `xbrldi:typedMember` or `explicitMember` | Require `dims == ()` for headline P&L/BS rows; store dimensional rows in a separate `xbrl_segment_facts` table |
| Sign inversions on expenses | Some companies tag changes in inventory or deferred tax credits with inverted signs versus narrative notes | Store raw signed value plus `sign_normalised_value` driven by a line-item sign rule and EBITDA reconciliation |
| Taxonomy namespace drift | Older FY19–FY22 filings reference `in-bse-fin` while newer integrated filings switch namespace prefixes and schema URLs | Strip prefixes and resolve against `(namespace_uri, local_name)` in a versioned mapping table |
| Basis hidden in cover tags | Separate XML files exist for standalone and consolidated results, occasionally mislabelled in API filenames | Always read `NatureOfReportStandaloneConsolidated` inside the XML body rather than trusting filename strings |
| Rounding & unit anomalies | `INR` values occasionally entered in lakhs instead of absolute rupees during manual utility entry | Run a 10× ratio check against prior-year XBRL and cross-validate against extracted PDF headline figures |
| Revised / rescheduled filings | Companies re-file corrected XBRL days after the board meeting with zero change to period dates | Never upsert in place; append a new `filing_id` and compute `is_latest` via SQL window functions |

```viz
type: bars
title: "Illustrative: share of XBRL parsing defects by root cause"
data:
  - ["Dimensional segment vs total collision", 29]
  - ["Taxonomy version / namespace mismatch", 22]
  - ["Standalone vs consolidated mislabel", 18]
  - ["Sign inversion (inventory / tax)", 14]
  - ["Unit entry error (lakhs vs INR)", 10]
  - ["Malformed XML / encoding error", 7]
highlight: ["Dimensional segment vs total collision", "Taxonomy version / namespace mismatch"]
unit: "%"
caption: "Illustrative breakdown of defects observed during historical backfill of Indian corporate XBRL filings. Nearly zero errors stem from malformed XML itself."
```

::: warn Never trust XML filenames for reporting basis
During peak earnings weeks, company secretaries occasionally upload standalone and consolidated XBRL files under swapped or ambiguous descriptions on exchange feeds. Your ingestion job must inspect the internal `NatureOfReportStandaloneConsolidated` element—and alert if consolidated revenue falls below standalone revenue—before updating downstream databases.
:::

## Validation rules and relational storage

Every parsed filing should clear deterministic accounting gates before transitioning from `staging` to `production`. Check that `TotalRevenue = RevenueFromOperations + OtherIncome`, `ProfitBeforeTax = TotalRevenue - TotalExpenses + ExceptionalItems`, and balance-sheet `TotalAssets == TotalEquityAndLiabilities` within a rounding tolerance of ₹0.1 crore (or 0.05%).

For multi-quarter auditability, keep two tables in PostgreSQL: `raw_xbrl_facts` (immutable, storing every single tag as filed) and `canonical_financials` (wide or typed view keyed by `(isin, basis, period_end, months, filing_id)`). During peak quarters, processing a single XML document with `lxml` takes roughly 15–40 milliseconds (illustrative benchmark on a standard 2-vCPU worker), allowing a lean desk to parse the entire Nifty 500 batch in under a minute once filings land.

## Operational monitoring and restatement replay

Running an XBRL parser reliably across multiple financial years requires treating taxonomy upgrades and filing amendments as normal events rather than outages. Version-pin every schema URI and mapping dictionary inside Git so a broken FY27 mapping change never alters historical FY23 numbers unexpectedly.

Whenever SEBI or BSE releases an updated corporate taxonomy, keep a CI fixture suite of 25 archived filings spanning manufacturing, software, banks, NBFCs, and holding companies. Replay the new mapping rules against that fixture pack and diff every output row numerically before promoting to production. If a company submits a corrected filing days after board approval, append the new `filing_id` without deleting the original record so analysts can audit both the initial reaction snapshot and the latest restated series side by side.

When a company omits XBRL details—such as granular working-capital footnotes or MD&A commentary—pair your XBRL engine with our workflow for [extracting Ind AS tables from Indian annual report PDFs](/blog/annual-report-pdf-table-extraction-python/) and feed both into an [automated earnings-result flash pipeline](/blog/automated-earnings-flash-generator-pipeline/).
