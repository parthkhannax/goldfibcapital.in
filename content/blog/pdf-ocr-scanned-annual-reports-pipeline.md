---
slug: pdf-ocr-scanned-annual-reports-pipeline
title: "PDF OCR Pipeline for Scanned Indian Annual Reports and Legacy Filings"
seo_title: "PDF OCR Pipeline for Scanned Annual Reports"
short: "OCR pipeline for scanned PDFs"
description: "Build a hybrid PDF OCR and table-recovery pipeline for scanned Indian annual reports, IPO DRHPs, and image-based legacy financial statements."
cluster: automation
level: intermediate
order: 51
date: '2026-12-23'
keywords: [PDF OCR scanned annual reports python, image based financial PDF extraction, OCR Indian filings table parser, vision LLM PDF pipeline, DRHP scanned annexure OCR, footing validation financial OCR]
answer: "A production PDF OCR pipeline for scanned Indian annual reports triages each page individually—routing clean digital text directly to native extractors, sending skewed or rasterised pages through deskewing and OCR or vision-language models, enforcing deterministic balance-sheet footing checks on recovered tables, and flagging low-confidence cells for rapid human verification."
takeaways:
  - "Never run expensive OCR blindly over a 400-page PDF; classify pages individually so only scanned annexures hit OCR or vision engines."
  - "Preprocess scanned images (300 DPI render, deskew, border removal, contrast boost) before OCR to cut digit misreads sharply."
  - "Validate every recovered financial table with arithmetic footing checks (`sum(rows) == total`) and comma/decimal Indian numbering rules."
  - "Keep bounding-box coordinates and cropped cell images alongside extracted numbers for one-second analyst verification."
faq:
  - q: "Why do Indian annual reports and exchange filings still contain scanned pages?"
    a: "While primary Reg 33 results increasingly arrive via XBRL or digital PDFs, signed auditor reports, board resolutions, postal-ballot annexures, legacy FY14–FY19 annual reports, and small-cap subsidiary accounts are frequently scanned flatbed images embedded inside PDFs."
  - q: "Which OCR errors are most dangerous in financial statements?"
    a: "Subtle single-character swaps—reading `8` as `3`, `0` as `O`, dropping a minus sign or accounting bracket `(142.5)`, or misinterpreting Indian lakh/crore comma grouping (`1,23,456`). Footing checks catch nearly all numeric swaps immediately."
  - q: "Should you use traditional OCR (Tesseract/PaddleOCR) or vision LLMs?"
    a: "Use a tiered funnel: native PDF text first (free), traditional OCR for clean single-column printed scans, and vision-language models selectively for complex multi-column tables, faint photocopies, or merged headers where traditional OCR breaks column alignment."
  - q: "What resolution should scanned pages be rasterised at?"
    a: "300 DPI grayscale hits the practical sweet spot for small 7- to 8-point footnote tables. Lower resolutions (150 DPI) blur decimal points and negative brackets; 600 DPI quadruples memory and latency with marginal accuracy gain."
cta:
  heading: "Stuck retyping legacy scanned annual reports?"
  body: "Goldfib Capital builds tiered OCR + footing-validation pipelines that turn scanned Indian filings and subsidiary accounts into verified SQL tables."
  subject: "PDF OCR pipeline enquiry"
sources:
  - title: "SEBI — ICDR Offer Documents & Public Filing Repository"
    url: "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=1&ssid=7&smid=0"
  - title: "BSE India — Corporate Filings Portal"
    url: "https://www.bseindia.com/corporates/corporate_act.aspx"
  - title: "Python Documentation — Regular Expression Operations"
    url: "https://docs.python.org/3/library/re.html"
---

Historical backfills, SME IPO annexures, unlisted subsidiary financial statements, and signed auditor certificates routinely arrive as crooked, rasterised PDF scans rather than searchable text. Running naive OCR across an entire document wastes compute and quietly corrupts decimal points. A **tiered PDF OCR pipeline** concentrates heavy vision parsing strictly on the pages that actually need it—while catching digit errors automatically.

## Page-level triage cuts compute cost and error rates

Even a "scanned annual report" is rarely 100% rasterised; often only 15% of pages—such as signed CARO reports, plant photographs with tables, or subsidiary balance sheets—lack embedded text layers. Inspecting text density page by page routes easy pages through instant native parsing and funnels only unreadable pages to OCR or vision models.

```viz
type: funnel
title: "Illustrative: page-level triage across a 320-page Indian annual report"
stages:
  - ["Total PDF pages ingested", 320, "Raw upload hashed in archive"]
  - ["Digital text layer OK", 268, "Instant native extraction"]
  - ["Low-text / scanned pages", 52, "Rasterised at 300 DPI + deskew"]
  - ["Complex table vision fallback", 14, "Multi-col / merged headers"]
  - ["Flagged for human check", 3, "Failed footing / confidence < 0.92"]
unit: " pp"
caption: "Illustrative funnel showing why page-level routing cuts vision API spend roughly 95% versus sending every page blindly."
```

## Preprocessing and tiered engine selection

Small accounting footnotes fail OCR largely because of skew, photocopy speckles, grey table shading, and thin parentheses denoting negative cash flows. Running lightweight image preprocessing before recognition pays back more accuracy than switching OCR vendors.

| Page tier | Detection rule | Extraction engine | Typical cost / page (illustrative) |
|---|---|---|---|
| Tier 0: Native digital | `> 120` chars & valid font map | `pypdf` / `pdfplumber` | ~₹0 (CPU only) |
| Tier 1: Clean printed scan | Low text + high image contrast | Deskew + Tesseract / PaddleOCR | ~₹0.05 (local CPU/GPU) |
| Tier 2: Dense table / faint scan | Broken column grid or low conf | Vision-LLM structured JSON | ~₹0.60–₹1.80 |
| Tier 3: Footing-check failure | `sum(rows) != stated_total` | Human review UI + crop preview | Analyst (30 sec) |

```viz
type: bars
title: "Illustrative: numeric cell accuracy on noisy 8pt scanned Indian tables"
data:
  - ["Raw OCR (150 DPI, no prep)", 78.4, "drops brackets/decimals"]
  - ["300 DPI + deskew + binarise", 89.2, "clean column OCR"]
  - ["OCR + Indian regex normaliser", 92.6, "fixes Cr/lakh commas"]
  - ["Vision LLM + footing retry", 97.4, "verified table grid"]
unit: "%"
highlight: ["Vision LLM + footing retry"]
caption: "Illustrative benchmarks on degraded legacy photocopy tables. Even at 97.4%, automated footing checks remain essential before database ingestion."
```

## Indian accounting normaliser and footing validator in Python

Traditional OCR frequently emits stray spaces inside Indian comma groupings (`1, 24,500`), substitutes letter `O` for zero, or drops right-hand closing brackets on negative losses. Normalise raw cell strings conservatively—never silently rewrite ambiguous text without flagging `needs_review=True`.

    import re
    from decimal import Decimal, InvalidOperation

    def parse_indian_cell(raw: str) -> Decimal | None:
        s = raw.strip().replace(" ", "").replace("O", "0").replace("l", "1")
        if s in {"-", "—", "–", ""}:
            return Decimal("0")
        neg = s.startswith("(") and s.endswith(")")
        cleaned = re.sub(r"[₹$,()]", "", s)
        try:
            val = Decimal(cleaned)
            return -val if neg else val
        except InvalidOperation:
            return None

    def check_table_footing(line_items: list[Decimal], stated_total: Decimal, tol="1.0") -> bool:
        return abs(sum(line_items) - stated_total) <= Decimal(tol)

::: warn Never auto-guess missing parentheses on cash-flow rows
A dropped bracket turns a `(₹240 Cr)` capex outflow into a positive `₹240 Cr` inflow—a ₹480 Cr swing. Whenever a balance-sheet or cash-flow footing fails by exactly `2 × row_value`, surface a direct side-by-side crop highlighting that specific cell for human confirmation.
:::

## Archiving bounding boxes for instant verification

Persist `(doc_hash, page_no, bbox_x1, bbox_y1, bbox_x2, bbox_y2, raw_ocr, confidence)` alongside every extracted figure inside PostgreSQL. During human verification, rendering the cropped source snippet next to the extracted number turns a tedious PDF hunt into a two-second keystroke approval.

Feed clean recovered text straight into [hybrid BM25 and vector search](/blog/hybrid-bm25-vector-search-financial-filings/) for footnote Q&A, enforce table invariants with [dbt financial pipeline data tests](/blog/data-quality-testing-dbt-financial-pipelines/), and prefer native structured data first via our [NSE/BSE XBRL filing parser](/blog/nse-bse-xbrl-filing-parser-python-guide/) whenever XBRL exists.
