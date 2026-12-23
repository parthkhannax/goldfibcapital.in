---
slug: pms-custodian-trustee-fund-admin-checks
title: "PMS and AIF Operational Due Diligence: Custodian, Trustee and Fund Admin Checks"
seo_title: "PMS & AIF Custodian, Trustee & Admin Checks"
short: "Custodian, trustee & admin checks"
description: "Operational due diligence for Indian PMS and AIFs: independent custodian, trustee duty, RTA/fund admin, auditor rotation and cash segregation checks."
cluster: funds-aif
level: beginner
order: 14
date: '2026-12-23'
keywords:
  - "aif custodian trustee role india"
  - "pms custodian segregation check"
  - "fund administrator rta aif india"
  - "operational due diligence aif pms"
  - "shadow nav reconciliation aif"
  - "aif trustee fiduciary responsibility"
answer: "Performance failures lose money slowly; operational failures lose money permanently. Before funding any Indian PMS or AIF, verify four independent gatekeepers surrounding the manager: a SEBI-registered custodian (holding securities safely), an independent trustee (policing PPM compliance), a third-party fund administrator/RTA (striking NAV and tracking units), and an independent statutory auditor—none controlled by the manager."
takeaways:
  - "Separate the *investment brain* (manager/GP) from the *vault* (custodian), *referee* (trustee) and *scorekeeper* (fund admin/RTA and auditor)."
  - "Never wire money to a manager's corporate operating bank account—fund transfers must go exclusively to the dedicated client or scheme pool account."
  - "Verify whether the custodian holds mandatory demat segregation across all PMS clients and AIF schemes, including Category I/II thresholds and all Category III funds."
  - "Maintain an independent internal shadow check on unit statements, fee accruals and capital-call notices rather than trusting PDF summaries blindly."
faq:
  - q: "If a portfolio manager goes bankrupt, do I lose the shares inside my PMS?"
    a: "Generally no—provided securities sit properly segregated inside your **own individual PAN demat account** with an independent SEBI-registered custodian, not pooled in the manager's proprietary account. Always log in directly to NSDL/CDSL CAS statements to verify your holdings match the PMS report."
  - q: "Does an AIF trustee actually stop a manager from making bad investments?"
    a: "No. Trustees are fiduciary *governance* gatekeepers, not investment committees. They ensure the manager obeys the Trust Deed, PPM investment restrictions, conflict rules and distribution waterfall—they will not veto a poorly priced equity deal that stays inside the stated mandate."
  - q: "Why should a family office care who the fund administrator (RTA) is?"
    a: "The fund administrator or Registrar and Transfer Agent (RTA) maintains the unit register, calculates fee accruals, tracks high-water marks, computes TDS, and processes NSDL/CDSL demat movements. Tier-1 independent RTAs dramatically lower spreadsheet errors, fee overcharges and side-letter mishandling."
  - q: "Can an AIF manager use an affiliated trustee or group-company auditor?"
    a: "An independent corporate trustee outside the sponsor's direct control is institutional best practice. While group trustees sometimes appear legally in legacy structures, always ask about conflict protocols—and insist on an independent Big-4 or reputable mid-tier statutory auditor with periodic partner rotation."
cta:
  heading: "Want operational controls verified across your PMS and AIF stack?"
  body: "Goldfib maps custodian segregation, fee-leak points and independent shadow-NAV workflows across Indian wealth accounts—without selling software or custody services."
  subject: "PMS & AIF operational check"
sources:
  - title: "SEBI Master Circulars Portal (AIF Custodian & Trustee Norms)"
    url: "https://www.sebi.gov.in/legal/master-circulars"
  - title: "SEBI (Portfolio Managers) Regulations, 2026 Summary, CorpLawUpdates"
    url: "https://www.corplawupdates.in/updates/sebi-portfolio-managers-regulations-2026-pms-prim"
  - title: "SEBI AIF Regulatory Updates and Press Releases"
    url: "https://www.sebi.gov.in/sebiweb/other/OtherAction.do?dobig=yes&intid=39"
---

## Why do four separate gatekeepers sit around every PMS and AIF?

Most investors spend 95% of their diligence time interviewing the CIO about stock picks—and 5% checking who actually holds the cash, counts the units and polices the rules. Yet institutional blow-ups globally overwhelmingly trace back to **weak segregation of duties**, where the same firm managed the money, calculated its own fees, and controlled cash disbursements.

A properly structured Indian PMS or AIF separates **four distinct jobs** across independent entities:

```viz
type: flow
title: "The four-gatekeeper control ring around an Indian AIF or PMS"
steps:
  - {title: "Investment Manager / GP (The Brain)", sub: "Makes buy/sell decisions, monitors investee companies and negotiates terms. Never holds client securities personally.", tag: "Mandate"}
  - {title: "Custodian (The Vault)", sub: "SEBI-registered entity holding demat/cash accounts, settling trades and reconciling corporate actions daily.", tag: "Safety"}
  - {title: "Trustee / Board (The Referee)", sub: "Holds AIF assets in trust for investors; monitors PPM compliance, related-party deals and conflict waivers.", tag: "Governance"}
  - {title: "Fund Admin / RTA & Auditor (The Scorekeeper)", sub: "Maintains unit register, verifies NAV, checks fee/carry math and runs annual statutory + PPM audits.", tag: "Accuracy"}
caption: "Segregation of duties prevents any single entity from concealing cash leaks, pricing errors or unauthorised trades."
```

## How do custodian, trustee and admin setups differ across PMS vs AIF?

The operational architecture varies depending on whether you hold individual securities (PMS) or pooled units (AIF / [SIF](/blog/sebi-specialized-investment-fund-sif-guide/)). Note that under [SEBI's Portfolio Managers Regulations, 2026](/blog/sebi-portfolio-managers-regulations-2026-pms-investors/) (effective 1 April 2027), quarterly client reporting remains the mandatory floor—meaning **you must still reconcile holdings independently** between quarterly statements.

| Gatekeeper / Control | Discretionary PMS | Category I & II AIF | Category III AIF |
|---|---|---|---|
| **Security ownership** | Individual client demat (your PAN) | Pooled AIF Trust demat | Pooled AIF Trust demat |
| **Custodian mandate** | Mandatory independent custodian (with limited exemptions) | Mandatory above corpus thresholds & for demat compliance | Mandatory for all Category III schemes |
| **Trustee oversight** | N/A (bilateral client agreement + PoA) | Mandatory Trust Deed & independent Trustee | Mandatory Trust Deed & independent Trustee |
| **Unit / accounting ledger** | Client-wise PMS accounting (TWRR) | RTA + Fund Admin (capital calls, units, NAV) | Daily/periodic NAV Fund Admin |
| **Statutory & compliance audit** | Annual audit of PMS accounts + DD CA cert | Annual financial audit + annual PPM audit (excl. LVF) | Annual audit + NAV verification |
| **Power of Attorney (PoA) risk** | Check scope—trade/settlement only, no cash sweep to GP | GP controls trust account under Trustee mandate | GP controls trust account under Custodian oversight |

## Which red flags expose weak operational due diligence (ODD)?

Score every manager's back office using the matrix below before wiring your first rupee. **Any item in the top-right quadrant is a deal-breaker**—no matter how impressive the trailing 3-year IRR looks.

```viz
type: quadrant
title: "Operational due diligence (ODD) red flags by severity"
x_label: "Ease of spotting before funding"
y_label: "Loss severity if it goes wrong"
quadrants: ["Hidden · Severe (audit deeply)", "STOP · Immediate Deal-Breaker", "Low risk · Monitor quarterly", "Easy fix before signing"]
points:
  - {label: "Cash wired to GP corp acct", x: 0.90, y: 0.94, hl: true}
  - {label: "Affiliated unknown auditor", x: 0.72, y: 0.80, hl: true}
  - {label: "Unrestricted PoA on demat", x: 0.64, y: 0.84, hl: true}
  - {label: "Excel-only manual NAV math", x: 0.34, y: 0.70}
  - {label: "No independent PPM audit", x: 0.48, y: 0.66}
  - {label: "Delayed Form 64C / K-1", x: 0.70, y: 0.34}
  - {label: "Slow investor-portal UX", x: 0.84, y: 0.22}
caption: "Qualitative ODD triage framework by Goldfib Capital. Illustrative mapping."
```

## Five practical checks your accounts team can run in 30 minutes

You do not need an international Big-4 ODD report to catch 90% of operational hazards. Ask the manager for these five primary proofs *before* signing:

1. **Direct CAS / Depository match:** For PMS accounts, log directly into NSDL/CDSL and compare stock quantities and ISINs against the manager's portal—*never* rely solely on PDF statements generated by the manager.
2. **Bank-account beneficiary verification:** Confirm the exact bank account title contains the **PMS Client Pool** or **AIF Scheme Trust** name (verified by a cancelled cheque or bank letter), never the manager's Pvt Ltd / LLP operating entity.
3. **Sample Capital Call & Distribution Notice:** Request a redacted template. Verify it clearly separates drawn capital, management fee, GST, setup costs, TDS withheld, and cumulative unfunded balance—and matches your unit class in the [PPM](/blog/aif-ppm-due-diligence-red-flags-checklist/).
4. **Dual-signature & cash-release controls:** Ask *who* signs off when ₹25 crore exits an escrow account for a private deal (typically **two authorized signatories + trustee/custodian confirmation** against executed share-purchase agreements).
5. **Cyber & continuity plan:** Ask where backup unitholder registers live and how the firm transitions client accounts if a key founder becomes incapacitated.

::: tip Automate monthly reconciliation instead of chasing PDFs
Once a family office crosses 5–6 PMS and AIF mandates, manual PDF tracking breaks down quickly. Read our guides on building an internal [shadow NAV and accounting system](/blog/shadow-nav-and-accounting-system/) and our [PMS & AIF operations automation tech stack](/blog/pms-aif-operations-automation-tech-stack/).
:::

## How should your team run a quarterly reconciliation across all four gatekeepers?

Operational checks are useless if they happen only on Day 1. Build a lightweight **quarterly four-way reconciliation** taking under two hours once templates are set:

| Reconciliation Check | Source A (Manager) | Source B (Independent Proof) | What a mismatch signals |
|---|---|---|---|
| **PMS share quantities & ISINs** | Quarterly PMS holding report | NSDL / CDSL Consolidated Account Statement (CAS) | Unsettled trades, corporate-action lag or pledging |
| **AIF unit count & demat balance** | GP capital-account statement | RTA ledger + NSDL/CDSL demat statement | Unprocessed transfer, bonus/split error or wrong unit class |
| **Cash balance & fee debits** | Manager expense summary | Custody / trust bank statement + capital-call invoice | Overbilled management fee, GST error or unapproved opex |
| **Realised tax & TDS credits** | Form 64C / PMS tax sheet | Income-tax portal **AIS / Form 26AS** | Missing TDS credit, wrong entity PAN or income-type mismatch |

Run this check before closing every quarter and archive PDFs alongside your signed **PPM, side letters and Disclosure Documents** inside a central version-controlled vault. When an accountant, auditor or successor trustee reviews the family portfolio five years later, clean independent records prevent disputes, missed tax credits and delayed secondary exits.

## What should you do immediately if you spot a reconciliation discrepancy?

Escalate in writing in a clear sequence: first to the **RTA or custodian** (not just your relationship manager) with screenshots of both statements, requesting a line-by-line correction within five working days. If the gap involves unexplained expenses, unapproved related-party trades or missing TDS filings inside an AIF, copy the **independent Trustee**—whose statutory fiduciary duty requires investigating investor complaints against the manager. Document every email thread; under SEBI's grievance-resolution timelines (including 21-day response rules for PMS managers under the 2026 regulations), dated written trails protect your statutory right to formal mediation or arbitration via SCORES / SMART ODR if needed.
