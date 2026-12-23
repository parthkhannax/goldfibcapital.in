---
slug: indian-life-insurance-ev-vnb-valuation
title: "Valuing Indian Life Insurers: Embedded Value, VNB Margin, APE and Persistency"
seo_title: "Indian Life Insurance Valuation: EV, VNB & Persistency"
short: "Life insurance EV & VNB guide"
description: "Value Indian life insurance stocks using APS 10 Indian Embedded Value (EV), VNB margin, APE growth, operating RoEV, and 13th/61st-month persistency ratios."
cluster: research
level: advanced
order: 35
date: '2026-12-23'
keywords:
  - Indian life insurance valuation EV VNB
  - Embedded Value APS 10 IAI
  - VNB margin APE formula India
  - life insurance persistency ratio India
  - Price to Embedded Value P EV India
  - appraisal value life insurer India
answer: "Conventional P/E and EV/EBITDA multiples fail for Indian life insurers because upfront commission costs depress Year 1 statutory profits while multi-decade renewal premiums emerge slowly. Analysts instead anchor on Indian Embedded Value (IEV, governed by APS 10) plus the present value of future Value of New Business (VNB)—testing product mix, VNB margin, operating RoEV, and 13th/61st-month persistency."
takeaways:
  - "Embedded Value equals Adjusted Net Worth (shareholder assets) plus Value of In-Force business (present value of future profits from existing policies)."
  - "Total Appraisal Value equals `Embedded Value + (VNB × Structural Multiple)`, which is why VNB growth and VNB margin dominate P/EV multiples."
  - "13th-month persistency checks initial mis-selling risk; 61st-month persistency proves long-term policy stickiness and protects future VNB assumptions."
  - "Track Operating EV Variance every year—repeated negative variances reveal overly optimistic actuarial assumptions inside reported EV and VNB."
faq:
  - q: "Why can't you value Indian life insurers on P/E ratio?"
    a: "Under IRDAI statutory accounting, acquisition expenses and commissions hit the P&L immediately when a policy is sold, while profits emerge over 10 to 30 years of renewals. A fast-growing life insurer booking strong long-term value actually reports temporarily *lower* accounting profits—making high P/E multiples misleading."
  - q: "What is Indian Embedded Value (IEV) under APS 10?"
    a: "Formulated by the Institute of Actuaries of India (IAI), Actuarial Practice Standard 10 (APS 10) sets the market-consistent methodology for calculating Embedded Value in India. IEV sums Adjusted Net Worth (free surplus plus required capital) and Value of In-Force business (PVFP minus TVOG, frictional costs, and cost of non-hedgeable risks)."
  - q: "How is Annualised Premium Equivalent (APE) calculated?"
    a: "APE normalizes regular and single-premium sales into one comparable base: `APE = 100% of Regular/Annualized New Premium + 10% of Single Premium`. VNB Margin is then simply `VNB ÷ APE`, showing how much economic profit margin each ₹100 of normalized new business creates."
  - q: "Why do non-par guaranteed savings and protection carry higher VNB margins than ULIPs?"
    a: "ULIPs face regulatory caps on charges and equity-linked customer returns, resulting in thinner margins (typically 10–15%). Retail protection (term life) and non-participating guaranteed savings carry higher embedded risk/mortality spreads and stronger pricing margins (often 30–60%+ on pure protection), lifting blended VNB margins."
cta:
  heading: "Comparing Indian life insurers on clean EV, VNB and variance trends?"
  body: "Goldfib Capital builds standardized APS 10 EV-walk models, persistency heatmaps, and sensitivity grids across listed and pre-IPO Indian life insurers."
  subject: "Life insurance valuation model enquiry"
sources:
  - title: "Institute of Actuaries of India — APS 10 (Embedded Value Standard)"
    url: "https://www.actuariesindia.org/"
  - title: "Insurance Regulatory and Development Authority of India (IRDAI)"
    url: "https://www.irdai.gov.in/"
  - title: "NSE India — Listed Life Insurer Embedded Value Disclosures"
    url: "https://www.nseindia.com/"
---

Apply a standard Price-to-Earnings screen to an Indian life insurer and every fast-growing market leader looks absurdly expensive at 50x–80x P/E. That is an accounting artifact, not overvaluation. Because IRDAI statutory rules force insurers to expense upfront agent commissions and underwriting costs immediately while stretching policy profits across 15 to 30 years, **statutory PAT lags real economic value creation by years**.

Institutional analysts replace P/E with **Appraisal Value**, built from **Indian Embedded Value (EV)** and **Value of New Business (VNB)**.

## Anatomy of Embedded Value (EV) and Appraisal Value

Under **Actuarial Practice Standard 10 (APS 10)** issued by the Institute of Actuaries of India (IAI), **Indian Embedded Value (IEV)** measures what the business is worth today *in run-off*—assuming not a single new policy is ever sold again:

`Embedded Value (EV) = Adjusted Net Worth (ANW) + Value of In-Force Business (VIF)`

Because a live insurer keeps adding profitable cohorts every year, equity market cap prices EV *plus* future new-business franchise value:

`Appraisal Value = Embedded Value + (Annual VNB × Structural VNB Multiple)`

| Core Metric | Formula / Definition | What It Tells Analysts | Healthy Benchmark Range (Illustrative) |
| --- | --- | --- | --- |
| **APE** | 100% Regular + 10% Single Premium | Normalized new sales volume | Steady 12–18% CAGR |
| **VNB Margin** | VNB ÷ APE | Economic profit per ₹100 of new sales | 22%–30% (mix-dependent) |
| **Operating RoEV** | (Unwind + VNB + Op. Variance) ÷ Opening EV | Compounding engine before equity swings | 16%–21% |
| **13th-Month Persistency** | Renewals paid after 1 year | Initial sales quality & mis-selling check | 84%–90%+ |
| **61st-Month Persistency** | Renewals paid after 5 years | Long-term stickiness & ULIP/par retention | 55%–68%+ |
| **P / EV Multiple** | Market Cap ÷ Reported EV | Valuation vs existing run-off book | 1.6x–3.5x (growth-led) |

*Ranges are **illustrative** across established listed Indian life insurers and vary by product mix and distribution channel.*

## Worked ₹ example: reading an annual EV Walk

Every listed Indian life insurer publishes an annual **EV Walk** showing how Opening EV compounded into Closing EV. Think of it as the insurer's equivalent of a cash flow reconciliation.

```viz
type: waterfall
title: "Illustrative annual EV Walk for an Indian life insurer (₹ Cr)"
steps:
  - ["Opening EV", 40000]
  - ["EV unwind (8.2%)", 3280]
  - ["New business (VNB)", 3850]
  - ["Operating variances", 270]
  - ["Economic / MTM swing", -650]
  - ["Dividends paid", -750]
  - ["=Closing EV", 0]
unit: " Cr"
prefix: "₹"
decimals: 0
caption: "Illustrative EV Walk. Operating RoEV = (₹3,280 + ₹3,850 + ₹270) ÷ ₹40,000 = 18.5%. Always strip out volatile equity/rate MTM economic swings when judging core compounding."
```

Look closely at the **Operating Variances** bar. If an insurer reports positive VNB growth while posting **negative operating assumption changes** year after year (for instance, lower actual persistency or higher mortality/expenses than assumed), its headline VNB margins were artificially overstated.

## Persistency and product mix: where margins are won or lost

Two insurers with identical ₹10,000 crore APE can earn vastly different VNB depending on **product mix** and **persistency**.

- **ULIPs:** Transparent customer charges, lower capital strain, thinner VNB margins (10–15%).
- **Participating (Par) Savings:** Bonus-sharing cushions insurer risk; steady mid-teens to ~22% margins.
- **Non-Par Guaranteed Savings:** Higher margin (30–40%) but carries **interest-rate reinvestment risk**—requires active hedging via bond forwards and FRAs.
- **Retail Protection (Term):** Highest VNB margin (50%+), though underwriting and mortality cycles demand discipline.

```viz
type: line
title: "Illustrative persistency decay curve: disciplined vs mis-sold book (%)"
x: ["13th mo", "25th mo", "37th mo", "49th mo", "61st mo"]
unit: "%"
decimals: 0
ymin: 30
series:
  - name: "Disciplined bancassurance/agency"
    values: [88, 79, 73, 68, 63]
  - name: "Aggressive mis-sold book"
    values: [74, 61, 52, 45, 39]
    dashed: true
caption: "Illustrative cohort retention. A 14-point gap at month 13 widens to 24 points by year 5—eroding Value of In-Force business and triggering painful actuarial assumption write-downs."
```

## Pricing the implied VNB multiple (Reverse EV check)

Instead of guessing a fair P/EV multiple out of thin air, flip the equation like a [reverse DCF model](/blog/reverse-dcf-valuation-model-india/):

`Implied VNB Multiple = (Market Cap − Reported EV) ÷ Forward Annual VNB`

Suppose an illustrative insurer trades at **₹90,000 crore** market cap against **₹46,000 crore** forward EV (1.96x P/EV) and **₹4,200 crore** forward VNB. The market is paying `(90,000 − 46,000) ÷ 4,200 =` **10.5x VNB** on top of existing book value. Ask one crisp question: given regulatory tax/surrender-value rules, bancassurance concentration, and long-run industry penetration, is 10.5x VNB cheap or demanding?

:::warn Check surrender-value rules and banca concentration risk
Always inspect **channel mix** (share of APE tied to a single parent bank) and **EV sensitivity tables** published in the annual report. A 100 bps shift in yield curves, a 10% jump in lapses, or regulatory changes to surrender-value economics can swing VNB margins by 300–600 bps in a single year.
:::

Cross-check governance and capital return policies using [promoter capital allocation track records](/blog/promoter-capital-allocation-track-record/) and [dividend vs buyback capital returns](/blog/dividend-yield-vs-buyback-capital-return-india/).

## Reading the sensitivity table & solvency margin under IRDAI rules

Every APS 10 disclosure in an Indian life insurer's annual report includes a mandatory **Sensitivity Table** measuring percentage impacts on both Embedded Value (EV) and VNB margin under standardized shocks. Always inspect four rows before assigning a target multiple:

- **Reference rate +100 bps / −100 bps:** Reveals how exposed the non-par guaranteed book is to bond-yield movements. Well-hedged insurers show EV/VNB sensitivities under 2–3% per 100 bps move.
- **Equity markets −10%:** Impacts ULIP fund-management fee streams and participating bonus pools; insurers heavily tilted toward ULIPs show wider mark-to-market EV swings.
- **Persistency / lapse rates +10% (higher surrenders):** Tests how fragile future profits are if policy cancellations rise during household liquidity squeezes or regulatory shifts.
- **Mortality / morbidity +5% or +10%:** Critical for insurers aggressively growing retail term protection or group credit-life riders—check whether reinsurance treaties cap tail catastrophe exposure.

Finally, verify **IRDAI Solvency Ratio** against the statutory minimum of **150%**. Top Indian life insurers maintain comfortable 180–215% solvency cushions, ensuring they can fund protection and non-par growth internally without dilutive equity issuances. A falling solvency ratio combined with rising new-business strain signals either aggressive capital-hungry product mix or weakening internal profit emergence. Monitoring quarterly VNB margin bridges, expense-ratio trends across agency versus bancassurance channels, and actual-to-expected mortality variances ensures your Appraisal Value rests on durable actuarial compounding rather than aggressive one-year product pushes.
