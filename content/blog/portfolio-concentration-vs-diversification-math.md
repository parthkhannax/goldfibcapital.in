---
slug: portfolio-concentration-vs-diversification-math
title: "Portfolio Concentration vs Diversification: Variance, Correlation, and Position Math"
seo_title: "Portfolio Concentration vs Diversification: Risk Math"
short: "Concentration vs diversification"
description: "Two-asset and N-stock portfolio variance formulas, correlation benefits, idiosyncratic risk decay, and position-sizing trade-offs for Indian equities."
cluster: research
level: intermediate
order: 72
date: '2026-12-23'
keywords:
  - portfolio variance formula
  - concentration vs diversification math
  - idiosyncratic vs systematic risk
  - correlation equity portfolio India
  - optimal number of stocks portfolio
  - Kelly criterion position sizing
answer: "Diversification reduces portfolio volatility without sacrificing expected return by lowering unsystematic (stock-specific) risk—provided holdings are imperfectly correlated. As you add stocks beyond roughly 15–25 diversified positions, marginal variance reduction flattens rapidly toward irreducible market (systematic) risk, making high-conviction sizing versus closet indexing a deliberate return-dispersion trade-off."
takeaways:
  - "Two-asset variance depends on weights, individual volatilities, and pairwise correlation (ρ); lowering ρ cuts portfolio swings far more effectively than adding similar stocks."
  - "Owning 20 Indian mid-caps that all share identical credit, rupee, or domestic capex beta provides far less real diversification than 12 uncorrelated drivers."
  - "Approximately 85–90% of diversifiable single-stock variance is eliminated around 15–25 genuinely uncorrelated holdings."
  - "Over-diversification (60–100+ stocks) converts an active research process into a high-fee closet index, capping upside from top-conviction ideas."
faq:
  - q: "How many stocks are needed for effective diversification in India?"
    a: "Assuming equal weights and average pairwise correlation around 0.25–0.30, most idiosyncratic variance drops away between 15 and 25 stocks spanning distinct sectors and economic drivers. Beyond 30 positions, volatility barely moves while research depth per company typically degrades."
  - q: "Why does sector correlation matter more than stock count?"
    a: "In a market sell-off or macro tightening cycle, correlated stocks fall together. Holding ten different Indian real-estate and NBFC lenders gives you one large interest-rate bet disguised as ten tickers. True diversification pairs distinct cash-flow drivers such as domestic staples, export IT, healthcare, and cash."
  - q: "Does concentration mathematically increase expected return?"
    a: "Only if your stock-picking edge (hit rate × payoff asymmetry) is genuinely positive. Concentration widens the distribution of outcomes in both directions—it increases your probability of beating the benchmark meaningfully, and equally increases the risk of severe permanent drawdowns if thesis conviction is wrong."
  - q: "What is the difference between systematic and unsystematic risk?"
    a: "Unsystematic (idiosyncratic) risk is company-specific—such as a plant fire, promoter fraud, or product failure—and can be diversified away. Systematic (market) risk reflects macro variables like RBI interest rates, inflation, GDP shocks, and global liquidity, which affect nearly all equities simultaneously."
cta:
  heading: "Want institutional risk-decomposition on your Indian equity book?"
  body: "Goldfib maps pairwise correlation matrices, factor concentration, drawdowns, and single-name risk contribution across concentrated PMS and family-office portfolios."
  subject: "Portfolio risk analytics enquiry"
sources:
  - title: "CFA Institute — Portfolio Risk and Return (Modern Portfolio Theory)"
    url: "https://www.cfainstitute.org/"
  - title: "SEBI — Mutual Fund & PMS Portfolio Diversification Guidelines"
    url: "https://www.sebi.gov.in/"
  - title: "NSE India — Nifty Index Correlation and Sector Weight Reports"
    url: "https://www.nseindia.com/"
---

Every portfolio manager faces the same mathematical tension: **concentration** fuels alpha when your research is right, while **diversification** prevents a single mistake from permanently impairing wealth. Fortunately, portfolio variance is not a matter of opinion—it obeys exact, testable algebra governed by **position count** and **correlation**.

## Exact variance formulas for portfolio risk

For a **two-asset portfolio** with weights `w₁` and `w₂`, standard deviations `σ₁` and `σ₂`, and pairwise correlation `ρ₁₂`, total variance drops whenever `ρ₁₂ < 1`. Extending that intuition to an **equal-weighted portfolio of N stocks** reveals why diversification eventually hits a mathematical floor.

```text
Two-Asset Variance:  σ²_p = w₁²σ₁² + w₂²σ₂² + 2·w₁·w₂·σ₁·σ₂·ρ₁₂

Equal-Weight N-Stock Variance (average stock variance σ², avg correlation ρ):
σ²_p = (σ² / N) + ((N − 1) / N) · ρ · σ²
As N → ∞, portfolio variance approaches the systematic floor: ρ · σ²
```

Notice the striking implication of that limit. Even if you buy **1,000 stocks**, your portfolio standard deviation never reaches zero—it collapses to `√ρ × σ`, the irreducible **market/systematic risk** shared across equities.

## How fast idiosyncratic risk decays across N stocks

Assume an **illustrative** Indian equity universe where a typical single stock carries **32% annualised volatility** and average pairwise correlation (`ρ`) equals **0.25**. Adding stocks cuts total volatility dramatically at first, then flattens almost completely after roughly **20 positions**.

| Portfolio Size (N) | Single-Stock Weight | Portfolio Volatility (σ_p) | % of Diversifiable Risk Removed |
| ---: | ---: | ---: | ---: |
| 1 stock | 100.0% | 32.0% | 0.0% |
| 5 stocks | 20.0% | 20.2% | 80.0% |
| 10 stocks | 10.0% | 18.3% | 90.0% |
| 15 stocks | 6.7% | 17.5% | 93.3% |
| 25 stocks | 4.0% | 16.9% | 96.0% |
| 50 stocks | 2.0% | 16.5% | 98.0% |
| ∞ (Market floor) | ~0% | 16.0% | 100.0% |

```viz
type: line
title: "Illustrative portfolio volatility decay by stock count (σ = 32%, ρ = 0.25)"
x: ["1", "3", "5", "10", "15", "20", "30", "50"]
ymin: 10
unit: "%"
decimals: 1
series:
  - name: "Portfolio Volatility (ρ=0.25)"
    values: [32.0, 22.6, 20.2, 18.3, 17.5, 17.1, 16.8, 16.5]
  - name: "High-Corr. Sector Book (ρ=0.55)"
    values: [32.0, 26.7, 25.6, 24.7, 24.4, 24.3, 24.1, 24.0]
    dashed: true
caption: "Illustrative decay curve. Going from 1 to 15 uncorrelated stocks removes 93% of diversifiable variance. When correlation spikes to ρ = 0.55 (e.g., owning only one sector), the volatility floor jumps from 16.0% to 23.7%."
```

:::example Why "10 lenders" is not a 10-stock portfolio
In a domestic liquidity crunch, pairwise correlation among Indian NBFCs and banks routinely climbs past **0.60–0.70**. Ten positions carrying 10% each behave mathematically closer to **one single 100% macro credit bet**—offering the complexity of ten annual reports without genuine variance protection.
:::

## Matching position sizing to conviction and downside risk

Institutional allocators combine correlation math with **drawdown budgets** rather than equal-weighting blindly. Rather than asking "what is my upside?", ask: *if this single position drops 40% overnight on an unexpected event, how much does the total portfolio absorb?* At a **10% weight**, a 40% crash costs **400 bps** of NAV; at a **3% weight**, it costs **120 bps**.

```viz
type: quadrant
title: "Position-sizing map: conviction edge vs balance-sheet risk"
x_label: "Business / Balance-Sheet Risk"
y_label: "Research Conviction & Margin of Safety"
quadrants: ["Core Compounder (6–10%)", "High-Upside Anchor (4–7%)", "Watchlist / Pass (0%)", "Optionality / Starter (1–2%)"]
points:
  - x: 0.22
    y: 0.80
    label: "Net-cash sector leader"
    hl: true
  - x: 0.30
    y: 0.65
    label: "Steady FMCG compounder"
  - x: 0.72
    y: 0.78
    label: "Deep-value cyclical"
    hl: true
  - x: 0.82
    y: 0.32
    label: "Levered turnaround"
  - x: 0.28
    y: 0.28
    label: "Fairly priced blue chip"
caption: "Illustrative sizing quadrant mapping weight limits against conviction and fundamental risk. Reserve 6–10% core weights strictly for resilient balance sheets bought with clear margins of safety."
```

## Stress-testing correlation spikes and practical weight caps

Historical correlation matrices computed during calm bull markets systematically underestimate downside co-movement. During acute macro shocks—global rate spikes, domestic liquidity crunches, or rupee depreciation events—pairwise correlations across Indian mid- and small-caps frequently jump from **0.25** toward **0.60–0.75**, erasing apparent diversification right when investors need it most.

To keep concentration disciplined rather than reckless, institutional Indian equity desks enforce four explicit **portfolio risk guardrails**:
- **Single-Name Cost Cap**: cap any individual position at 8–10% at cost (letting winners run slightly higher only with active trim bands) so a surprise governance event cannot inflict a fatal double-digit NAV hit.
- **Sector / Factor Bucket Cap**: group stocks by underlying macro sensitivity—such as domestic credit, rupee exports, commodity spreads, or government capex—not merely exchange industry tags. Cap any single economic driver near 25–30%.
- **Liquidity-Adjusted Sizing**: limit small-cap weights so the entire position can theoretically be exited inside **10–15 trading days** without exceeding 20–25% of average daily traded volume (ADTV).
- **Rebalancing Discipline**: trim oversized low-margin-of-safety winners systematically back toward target weights and recycle capital into higher-asymmetry ideas, improving risk-adjusted compounding without chasing momentum.

## Position sizing example: drawdown-budget math in practice

Suppose a ₹100 crore Indian equity portfolio enforces a **maximum 3.0% NAV loss budget** from any single position suffering an adverse thesis break. Work backward from each stock's **realistic downside to bear-case value** rather than choosing weights intuitively.

| Holding Archetype | Current Price (₹) | Bear-Case Value (₹) | Downside % | Max Weight (3% NAV Budget) |
| --- | ---: | ---: | ---: | ---: |
| Net-cash consumer leader | 1,000 | 750 | −25% | **12.0%** *(cap at 10%)* |
| Industrial mid-cap (moderate debt) | 500 | 325 | −35% | **8.6%** |
| Cyclical commodity producer | 400 | 200 | −50% | **6.0%** |
| High-beta turnaround small-cap | 250 | 100 | −60% | **5.0%** *(or starter 2–3%)* |

Notice how cleanly this framework connects **fundamental research** to **portfolio risk**: improving margin of safety directly earns a larger weight, while wide valuation uncertainty shrinks position size automatically before a drawdown ever occurs.

:::warn Beware the hidden cost of over-diversification
Holding 60+ positions dilutes your best ten ideas down to ~1.5% weights each—forcing even a +100% multibagger to contribute only **150 bps** to total portfolio return. Once position count exceeds what your analyst team can track quarterly, edge decays faster than variance falls.
:::

Align your position sizing directly with downside protection using our [margin of safety sensitivity guide](/blog/margin-of-safety-valuation-sensitivity-guide/) and check company-level earnings fragility with [operating vs financial leverage math](/blog/operating-leverage-vs-financial-leverage-math/).
