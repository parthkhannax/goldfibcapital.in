---
slug: annual-report-pdf-table-extraction-python
title: "Extracting Ind AS Tables Reliably from Indian Annual Report PDFs"
seo_title: "Indian Annual Report PDF Table Extraction in Python"
short: "Extract Ind AS tables from PDF reports"
description: "Extract Ind AS tables, RPT schedules, and footnotes from Indian annual report PDFs in Python using layout routing and accounting checks."
cluster: automation
level: intermediate
order: 26
date: '2026-12-23'
keywords: [annual report pdf table extraction python, ind as pdf parsing python, extract financial tables indian annual report, pdfplumber camelot financial pdf, related party table extraction python, vision llm pdf table extraction]
answer: "Extracting Ind AS tables from Indian annual report PDFs reliably requires a routed pipeline rather than a single parser. Classify each page as digital text, borderless table, or scanned image; use deterministic geometry tools like pdfplumber for crisp digital schedules, vision-language models for complex multi-level headers, and strict Ind AS row-sum checks to quarantine errors automatically."
takeaways:
  - "No single PDF library handles 300-page Indian annual reports accurately; hybrid routing cuts extraction errors sharply while keeping compute costs predictable."
  - "Detecting unit multipliers (₹ lakh, ₹ crore, ₹ million) from table headers is non-negotiable before inserting footnote numbers into a database."
  - "Multi-page Schedules like Related Party Transactions (RPT) and CWIP ageing require header carryover and continued-table stitching logic."
  - "Run automated row-sum and footing checks on every extracted schedule so analysts only review flagged exceptions."
faq:
  - q: "Why do Indian annual report PDFs break generic PDF-to-Excel tools?"
    a: "Design agencies produce Indian annual reports using Adobe InDesign with decorative shading, thin hairline separators, merged multi-year headers, bracketed negative numbers, and wrapped narrative footnotes inside table cells. Generic grid detectors frequently split single columns, drop minus signs, or merge footnote reference digits into dollar or rupee figures."
  - q: "Should we use OCR, Camelot, pdfplumber, or Vision LLMs for financial tables?"
    a: "Use a waterfall: digital text pages with crisp column spacing go to pdfplumber or PyMuPDF table extractors first; scanned annexures or dense multi-span Ind AS schedules (such as Ind AS 116 lease maturity or RPT matrices) route to a vision-language model (VLM) returning strict JSON schemas."
  - q: "How do you prevent footnote superscripts from corrupting extracted numbers?"
    a: "Inspect font size and vertical baseline offset (`y0` coordinates in PyMuPDF or pdfplumber). Superscript note markers like `1` or `2` sit higher and use smaller font sizes than numeric cells, allowing pre-filtering before stripping whitespace and commas."
  - q: "What accuracy should an institutional desk expect on automated RPT extraction?"
    a: "With hybrid routing plus automated column-sum validation, illustrative benchmarks typically reach 94–97% cell-level exactness on structured digital schedules and route the remaining 3–6% of low-confidence tables directly to human analysts with page highlights."
cta:
  heading: "Drowning in 350-page annual report PDFs?"
  body: "Goldfib Capital builds automated PDF extraction and forensic footnote engines that turn Indian annual reports into audited, page-cited datasets."
  subject: "Annual report PDF extraction enquiry"
sources:
  - title: "ICAI — Indian Accounting Standards (Ind AS) Compendium"
    url: "https://www.icai.org/post/indian-accounting-standards-indas"
  - title: "SEBI — Listing Obligations and Disclosure Requirements (LODR)"
    url: "https://www.sebi.gov.in/legal/regulations/aug-2023/securities-and-exchange-board-of-india-listing-obligations-and-disclosure-requirements-regulations-2015-last-amended-on-august-16-2023-_75425.html"
  - title: "Python Documentation — Decimal Fixed Point Arithmetic"
    url: "https://docs.python.org/3/library/decimal.html"
---

Even after quarterly results move to XBRL, the highest-signal forensic disclosures in Indian equities still live inside 250- to 450-page **annual report PDFs**: Related Party Transaction (RPT) matrices, CWIP ageing schedules, contingent liabilities, segment reconciliations, and auditor CARO annexures. Parsing these reliably demands treating table extraction as a **classification and verification problem**, not a one-line library call.

Where core P&L and balance-sheet lines exist in XML, pull those via our [NSE & BSE XBRL filing parser architecture](/blog/nse-bse-xbrl-filing-parser-python-guide/) first and reserve PDF extraction strictly for footnote schedules and pre-XBRL history.

## Choosing the right extraction engine per page

A single Indian annual report routinely mixes vector-text accounting pages, decorative infographic spreads, and scanned subsidiary auditor certificates. Sending every page through an expensive vision-language model (VLM) wastes budget, while forcing every page through grid parsers drops columns on borderless Ind AS schedules.

| Engine | Best suited for | Weaknesses | Illustrative cost / 100 pages |
|---|---|---|---|
| PyMuPDF (`fitz`) / `pdfplumber` | Digital text, crisp borderless financial statements | Fails on scanned images, rotated pages, dense merged headers | < ₹5 (CPU only) |
| Camelot (`lattice` / `stream`) | Ruled grids with crisp vertical/horizontal borders | Sensitive to faint InDesign shading and line weights | < ₹10 (CPU only) |
| Table-aware OCR (e.g., DocTR / Tesseract) | Scanned statutory annexures and older FY10–FY16 PDFs | Misreads commas, brackets, and faint decimals without checks | ₹15–₹40 |
| Vision LLM (structured JSON mode) | Multi-level merged Ind AS headers, RPT matrices, footnotes | Higher latency; requires deterministic footing validation | ₹120–₹450 |

```viz
type: quadrant
title: "Illustrative: PDF table extractor trade-offs across Indian annual reports"
quadrants: ["High accuracy / Low cost", "High accuracy / Higher cost", "Lower accuracy / Low cost", "Avoid"]
x_label: "Cost & latency per 100 pages"
y_label: "Accuracy on complex Ind AS footnotes"
points:
  - label: "PyMuPDF + rules (digital)"
    x: 0.14
    y: 0.62
  - label: "Camelot lattice (ruled grids)"
    x: 0.20
    y: 0.44
  - label: "Generic OCR only"
    x: 0.38
    y: 0.30
  - label: "Hybrid router (rules + VLM)"
    x: 0.42
    y: 0.88
    hl: true
  - label: "Full-report Vision LLM"
    x: 0.86
    y: 0.90
  - label: "Raw pdftotext dump"
    x: 0.08
    y: 0.16
caption: "Illustrative positioning. Routing 80–85% of simple pages through deterministic parsers and escalating only ambiguous schedules to VLMs delivers near-frontier accuracy at a fraction of the cost."
```

## Step 1: Table discovery and Ind AS section tagging

Before parsing a single number, score every page using cheap keyword and character-density heuristics. Pages matching `Note 3` to `Note 45`, `Related Party`, `Contingent Liabilities`, `Ageing Schedule`, `Segment Information`, or `Standalone Statement of Cash Flows` plus a numeric-token ratio above 15% belong in the high-priority extraction queue.

Always capture the **two lines above every table** alongside the first column header. That is where Indian preparers bury the critical unit label (`(₹ in lakhs)`, `(₹ in crores)`, `(in USD million)`), the reporting basis (`Standalone` vs `Consolidated`), and the currency symbol. Store `unit_scale` explicitly on every extracted row—never silently divide values during ingestion.

## Step 2: Normalising Indian numeric conventions

Indian PDFs mix commas (`1,24,560.75`), accounting brackets (`(4,120.50)`), unicode minus signs (`−`), en-dashes representing zero (`–` or `—`), and `Nil` strings. Parsing with `float()` introduces binary rounding noise when summing large balance sheets; use Python's `Decimal` module for every accounting check.

    import re
    from decimal import Decimal, InvalidOperation

    def parse_indas_number(raw: str, scale: Decimal) -> Decimal | None:
        s = raw.strip().replace("\u2212", "-").replace("\u2013", "-")
        if s.lower() in {"", "-", "--", "nil", "n.a.", "na"}:
            return Decimal("0")
        neg = s.startswith("(") and s.endswith(")")
        cleaned = re.sub(r"[(),\s₹$]", "", s)
        # Strip trailing footnote markers like 1,234.56* or 1,234.56#
        cleaned = re.sub(r"[*#†‡]+$", "", cleaned)
        try:
            val = Decimal(cleaned)
            return (-val if neg else val) * scale
        except InvalidOperation:
            return None

Also watch out for **wrapped multi-page tables**. If page `N+1` starts with the same column count and omits a new Note heading (or repeats `(contd.)`), stitch its rows onto the preceding table before triggering footing checks.

## Step 3: Accounting verification and exception routing

The real moat in institutional PDF extraction is knowing **which tables failed** without having analysts re-read 350 pages. Every extracted table runs three deterministic gates before entering the research warehouse:

- **Horizontal and vertical footing.** Sum numeric rows into the extracted `Total` row; tolerate at most `±0.5` unit (rounding). Any larger drift marks `status = 'NEEDS_REVIEW'`.
- **Cross-statement anchor checks.** Match `Total Assets`, `Cash & Cash Equivalents`, and `Property, Plant & Equipment` from footnote schedules directly against the audited Balance Sheet or XBRL master row.
- **Note-reference integrity.** Reject rows where extracted values jump by 100× or 100,000× year-on-year—the classic signature of a missed unit-header change between lakhs and crores.

```viz
type: columns
title: "Illustrative: PDF extraction failure rate before vs after validation gates"
unit: "%"
data:
  - ["Raw pdftotext", 38]
  - ["Single parser (no router)", 19]
  - ["Hybrid router (unverified)", 8]
  - ["Hybrid + footing checks", 2]
highlight: ["Hybrid + footing checks"]
caption: "Illustrative share of footnote tables requiring manual rework after extraction. Automated footing checks catch most structural mistakes before analysts see the data."
```

::: note Keep bounding boxes for one-click auditability
Whenever an analyst opens a flagged cell in an internal research dashboard, render a cropped PNG of the exact PDF page region using stored bounding-box coordinates (`x0, y0, x1, y1`). Turning a 4-minute page hunt into a 3-second visual verification makes analysts actually trust the automation.
:::

## Production batch processing and cost controls

Processing 500 annual reports each AGM season means ingesting roughly 150,000 PDF pages inside a six-week window. Running a cloud vision model blindly on every page would cost several lakh rupees and burn hours of rate-limited API latency—most of it wasted on chairman letters, ESG photography, and boilerplate proxy forms.

Instead, execute a two-stage worker queue. Stage one runs strictly on cheap CPU workers (`PyMuPDF`), hashing each PDF, caching raw text layers, classifying pages into `SKIP`, `DIGITAL_TABLE`, or `COMPLEX_SCAN`, and persisting candidate page indices to PostgreSQL. Stage two sends only the 12–20 high-value forensic schedules per report (typically 3–5% of total pages) to higher-tier table extraction or structured vision models. Across a 500-company Indian universe, this selective routing keeps illustrative total annual-report compute cost below ₹25,000–₹60,000 per year while delivering consistent JSON schemas, unit metadata, and bounding-box citations ready for downstream review.

Once annual report schedules are normalised and anchored to page numbers, they plug directly into forensic screens, [RAG search engines over concall transcripts and filings](/blog/rag-pipeline-indian-concall-transcripts/), and automated [IC memo board-pack workflows](/blog/automated-investment-committee-memo-workflow/).
