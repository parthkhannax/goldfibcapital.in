---
slug: cost-of-equity-wacc-india-risk-free-erp
title: "Cost of Equity & WACC in India: Risk-Free Rate, ERP, Beta, and Double-Counting"
seo_title: "Cost of Equity & WACC in India: Rf, ERP & Beta Guide"
short: "Indian CoE & WACC build"
description: "Rupee cost of equity and WACC for Indian firms: 10Y G-sec default spread adjustment, India ERP, bottom-up beta, and worked ₹ crore calculations."
cluster: research
level: advanced
order: 79
date: '2026-12-23'
keywords:
  - cost of equity India WACC
  - Indian equity risk premium ERP
  - 10 year G-sec risk free rate
  - sovereign default spread double counting
  - unlevered bottom up beta India
  - WACC calculation worked example
answer: "Indian WACC blends rupee after-tax cost of debt and rupee cost of equity weighted by target market-value capital structure. Build cost of equity from a clean risk-free rate (10Y G-sec yield stripped of sovereign default spread when adding a full India country risk premium), a bottom-up levered beta, and an equity risk premium—matching rupee cash flows strictly to a rupee discount rate."
takeaways:
  - "Never add a full India Country Risk Premium directly atop the raw 10-year G-sec yield without removing the sovereign default spread—doing so double-counts India risk."
  - "Use market-value weights of equity and debt (never accounting book equity) inside WACC to reflect true opportunity cost of capital."
  - "Replace noisy regression betas for thinly traded Indian small caps with unlevered industry bottom-up betas re-levered for company-specific D/E."
  - "Always keep currencies matched: rupee cash flows require a rupee WACC; dollar export models require a dollar WACC."
faq:
  - q: "Why isn't the raw 10-year Indian G-sec yield a pure risk-free rate?"
    a: "A risk-free rate theoretically contains zero default risk. Because India carries a sovereign credit rating below AAA (investment grade BBB−/Baa3 tier), part of the rupee 10-year G-sec yield compensates investors for sovereign default risk. Adding a full equity country risk premium on top counts that same sovereign risk twice."
  - q: "What is the typical rupee WACC range for Indian equities?"
    a: "Depending on the prevailing 10-year G-sec yield, leverage, and sector beta, institutional practitioners commonly arrive around 11.0–13.5% rupee cost of equity for large caps and 13.5–16.0%+ for smaller, less liquid companies. Blended WACC is slightly lower whenever tax-deductible debt is present."
  - q: "Should WACC use historical or marginal cost of debt?"
    a: "Use marginal pre-tax cost of debt—what the company would pay to raise new 5–10 year rupee borrowings today given its credit rating—multiplied by (1 − marginal corporate tax rate, typically ~25.17% under India's new domestic regime). Historical coupon rates on old bonds are sunk."
  - q: "Why use bottom-up beta instead of Bloomberg/NSE regression beta?"
    a: "Single-stock regression betas suffer wide standard errors, thin-trading bias in small caps, and backward-looking business mix shifts. Bottom-up beta averages unlevered betas across liquid comparable peers and re-levers using the target firm's own market-value debt-to-equity ratio (Hamada formula)."
cta:
  heading: "Need defensible, audit-sourced WACC builds for Indian IC memos?"
  body: "Goldfib supplies clean rupee cost-of-equity waterfalls, sovereign-spread adjustments, bottom-up peer betas, and sensitivity grids for valuation committees."
  subject: "WACC and cost of equity enquiry"
sources:
  - title: "CFA Institute — Cost of Capital (CAPM, WACC, and Country Risk)"
    url: "https://www.cfainstitute.org/"
  - title: "NSE India — Government Securities (G-Sec) Yield Curve Data"
    url: "https://www.nseindia.com/"
  - title: "ICAI — Valuation Standards: Discount Rate & Capital Structure"
    url: "https://www.icai.org/"
---

Small errors in **cost of equity (Ke)** or **WACC** compound relentlessly across every year of a DCF—especially inside the terminal value. In India, two recurring practitioner mistakes distort intrinsic value more than any other: **double-counting sovereign default risk** inside the rupee G-sec yield, and weighting debt/equity using **accounting book values** instead of market values.

## Exact CAPM, Hamada beta, and WACC formulas

Build `Ke` cleanly in rupee terms first, adjust peer beta for capital structure via **Hamada**, and weight equity and marginal debt using **current market values** (including lease liabilities treated consistently as debt).

```text
Clean Rupee Rf       = 10Y G-Sec Yield − India Sovereign Default Spread
Cost of Equity (Ke)  = Clean Rf + β_L × (Mature-Market ERP + India CRP)
Hamada Re-levering   = β_U × [1 + (1 − T) × (D / E)]
After-Tax Kd         = Marginal Rupee Borrowing Rate × (1 − T)
WACC                 = [E / (D + E)] × Ke + [D / (D + E)] × Kd × (1 − T)
```

Notice the **currency parity rule**: if your cash-flow statement is forecast in Indian rupees with rupee inflation, **never** discount it at a US dollar WACC. Converting dollar WACC to rupees requires matching the long-run inflation differential implied by sovereign yield curves.

```viz
type: tree
title: "Clean WACC architecture for an Indian listed company"
node_width: 170
col_gap: 38
root:
  label: "Rupee WACC"
  hl: true
  children:
    - label: "Cost of Equity (Ke)"
      children:
        - label: "Clean Rf (G-Sec − Spread)"
        - label: "Bottom-up β_L (Hamada)"
        - label: "ERP (Mature + India CRP)"
    - label: "After-Tax Kd"
      children:
        - label: "Marginal Borrowing Rate"
        - label: "Tax Shield (1 − 25.17%)"
    - label: "Market Weights"
      children:
        - label: "Equity Market Cap (E)"
        - label: "Debt + Leases (D)"
caption: "Structural blueprint preventing the three most common Indian WACC mistakes: sovereign double-counting, noisy regression betas, and book-value capital-structure weights."
```

## Worked ₹ crore illustrative rupee WACC build

Consider an **illustrative** Indian specialty industrials company with **₹8,000 crore market cap (`E = 80%`)**, **₹2,000 crore total adjusted debt including leases (`D = 20%`)**, **marginal pre-tax borrowing cost of 8.8%**, and India's **25.17%** corporate tax rate (`1 − T = 0.7483`). Peer unlevered beta (`β_U`) averages **0.92**.

| Step / Input | Formula / Source | Illustrative Value |
| --- | --- | ---: |
| 10Y Indian G-sec yield | Sovereign benchmark (illustrative) | 6.80% |
| Less: Sovereign default spread | Sovereign rating spread estimate | (1.40%) |
| **Clean rupee risk-free rate (`Rf`)** | `6.80% − 1.40%` | **5.40%** |
| Mature-market ERP + India CRP | `4.60% + 2.20%` (total India ERP) | **6.80%** |
| Re-levered beta (`β_L`) | `0.92 × [1 + 0.7483 × (2000/8000)]` | **1.09** |
| **Cost of Equity (`Ke`)** | `5.40% + 1.09 × 6.80%` | **12.81%** |
| After-tax Cost of Debt (`Kd`) | `8.80% × (1 − 0.2517)` | **6.58%** |
| **Blended Rupee WACC** | `(0.80 × 12.81%) + (0.20 × 6.58%)` | **11.56%** |

```viz
type: waterfall
title: "Illustrative build from 10Y G-sec to Ke and WACC (%)"
unit: "%"
decimals: 2
steps:
  - ["=10Y G-Sec", 0]
  - ["10Y G-Sec", 6.80]
  - ["Def. Spread", -1.40]
  - ["=Clean Rf", 0]
  - ["β×ERP (India)", 7.41]
  - ["=Cost of Eq.", 0]
  - ["Debt Weight*", -1.25]
  - ["=WACC", 0]
caption: "Illustrative build stripping out 140 bps of sovereign default spread before adding India's full ERP—yielding 12.81% Ke and 11.56% blended WACC (*20% debt weight impact)."
```

:::example What happens when analysts forget to strip the default spread?
If you lazily plug raw **6.80%** G-sec *plus* `1.09 × 6.80%` India ERP, Cost of Equity jumps erroneously to **14.21%**—adding **140 bps of phantom risk**. Inside a 12% WACC / 5% growth Gordon perpetuity, a 140 bps error **slashes terminal value by roughly 17%**, penalising Indian equities unfairly.
:::

## Handling exporters, currency shifts, and target leverage

Real-world Indian equity models frequently span multi-currency revenues and shifting balance sheets. Applying a single static WACC blindly across ten years breaks theoretical consistency whenever debt pays down rapidly or export revenue dominates the income statement.

- **Export-Heavy IT & Pharma Companies**: even when revenue arrives in USD or EUR, an Indian parent reports and discounts consolidated cash flows in **rupees**. Use consistent inflation parity rather than discounting rupee forecasts at a raw US dollar WACC—or build the entire cash-flow model and discount rate in USD together.
- **Target vs Current Capital Structure**: if a leveraged Indian manufacturer currently carries 50% debt-to-value after greenfield capex but guides to 20% over four years, either iterate WACC year by year alongside the debt schedule or weight equity and debt at the realistic **long-run target mix**.
- **Lease Liabilities Under Ind AS 116**: whenever you include lease liabilities inside enterprise value and total debt `D`, include the **incremental borrowing rate** from the Ind AS 116 footnote inside your weighted pre-tax cost of debt so both numerator and denominator treat leases symmetrically.

## Common Indian WACC mistakes that distort intrinsic value

Small parameter errors compound sharply across long-duration growth stocks. Before finalising any valuation committee memo, audit your discount-rate tab against four frequent shortcuts that bias target prices upward or downward unfairly.

1. **Using Book Equity Instead of Market Cap**: book equity understates true shareholder capital dramatically for high-ROIC Indian consumer and IT leaders, artificially inflating debt weight `D / (D+E)` and understating WACC.
2. **Pulling Historical Effective Tax Rates**: a company enjoying temporary SEZ or carried-forward loss tax shields should not carry a 10% tax shield forever in WACC—anchor the perpetual debt tax shield to India's statutory **25.17%** corporate rate.
3. **Mixing Pre-Tax Cash Flows with After-Tax WACC**: always discount **after-tax FCFF** at **after-tax WACC**, or **FCFE** strictly at **cost of equity (`Ke`)**.
4. **Adding Arbitrary Country + Size + Governance Plugs**: stacking unverified premiums atop CAPM turns `WACC` into a subjective black box. Model explicit downside cash-flow probabilities transparently instead.

:::warn Small-cap illiquidity premiums need documentation, not guesswork
Some practitioners tack on an arbitrary 2–4% "small-cap premium" atop `Ke` to cover thin trading, governance risk, or single-product concentration. Prefer modelling **operating risk directly inside cash-flow scenarios** (bear/base/bull) rather than burying every fear inside an unverified discount-rate fudge factor.
:::

Connect this WACC build directly to valuation outputs using [terminal value: Gordon growth vs exit multiple](/blog/terminal-value-gordon-growth-vs-exit-multiple/), [margin of safety sensitivity grids](/blog/margin-of-safety-valuation-sensitivity-guide/), and our full [DCF valuation guide for Indian companies](/blog/dcf-valuation-indian-companies/).
