---
slug: python-portfolio-var-cvar-factor-attribution
title: Python Portfolio VaR, CVaR, and Factor Risk Attribution Guide
seo_title: Python Portfolio VaR, CVaR & Factor Risk Attribution
short: Portfolio VaR, CVaR & Attribution
description: Compute parametric VaR, historical CVaR, and factor risk attribution in Python for multi-asset Indian equity and derivatives portfolios.
cluster: automation
level: advanced
order: 56
date: '2026-12-23'
keywords:
- python portfolio var cvar
- conditional value at risk python
- factor risk attribution indian equities
- portfolio risk engine python
- expected shortfall calculation india
- institutional risk management automation
answer: Portfolio desks automate risk oversight in Python by pairing Value at Risk (VaR) with Conditional Value at Risk (CVaR, or Expected Shortfall) across historical, parametric, and Monte Carlo simulations. Combining tail-loss metrics with OLS factor risk attribution isolates unintended beta, size, value, and momentum exposures across Indian equity portfolios before drawdowns compound.
takeaways:
- Parametric Gaussian VaR systematically understates tail risk in Indian equities because return distributions exhibit fat tails and negative skew.
- CVaR (Expected Shortfall) measures the average loss inside the worst alpha percent of days, capturing tail severity that VaR ignores.
- Factor risk attribution decomposes total portfolio variance into systematic exposures versus idiosyncratic stock-selection risk.
- Automating daily risk reports with position limits prevents silent style drift during volatile earnings seasons or macro shocks.
faq:
- q: What is the practical difference between VaR and CVaR?
  a: Value at Risk (VaR) marks the loss threshold exceeded only a specified percentage of days, such as 5% or 1%, but says nothing about how severe losses become beyond that cutoff. Conditional Value at Risk (CVaR), also called Expected Shortfall, calculates the average loss across all scenarios worse than the VaR threshold, making it far more useful for sizing capital buffers.
- q: Why does historical simulation often outperform parametric VaR in India?
  a: Parametric VaR assumes returns follow a normal distribution defined purely by mean and standard deviation. Indian equities experience periodic liquidity air pockets, policy surprises, and global risk-off gaps that produce excess kurtosis. Historical simulation retains actual empirical tail events without imposing a bell-curve assumption.
- q: How often should an institutional desk run factor risk attribution?
  a: Liquid equity and long-short desks typically run automated risk and factor attribution snapshots nightly after NSE bhavcopy settlement, flagging threshold breaches before the next morning's pre-open session. Lower-turnover PMS and family office mandates may run full factor decompositions weekly or around major rebalancing trades.
cta:
  heading: Building an automated portfolio risk dashboard?
  body: Goldfib Capital engineers Python risk engines covering VaR, CVaR, factor exposure tracking, and automated stress-testing for PMS funds, AIFs, and family offices.
  subject: Portfolio risk automation enquiry
sources:
- title: CFA Institute — Portfolio Risk Measurement and Attribution
  url: https://www.cfainstitute.org
- title: Python Documentation — Statistics and Array Processing
  url: https://docs.python.org
- title: SEBI — Risk Management Framework for Portfolio Managers & AIFs
  url: https://www.sebi.gov.in
---

A portfolio generating 18% annual returns can still breach mandate drawdowns if hidden factor bets concentrate during a market sell-off. Traditional volatility alone hides skewness and left-tail severity, leaving risk committees blind to gap risk. Institutional desks automate Value at Risk (VaR), Conditional Value at Risk (CVaR), and factor risk attribution in Python to monitor both tail losses and underlying return drivers systematically.

## Choosing Between Parametric, Historical, and CVaR Metrics

Risk managers rely on three complementary lenses to quantify downside exposure over a fixed horizon—typically 1 day or 10 days at 95% or 99% confidence. Parametric VaR multiplies portfolio standard deviation by a normal z-score, offering speed and clean analytical gradients. However, it misses fat tails and crash correlations when equity sectors sell off together.

Historical VaR sorts empirical portfolio returns from worst to best without distributional assumptions, while **CVaR (Expected Shortfall)** averages every return sitting inside the left tail beyond the VaR cutoff. Because CVaR is coherent and sub-additive, combining diversified positions never produces a falsely higher tail-risk score—a theoretical advantage recognized in modern institutional standards.

| Metric | Assumption | Captures Tail Severity? | Typical Use Case |
| :--- | :--- | :--- | :--- |
| Parametric VaR (95%) | Normal distribution | No | Quick intraday margin check |
| Historical VaR (99%) | Empirical distribution | No | Daily desk limit reporting |
| Historical CVaR (99%) | Empirical tail average | Yes | Capital buffer & drawdown sizing |
| Factor-adjusted Stress | Regime covariance | Yes (shock-specific) | Event & macro shock testing |

```viz
type: columns
title: "Illustrative 1-day 99% tail loss estimates on a ₹100 Cr equity book (₹ Cr)"
prefix: "₹"
unit: " Cr"
decimals: 1
highlight: ["Historical CVaR", "Monte Carlo CVaR"]
data:
  - ["Parametric VaR", 3.1]
  - ["Historical VaR", 3.8]
  - ["Historical CVaR", 5.2]
  - ["Monte Carlo CVaR", 5.5]
caption: "Illustrative comparison showing how fat-tailed empirical losses push 99% CVaR meaningfully above Gaussian parametric VaR on an identical equity portfolio."
```

## Computing VaR, CVaR, and Marginal Risk in Python

Implementing a clean daily risk engine in Python requires aligned adjusted daily returns, normalized portfolio weights, and explicit missing-data handling. Using historical simulation on log or simple portfolio returns keeps the implementation transparent and easy for risk committees to audit during quarterly compliance reviews.

    import numpy as np

    def compute_var_cvar(port_returns, confidence=0.99):
        """Illustrative empirical VaR and CVaR returned as positive loss ratios."""
        alpha = 1.0 - confidence
        r = np.asarray(port_returns, dtype=float)
        var_threshold = np.percentile(r, alpha * 100.0)
        tail_losses = r[r <= var_threshold]
        return float(-var_threshold), float(-tail_losses.mean())

    def factor_attribution(port_r, factor_matrix):
        """OLS regression returning factor betas and annualized R-squared."""
        X = np.column_stack([np.ones(len(port_r)), factor_matrix])
        coeffs, *_ = np.linalg.lstsq(X, port_r, rcond=None)
        alpha, betas = coeffs[0], coeffs[1:]
        fitted = X @ coeffs
        ss_res = np.sum((port_r - fitted) ** 2)
        ss_tot = np.sum((port_r - port_r.mean()) ** 2)
        r2 = 1.0 - (ss_res / ss_tot)
        return alpha, betas, r2

For live books with options or nonlinear payoffs, pair empirical return simulation with full option repricing rather than linear delta approximations. When evaluating tail protection alternatives, cross-check your portfolio engine against principles covered in [stop-loss vs hedged risk for tail events in India](/blog/stop-loss-vs-hedged-risk-tail-events-india/) and [position sizing with Kelly criterion and volatility targeting](/blog/position-sizing-kelly-criterion-volatility-targeting/).

## Decomposing Variance Through Factor Risk Attribution

Knowing that 99% CVaR equals ₹5.2 Cr tells a CIO *how much* the book could lose, but not *why*. Factor risk attribution breaks portfolio returns into systematic exposures—such as market beta, small-cap tilt, value, quality, and 12-month momentum—leaving the residual as idiosyncratic stock-picking alpha.

If a concentrated Indian mid-cap mandate attributes 82% of total variance to market beta plus small-cap size factors, the manager is running leveraged factor exposure rather than uncorrelated alpha. Plotting variance shares highlights hidden crowding before an industry rotation erodes months of gains.

```viz
type: donut
title: "Illustrative portfolio variance decomposition by risk source"
center: "16.4%"
center_sub: "Ann. Volatility"
unit: "%"
data:
  - ["Market Beta (Nifty 500)", 48]
  - ["Size (Mid / Small-Cap)", 19]
  - ["Momentum Factor", 12]
  - ["Quality / Value Tilt", 8]
  - ["Idiosyncratic Stock Risk", 13]
caption: "Illustrative variance attribution showing 87% systematic factor exposure and 13% stock-specific variance inside a hypothetical multi-cap Indian equity portfolio."
```

::: warn Avoiding stale covariance traps
Rolling 60-day covariance matrices react slowly after calm bull-market regimes and underestimate sudden correlation spikes during stress events. Always run a parallel exponentially weighted moving average (EWMA) covariance or stressed-regime replay using historical crisis windows alongside your trailing baseline.
:::

## Operationalizing Automated Daily Risk Monitoring

An effective Python risk script runs automatically inside your nightly settlement pipeline rather than waiting for ad-hoc committee requests. After market close, ingest updated holdings from the custodian, join corporate-action-adjusted prices, compute VaR/CVaR and factor betas, and push threshold alerts when any limit trips.

Enforce three practical guardrails across production deployments:

- **Data freshness assertions**: Abort report generation if any constituent lacks a valid closing price or adjusted split factor, borrowing test patterns from [data quality testing with dbt for financial pipelines](/blog/data-quality-testing-dbt-financial-pipelines/).
- **Marginal risk budgets**: Compute each holding's marginal contribution to CVaR so traders see which single ticker drives disproportionate tail exposure.
- **Persistent historical logs**: Store nightly risk snapshots inside a versioned warehouse table to audit whether risk drift happened deliberately via sizing changes or passively through volatility expansion.

Automating VaR, CVaR, and factor attribution equips investment committees with objective risk telemetry—ensuring capital allocation matches the mandate rather than hindsight.

## Stress-Testing Factor Crowding During Macro Regimes

Historical return windows frequently mask how rapidly correlations converge toward one during panic liquidations. A book holding Indian private banks, industrial capex plays, and mid-cap IT exporters may appear well diversified over a quiet trailing twelve-month stretch, yet during a global dollar surge or domestic liquidity crunch, foreign portfolio investor (FPI) outflows hit high-beta liquid baskets simultaneously.

To expose hidden crowding early, run three scenario replays alongside nightly VaR and CVaR numbers:

- **Rate-shock replay**: Shift the 10-year G-Sec yield up 100 bps and measure portfolio duration sensitivity across long-duration growth stocks, NBFCs, and rate-sensitive real estate holdings.
- **Mid/small-cap liquidity squeeze**: Apply a 3× volatility multiplier to positions representing less than ₹10 Cr in average daily turnover, capturing realistic exit slippage if redemptions spike during a sharp drawdown.
- **Factor reversal check**: Shock trailing 12-month momentum winners downward by two standard deviations while lifting defensive value names, revealing whether alpha relies excessively on one crowded thematic trade.

Publishing these stress numbers beside component CVaR helps CIOs decide *which* single position to trim first when risk budgets tighten—maximizing drawdown reduction per rupee of turnover and minimizing unnecessary capital-gains churn.
