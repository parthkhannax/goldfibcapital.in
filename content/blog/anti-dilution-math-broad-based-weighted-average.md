---
slug: anti-dilution-math-broad-based-weighted-average
title: "Anti-Dilution Math in India: Broad-Based Weighted Average vs Full Ratchet"
seo_title: "Broad-Based Weighted Average vs Full Ratchet Math | Goldfib"
short: "Anti-Dilution Math Explained"
description: "Worked ₹ crore Indian startup math comparing broad-based weighted average, narrow-based, and full-ratchet anti-dilution protection during a down round."
cluster: deal-playbooks
level: advanced
order: 4
date: '2026-12-23'
keywords:
  - "anti-dilution math india"
  - "broad based weighted average formula"
  - "full ratchet anti dilution example"
  - "down round dilution calculation"
  - "ccps conversion price adjustment india"
  - "fema pricing guidelines anti dilution"
answer: "Anti-dilution clauses adjust the conversion ratio of existing Compulsorily Convertible Preference Shares (CCPS) when a startup raises a subsequent down round below the prior issue price. Broad-based weighted-average formulas dilute founders proportionally by factoring in both the size and price of the new round, whereas full-ratchet protection reprices every prior share to the new low price."
takeaways:
  - "Broad-based weighted average (BBWA) is Indian market standard because it penalizes small bridge down-rounds gently rather than wiping out founders."
  - "The difference between 'broad-based' and 'narrow-based' hinges on whether the denominator counts unissued ESOP pools, warrants, and all equity."
  - "Full-ratchet repricing can instantly transfer 15%–30% additional company equity to legacy investors even after a tiny ₹2–5 crore down round."
  - "Cross-border anti-dilution adjustments must respect FEMA pricing floors when foreign investors hold CCPS in Indian companies."
faq:
  - q: "What is the broad-based weighted-average anti-dilution formula?"
    a: "New Conversion Price (CP2) = CP1 × [(A + B) ÷ (A + C)], where CP1 is the prior conversion price, A is total pre-round fully diluted shares (including ESOPs and options), B is the shares the new round capital would have bought at CP1, and C is the actual new shares issued at the lower price."
  - q: "What makes a weighted-average formula 'narrow-based' instead of 'broad-based'?"
    a: "A narrow-based formula shrinks variable 'A' to include only issued and outstanding preference shares (or excludes unallocated ESOP pools and warrants). Because the denominator is smaller, the downward price adjustment is sharper—favoring investors over founders."
  - q: "Does anti-dilution trigger on ESOP grants or strategic warrants?"
    a: "Normally no. Well-drafted SHAs carve out 'Excluded Issuances'—such as approved ESOP pool grants, share splits, bonus issues, bank debt warrants up to a small cap, and shares issued in M&A acquisitions—so routine corporate activity never triggers repricing."
  - q: "Are anti-dilution adjustments restricted under FEMA in India?"
    a: "Yes. Under FEMA NDI Rules 2019, the effective conversion price of CCPS held by non-residents cannot fall below the fair market value determined at the time of original issuance using an internationally accepted pricing methodology, which can constrain extreme full-ratchet resets."
cta:
  heading: "Modeling a down round, bridge note, or CCPS conversion reset?"
  body: "Goldfib Capital builds audit-ready Indian cap tables and anti-dilution waterfalls covering BBWA, pay-to-play, and FEMA compliance constraints."
  subject: "Anti-dilution modeling enquiry"
sources:
  - title: "Reserve Bank of India — FEMA (Non-Debt Instruments) Rules, 2019"
    url: "https://www.rbi.org.in"
  - title: "Ministry of Corporate Affairs — Companies Act, 2013 (Section 62)"
    url: "https://www.mca.gov.in"
  - title: "AZB & Partners — Venture Capital Down-Round Mechanics in India"
    url: "https://www.azbpartners.com"
---

*Educational overview only — not legal, tax, or investment advice. All company figures, share counts, and round prices are illustrative.*

In rising markets, anti-dilution language sits unread near the back of a Shareholders' Agreement. During funding resets, it becomes the single sharpest lever redistributing equity between founders and legacy investors. Because Indian venture rounds use **Compulsorily Convertible Preference Shares (CCPS)**, anti-dilution works by changing the *conversion ratio*—issuing additional equity shares upon conversion without demanding extra cash from the protected investor.

## The Three Anti-Dilution Formulas Compared

Every price-based anti-dilution formula answers one question: how sharply should a legacy investor's effective entry price (`CP₁`) drop when new shares are sold at a lower price (`P₂`)? The market relies on three distinct approaches ranging from balanced proportionality to punitive repricing.

```
Broad-Based Weighted Average:   CP₂ = CP₁ × [ (A + B) / (A + C) ]

Where:
  CP₁ = Legacy investor's original CCPS conversion price
  A   = Total fully diluted pre-round shares (incl. common, CCPS, ESOP pool)
  B   = New investment ₹ raised ÷ CP₁  (shares it WOULD have bought at old price)
  C   = New investment ₹ raised ÷ P₂   (actual new shares issued at down-round price)
```

| Variant | Variable `A` Definition | Sensitivity to Down-Round Size | Indian Market Frequency |
| --- | --- | --- | --- |
| Broad-Based Weighted Average (BBWA) | Common + CCPS + issued & reserved ESOPs | Low–Moderate (proportional) | Standard (>85% of VC deals) |
| Narrow-Based Weighted Average | Issued shares only (excl. unissued ESOPs) | Moderate–High | Occasional in bridge/distress |
| Full Ratchet | Ignores share count entirely (`CP₂ = P₂`) | Extreme (100% reset on any size) | Rare; mostly distress leverage |

Note that **no formula triggers unless the new price is strictly below `CP₁`**, and standard carve-outs ("Excluded Issuances") shield approved ESOP grants, bonus splits, and M&A consideration shares from triggering adjustments.

## Worked Example: ₹100 Cr Startup Down Round

To see the exact rupees and equity percentages at stake, consider **AcmeCloud India Pvt. Ltd.** (illustrative). Prior to Series B, the fully diluted cap table holds **10,00,000 shares** (`A`): 6,50,000 founder shares, 1,50,000 ESOP pool shares (reserved & granted), and 2,00,000 Series A CCPS held by Alpha VC. Alpha VC invested **₹20 crore at ₹1,000/share** (`CP₁ = ₹1,000`).

Now a harsher market forces a **Series B down round raising ₹15 crore at ₹500/share** (`P₂ = ₹500`, a 50% price drop):
- **New shares issued (`C`)** = ₹15,00,00,000 ÷ ₹500 = **3,00,000 Series B shares**.
- **Hypothetical shares at old price (`B`)** = ₹15,00,00,000 ÷ ₹1,000 = **1,50,000 shares**.

1. **Broad-Based Weighted Average (`A = 10,00,000`)**:
   `CP₂ = ₹1,000 × (10,00,000 + 1,50,000) ÷ (10,00,000 + 3,00,000)` = `₹1,000 × (11.5L ÷ 13.0L)` = **₹884.62/share**.
   Alpha VC's ₹20 Cr converts into `2,00,00,000 × 10 ÷ 884.62` = **2,26,087 shares** (**+26,087 bonus shares**, a 1.13x conversion ratio).
2. **Narrow-Based Weighted Average (excluding 1,50,000 ESOP pool, so `A = 8,50,000`)**:
   `CP₂ = ₹1,000 × (8,50,000 + 1,50,000) ÷ (8,50,000 + 3,00,000)` = **₹869.57/share**.
   Alpha VC receives **2,30,000 shares** (**+30,000 bonus shares**, a 1.15x ratio).
3. **Full Ratchet (`CP₂ = P₂ = ₹500`)**:
   Alpha VC reprices completely to ₹500/share, converting ₹20 Cr into **4,00,000 shares** (**+2,00,000 bonus shares**, a 2.00x ratio)—even though Series B raised only ₹15 Cr!

```viz
type: columns
title: "Illustrative Series A shares after ₹15 Cr down round at ₹500/sh"
unit: " sh"
highlight:
  - "Full Ratchet"
data:
  - ["No Protection", 200000]
  - ["Broad-Based WA", 226087]
  - ["Narrow-Based WA", 230000]
  - ["Full Ratchet", 400000]
caption: "Illustrative conversion outcomes for Alpha VC's ₹20 Cr Series A stake. Full ratchet doubles Alpha's share count at founders' expense."
```

## Ownership Impact & Cap Table Cascade

Who pays for Alpha VC's bonus shares? In nearly every Indian SHA, the incoming Series B investor insists its ownership percentage be calculated **after** legacy anti-dilution takes effect—meaning existing founders and employee ESOP holders absorb the entire incremental share issuance.

```viz
type: stacked
title: "Illustrative post-Series B ownership split across anti-dilution clauses (%)"
unit: "%"
label_width: 175
series:
  - "Founders"
  - "ESOP Pool"
  - "Series A (Alpha)"
  - "Series B (New)"
rows:
  - label: "No Anti-Dilution"
    values: [50.0, 11.5, 15.4, 23.1]
  - label: "Broad-Based WA"
    values: [49.0, 11.3, 17.0, 22.6]
  - label: "Narrow-Based WA"
    values: [48.9, 11.3, 17.3, 22.6]
  - label: "Full Ratchet"
    values: [43.3, 10.0, 26.7, 20.0]
caption: "Note: Shares shown on exact diluted count (13.0L, 13.26L, 13.30L, 15.0L total shares). Full ratchet cuts founders from 50.0% to 43.3%—or lower if Series B tops up to 23.1%."
```

Look closely at the **full-ratchet** row above: without Series B protection, Series B also suffers dilution from 23.1% down to 20.0%. In real negotiations, Series B refuses that hit, pushing the full 6.7–9.8 percentage-point penalty directly onto founders and the ESOP pool. Once founders drop below meaningful economic ownership, retention collapses—often forcing a costly management "re-up" pool at the next round.

::: example Why "Pay-to-Play" pairs cleanly with down rounds
During steep restructurings, lead investors frequently attach a **pay-to-play** clause: legacy investors keep their anti-dilution protection and senior liquidation preference *only* if they fund their pro-rata share of the down round. Non-participating funds automatically convert to plain common equity, cleaning up the cap table for future capital.
:::

## Indian Statutory & FEMA Constraints

Anti-dilution adjustments are not purely spreadsheet math in India—foreign exchange regulations and company law impose enforceable boundaries on downward repricing. Under FEMA (Non-Debt Instruments) Rules 2019, the effective conversion price of non-resident-held CCPS generally cannot breach the fair market value floor certified on initial issuance.

While domestic shareholders face no FEMA price floor, a sharp full-ratchet adjustment on foreign-held CCPS that pushes the effective issue price below Day-1 FMV requires specialist legal review and potential RBI compounding or alternative restructuring. Also confirm under Section 62 of the Companies Act 2013 that bonus-share or conversion mechanics match the approved terms filed in Form PAS-3 at original allotment.

::: warn Check circularity before signing
In complex multi-series Indian cap tables (Series A, B, and C all carrying anti-dilution), one series' conversion ratio adjustment changes total shares `A`—which alters every other series' adjustment. Always specify whether anti-dilution adjusts simultaneously or sequentially, and verify compatibility inside your [cap table model](/blog/cap-table-modelling-seed-to-series-c-india/) and [liquidation preference waterfall](/blog/liquidation-preference-1x-participating-math/).
:::

## Practical Negotiation Guardrails for Founders & Investors

Whether you sit on the founder side defending equity ownership or on the fund side protecting downside entry pricing, anti-dilution terms are best negotiated before distress ever hits. Combining proportional formulas with clean participation incentives preserves management motivation while rewarding supportive existing investors during tougher funding cycles.

- **Insist on Broad-Based Denominators Explicitly**: Spell out the exact components inside variable `A`—common equity, as-converted CCPS, granted options, unallocated reserved ESOP pools, and exercisable warrants—so nobody later disputes whether unissued options count.
- **Carve Out Standard Excluded Issuances**: Explicitly exclude approved ESOP pool refreshes, share splits, bonus issues, strategic vendor warrants up to a small cap (e.g., 1%–2%), and M&A consideration shares from triggering anti-dilution formulas.
- **Consider "Soft" Down-Round Alternatives**: Rather than aggressively repricing legacy shares downward, growing startups sometimes raise structured flat-round bridges with modest warrant coverage or milestone-based **pay-to-play** terms—rewarding backers who commit fresh capital while keeping cap tables investable for future Series C/D leads.
