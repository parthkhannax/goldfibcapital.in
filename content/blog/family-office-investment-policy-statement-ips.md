---
slug: family-office-investment-policy-statement-ips
title: "Writing a Family Office Investment Policy Statement (IPS)"
seo_title: "Family Office Investment Policy Statement (IPS) Guide"
short: "Family office IPS guide"
description: "Write a clear family office Investment Policy Statement covering return targets, risk caps, liquidity buckets, governance and rebalancing."
cluster: family-office
level: beginner
order: 43
date: '2026-12-23'
keywords:
  - family office investment policy statement
  - ips template indian family office
  - family office asset allocation policy
  - how to write an ips india
  - rebalancing rules family office
  - investment committee mandate india
answer: "A family office Investment Policy Statement (IPS) is a concise written rulebook — typically 8 to 15 pages — that defines the family's return objective, drawdown tolerance, liquidity floor, asset-class bands, concentration caps, prohibited assets, and rebalancing triggers. Written calmly during normal markets, it stops principals and advisers from making emotional, inconsistent decisions during crashes or rallies."
takeaways:
  - "Anchor your target return explicitly to post-tax, inflation-adjusted growth (for example, CPI + 4%–5% net) rather than chasing arbitrary annual market benchmarks."
  - "Write hard numerical limits on single-stock exposure, promoter-business correlation, illiquid PE/VC lock-ups, and maximum portfolio drawdown."
  - "Set calendar plus tolerance-band rebalancing rules (such as ±5% around target weight) so capital automatically moves away from overheated assets."
  - "Review the IPS formally once a year, but change core allocation rules only after a cooling-off period rather than mid-panic."
faq:
  - q: "How long should a family office Investment Policy Statement be?"
    a: "Eight to fifteen crisp pages is ideal. An IPS too long gets buried in a drawer and ignored at Investment Committee meetings. Every page should state an enforceable rule, a numeric threshold, or a named decision owner."
  - q: "Should an IPS include the family's operating business?"
    a: "Yes, at least in the risk-correlation summary. If 60% of total family wealth sits in an Indian textile or auto-ancillary operating company, the liquid investment portfolio should avoid doubling down on the same sector, credit cycle, or domestic rupee exposure."
  - q: "How often should a family office update its IPS?"
    a: "Conduct an annual compliance check and refresh only when core life circumstances change — such as a major business exit, new liquidity commitments, residency shifts, or updated philanthropic pledges. Avoid rewriting targets just because one asset class rallied over the past 12 months."
  - q: "Who signs off on the Investment Policy Statement?"
    a: "The family principals (or settlors/council), the Investment Committee Chair, and the CIO or lead investment adviser should co-sign the IPS so external wealth managers, banks, and PMS/AIF teams work from one consistent mandate."
cta:
  heading: "Need a clean first draft of your family office IPS?"
  body: "Goldfib translates your asset list, cash-flow commitments, and risk preferences into a structured Investment Policy Statement draft ready for IC sign-off and adviser alignment."
  subject: "Family office IPS drafting brief"
sources:
  - title: "SEBI: Investor education and pooled vehicle framework"
    url: https://www.sebi.gov.in/
  - title: "Reserve Bank of India: Financial Stability and policy benchmarks"
    url: https://www.rbi.org.in/
---

Without an Investment Policy Statement (IPS), every private banker, startup friend, and AIF distributor sets your portfolio's strategy. One strong quarter pulls money into small-cap funds; one bad headline pushes cash back into overnight deposits; and three years later nobody can explain why the family owns eleven overlapping PMS accounts and seven illiquid angel cheques.

An IPS solves this quietly. It is the investment constitution that tells everyone — including yourself — what the portfolio is trying to achieve, what risks are banned, and what happens automatically when markets drop 25%.

## The six sections every IPS needs

Skip academic boilerplate. A practical Indian family office IPS fits on roughly ten pages and answers six concrete questions with real numbers.

| Section | Core Question Answered | Concrete Rule Example (Illustrative) |
|---|---|---|
| **1. Mission & Return Target** | What is the money for, net of tax and inflation? | Preserve purchasing power + deliver CPI + 4.5% post-tax annually over rolling 7-year cycles |
| **2. Liquidity & Cash-Flow Needs** | How much cash must leave the portfolio each year? | Fund 3% annual lifestyle/philanthropy draw + keep 24 months of commitments in liquid/arbitrage debt |
| **3. Strategic Asset Allocation** | Where does each rupee sit in normal markets? | Target weights + min/max tolerance bands (e.g., Domestic Equity 40% ± 7%) |
| **4. Concentration & Correlation Caps** | How much can go wrong in one bet? | Max 5% in any single listed stock; max 1.5% in any single startup; max 25% in one sector |
| **5. Prohibited & Restricted Actions** | What is strictly off-limits without unanimous IC vote? | No naked short options, no unhedged promoter-share pledges, no personal loans to friends |
| **6. Governance & Rebalancing** | Who approves exceptions and when do we rebalance? | Review quarterly; rebalance automatically if any asset class breaches ±5% band |

## Illustrative target allocation inside an IPS

On an illustrative ₹100 crore financial corpus (separate from the operating business), a balanced growth-oriented Indian family office might anchor its IPS strategic weights as follows before fine-tuning for individual tax brackets and cash needs.

```viz
type: donut
title: "Illustrative strategic asset allocation (₹100 Cr corpus)"
data:
  - ["Indian Listed Equity", 38]
  - ["Fixed Income & Treasury", 22]
  - ["Private Equity / VC / AIFs", 16]
  - ["Global Equities & Offshore", 14]
  - ["Real Assets / REITs / Gold", 10]
center: "₹100 Cr"
center_sub: "Illustrative IPS"
unit: " Cr"
decimals: 0
caption: "Illustrative baseline for a second-generation growth family with moderate drawdowns tolerance and 7+ year horizon. Actual weights depend on operating-business correlation."
```

Compare those bands against our deeper guide on [family office asset allocation in India](/blog/family-office-asset-allocation-india/). Notice that the IPS specifies **tolerance bands**, not rigid point weights. If Indian Listed Equity rallies from 38% to 46% — crossing a +7% upper band — the rulebook automatically directs trims back toward 38% rather than waiting for a committee member to predict the market top.

## Map risk limits visually for the family

Many principals glance past percentage volatility tables (`σ = 14%`), yet instantly grasp a simple visual mapping liquidity against capital-loss risk. Including a portfolio risk map in the IPS helps non-financial spouses and next-gen members understand why cash yields less than private equity — and why you cannot put emergency cash into five-year lock-up funds.

```viz
type: quadrant
title: "IPS sleeve map: liquidity vs. capital-loss tolerance"
x_label: "Illiquidity / lock-up horizon (low to high)"
y_label: "Acceptable drawdown / loss risk (low to high)"
quadrants:
  - "LIQUID GROWTH"
  - "PATIENT ALPHA"
  - "TREASURY SHIELD"
  - "YIELD & INCOME LOCK"
points:
  - {x: 0.14, y: 0.12, label: "Overnight & Liquid Funds", hl: true}
  - {x: 0.25, y: 0.22, label: "Arbitrage & G-Secs"}
  - {x: 0.35, y: 0.65, label: "Indian Listed Equity", hl: true}
  - {x: 0.30, y: 0.58, label: "Global Equity ETFs"}
  - {x: 0.68, y: 0.34, label: "Private Credit / REITs"}
  - {x: 0.85, y: 0.84, label: "Direct VC & Growth PE", hl: true}
  - {x: 0.80, y: 0.72, label: "Secondary PE Stakes"}
caption: "Illustrative positioning for IC discussion. Each quadrant carries distinct tax treatment and rebalancing cadence."
```

::: note Add a "Drawdown Playbook" Paragraph
Write one calm paragraph describing what the family office will do if Nifty 50 drops 25%: *“When broad Indian equity indices fall 20% from trailing 12-month highs, the IC convenes within 10 business days to review deploying up to 50% of the excess treasury reserve in three monthly tranches — never all at once, and never funded with margin debt.”* Reading those words in calm weather saves fortunes in panic weather.
:::

## Turn the IPS into a live quarterly check

An IPS only works if every quarterly meeting opens with a one-page **Policy Compliance Traffic Light**:

- **Green:** Asset class within tolerance band, single-stock cap respected, counterparty ratings intact.
- **Amber:** Within 1% of breaching a band, upcoming AIF capital call exceeding liquid bucket buffer, or manager underperforming benchmark for 4 straight quarters.
- **Red:** Hard breach requiring documented action, timeline, and owner inside the meeting minutes.

## Five mistakes that weaken a first IPS

Even well-intentioned families undermine their rulebook within twelve months through five avoidable habits:

- **Confusing gross returns with net wealth creation:** A 12% pre-tax return from a taxable debt structure can underperform a 9% equity-taxed or tax-deferred return. Always benchmark each sleeve after fees, taxes, and inflation.
- **Ignoring unfunded commitments:** Promising ₹15 crore to three AIFs feels manageable when only ₹3 crore is called in year one. Your IPS must count *total committed capital* against future liquidity buckets, not just paid-in value.
- **Leaving out manager hire-and-fire rules:** Spell out upfront why a PMS, mutual fund, or adviser gets placed on watch — such as process drift, key-person exit, or persistent three-year benchmark lag — rather than firing solely after one bad quarter.
- **Rewriting bands during euphoria:** If your target small-cap cap is 10%, resist lifting it to 20% after a 60% rally. Require a 90-day cooling-off period and formal IC rationale before altering strategic weights.
- **Omitting currency exposure:** Families sending children overseas or retiring abroad have natural USD/EUR liabilities. Match a share of the IPS directly to foreign-currency purchasing power rather than holding 100% INR assets by inertia.

Connect the IPS directly to your [cash and treasury ladder](/blog/family-office-cash-ladder-liquidity-buckets/), enforce every breach exception inside your [Investment Committee minutes template](/blog/investment-committee-minutes-template-family-office/), and revisit the lifestyle withdrawal rate annually using our guide on [separating concierge and investment budgets](/blog/family-office-concierge-vs-investment-budget/).

Finally, treat the IPS like a seatbelt — useless if you only fasten it after the skid begins. Sign version 1.0 this quarter even if it feels 80% complete, then sharpen the rules across your next two annual reviews.
