---
slug: co-investment-fee-carry-economics-lps
title: "Co-Investment Fee & Carry Economics for LPs & Family Offices"
seo_title: "Co-Investment Fee & Carry Economics for LPs | Goldfib"
short: "Co-Investment Fee & Carry Math"
description: "How zero-fee/zero-carry co-investments lower blended PE costs: 2/20 fee drag math, net IRR uplift, adverse selection risk, and SEBI CIV rules in India."
cluster: deal-playbooks
level: intermediate
order: 32
date: '2026-12-23'
keywords:
  - "co investment fee carry economics"
  - "zero fee zero carry private equity"
  - "blended pe fee drag calculator"
  - "adverse selection co investment risk"
  - "sebi aif co investment scheme"
  - "family office co investment terms"
answer: "Direct co-investment lets LPs and family offices invest directly alongside a lead PE/VC fund into a specific portfolio company—typically on 'no-fee, no-carry' (0/0) or discounted (1/10) terms. Pairing a 0/0 co-investment with a standard 2/20 fund commitment slashes blended fee drag sharply and boosts net MOIC, provided LPs guard against adverse selection and broken-deal cost leakage."
takeaways:
  - "Adding a 1:1 co-investment sleeve at 0% fee / 0% carry halves effective blended fund economics from 2%/20% down to ~1%/10%."
  - "Over a 5-year 2.5x gross exit, fee-free co-investing can lift net LP MOIC by roughly 0.30x–0.40x—saving crores on ₹50–100 Cr tickets."
  - "Screen strictly for *adverse selection*: never blindly take oversized equity cheques that other institutional funds declined to syndicate."
  - "Confirm how broken-deal expenses, monitoring fees, and exit drag-along rights flow inside side letters and SEBI Co-Investment Vehicles (CIVs)."
faq:
  - q: "Why do PE sponsors offer LPs fee-free and carry-free co-investments?"
    a: "When a target equity cheque exceeds a fund's single-deal concentration limit (e.g., 15% of committed capital), bringing existing LPs directly into the cap table lets the GP win larger buyouts without sharing control with competing PE rivals—while deepening LP loyalty for the next fundraise."
  - q: "What is the biggest hidden risk in LP co-investment programs?"
    a: "Adverse selection. Because GPs sometimes syndicate deals that are over-levered, cyclical, or hard to fund internally—and because co-invest timelines compress to 2–4 weeks—unprepared LPs can end up over-concentrated in the sponsor's weakest vintages."
  - q: "Do zero-fee co-investments still carry expenses?"
    a: "Yes. Co-investors normally pay their pro-rata share of actual third-party deal closing expenses (legal, QoE, tax DD, stamp duty) and SPV audit/administration fees—and sometimes broken-deal costs if agreed explicitly in the subscription documents."
  - q: "How are co-investments structured for Indian Category I & II AIF investors?"
    a: "In India, LPs can co-invest either directly on the portfolio company's cap table (outside the fund), through a PMS-routed co-investment mandate, or via SEBI's dedicated Co-Investment Scheme / CIV framework under Category I & II AIF regulations."
cta:
  heading: "Evaluating a direct co-investment alongside a PE or VC sponsor?"
  body: "Goldfib Capital delivers rapid independent IC memos, fee-drag sensitivity models, and adverse-selection checks for Indian family offices and institutional LPs."
  subject: "Co-investment diligence enquiry"
sources:
  - title: "SEBI — Co-Investment Framework for Category I & II AIFs"
    url: "https://www.sebi.gov.in"
  - title: "Khaitan & Co — Co-Investment Structures & Side Letters in India"
    url: "https://www.khaitanco.com"
  - title: "AZB & Partners — Family Office Direct & Co-Investment Governance"
    url: "https://www.azbpartners.com"
---

*Educational overview only — not legal, tax, or investment advice. All fee drags, net MOICs, and allocation ratios are illustrative.*

For institutional LPs and Indian family offices, **direct co-investments** are the single most effective lever to compress private-market fee drag. Standard **2% management fee / 20% carried interest (2/20)** fund structures absorb a massive share of gross compounding over a 5-to-7-year hold. Blending fee-free co-investment cheques alongside core fund commitments materially boosts **net cash returned to LPs**—if execution discipline keeps pace.

## Quantifying the Fee-Drag Advantage (2/20 vs Blended vs 0/0)

Consider an illustrative **₹100 crore equity investment** compounding over **5 years to a 2.50x gross exit (₹250 crore gross proceeds)** before management fees and carry (assuming an 8% preferred hurdle with 100% GP catch-up). Compare net LP proceeds across a **standalone 2/20 fund**, a **50/50 blended fund + co-invest**, and a **pure 0/0 co-investment**:

```viz
type: bars
title: "Illustrative net LP proceeds on ₹100 Cr at 2.50x gross exit (₹ Cr)"
prefix: "₹"
unit: " Cr"
label_width: 225
highlight:
  - "Pure Co-Invest (0% / 0%)"
data:
  - ["Pure Co-Invest (0% / 0%)", 247, "Net ~2.47x MOIC"]
  - ["Blended 50/50 (1% / 10%)", 229, "Net ~2.29x MOIC"]
  - ["Standard Fund (2% / 20%)", 211, "Net ~2.11x MOIC"]
caption: "Illustrative 5-yr hold after typical 0.6% annual SPV admin on co-invest. Zero-fee co-investing adds ₹36 Cr net wealth per ₹100 Cr deployed at identical gross performance."
```

That **₹36 crore net difference** comes purely from eliminating compounded management fees (₹10 crore over 5 years) and carried interest (roughly ₹26–28 crore on gross gains after fees). Every rupee saved in fees flows **directly to LP Net IRR** with zero extra operating risk.

## Compounding Fee Drag Across Exit Multiples

Notice how the **net MOIC advantage widens dramatically on home-run exits**. On modest 1.2x deals below the hurdle, carry stays zero and only management fees diverge. Once an asset compounds to **3.0x–4.0x gross**, eliminating 20% carry produces huge absolute outperformance:

```viz
type: line
title: "Illustrative net LP MOIC vs gross deal MOIC (5-year hold)"
unit: "x"
x: ["1.0x", "1.5x", "2.0x", "2.5x", "3.0x", "3.5x", "4.0x"]
series:
  - name: "Co-Invest (0/0)"
    values: [0.97, 1.47, 1.97, 2.47, 2.97, 3.47, 3.97]
  - name: "Blended (1/10)"
    values: [0.94, 1.38, 1.84, 2.29, 2.71, 3.13, 3.55]
  - name: "Fund (2/20)"
    values: [0.90, 1.30, 1.71, 2.11, 2.45, 2.79, 3.13]
    dashed: true
caption: "Illustrative 5-year net MOIC curves (simplified hurdle/catch-up). At 4.0x gross, 0/0 co-investing delivers 0.84x extra net MOIC vs 2/20."
```

## Five Co-Investment Term Sheet Clauses to Negotiate

Fee-free headlines do not mean risk-free documents. Before wiring capital into a co-investment SPV or direct cap-table slot, verify these five structural terms:

| Term / Clause | Institutional LP Standard | Watch-Out / Red Flag |
| --- | --- | --- |
| **Management Fee / Carry** | 0% / 0% (or max 1% / 10% non-LP) | Hidden monitoring or transaction fees |
| **Entry & Exit Alignment** | Exact same price, class & exit date | Sponsor exiting early via side-door |
| **Broken-Deal Costs** | Paid *only* by closed deals or GP | Co-investors billed on dead deals |
| **Information Rights** | Quarterly KPI packs + annual audited FS | Zero reporting until exit notice |
| **Drag / Tag-Along Rights** | Full pari-passu tag-along protection | GP drags co-investors into related CV |

Pair term-sheet checks directly with our [family office direct co-investment diligence guide](/blog/family-office-direct-co-investment-diligence/) and [continuation funds & secondary buyouts guide](/blog/continuation-funds-secondary-buyouts-guide/) to protect downside governance.

::: note Guarding against hidden GP deal fees
Verify whether the GP charges the portfolio company annual **advisory, monitoring, or transaction closing fees**. If yes, confirm whether 100% of those fees offset fund fees or leak into GP revenue—reducing the effective fairness of a "0/0" co-investment offer.
:::

## Avoiding Adverse Selection & Sizing Discipline

Low fees cannot rescue a bad deal. Ask three blunt underwriting questions on every co-invest memo: (1) **How big is the GP's *own* fund cheque relative to the co-invest slice?** (If the fund puts ₹20 crore and syndicates ₹150 crore, be cautious); (2) **Why is this slot available?** (Genuine concentration cap vs soft syndication?); and (3) **Does our portfolio already hold correlated sector exposure?** Enforce a strict rule: **never exceed 2x–3x your core fund commitment size in a single unverified co-investment**, keeping concentration diversified even when fees drop to zero.

Also prepare **internal execution speed** before requesting co-invest allocation rights in side letters. Top-quartile PE sponsors routinely close syndication books within **10 to 20 business days** of distributing the IC memo and VDR link. Family offices lacking pre-approved ticket limits, dedicated legal counsel, or rapid independent QoE/commercial review capability inevitably miss the best deals—and risk receiving *only* leftover allocations that faster institutional LPs passed on.

Maintain a simple **post-close co-investment pacing log** measuring blended all-in fee drag across your entire private equity sleeve (`Total Annual Fees + Accrued Carry ÷ Total Deployed Capital`), vintage diversification, and net IRR spread between direct co-investments and underlying blind-pool funds. Review **SEBI Co-Investment Vehicle (CIV)** compliance and domestic tax pass-through treatment with fund counsel before executing onshore Category I or II AIF co-investment structures.

## Building an Institutional Co-Investment Side-Letter Policy

When committing capital to a new flagship fund, negotiate **explicit pro-rata co-investment priority language** inside the side letter while your leverage is highest. Specify clear notice windows, fee-free caps (0% management fee, 0% carried interest), zero broken-deal liability for non-closed transactions, and quarterly portfolio KPI reporting matching flagship fund LPs. Over a 10-year compounding horizon, disciplined co-investment pacing consistently adds **250 to 400 basis points** of pure net IRR with zero incremental leverage.

For smaller Indian family offices building internal capability gradually, start by co-investing strictly inside **high-conviction follow-on rounds** or **proven secondary buyouts** alongside 2–3 long-standing GP partners whose audited QoE standards and exit discipline you have already validated across full market cycles. Pair fee analysis directly with our [Quality of Earnings (QoE) guide](/blog/quality-of-earnings-qoe-due-diligence-india/) before approving any single-asset equity cheque.

Never overlook **exit-timing autonomy and follow-on dilution risk** in direct equity slots. Confirm whether the co-investment vehicle holds explicit **pro-rata pre-emptive rights** to defend ownership if a portfolio company raises unexpected rescue or expansion equity later—otherwise early co-investors can get squeezed down sharply during down-rounds. Transparent fee-drag math paired with disciplined downside governance turns direct co-investments into a durable engine of net private-market alpha.
