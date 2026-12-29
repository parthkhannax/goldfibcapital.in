---
slug: saas-private-deal-due-diligence-checklist
title: "SaaS Private Deal Due Diligence Checklist: Metrics, IP & QoE"
seo_title: "SaaS Due Diligence Checklist for Private Deals | Goldfib"
short: "SaaS Private Deal DD Checklist"
description: "SaaS due diligence checklist for Indian PE, VC & M&A deals: ARR bridge audits, NRR, Rule of 40, SOC 2, IP assignment, and cloud gross margin."
cluster: deal-playbooks
level: intermediate
order: 20
date: '2026-12-23'
keywords:
  - "saas due diligence checklist india"
  - "arr bridge audit private equity"
  - "net revenue retention diligence"
  - "saas ip assignment code audit"
  - "cloud gross margin hosting costs"
  - "b2b saas m&a valuation metrics"
answer: "SaaS private deal due diligence audits whether Annual Recurring Revenue (ARR) is truly contractual, repeatable, and expandable rather than inflated by one-time implementation fees or pilot credits. Institutional buyers in India test the ARR bridge, cohort Net Revenue Retention (NRR), cloud-adjusted gross margin, open-source license risk, and complete employee IP assignment before pricing Enterprise Value."
takeaways:
  - "Separate recurring software subscriptions from one-off onboarding, customisation, and pass-through SMS or AI API usage before multiplying ARR."
  - "Reconcile management ARR directly to signed order forms, billing exports, and GST invoices across the trailing 12 months."
  - "Include DevOps salaries, third-party LLM tokens, and customer support engineers inside COGS to compute true SaaS gross margin."
  - "Verify written IP assignment deeds from every founder, employee, and external agency—missing contractor assignments stall cross-border exits."
faq:
  - q: "What is the biggest difference between SaaS QoE and traditional EBITDA diligence?"
    a: "Traditional QoE focuses on cash EBITDA and working capital swings. SaaS diligence focuses on contracted ARR quality, gross and net dollar retention, deferred revenue liabilities, CAC payback efficiency, and whether sales commissions or R&D software costs are aggressively capitalised."
  - q: "How should buyers treat AI API and cloud compute costs in SaaS gross margins?"
    a: "Any variable compute, vector database, or third-party LLM token cost required to serve active customers belongs directly inside Cost of Goods Sold (COGS). Excluding AI inference costs inflates gross margin by 10 to 25 percentage points and distorts exit valuation multiples."
  - q: "Why do Indian SaaS startups face extra scrutiny during global M&A IP diligence?"
    a: "Many Indian SaaS firms begin inside domestic parent entities using external dev shops or freelancers without signed perpetual IP assignment agreements. Global acquirers also check Delaware/India flip structures, transfer pricing agreements, and open-source GPL copyleft contamination inside core codebases."
  - q: "What Net Revenue Retention (NRR) threshold attracts premium buyout multiples?"
    a: "Enterprise B2B SaaS businesses maintaining NRR above 115% with gross logo retention above 92% consistently command higher EV/ARR multiples because existing cohorts self-fund growth without proportional new-logo sales spend."
cta:
  heading: "Evaluating a B2B SaaS acquisition or growth equity investment?"
  body: "Goldfib Capital runs institutional ARR bridge audits, cohort retention models, and commercial diligence for Indian and cross-border software transactions."
  subject: "SaaS due diligence enquiry"
sources:
  - title: "Ministry of Corporate Affairs — Indian Corporate & IP Governance Filings"
    url: "https://www.mca.gov.in"
  - title: "Trilegal — Technology M&A & Software IP Due Diligence in India"
    url: "https://trilegal.com"
  - title: "Khaitan & Co — SaaS Cross-Border Flip & Exit Playbooks"
    url: "https://www.khaitanco.com"
---

*Educational overview only — not legal, tax, or investment advice. All figures, ARR bridges, and SaaS multiples are illustrative.*

Private equity and strategic software buyers do not value SaaS companies on management's pitch-deck revenue slide. They underwrite **contracted, cash-collecting Annual Recurring Revenue (ARR)** backed by clean code ownership and predictable unit economics. In Indian and cross-border SaaS deals, a disciplined due diligence checklist prevents overpaying for lumpy services revenue, hidden AI inference costs, or defective IP chains of title.

## Auditing the Reported ARR Bridge

Every SaaS diligence mandate begins by reconstructing the **trailing 12-month ARR bridge** from signed order forms, bank receipts, and GST-filed invoices rather than internal CRM summaries. Consider **CloudLedger Technologies** (illustrative), a B2B finance SaaS vendor pitching **₹48.0 crore Ending ARR** at **6.5x EV/ARR** before buy-side analysts reclassify non-recurring lines and unbilled churn:

```viz
type: waterfall
title: "Illustrative SaaS ARR bridge: management vs verified (₹ Cr)"
prefix: "₹"
unit: " Cr"
steps:
  - ["Beginning ARR", 36.0]
  - ["New Logo Bookings", 11.4]
  - ["Expansion Upsell", 5.8]
  - ["Contraction / Downsell", -2.1]
  - ["Churned Logos", -3.1]
  - ["Non-Recurring Setup Removed", -3.8]
  - ["=Verified Ending ARR", 44.2]
caption: "Illustrative FY26 ARR audit. Removing ₹3.8 Cr of bundled onboarding and custom dev fees lowers Enterprise Value by ₹24.7 Cr at 6.5x ARR."
```

Reconciling the bridge exposes two common traps. First, **month-to-month pilots** or annual discounts booked upfront are sometimes annualised prematurely into headline ARR. Second, **implementation and custom API integration fees** bundled inside multi-year contracts belong in a separate low-multiple services bucket, not recurring software revenue. At 6.5x EV/ARR, stripping ₹3.8 crore of disguised services immediately removes **₹24.7 crore** from headline Enterprise Value.

## Core SaaS Diligence Pillars and Red Flags

Beyond the top-line ARR waterfall, institutional SaaS buyers organise diligence into five parallel workstreams spanning revenue durability, unit economics, security posture, and statutory compliance. Each workstream pairs a specific primary data source with a clear walk-away or price-adjustment trigger that feeds directly into the share purchase agreement:

| Diligence Pillar | Primary Evidence Checked | Benchmark / Target | Red Flag Trigger |
| --- | --- | --- | --- |
| **Revenue & Billing** | Signed MSAs, Stripe/bank logs, GSTR-1 | >90% annual prepay contracts | Verbal renewals or >20% AR >90 days |
| **Retention & Cohorts** | Customer-level monthly ARR matrix | Gross >90%, Net >115% (Ent.) | Expansion masking >15% logo churn |
| **Gross Margin (COGS)** | AWS/GCP bills, LLM API, DevOps payroll | 72%–82% pure SaaS | Infrastructure + support >35% of rev |
| **Tech & Cyber Security** | SOC 2 Type II, pentest, SBOM scan | Zero critical open CVEs | Copyleft GPL code in core product |
| **IP & Statutory Chain** | Assignment deeds, ESOP register, FEMA | 100% signed employee/agency IP | Missing founder or contractor deeds |

Cross-reference every commercial assumption against [cohort retention and churn analysis](/blog/cohort-retention-churn-analysis-private-deals/) and verify whether top accounts create dangerous bargaining power via a [revenue concentration customer audit](/blog/revenue-concentration-customer-audit-ma/). Never rely on blended company-wide churn; split SMB, mid-market, and enterprise cohorts separately.

## Technical, IP, and Data Privacy Checks

Technical diligence determines whether the software architecture can scale without triggering a costly post-close rewrite or legal injunction. Buyers run automated software composition scans, review multi-tenant database isolation, inspect cloud cost-to-serve per customer tier, and verify complete intellectual property transfers from every contributor across Indian and overseas subsidiaries:

```viz
type: radar
title: "Illustrative target vs buyout benchmark: SaaS readiness score (0–10)"
max: 10
axes:
  - "ARR Quality"
  - "NRR Durability"
  - "Gross Margin"
  - "IP Cleanliness"
  - "SOC 2 / Privacy"
  - "Rule of 40"
series:
  - name: "Target Score"
    values: [7.2, 8.1, 6.0, 5.5, 6.4, 7.0]
  - name: "PE Buyout Bar"
    values: [8.5, 8.5, 7.8, 9.0, 8.0, 7.5]
caption: "Illustrative pre-LOI readiness scoring. Gaps in IP cleanliness and gross margin typically drive escrow holdbacks or earnout milestones."
```

In India, verify compliance with the **Digital Personal Data Protection (DPDP) Act** framework, cross-border data residency clauses in enterprise contracts, and explicit ownership of fine-tuned models or proprietary training datasets. If an external agency wrote early MVP modules without a signed *present assignment* deed covering worldwide perpetual rights, mandate confirmatory assignments as a strict Condition Precedent (CP) to closing.

::: warn Watch for capitalised R&D disguising low EBITDA
Aggressive capitalisation of routine bug fixes and maintenance sprints inflates reported EBITDA and Rule of 40 scores. Re-expense recurring engineering payroll inside your [Quality of Earnings (QoE) bridge](/blog/quality-of-earnings-qoe-due-diligence-india/) unless strict Ind AS 38 criteria prove genuine new-product development.
:::

## Go-to-Market Efficiency and Unit Economics

Sustained SaaS valuation multiples depend on how efficiently capital converts into durable recurring gross profit. Diligence teams calculate fully loaded **CAC payback period**, **magic number**, and **LTV/CAC** using only *gross-margin-adjusted* recurring revenue—adding back founder-led selling costs and under-market agency retainers that vanish after institutionalisation.

Inspect **sales rep quota attainment distribution** over four quarters. When one star rep or founder drives 60% of new bookings, post-close revenue growth faces acute key-person risk. Pair CRM pipeline ageing reviews with direct [founder and customer reference checks](/blog/founder-customer-reference-check-questions/) covering both active champions and recently churned logos. Check **sales commission accounting** under Ind AS 115 as well: if commissions are paid upfront on multi-year contracts but amortised over five years instead of true customer lifetime, reported EBITDA overstates operating cash flow materially.

Also audit **geographic and currency exposure** inside cross-border SaaS models. Indian B2B software firms billing US or European enterprises in USD/EUR carry natural FX tailwinds, but also face withholding-tax friction, transfer-pricing mark-ups on Indian R&D cost centres (commonly cost-plus 15%–20%), and **FEMA Softex export compliance** for every software invoice remitted back to India.

## Translating Findings into Deal Protection

Every material diligence exception should map cleanly into one of three deal mechanisms: **valuation price adjustment**, **deferred earnout / milestone tranche**, or **specific indemnity backed by escrow**. Minor SOC 2 remediation items or routine DevOps debt justify a defined 90-day post-close integration budget deducted from Enterprise Value. Unresolved IP ownership gaps, disputed tax liabilities under India-US transfer pricing, or pending enterprise terminations belong in strict Conditions Precedent and ring-fenced escrow holdbacks—often 10% to 15% of proceeds for 18 months—protecting buyer equity until every contractual defect cures cleanly.

Before closing, align your **Day-100 operational roadmap** directly with diligence gaps: formalise quarterly SOC 2 penetration testing, shift high-usage AI customers onto usage-tiered pricing floors protecting gross margin above 72%, migrate missing contractor IP onto signed confirmatory deeds, and appoint an independent VP of Finance to automate monthly ARR bridge reporting for the board.
