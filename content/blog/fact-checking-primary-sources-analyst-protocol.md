---
slug: fact-checking-primary-sources-analyst-protocol
title: "Fact-Checking & Primary Sources Protocol for Equity Analysts in India"
seo_title: "Fact-Checking & Primary Sources Protocol for Analysts"
short: "Primary-source fact-checking"
description: "Institutional fact-checking SOP for Indian equity analysts covering primary-source hierarchy, footnote standards, unit checks and error prevention."
cluster: talent
level: beginner
order: 28
date: '2026-12-23'
keywords:
  - fact checking equity research protocol
  - primary sources Indian stock market
  - analyst verification checklist India
  - NSE BSE annual report verification
  - equity research citation standards
  - avoiding errors financial analysis
answer: "An institutional analyst fact-checking protocol verifies every quantitative claim against Tier-1 primary filings (BSE/NSE audited annual reports, XBRL results, shareholding patterns, DRHPs, and credit rating rationales) rather than third-party screener websites or press summaries. Analysts record exact document dates, note numbers, standalone vs consolidated basis, and INR units alongside every table and model tab."
takeaways:
  - "Screener websites and financial blogs are discovery tools, never final citations—always verify ratios against the audited filing PDF."
  - "Four silent bugs ruin junior research: standalone vs consolidated mix-ups, fiscal-year mismatches, crore vs million slips, and unadjusted splits."
  - "Use a two-column citation habit inside Excel: value cell next to a short text source tag (`AR25 Note 18`)."
  - "When two sources conflict, prioritize the latest audited statutory filing and footnote the discrepancy explicitly."
faq:
  - q: "Why can't I cite a popular stock screener directly in an institutional memo?"
    a: "Screeners scrape and normalize thousands of companies automatically. They frequently misclassify Ind AS lease liabilities, exceptional items, other income, or minority interest—and occasionally lag restated prior-year figures. Always confirm directly against the exchange PDF."
  - q: "How should analysts handle restatements or regrouped prior-year numbers?"
    a: "Always use the restated comparative column published in the most recent audited annual report so YoY growth rates compare apples to apples, and add a brief footnote explaining the regrouping."
  - q: "What is the safest unit convention for Indian equity research?"
    a: "Standardize every model and memo in `₹ Crore` (with one decimal place where materiality warrants) unless a global IT/pharma company reports primarily in USD millions—in which case state the exact FX rate and date explicitly."
  - q: "How do I cite management remarks from an earnings conference call?"
    a: "Reference the official exchange-filed transcript date and quarter (e.g., `Q2 FY26 Concall Transcript, p. 8`) rather than paraphrasing a media headline or summary blog."
cta:
  heading: "Need zero-hallucination, source-linked research?"
  body: "Every figure produced by Goldfib analysts carries an auditable primary-source tag traceable straight back to BSE, NSE, MCA, or regulator filings."
  subject: "Source-verified equity research"
sources:
  - title: "National Stock Exchange of India — Corporate Filings & XBRL"
    url: "https://www.nseindia.com"
  - title: "Ministry of Corporate Affairs (MCA) — Statutory Company Filings"
    url: "https://www.mca.gov.in"
  - title: "SEBI — Disclosures & Research Analyst Recordkeeping"
    url: "https://www.sebi.gov.in"
---

A single wrong number destroys ten pages of brilliant insight. Once a portfolio manager catches one misstated debt figure or a standalone-versus-consolidated mix-up, **every remaining line in the memo becomes suspect**. Institutional credibility is built on boring, repeatable primary-source verification.

## Ranking Indian research sources by reliability

Every source in Indian equity research sits along two distinct axes: **legal accountability** (statutory penalties for misreporting) and **analytical timeliness**. Anchor every final spreadsheet cell and investment memo table strictly in the upper-right quadrant—audited statutory filings, exchange disclosures, and regulator datasets.

```viz
type: quadrant
title: "Primary source hierarchy for Indian equity research"
x_label: "Analytical timeliness"
y_label: "Statutory reliability / audit rigour"
quadrants:
  - "High rigour, slower"
  - "Gold standard (Tier 1)"
  - "Low rigour, stale"
  - "Fast, verify before citing"
points:
  - label: "Audited Annual Report"
    x: 0.42
    y: 0.90
    hl: true
  - label: "BSE/NSE Reg 30 & Results"
    x: 0.85
    y: 0.82
    hl: true
  - label: "DRHP / Offer Docs"
    x: 0.32
    y: 0.88
  - label: "Credit Rating Rationale"
    x: 0.65
    y: 0.72
  - label: "Concall Transcript"
    x: 0.78
    y: 0.56
  - label: "Investor Presentation"
    x: 0.82
    y: 0.42
  - label: "Screener Websites"
    x: 0.90
    y: 0.25
  - label: "Social Media / Blogs"
    x: 0.94
    y: 0.10
caption: "Institutional source hierarchy for Indian equities. Investor presentations are management marketing; screeners are discovery shortcuts. Final citations belong in audited filings and exchange disclosures."
```

When citing management presentations, treat promotional EBITDA adjustments or "TAM estimates" cautiously. Always cross-check adjusted metrics back to the audited notes to accounts and cash-flow statement.

## The four silent bugs that slip into drafts

Even diligent, experienced analysts introduce quiet factual errors during tight copy-paste sprints or late-night model updates. Screen every single table, chart label, and prose paragraph against this four-row defect matrix before submitting any research draft for peer or senior desk review.

| Silent Bug | How It Happens | 10-Second Prevention Check |
| --- | --- | --- |
| Standalone vs Consolidated | Pulling P&L from consolidated, debt from standalone | Print `(C)` or `(S)` in every tab header & table title |
| Unit Conversion Slip | Annual report in `₹ Lakhs` or `₹ Millions`, model in `₹ Cr` | Convert immediately (`1 Cr = 100 Lakhs = 10 Mn`) |
| Unadjusted Split / Bonus | Comparing pre-split historical EPS to post-split CMP | Check corporate-actions tab on BSE/NSE first |
| Fiscal / Calendar Mix-Up | Comparing `CY25` global peer to `FY26` Indian peer | Label every column explicitly (`FY26 = Apr25–Mar26`) |

::: warn
**Never trust AI summaries for numbers without opening the PDF:** Large language models summarize long Indian annual reports well, but they regularly swap fiscal-year columns, drop negative signs in parentheses, or confuse lakhs with crores. Use AI to *locate* the page, then read and enter the number yourself.
:::

## Where verification errors cluster in student audits

Examining rejected first drafts across junior research desks reveals a consistent pattern: most factual mistakes do not come from intricate valuation math—they arise from skipping basic citation hygiene on descriptive statistics, market-share claims, share counts, and rapid Indian unit conversions.

```viz
type: donut
title: "Illustrative: breakdown of factual errors caught in peer review"
center: "100%"
center_sub: "avoidable"
data:
  - ["Standalone vs consolidated mix-up", 28]
  - ["Unit / rounding mismatch", 24]
  - ["Outdated price or share count", 20]
  - ["Unverified media / screener stat", 16]
  - ["FY / CY period mismatch", 12]
unit: "%"
caption: "Illustrative distribution of factual defects caught during pre-publication desk reviews of junior analyst memos. Every category is preventable with a 15-minute source check."
```

A simple rule eliminates most of these immediately: **freeze a "Market Data Stamp"** at the top of every draft recording `CMP`, `Date`, `Market Cap`, `Diluted Shares`, and `FX Rate` in one locked box.

## Standardized inline citation format inside models and memos

Good citations never clutter a sentence—they reassure skeptical readers invisibly without breaking reading flow. Adopt one lightweight tagging habit across every Excel tab and PDF exhibit so any colleague can audit your work six months later without pinging you on chat.

- **Excel historical tabs:** Add one narrow grey column beside every input block storing the exact filing reference—for example, `AR25 p.184 N32` (Annual Report FY25, page 184, Note 32).
- **Quarterly updates:** Tag numbers as `Q2FY27 BSE Reg30 (14 Nov 2026)` or `Q2FY27 Concall Tr. p.9`.
- **Management guidance vs desk view:** Prefix forward projections clearly—use `Mgmt Target` for stated goals and `Desk Est.` for modelled assumptions so readers never conflate the two.
- **Third-party market statistics:** Quote the original underlying regulator or industry body (e.g., *SIAM*, *DGCA*, *TRAI*, *RBI Database*), never a secondary newspaper rewrite citing "industry sources."

::: example
**Illustrative discrepancy check:** If an investor presentation claims `₹450 Cr` net cash while the audited consolidated balance sheet implies `₹385 Cr` after counting `₹65 Cr` of Ind AS 116 lease liabilities, always carry `₹385 Cr` inside your EV-to-equity bridge and footnote the exact `₹65 Cr` reconciliation clearly beneath the table.
:::

## The two-minute peer-trace test

Before finalizing any report or model, ask a colleague to point at **five random numbers** inside your PDF. You should be able to open the exact primary PDF page, spreadsheet formula, or transcript timestamp supporting each figure in under twenty seconds. If you hesitate on even one number, pause publication and re-audit the sheet.

Build a simple **Source Check Matrix** directly inside your memo appendix for every key table containing five or more rows: list the exhibit title, primary document name, filing date, standalone or consolidated tag, and page or note number. That tiny half-page table saves reviewers an hour of manual cross-checking and gives external readers instant confidence in your analytical discipline.

When auditing **shareholding patterns and promoter pledges** on Indian stocks, always pull the latest quarterly *Shareholding Pattern* filing from BSE/NSE rather than relying on static annual-report tables that lag by several months. Small promoter stake sales, creeping acquisitions, or rising pledge ratios frequently show up there well before quarterly earnings commentary acknowledges any balance-sheet strain.

Similarly, check the **independent auditor's report and CARO annexure** inside every annual report for emphasis-of-matter paragraphs, disputed tax demands, statutory-dues delays, or internal-control remarks. Those short statutory disclosures rarely appear on stock screeners, yet they provide the single cleanest early warning system against governance surprises.

Embed this habit directly into our [peer review protocol for student research desks](/blog/peer-review-protocol-student-research-desks/) and verify every draft end-to-end with the [investment memo quality review checklist](/blog/investment-memo-quality-review-checklist/) and [daily morning note workflow](/blog/daily-morning-note-workflow-research-desk/).
