---
slug: aif-hurdle-rate-catch-up-waterfall-math
title: "AIF Hurdle Rates, Catch-Up and Waterfall Math: European vs American Worked Example"
seo_title: "AIF Hurdle Rate, Catch-Up & Waterfall Math (₹)"
short: "Hurdle, catch-up & waterfall ₹ math"
description: "Worked ₹100 crore AIF waterfall example: hurdle rates, 100% GP catch-up vs no catch-up, and European vs American deal-by-deal clawback risk."
cluster: funds-aif
level: advanced
order: 9
date: '2026-12-23'
keywords:
  - "aif hurdle rate catch up calculation"
  - "european vs american waterfall aif"
  - "aif distribution waterfall worked example"
  - "carried interest clawback private equity"
  - "soft hurdle vs hard hurdle aif"
  - "20 percent carry catch up math india"
answer: "An AIF distribution waterfall sets the exact order exit proceeds split between LPs and the GP: capital returned first, then a preferred hurdle (e.g., 8%–10% CAGR), a GP catch-up tranche, and an 80/20 split. Adding a 100% catch-up shifts substantial rupees to the GP, while American deal-by-deal waterfalls introduce clawback risk."
takeaways:
  - "On an illustrative ₹100 crore fund exiting at ₹200 crore after 5 years (8% hurdle, 20% carry), a 100% catch-up pays the GP ₹20.00 cr vs ₹10.61 cr without catch-up—a ₹9.39 cr swing."
  - "European (whole-fund) waterfalls repay 100% of total LP drawn capital plus hurdle before the GP earns any carry, protecting investors from early winners masking late losers."
  - "American (deal-by-deal) waterfalls pay GP carry on each profitable exit individually, requiring strong clawback and 20%–30% escrow clauses."
  - "Verify whether your INR hurdle is calculated on *drawn* vs *committed* capital, compounded annually vs simple interest, and net of management fees and expenses."
faq:
  - q: "Why do Indian PE and VC funds almost always use a European waterfall?"
    a: "Domestic LPs and institutional investors heavily favour whole-fund (European) waterfalls because Indian exit cycles can span 6–10 years with uneven winners and write-offs. Returning 100% of drawn LP capital and accrued hurdle first prevents paying cash carry on an early winner only to chase the GP for a refund after later failures."
  - q: "What is the difference between a hard hurdle and a soft (catch-up) hurdle?"
    a: "A hard hurdle charges 20% carry strictly on profits *above* the hurdle rate—leaving the GP with less than 20% of total fund profits. A soft hurdle (100% catch-up) lets the GP take 100% of profits immediately after the LP hurdle until the GP catches up to 20% of *all* profits from rupee one."
  - q: "Does a hurdle rate of 8%–10% in INR protect investors fairly?"
    a: "Compare the hurdle against risk-free 5–10 year Indian G-Sec yields (~6.5%–7.2% historically). An 8% INR hurdle provides very little cushion over sovereign bonds, while 10%–12% compounded better distinguishes true private-market alpha from plain market beta."
  - q: "How does a clawback clause protect me in an American waterfall?"
    a: "If early profitable exits pay the GP excess carry and later portfolio losses pull the whole fund below the hurdle, the clawback obligates the GP to refund the overpaid carry (usually net of taxes paid by the GP). Without a 20%–30% cash escrow, collecting clawbacks years later can be slow and contested."
cta:
  heading: "Want your AIF's exact rupee waterfall rebuilt in Excel?"
  body: "Goldfib models hurdle compounding, catch-up tiers, fee offsets and deal-by-deal clawbacks across 3–5 exit scenarios before you commit capital. We are not a SEBI-registered advisor."
  subject: "AIF waterfall math review"
sources:
  - title: "SEBI Master Circulars Portal (AIF Performance Reporting & PPM Templates)"
    url: "https://www.sebi.gov.in/legal/master-circulars"
  - title: "SEBI AIF Regulatory Updates and Press Releases"
    url: "https://www.sebi.gov.in/sebiweb/other/OtherAction.do?dobig=yes&intid=39"
  - title: "SEBI Board Paper: Review of the Accredited Investor Framework, October 2026"
    url: "https://www.sebi.gov.in/sebi_data/meetingfiles/oct-2026/1791434641117_1.pdf"
---

## How do the four tiers of an AIF distribution waterfall work?

A standard institutional AIF waterfall distributes exit proceeds in four sequential tiers: **(1) Return of Capital** to LPs, **(2) Preferred Return (Hurdle)** to LPs, **(3) GP Catch-Up**, and **(4) Carried Interest Split** (commonly 80% LP / 20% GP). Every rupee stays in Tier 1 until LPs are made whole—then spills into Tier 2, Tier 3 and Tier 4.

The phrasing inside those four tiers silently moves crores. In a **no-catch-up (hard hurdle)** waterfall, Tier 3 does not exist: the GP receives 20% strictly of gains *above* the hurdle. In a **100% catch-up** waterfall, Tier 3 hands *every single rupee* above the hurdle to the GP until the GP catches up to 20% of *all* net profits from rupee one.

## Worked illustrative example: ₹100 crore fund with vs without 100% catch-up

Assume an **illustrative** Indian Category II AIF with **₹100.00 crore** of net drawn capital (ignoring interim fees for clarity), an **8% annual compounded INR hurdle**, **20% carry**, and a single exit at the end of **Year 5 for ₹200.00 crore** (2.0x MOIC, **₹100.00 crore total profit**).

- **Tier 1 (Return of Capital):** LP gets **₹100.00 cr** back. Remaining profit pool = **₹100.00 cr**.
- **Tier 2 (8% Compounded Hurdle, 5 yrs):** `₹100 cr × (1.08^5 − 1)` = **₹46.93 cr** to LP. Remaining profit pool = **₹53.07 cr**.
- **Tier 3 (100% GP Catch-up):** To make GP equal 20% of `(₹46.93 cr + Catch-up)`, solve `C = 0.20 × (46.93 + C)` → `C` = **₹11.73 cr** to GP. Verify: `11.73 / (46.93 + 11.73) = 20.0%`. Remaining profit pool = **₹41.34 cr**.
- **Tier 4 (80/20 Residual Split):** LP gets `80% × ₹41.34 cr` = **₹33.07 cr**. GP gets `20% × ₹41.34 cr` = **₹8.27 cr**.

```viz
type: waterfall
title: "Illustrative ₹200 cr exit proceeds: 100% catch-up waterfall"
prefix: "₹"
unit: " cr"
decimals: 2
steps:
  - ["LP Capital Returned", 100.00]
  - ["LP Hurdle (8%×5 yr)", 46.93]
  - ["GP 100% Catch-up", 11.73]
  - ["LP 80% Residual", 33.07]
  - ["GP 20% Residual", 8.27]
  - ["=Total Exit Pool", 0]
caption: "Illustrative worked example: ₹100 cr drawn, 5-year hold, ₹200 cr gross exit (₹100 cr profit). Totals: LP ₹180.00 cr | GP ₹20.00 cr."
```

Now compare that exact same ₹200 crore exit **without catch-up (hard hurdle)**:

| Waterfall component | With 100% GP Catch-up | Without Catch-up (Hard Hurdle) | Difference (GP vs LP) |
|---|---|---|---|
| **Tier 1: LP Return of Capital** | ₹100.00 cr | ₹100.00 cr | ₹0.00 cr |
| **Tier 2: LP Hurdle (8% CAGR)** | ₹46.93 cr | ₹46.93 cr | ₹0.00 cr |
| **Tier 3: GP Catch-up** | ₹11.73 cr | ₹0.00 cr | +₹11.73 cr to GP |
| **Tier 4: LP Residual (80%)** | ₹33.07 cr | ₹42.46 cr | −₹9.39 cr to LP |
| **Tier 4: GP Residual (20%)** | ₹8.27 cr | ₹10.61 cr | −₹2.34 cr to GP |
| **Total LP proceeds** | **₹180.00 cr (1.80x)** | **₹189.39 cr (1.89x)** | **LP loses ₹9.39 cr** |
| **Total GP carry** | **₹20.00 cr (20.0% of profit)** | **₹10.61 cr (10.6% of profit)** | **GP gains ₹9.39 cr** |

Catch-up adds **₹9.39 crore** to the manager's pocket—nearly **doubling** carry from 10.6% to 20.0% of total profit—even though the underlying portfolio companies performed identically. Note that in a **partial 80/20 or 50/50 catch-up**, the manager still climbs toward 20% of profits, just slightly slower (giving LPs a modest buffer near the hurdle).

## European vs American waterfall: why timing creates clawback risk

A **European (whole-fund) waterfall** pools every investment together: the GP earns zero carry until **100% of drawn capital across the entire fund** (plus accrued hurdle) returns to LPs. An **American (deal-by-deal) waterfall** calculates carry on *each exited company independently*—letting the GP pocket cash carry on Deal 1 even while Deals 2 and 3 are still underwater.

Consider an **illustrative ₹100 crore fund** split evenly into two ₹50 crore deals (ignoring hurdle for simplicity, 20% carry):
- **Deal A (Year 2):** Exits at **₹100 crore** (2.0x, ₹50 crore profit).
- **Deal B (Year 5):** Exits at **₹25 crore** (0.5x, ₹25 crore loss).
- **Whole-fund net profit:** `₹125 cr − ₹100 cr` = **₹25 crore**. True GP carry owed = `20% × ₹25 cr` = **₹5.00 crore**.

```viz
type: columns
title: "Illustrative GP cash carry paid: European vs American waterfall (₹ crore)"
prefix: "₹"
unit: " cr"
decimals: 1
data:
  - ["True carry owed (net)", 5.0]
  - ["European (paid Yr 5)", 5.0]
  - ["American (paid Yr 2)*", 10.0]
  - ["Overpayment / clawback", 5.0]
highlight: ["American (paid Yr 2)*", "Overpayment / clawback"]
caption: "*Illustrative: Deal A exits at ₹100 cr (+₹50 cr profit, GP takes ₹10 cr); Deal B later loses ₹25 cr. Without a clawback escrow, LPs must chase ₹5 cr back from the GP."
```

That ₹5 crore gap is why **American waterfalls require 20%–30% cash escrow holdbacks** plus personal or sponsor-level clawback guarantees. Even better, check whether clawback obligations are capped **"net of taxes paid by the GP"**—because if the GP already paid income tax on Year 2's ₹10 crore carry, they may return less cash than LPs actually overpaid.

## What three details should you check alongside the hurdle rate?

Before accepting any hurdle headline, check three fine-print definitions in the PPM's distribution clause (and verify against our [PMS fee structure guide](/blog/pms-fixed-fee-vs-performance-fee-india/) if comparing liquid alternatives):

1. **Compounded vs simple hurdle:** An 8% *simple* hurdle over 5 years totals 40.0% (`₹40.00 cr` on ₹100 cr). An 8% *compounded* hurdle totals **46.93%** (`₹46.93 cr`)—a ₹6.93 crore difference before carry even starts.
2. **IRR base (gross drawn vs net invested):** Hurdles should accrue from the exact **date cash leaves your bank account** (capital-call due date), *including* drawn management fees and fund expenses—not solely on the subset of cash wired to target companies.
3. **Currency mismatch:** For USD-based offshore or [GIFT City fund structures](/blog/gift-city-inbound-outbound-fund-structures/), an 8% USD hurdle equals roughly **11%–12% in INR** after historical rupee depreciation. Compare INR funds against an INR hurdle—never blindly accept an "international standard 8%" as equivalent across currencies.

::: note Remember to check interim fee-recycling math
When a manager **recycles** early exit proceeds instead of returning them to LPs, confirm whether recycled rupees restart the hurdle clock or dilute total return multiples. Read our [15 red flags inside an AIF PPM](/blog/aif-ppm-due-diligence-red-flags-checklist/) to check recycling caps.
:::
