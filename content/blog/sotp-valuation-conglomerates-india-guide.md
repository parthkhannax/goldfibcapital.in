---
slug: sotp-valuation-conglomerates-india-guide
title: "Sum-of-the-Parts (SOTP) Valuation for Indian Conglomerates: A Worked Rupee Guide"
seo_title: "SOTP Valuation for Indian Conglomerates: Worked Guide"
short: "SOTP valuation for conglomerates"
description: "Build a Sum-of-the-Parts (SOTP) valuation for Indian conglomerates: match divisional multiples, handle group debt cleanly, and compute stub value."
cluster: research
level: intermediate
order: 33
date: '2026-12-23'
keywords:
  - SOTP valuation Indian conglomerates
  - sum of the parts valuation guide India
  - conglomerate discount India
  - divisional valuation multiples India
  - corporate overhead SOTP deduction
  - demerger valuation unlocking India
answer: "Sum-of-the-Parts (SOTP) valuation prices an Indian conglomerate by valuing each business segment independently—using the multiple or DCF best suited to its economics—before subtracting consolidated net debt, minority interest, unallocated corporate overhead, and contingent liabilities. It prevents blending low-multiple cyclicals with high-multiple consumer or digital engines inside one misleading consolidated P/E."
takeaways:
  - "Never apply a single blended EV/EBITDA multiple to a conglomerate combining regulated utilities, consumer brands, EPC contracting, and fintech subsidiaries."
  - "Always deduct unallocated corporate expenses (typically capitalized at 8x–10x) so shared head-office costs are not silently forgotten."
  - "Match numerator and denominator across segments: deduct segment-specific debt inside equity-valued units (like NBFCs) and consolidated debt once at the group bridge."
  - "Express the output as a Bull / Base / Bear range and compare the implied multiple of the remaining 'stub' business against listed pure-play peers."
faq:
  - q: "When should analysts use SOTP instead of a single consolidated DCF or P/E?"
    a: "Use SOTP whenever a company operates two or more distinct business units with sharply different capital intensities, growth rates, regulatory regimes, or margin profiles—or owns a mix of listed subsidiaries, financial-services arms (valued on P/B), and industrial assets (valued on EV/EBITDA)."
  - q: "What is 'stub valuation' in Indian conglomerate research?"
    a: "Stub valuation takes the conglomerate's total market cap, subtracts the current market value of its listed subsidiaries (often with a modest holdco haircut), and divides the residual equity value by the earnings of the unlisted core business. It instantly tells you how cheaply—or expensively—the market is pricing the core operation."
  - q: "How do you avoid double-counting debt in an SOTP model?"
    a: "If you value industrial divisions on Enterprise Value (EV/EBITDA), subtract total consolidated net debt (excluding financial-services subsidiary debt) once at the bottom. If you value an NBFC or bank subsidiary on Equity Value (Price-to-Book), never subtract that lender's debt again in the group bridge."
  - q: "Should you apply a conglomerate discount to every diversified Indian group?"
    a: "Not automatically. Groups with clean capital allocation, transparent segment disclosures, minimal intercompany loans, and high RoIC across divisions earn zero or narrow discounts (0–10%). Groups with unrelated diversifications, heavy cross-subsidization, or poor governance warrant 15–30% haircuts."
cta:
  heading: "Need an investment-committee-ready SOTP model on an Indian group?"
  body: "Goldfib Capital builds clean divisional SOTP workbooks with live peer multiples, unallocated-cost bridges, stub-valuation trackers, and bull/base/bear sensitivity ranges."
  subject: "SOTP valuation model enquiry"
sources:
  - title: "ICAI — Ind AS 108 (Operating Segments)"
    url: "https://www.icai.org/"
  - title: "SEBI — Listing Regulations & Segment Reporting Framework"
    url: "https://www.sebi.gov.in/"
  - title: "NSE India — Listed Conglomerate Filings and Presentations"
    url: "https://www.nseindia.com/"
---

Valuing a diversified Indian conglomerate on a single consolidated P/E or EV/EBITDA ratio guarantees pricing errors. When one ticker houses a 4x P/B retail lender, a 16x EV/EBITDA consumer brand, a 7x EV/EBITDA chemicals division, and a cash-burning green-energy buildout, the headline blended multiple describes **none** of the actual businesses.

**Sum-of-the-Parts (SOTP)** disassembles the group into clean economic pieces, values each against true pure-play peers, and bridges cleanly back to equity value per share.

## Matching the right valuation method to each Indian segment

Indian companies disclose segment revenues, EBIT, assets, and liabilities under **Ind AS 108 (Operating Segments)**. Match the valuation tool to the segment's cash-flow profile—never force EV/EBITDA onto a lender or P/E onto an early-stage greenfield build:

| Segment Type | Correct Valuation Metric | Common SOTP Mistake | Debt Handling Rule |
| --- | --- | --- | --- |
| **Consumer / Retail / QSR** | Pre-Ind AS 116 EV/EBITDA or DCF | Ignoring lease liabilities in group debt | Deduct at group EV bridge |
| **Chemicals / Cement / Metals** | Mid-cycle EV/EBITDA or EV/tonne | Using peak-cycle margins | Deduct at group EV bridge |
| **Banking / NBFC / Insurance** | P/B (RoE-justified) or P/EV | Adding lender debt to industrial debt | **Do not** subtract in group bridge |
| **Listed Subsidiaries** | Market cap × stake % × (1 − haircut) | Using stale historical book value | Market cap is already net of debt |
| **Early-Stage / CWIP Projects** | DCF or 1.0× invested equity capital | Assigning full mature peer multiple early | Include committed capex |

## Worked ₹ SOTP example: valuing an illustrative Indian group

Consider an illustrative Indian diversified group (**10 crore diluted shares**, current share price **₹1,480**, market cap **₹14,800 crore**):

- **Specialty Chemicals Division (100% owned):** FY27E EBITDA ₹650 Cr × **11.0x** peer multiple = **₹7,150 Cr EV**.
- **Consumer Brands Division (100% owned):** FY27E EBITDA ₹320 Cr × **22.0x** peer multiple = **₹7,040 Cr EV**.
- **Listed NBFC Subsidiary (55% stake):** Live market cap ₹8,000 Cr × 55% = ₹4,400 Cr; less **20% holdco haircut** = **₹3,520 Cr equity value**.
- **Unallocated Corporate Overhead:** ₹45 Cr/yr × **10.0x** capitalized cost = **−₹450 Cr**.
- **Industrial Net Debt (excl. NBFC debt) + Lease Liabilities:** **−₹1,460 Cr**.
- **Minority Interest (other non-listed JV stakes):** **−₹200 Cr**.

Adding the parts yields **₹15,600 crore** of total equity value (**₹1,560/share**)—or **+5.4% upside** before applying a conglomerate discount. Now run a **Base / Bull / Bear** grid instead of trusting one number.

```viz
type: waterfall
title: "Illustrative conglomerate SOTP bridge to equity value (₹ Cr)"
steps:
  - ["Specialty Chemicals (11×)", 7150]
  - ["Consumer Brands (22×)", 7040]
  - ["Listed NBFC (55% − 20%)", 3520]
  - ["Unallocated overhead", -450]
  - ["Industrial net debt", -1460]
  - ["Minority interest", -200]
  - ["=Base SOTP Equity", 0]
unit: " Cr"
prefix: "₹"
decimals: 0
caption: "Illustrative SOTP valuation across three distinct business models. Mixing EV-based industrial units with an equity-valued NBFC works only because NBFC debt is kept completely outside industrial net debt."
```

## Run the "stub valuation" sanity check

Investors frequently discover asymmetric value faster with a **stub trade** than a full bottom-up SOTP. Subtract the value of the listed stakes (and any cleanly valued division) directly from live market cap to see what the market charges for what remains:

`Implied Stub Value = Market Cap (₹14,800 Cr) − Listed NBFC Stake at 20% haircut (₹3,520 Cr) − Net Debt Adjustments`

When market cap temporarily dips so that the implied stub trades at 5x normalized EBITDA versus 12x pure-play peers, the market is essentially handing investors the remaining franchise at a liquidation discount—even if the consolidated headline P/E looks expensive.

```viz
type: bars
title: "Illustrative SOTP valuation range per share (₹)"
prefix: "₹"
decimals: 0
highlight:
  - "Base case SOTP"
data:
  - ["Bear (cycle trough + 15% disc.)", 1190]
  - ["Current market price", 1480]
  - ["Base case SOTP", 1560]
  - ["Bull (demerger re-rating)", 1940]
caption: "Illustrative scenario grid per share. Presenting Bull/Base/Bear bands clarifies whether downside sits below current prices—far safer than anchoring on a single ₹1,560 target."
```

:::warn Check intercompany cross-subsidization before trusting Ind AS 108
Management occasionally shifts high corporate costs onto mature divisions to make a glamorous new segment look profitable ahead of a fundraising round or demerger. Cross-check **segment capital employed, inter-segment transfer pricing, and standalone vs consolidated gaps** using our guides on [consolidated vs standalone gaps](/blog/consolidated-vs-standalone-financials-gap-india/) and [holding company discounts](/blog/holding-company-discount-india-sotp-math/).
:::

## Three common SOTP errors to catch before IC presentation

1. **Forgetting the corporate tax & demerger cost:** Splitting subsidiaries may trigger stamp duty, debt refinancing costs, or capital gains taxes if structured carelessly.
2. **Omitting unallocated head-office costs:** Indian corporate HQ salaries, brand campaigns, and group IT bills often sit unallocated in the Ind AS 108 reconciliation footnote—failing to capitalize and subtract them inflates SOTP by 5–12%.
3. **Applying peak peer multiples across the board:** Cross-check implied EV/EBITDA of each industrial unit against [DCF valuation reality checks](/blog/dcf-valuation-indian-companies/) and [EV/EBITDA trap adjustments](/blog/ev-ebitda-multiple-traps-indian-equities/).

## Sensitivity testing: which segment actually drives the stock?

An institutional SOTP pitch should never stop at a static table. Build a **driver-sensitivity checklist** that identifies which one or two assumptions move total per-share value by more than 10%—because that is where your research hours belong.

Using our illustrative ₹1,560/share base case above (10 crore shares):

- **A ±2.0x swing on Consumer Brands (20x to 24x EV/EBITDA):** Shifts total equity by ±₹640 crore (**±₹64/share**, or ±4.1%).
- **A ±15% move in the Listed NBFC share price:** Shifts the 55% stake post-20% haircut by ±₹528 crore (**±₹53/share**, or ±3.4%).
- **Eliminating the 20% holdco haircut via demerger:** Unlocks **₹880 crore (+₹88/share, or +5.6%)** purely from structural simplification, even if underlying operations never change.
- **A ±1.5x cyclical swing on Specialty Chemicals (9.5x to 12.5x):** Shifts equity by ±₹975 crore (**±₹98/share**, or ±6.3%).

Presenting those exact rupee deltas tells an investment committee immediately where risk sits, prevents anchoring on false decimal-point precision, and helps track real-time re-rating triggers quarter by quarter as demerger approvals, segment margins, and subsidiary prices evolve. Whenever two divisions share joint manufacturing plants, corporate brands, or treasury pools, document your transfer-pricing assumptions explicitly and update peer multiples after every quarterly earnings season to keep stub values anchored in current market reality rather than stale historical targets.
