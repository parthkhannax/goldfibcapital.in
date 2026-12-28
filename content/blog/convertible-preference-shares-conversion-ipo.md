---
slug: convertible-preference-shares-conversion-ipo
title: "CCPS & CCD Conversion Before an IPO: Anti-Dilution, Ratchets & Fully Diluted Math"
seo_title: "CCPS & CCD Conversion Before IPO: Anti-Dilution & Dilution"
short: "CCPS/CCD conversion before IPO"
description: "How VC-backed Indian startups convert CCPS and CCDs into equity before DRHP/RHP filing, SEBI ICDR Regulation 5(2) mandates, anti-dilution ratchets & math."
cluster: ipo
level: advanced
order: 57
date: '2026-12-23'
keywords: [CCPS conversion before IPO India, compulsorily convertible preference shares DRHP, SEBI ICDR Regulation 5 2 convertibles, CCD conversion ratio IPO valuation, anti-dilution ratchet startup IPO, fully diluted share count DRHP]
answer: "Under SEBI (ICDR) Regulations, 2018 Regulation 5(2), an issuer cannot file a Red Herring Prospectus (RHP) with outstanding convertible securities. All Compulsorily Convertible Preference Shares (CCPS) and Debentures (CCDs) held by VC/PE investors must convert into ordinary equity shares before RHP filing—unlocking anti-dilution ratchets, liquidation preference waivers, and true fully diluted EPS."
takeaways:
  - "Regulation 5(2) prohibits outstanding convertibles at IPO: CCPS, CCDs, and warrants (except qualifying ESOPs) must convert into equity prior to RHP filing."
  - "The exact conversion ratio often depends on the final IPO valuation—broad-based weighted-average or full-ratchet clauses can silently expand share count in down-rounds."
  - "Always compute IPO P/E and Market Cap on the *post-conversion, post-fresh-issue* fully diluted share count—not historical statutory equity capital."
  - "The 6-month pre-IPO lock-in clock counts from the original date of CCPS allotment, not the conversion date, provided the shares were held for at least one year."
faq:
  - q: "Why do Indian startups raise venture capital via CCPS instead of ordinary equity?"
    a: "CCPS allow investors to embed downside protections—such as liquidation preferences, anti-dilution clauses, veto rights, and variable conversion ratios tied to future milestones or IPO pricing—while complying with FEMA foreign-investment rules that treat mandatorily convertible instruments as equity."
  - q: "Do liquidation preferences survive after an IPO?"
    a: "No. Standard shareholder agreements (SHAs) mandate automatic termination of liquidation preferences, board veto rights, and anti-dilution protections upon completion of a qualified IPO—and SEBI strictly scrutinises any special rights remaining post-listing."
  - q: "What is the difference between a valuation ratchet and weighted-average anti-dilution?"
    a: "If an IPO prices below a prior private round, weighted-average anti-dilution adjusts the conversion ratio moderately using the size of the new round relative to total capital. A full ratchet resets the investor's entire prior entry price downward to the lower IPO price, sharply diluting founders and earlier holders."
  - q: "When does the 6-month pre-IPO lock-in start for converted CCPS shares?"
    a: "Under SEBI ICDR Regulations, where CCPS convert into equity prior to filing the RHP, the holding period of the original convertible securities counts toward the 6-month lock-in calculation—meaning long-tenured VC funds often qualify smoothly for post-IPO lock-in release."
cta:
  heading: "Dissecting cap tables, CCPS ratchets, and pre-IPO dilution in DRHPs?"
  body: "Goldfib reconstructs fully diluted share-count bridges from DRHP Capital Structure chapters to reveal true IPO multiples and hidden VC overhang."
  subject: "Pre-IPO CCPS cap-table audit"
sources:
  - title: "SEBI (ICDR) Regulations, 2018 — Regulation 5(2) (Outstanding Convertibles)"
    url: "https://www.sebi.gov.in/legal/regulations/sep-2018/securities-and-exchange-board-of-india-issue-of-capital-and-disclosure-requirements-regulations-2018-last-amended-on-may-17-2024-_40328.html"
  - title: "MCA — Companies Act, 2013 Section 55 (Preference Shares)"
    url: "https://www.mca.gov.in/content/mca/global/en/acts-rules/ebooks/acts.html"
  - title: "Cyril Amarchand Mangaldas — Pre-IPO Restructuring & SHA Termination Notes"
    url: "https://corporate.cyrilamarchandblogs.com/"
---

Read the statutory balance sheet of a venture-backed Indian startup a year before its IPO and you will often see tiny ordinary share capital—sometimes just a few crore shares—alongside massive reserves labeled **"Instruments entirely equity in nature."** Those lines house **Compulsorily Convertible Preference Shares (CCPS)** and **Compulsorily Convertible Debentures (CCDs)**.

Before a company can launch its public offering, **SEBI (ICDR) Regulation 5(2)** forces every convertible security (excluding qualifying employee stock options under an approved ESOP scheme) to collapse into one clean class of ordinary equity shares. That mandatory conversion can dramatically reshape valuation multiples—a critical check from our [DRHP reading checklist](/blog/how-to-read-drhp-sebi-prospectus-checklist/).

## Why Regulation 5(2) Forces Clean Single-Class Equity

SEBI requires every public equity buyer to sit on an identical **one-share, one-vote** footing with transparent share counts before the Red Herring Prospectus (RHP) opens for bidding. Allowing VC funds to retain senior preference shares, liquidation preferences, or floating conversion ratios post-listing would distort price discovery for public institutions and retail investors alike.

Consequently, the **Capital Structure** chapter of a DRHP contains a detailed reconciliation showing how basic founder equity expands through each Series A–F CCPS tranche, CCD conversions, vested ESOPs, and the fresh IPO issue.

```viz
type: waterfall
title: "Illustrative fully diluted share-count bridge before IPO (crore shares)"
steps:
  - ["=Founder Equity", 4.0]
  - ["Series A-C CCPS", 3.2]
  - ["Series D-E CCPS", 2.1]
  - ["Anti-Dilution Ratchet", 0.5]
  - ["CCD Conversion", 0.7]
  - ["Fresh IPO Issue", 1.5]
  - ["=Post-IPO Total", 12.0]
caption: "Illustrative share-count expansion from 4.0 cr founder equity to 12.0 cr post-IPO fully diluted equity shares."
```

## Anti-Dilution Clauses & IPO Price Sensitivity

Many late-stage private rounds carry **anti-dilution ratchets** that kick in if the IPO price band lands below the Series D or E private valuation (a "down-round IPO"). Because those ratchets grant *extra* ordinary shares to late-stage investors at conversion for zero incremental cash, they lower the effective entry price of the VC fund—and shift dilution directly onto founders and earlier shareholders.

```viz
type: heatmap
title: "Illustrative CCPS conversion ratio per preference share (shares issued)"
col_title: "IPO Price Band vs Last Private Round"
row_title: "Anti-Dilution Protection Clause"
rows: ["No Ratchet (1:1)", "Broad Weighted Avg", "Narrow Weighted Avg", "Full Ratchet"]
cols: ["₹120 (-40%)", "₹160 (-20%)", "₹200 (Flat)", "₹240 (+20%)"]
values:
  - [1.00, 1.00, 1.00, 1.00]
  - [1.14, 1.06, 1.00, 1.00]
  - [1.28, 1.11, 1.00, 1.00]
  - [1.67, 1.25, 1.00, 1.00]
base: [1, 1]
decimals: 2
caption: "Illustrative shares received per CCPS when the last private round occurred at ₹200/share. Full-ratchet clauses sharply boost share count in down-rounds."
```

| Instrument Feature | Pre-IPO Private Life | At / Post-RHP Filing |
|---|---|---|
| Voting & veto rights | Super-majority reserved matters | **Terminated** (single-class equity) |
| Liquidation preference | 1x–1.5x senior payout on exit | **Waived** automatically on IPO |
| Conversion ratio | Floating / formula-linked | **Fixed** prior to RHP filing |
| Dividend preference | Nominal 0.001%–0.1% cumulative | Converted to common equity rights |
| OFS exit eligibility | Held as CCPS/CCDs | Eligible for [OFS vs fresh issue exit](/blog/offer-for-sale-ofs-vs-fresh-issue-ipo-signals/) |

## Watch Out for Special Rights & Post-IPO Conversion Traps

Even though CCPS convert before the RHP, savvy analysts scan **Article of Association (AoA)** amendments attached to the DRHP for two recurring traps:

::: warn Remaining "Special Rights" Require Shareholder Approval
Certain marquee PE/VC funds retain **board nomination rights** or information rights after listing under revised Articles. Under SEBI LODR rules, any special shareholder right continuing post-IPO must be explicitly disclosed in the RHP and **ratified by shareholders at the first general meeting post-listing**—never buried quietly in private agreements.
:::

::: example Illustrative Multiple Shock from Missed Dilution
Suppose a fintech files a DRHP showing **₹120 crore** restated PAT and **6 crore** basic ordinary shares—implying headline EPS of **₹20.00**. A hasty analyst valuing the stock at ₹400/share computes a **20x P/E**. Once you include **4 crore** shares from CCPS/CCD conversion and **2 crore** fresh/ESOP shares (total **12 crore** diluted shares), true EPS falls to **₹10.00**—doubling the actual IPO multiple to **40x P/E**.
:::

## How Pre-IPO Holding Periods Interact with Lock-Ins

For institutional investors tracking post-listing supply overhangs, SEBI counts the holding period of CCPS **from the original allotment date of the convertible security**—not the day it converted into equity prior to RHP. That means early Series A/B investors satisfy the 1-year pre-issue holding rule cleanly and exit the **6-month lock-in** together in one predictable tranche. Compare these pre-IPO structures with listed-company [preferential warrants and promoter signalling](/blog/preferential-warrants-promoter-signalling-india/), where conversion windows remain open for 18 months post-allotment.

## Ind AS Balance-Sheet Distortion & Bonus-Adjusted EPS

One subtle accounting pitfall trips up retail and junior institutional analysts comparing pre-IPO financials across fiscal years: **Compulsorily Convertible Debentures (CCDs) and CCPS carrying variable conversion clauses** can be classified under **financial liabilities** (rather than equity) under Ind AS 32 until their conversion ratio is fixed.

When a fast-growing startup's valuation climbs between Series C and Series D, accountants revalue those derivative liabilities upward—booking massive **non-cash "fair-value loss on financial instruments"** straight through the P&L. A profitable operating business can suddenly look heavily loss-making on statutory PAT, masking underlying cash generation. Conversely, the moment conversion terms fix before DRHP filing, that non-cash charge vanishes. Always reconcile **adjusted operating EBITDA and free cash flow** alongside statutory PAT, and verify whether bonus issues were allotted purely to optical-adjust share prices before the public issue.

### Five-Minute DRHP Capital Structure Audit Checklist

Before valuing any VC-backed Indian IPO, pull the **Capital Structure** and **History & Certain Corporate Matters** chapters and verify five numbers:

1. **Exact conversion trigger & ratio date:** Confirm the board resolution fixing every CCPS/CCD conversion ratio *before* RHP filing, leaving zero post-listing floating shares.
2. **Pre-IPO secondary transfer prices:** Compare the weighted average cost of acquisition (WACA) of each selling shareholder against the IPO price band—revealing who sits on 10x gains and is most eager to liquidate after Month 6.
3. **ESOP pool overhang:** Check vested, unvested, and granted-but-unissued ESOP pools. A 6%–8% unexercised ESOP overhang creates persistent multi-year equity dilution post-listing.
4. **Surviving AoA rights:** Verify which private investor nomination, observer, or information rights terminate automatically at listing versus those requiring post-IPO shareholder ratification.
5. **Restated diluted EPS check:** Never divide historical PAT by legacy statutory equity capital—always anchor your valuation multiple to the **post-conversion, post-fresh-issue share count** disclosed on the RHP's "Basis for Offer Price" page.
