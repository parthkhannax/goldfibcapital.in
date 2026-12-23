---
slug: aif-co-investment-scheme-civ-rules-sebi
title: "SEBI Co-Investment Scheme (CIV) Rules: Ring-Fencing and the 3x Cap Explained"
seo_title: "AIF Co-Investment Scheme (CIV) Rules SEBI (2026)"
short: "SEBI CIV rules, ring-fencing & 3x cap"
description: "SEBI's AIF Co-Investment Scheme (CIV) rules under Regulation 17A: 3x contribution cap, ring-fenced accounts, zero leverage and PMS comparison."
cluster: funds-aif
level: advanced
order: 4
date: '2026-12-23'
keywords:
  - "aif co investment scheme civ sebi"
  - "regulation 17a aif co investment"
  - "civ 3x contribution cap india"
  - "co investment pms vs civ scheme"
  - "aif co investment accredited investor"
  - "shelf ppm co investment scheme"
answer: "Introduced under Regulation 17A of the AIF Regulations in September 2025, a Co-Investment Scheme (CIV) lets Category I and II AIFs offer single-deal co-investments directly inside the AIF structure for Accredited Investors. Each CIV must be ring-fenced with separate bank and demat accounts, use zero leverage, cap investor exposure at 3x their main-fund stake in that company, and exclude defaulting or excused investors."
takeaways:
  - "Only Accredited Investors in Category I and II AIFs (excluding Angel Funds and Category III) can participate in CIV schemes."
  - "Each co-investment requires its own single-company CIV scheme backed by a shelf PPM filed via a merchant banker, with separate bank and demat accounts."
  - "An investor's co-investment across CIVs in one company is capped at 3x their proportionate contribution via the main AIF scheme (with sovereign/DFI exemptions)."
  - "Zero leverage is permitted inside a CIV, exits must align with the main fund's terms, and defaulting or excused investors cannot join."
faq:
  - q: "Can a Category III AIF or Angel Fund launch a CIV scheme?"
    a: "No. Regulation 17A restricts CIV schemes strictly to Category I and Category II AIFs, and explicitly excludes Angel Funds and Category III AIFs."
  - q: "How does the 3x co-investment cap work in rupees?"
    a: "If your pro-rata share of the main AIF's investment into Company X is ₹2 crore, your co-investment across CIV schemes into Company X cannot exceed ₹6 crore (3 × ₹2 crore). Certain entities such as sovereign wealth funds, multilateral agencies and DFIs may qualify for exemptions."
  - q: "Can a GP run both a Co-Investment PMS and a CIV scheme for the same investor?"
    a: "Not for the same investee company. Managers must offer co-investment to a given investor in a specific target company via either the CIV scheme route or the Co-Investment PMS route—never a mix of both."
  - q: "Why were CIV schemes introduced alongside Co-Investment PMS?"
    a: "The older Co-Investment PMS route forced AIF managers to obtain separate Portfolio Manager registrations, run dual compliance calendars and hold shares in individual client demat accounts. CIVs bring co-investments under one AIF trust with cleaner ring-fencing and faster shelf-PPM execution."
cta:
  heading: "Evaluating a GP co-investment offer next to your main AIF cheque?"
  body: "Goldfib models adverse-selection risk, blended fee economics and the 3x cap math before you sign a CIV commitment—independent of the fund manager."
  subject: "AIF CIV co-investment review"
sources:
  - title: "SEBI Circulars Portal (Regulation 17A / CIV Operational Circular, Sep 2025)"
    url: "https://www.sebi.gov.in/legal/circulars"
  - title: "SEBI Master Circulars Portal (Alternative Investment Funds)"
    url: "https://www.sebi.gov.in/legal/master-circulars"
  - title: "SEBI Board Paper: Review of the Accredited Investor Framework, October 2026"
    url: "https://www.sebi.gov.in/sebi_data/meetingfiles/oct-2026/1791434641117_1.pdf"
---

## What is a SEBI Co-Investment Scheme (CIV) under Regulation 17A?

A Co-Investment Scheme (CIV) is a dedicated, single-company scheme launched within a Category I or Category II AIF that allows the fund's **Accredited Investors** to commit extra capital alongside the main fund on identical or no-more-favourable terms. Notified by SEBI in September 2025 under Regulation 17A, the CIV framework provides an in-house alternative to the older Co-Investment Portfolio Manager (PMS) structure.

Historically, when a private equity or [private credit AIF](/blog/private-credit-aif-covenants-collateral-india/) identified a ₹300 crore deal but its diversification cap allowed only ₹120 crore from the main fund, the GP had to either syndicate the excess to outside rivals or run a separate **Co-Investment PMS** licence with separate demat agreements for every participating LP. CIVs solve that friction inside the existing AIF trust—while adding tight ring-fencing rules to stop GPs from cherry-picking winners.

```viz
type: flow
title: "How a SEBI CIV scheme sits beside a main AIF scheme"
steps:
  - {title: "File shelf PPM via merchant banker", sub: "Main Category I/II AIF files a master shelf PPM outlining governance, fees and conflict rules for future CIVs.", tag: "One-time"}
  - {title: "Launch single-investee CIV scheme", sub: "For each deal (e.g., Company X), launch a ring-fenced CIV scheme restricted to Accredited Investors of the main fund.", tag: "Per deal"}
  - {title: "Open separate bank & demat accounts", sub: "Assets and cash of CIV-X are legally isolated from the main fund and from CIV-Y to prevent cross-contamination.", tag: "Ring-fenced"}
  - {title: "Enforce 3x cap & eligibility screen", sub: "Block defaulting/excused investors; cap each LP at 3x its proportionate main-fund stake in Company X.", tag: "Guardrail"}
  - {title: "Execute co-terminus entry & exit", sub: "CIV cannot borrow/leverage and cannot receive better pricing or earlier exit terms than the main AIF scheme.", tag: "Alignment"}
caption: "Structural mechanics of Regulation 17A CIV schemes under SEBI AIF Regulations."
```

## How does the 3x co-investment cap work? (Illustrative example)

SEBI caps an Accredited Investor's total co-investment across CIV schemes into any single investee company at **three times (3x)** the investor's proportionate contribution to that same company through the main AIF scheme. Sovereign wealth funds, multilateral institutions and specified domestic financial institutions may be exempted from this cap.

**Illustrative rupee example:** Suppose you committed ₹20 crore to a ₹200 crore Category II growth fund—a **10% share** of the main fund. The main fund invests ₹30 crore into Company X.
- Your indirect main-fund exposure to Company X = 10% × ₹30 crore = **₹3 crore**.
- Your maximum permitted CIV co-investment into Company X = 3 × ₹3 crore = **₹9 crore**.
- Your combined economic exposure to Company X = ₹3 crore (main fund) + ₹9 crore (CIV) = **₹12 crore**.

```viz
type: bars
title: "Illustrative max exposure per investee company (₹ crore)"
prefix: "₹"
unit: " cr"
decimals: 1
data:
  - ["Main fund pro-rata stake (10% of ₹30 cr)", 3.0]
  - ["Max CIV co-investment (3x cap)", 9.0]
  - ["Combined exposure ceiling", 12.0]
  - ["Blended exposure if 0% fee CIV saves 2% drag", 12.0]
highlight: ["Max CIV co-investment (3x cap)", "Combined exposure ceiling"]
caption: "Illustrative calculation for a 10% LP in a ₹200 crore main AIF investing ₹30 crore in Company X. Note: the 3x cap applies per investee company."
```

Why did SEBI impose the 3x ceiling? Without a cap, managers could collect tiny ₹1 crore commitments in the main fund simply to qualify wealthy backers, then route 95% of deal flow into zero-fee, bespoke single-asset funds—effectively bypassing blind-pool diversification rules and turning the main AIF into a mere regulatory wrapper.

## How do CIV schemes compare with Co-Investment PMS?

AIF managers may run co-investments via **either** the CIV scheme route or the Co-Investment PMS route—but cannot combine both routes for the same investor in the same investee company.

| Feature | AIF Co-Investment Scheme (CIV) | Co-Investment PMS |
|---|---|---|
| **Governing regulation** | SEBI (AIF) Regulations, 2012 (Reg 17A) | SEBI (Portfolio Managers) Regulations |
| **Eligible investors** | Accredited Investors only (excl. defaulting/excused) | Co-investors of the AIF |
| **Account structure** | Separate ring-fenced bank & demat per CIV scheme | Individual demat account per investor |
| **3x contribution cap** | Yes (exemptions for SWFs / DFIs) | No statutory 3x cap (subject to PMS terms) |
| **Leverage / borrowing** | Strictly zero leverage allowed | Not permitted |
| **Filing document** | Shelf PPM filed via merchant banker | Individual client agreement & disclosure doc |
| **Exit terms vs main fund** | Cannot be more favourable (co-terminus) | Aligned terms required |
| **Angel / Cat III eligibility** | Excluded | Generally Cat I/II unlisted focus |

## What hidden risks should LPs watch in co-investment offers?

Co-investments are marketed as "no-fee, no-carry alpha enhancers," yet empirical LP data globally shows wide dispersion because of **adverse selection**. When a GP offers you a deal, pause and ask *why* they did not want the entire allocation inside their main fund or their own GP balance sheet:

1. **Fee-free is rarely cost-free:** Even if a CIV charges 0% management fee and 0% carry, check who bears **broken-deal costs**, legal diligence bills, merchant-banker shelf-PPM filing fees, and ongoing custodian/RTA expenses for a single-company scheme.
2. **Excused or defaulting investor traps:** If you defaulted on an earlier capital call—or exercised an excuse right on a sector conflict—Regulation 17A bars you from joining that deal's CIV. Ensure your excuse criteria are narrowly drafted so you do not accidentally lock yourself out of future winners.
3. **Timing mismatch on follow-on rounds:** A single-company CIV has **zero leverage** and no undeployed dry powder unless pre-agreed. If Company X needs a bridge round six months later, you may face sudden dilution unless follow-on reserves are explicitly documented.
4. **Governance parity:** Verify that the CIV holds identical tag-along, drag-along and liquidation-preference rights as the main fund—not a junior share class stripped of protective covenants.

::: note Compliance check: shelf PPM vs actual fee terms
Under SEBI's CIV rules, the shelf PPM covers structural guardrails, while the deal-specific contribution addendum carries the actual rupee economics. Never assume "co-investment" means 0/0 terms—many Indian mid-market GPs charge 0.5%–1.0% monitoring fees or 10% carry on CIV sleeves.
:::

## How should LPs size co-investments across a full vintage?

Even when Regulation 17A lets you write up to 3x your main-fund stake, avoid maxing out every deal the GP brings to your inbox. A disciplined family office caps total single-company exposure—combining main-fund indirect stake plus direct CIV—at **5% to 8% of its private-market sleeve**, preventing one leveraged buyout or mid-market promoter blow-up from wrecking an entire vintage. Track every CIV alongside the main fund inside your internal portfolio ledger so your investment committee sees true **look-through sector and borrower concentration**, not just the neat diversified pie chart printed on the main fund's quarterly factsheet.

For related structuring decisions—especially if your family office commits ₹25 crore+ across main funds and CIVs—review [Large Value Fund (LVF) ₹25 crore rules](/blog/large-value-fund-lvf-25-crore-rules-india/) and our [fund-of-funds vs direct AIF fee drag guide](/blog/fund-of-funds-vs-direct-aif-allocation/).
