---
slug: terminal-value-gordon-growth-vs-exit-multiple
title: "Terminal Value in DCF: Gordon Growth vs Exit Multiple Methods for India"
seo_title: "Terminal Value: Gordon Growth vs Exit Multiple Guide"
short: "Gordon growth vs exit multiple"
description: "Master DCF terminal value using Gordon growth and exit-multiple cross-checks, implied perpetual growth checks, and ₹ crore Indian worked examples."
cluster: research
level: intermediate
order: 78
date: '2026-12-23'
keywords:
  - terminal value DCF India
  - Gordon growth vs exit multiple
  - implied perpetual growth formula
  - terminal value percentage DCF
  - terminal growth rate India GDP
  - EV EBITDA exit multiple DCF
answer: "Terminal value captures all cash flows beyond the explicit 5–10 year DCF forecast period and commonly represents 60–80% of total enterprise value for Indian growth stocks. Analysts estimate it using either the Gordon Growth (perpetuity) method or an Exit Multiple applied to terminal-year EBITDA/EBIT, and must always cross-check each method against the other to expose hidden valuation bias."
takeaways:
  - "Never trust a Gordon Growth rate above long-run nominal rupee GDP growth (~5–6% conservative mature anchor); higher perpetual rates imply outgrowing the economy."
  - "Using today's frothy peak-cycle peer multiple as a Year-10 exit multiple smuggles current market optimism right back into an 'intrinsic' DCF."
  - "Always back-solve the implied perpetual growth rate inside any exit multiple—and the implied exit multiple inside any Gordon Growth output."
  - "Verify that terminal-year ROIC exceeds WACC slightly or converges realistically, matching the reinvestment rate implied by growth (g ÷ ROIC)."
faq:
  - q: "Which terminal value method is better: Gordon Growth or Exit Multiple?"
    a: "Neither stands alone. Institutional DCF models compute value using Gordon Growth as the theoretical anchor (grounded in WACC and nominal GDP bounds), then immediately cross-check with a mature-peer Exit Multiple. Material gaps above 15–20% force you to examine which assumption is unrealistic."
  - q: "What is the exact formula linking terminal growth, ROIC, and reinvestment?"
    a: "Reinvestment Rate = Terminal Growth (g) ÷ Terminal ROIC. If a company forecasts 6% perpetual growth at a 12% terminal ROIC, it must permanently reinvest 50% of NOPAT every single year forever—so terminal FCF cannot simultaneously assume 90% cash conversion."
  - q: "Why does terminal value make up 70%+ of Indian DCF valuations?"
    a: "Because Indian companies often reinvest heavily during years 1–7 to capture domestic growth, pushing free cash flow far into the future. Additionally, lower near-term FCF relative to future earnings means discounting distant perpetuity cash flows dominates total present value."
  - q: "How do I back-solve the implied perpetual growth rate from an exit multiple?"
    a: "Invert the Gordon Growth formula after converting your terminal-year EV/EBITDA exit multiple into equivalent EV/FCF. Set Terminal Value = FCF_(n+1) ÷ (WACC − g), solve for g = WACC − [FCF_(n+1) ÷ Terminal Value], and test whether that g looks defensible."
cta:
  heading: "Need IC-ready DCF models with dual terminal-value cross-checks?"
  body: "Goldfib builds transparent Indian equity DCFs linking explicit ROIC, reinvestment rates, Gordon Growth grids, and implied exit multiples side by side."
  subject: "Terminal value DCF enquiry"
sources:
  - title: "CFA Institute — Free Cash Flow Valuation and Terminal Value Estimation"
    url: "https://www.cfainstitute.org/"
  - title: "NSE India — Long-Term Sector Valuation Multiple Benchmarks"
    url: "https://www.nseindia.com/"
  - title: "ICAI — Valuation Standards on Discounted Cash Flow Methods"
    url: "https://www.icai.org/"
---

In almost every Indian equity DCF, **5 to 10 years of painstaking quarterly modelling drives only 25–35% of the answer**—while **two innocent numbers** in the terminal-value cell decide the remaining **65–75%**. Choosing poorly between **Gordon Growth** and an **Exit Multiple** quietly turns rigorous valuation into circular guesswork.

## Exact formulas: Gordon Growth vs Exit Multiple

Both approaches estimate Enterprise Value at the end of explicit forecast year `N`, which is then discounted back to today at `WACC`. The difference lies in *what anchors that Year-N value*: fundamental cash-flow economics or market trading multiples.

```text
Gordon Growth TV  = [FCFF_N × (1 + g)] / (WACC − g)
Exit Multiple TV  = EBITDA_N × Exit EV/EBITDA Multiple
Present Value TV  = TV_N / (1 + WACC)^N
Reinvestment Rate = g / Terminal ROIC     (consistency check!)
```

Remember the **reinvestment consistency trap**: you cannot assume `g = 6%` forever while keeping `FCFF_N = 90% of NOPAT` unless **Terminal ROIC is 60%**. At a realistic mature **15% ROIC**, `6%` growth forces permanent reinvestment of `6% / 15% = 40%` of NOPAT—cutting distributable FCF automatically.

## Worked ₹ crore illustrative comparison at Year 10

Consider an **illustrative** Indian mid-cap manufacturer finishing Year 10 with **₹1,000 crore EBITDA**, **₹580 crore FCFF**, and **12.0% rupee WACC**. Compare both methods and observe how dramatically assumptions diverge.

```viz
type: donut
title: "Illustrative DCF Enterprise Value split (Year 10 horizon)"
unit: "%"
decimals: 0
center: "71%"
center_sub: "Terminal Value"
data:
  - ["PV of Explicit Years 1–10 FCFF", 29]
  - ["PV of Terminal Value (Year 10+)", 71]
caption: "Illustrative two-stage Indian growth DCF. Seventy-one percent of total present value resides beyond Year 10—explaining why small tweaks to terminal growth or exit multiples dominate target prices."
```

| Terminal Method | Key Assumption | Year-10 TV (₹ Cr) | PV Today @ 12% (₹ Cr) | Cross-Check Implied Output |
| --- | --- | ---: | ---: | --- |
| **Gordon Growth (Conservative)** | `g = 4.5%`, `WACC = 12.0%` | 8,081 | 2,602 | Implies **8.1×** Yr-10 EV/EBITDA |
| **Gordon Growth (Base)** | `g = 5.5%`, `WACC = 12.0%` | 9,414 | 3,031 | Implies **9.4×** Yr-10 EV/EBITDA |
| **Exit Multiple (Mature Peer)** | **10.0×** Yr-10 EBITDA | 10,000 | 3,220 | Implies **5.9% `g`** forever |
| **Exit Multiple (Peak/Current)** | **16.0×** Yr-10 EBITDA | 16,000 | 5,152 | Implies **8.2% `g`** *(unrealistic)* |

Notice that last row. Slapping **today's 16× growth multiple** onto Year-10 EBITDA silently embeds **8.2% perpetual nominal growth**—higher than realistic mature-company economics and nearly doubling present value over the conservative Gordon case!

## Visualizing sensitivity across WACC and terminal growth

Because `TV` sits over `(WACC − g)`, value behaves **non-linearly** whenever `g` creeps closer to `WACC`. Inspect the grid below (computed on **₹580 crore** Year-10 FCFF, **not** yet discounted back 10 years) before citing any terminal figure.

```viz
type: heatmap
title: "Illustrative Year-10 Terminal Value (Gordon Growth), ₹ crore"
compute: gordon
params:
  fcf: 580
  wacc: [10.5, 11.5, 12.0, 13.0, 14.0]
  growth: [3.5, 4.5, 5.5, 6.5]
row_title: "WACC"
col_title: "Terminal g"
base: [2, 2]
prefix: "₹"
decimals: 0
caption: "Computed Year-10 TV = ₹580 × (1 + g) ÷ (WACC − g). At 12.0% WACC and 5.5% g, undiscounted TV equals ₹9,414 Cr. Pushing g up 100 bps and trimming WACC 150 bps nearly doubles TV to ₹15,443 Cr."
```

:::example Always run the "economy takeover" sanity check
If your company grows at `g = 8%` forever while India's nominal rupee GDP expands at `6–7%` long-run, your single company mathematically becomes **larger than the entire Indian economy** given enough time. Cap perpetual rupee growth cleanly **at or below** long-run nominal GDP growth—typically **4–5.5%** for mature franchises.
:::

## Practical guardrails when auditing a DCF terminal year

Before sending any discounted cash-flow model to an investment committee, run a quick **four-point terminal-value audit**. Fixing a single inconsistent assumption in Year 10 routinely matters more than refining quarterly volume estimates in Year 1.

- **Extend the Explicit Forecast Period**: if a high-growth Indian franchise still expands 18% in Year 5, do not jump straight to a 5% Gordon perpetuity—extend the model to **10 or 15 explicit years** so growth fades gradually down toward nominal GDP.
- **Force Steady-State Reinvestment**: compute `g ÷ Terminal ROIC` explicitly and verify that Year-10 capex minus depreciation plus working-capital investment matches that exact rupee reinvestment requirement.
- **Converge ROIC Toward WACC**: economic competition erodes excess returns over long horizons; for moat-light businesses, fade terminal ROIC down toward `WACC + 0 to 200 bps` rather than sustaining 40% ROIC forever.
- **Cross-Check Implied Multiple vs Mature Peers**: compare the Gordon-implied Year-10 EV/EBITDA directly against where *global or domestic mature leaders* trade today at similar single-digit growth rates.

## Back-solving implied multiples and growth side by side

Whenever a valuation report presents a single terminal number, run the **cross-check table** below to translate between Gordon Growth (`g`) and Exit Multiple (`EV/EBITDA`). Seeing both languages side by side exposes overly optimistic forecasts immediately.

| If Gordon Growth Says (`g`) | Implied Yr-10 EV/EBITDA | If Exit Multiple Says | Implied Perpetual `g` |
| --- | ---: | --- | ---: |
| 3.5% (low-growth mature) | 7.1× | 8.0× EV/EBITDA | 4.4% |
| 4.5% (conservative India) | 8.1× | 10.0× EV/EBITDA | 5.9% |
| 5.5% (base India nominal) | 9.4× | 12.0× EV/EBITDA | 6.9% |
| 6.5% (aggressive upper cap) | 11.2× | 16.0× EV/EBITDA | 8.2% |

Notice how cleanly **exit multiples translate into perpetual growth assumptions**: any Year-10 multiple above **12–13×** on an ordinary industrial business implies growth faster than conservative long-run GDP unless ROIC remains structurally exceptional with minimal capital reinvestment.

:::warn Never double-count growth inside both EBITDA margin and Exit Multiple
Forecasting peak 25% margins in Year 10 **and** multiplying by a peak-cycle 15× EV/EBITDA double-counts optimism. Mature Year-10 companies command **mature multiples** reflecting slower growth and normalised ROIC.
:::

Build the exact discount rate driving your terminal denominator using [cost of equity and WACC for India](/blog/cost-of-equity-wacc-india-risk-free-erp/), and stress-test full downside ranges in [margin of safety sensitivity grids](/blog/margin-of-safety-valuation-sensitivity-guide/) and [DCF valuation for Indian companies](/blog/dcf-valuation-indian-companies/).
