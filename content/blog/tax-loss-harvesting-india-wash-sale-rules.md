---
slug: tax-loss-harvesting-india-wash-sale-rules
title: "Tax-Loss Harvesting in India: Rules, Set-Off Math & Wash-Sale Risk"
seo_title: "Tax-Loss Harvesting India: Set-Off & Wash-Sale Rules"
short: "Tax-loss harvesting & wash-sale rules"
description: "How tax-loss harvesting works under Section 111 of the Income-tax Act, 2025: STCL vs LTCL pairing, 8-year carry forward, and why India has no fixed 30-day wash-sale rule."
cluster: investor-tax
level: beginner
order: 39
date: '2026-12-23'
keywords:
  - tax loss harvesting India 2026
  - wash sale rule India stocks
  - Section 111 capital loss Income-tax Act 2025
  - STCL vs LTCL set off rules
  - March 31 tax harvesting checklist
  - bonus stripping dividend stripping India
answer: "Tax-loss harvesting lowers your annual tax bill by selling underwater investments before 31 March to offset realised capital gains. Under Section 111 of the Income-tax Act, 2025 (old Section 74), short-term capital losses offset both STCG and LTCG, while long-term capital losses offset only LTCG—and unused losses carry forward up to 8 tax years if the ITR is filed on time."
takeaways:
  - "Unlike the US 30-day wash-sale rule, India has no bright-line statutory waiting period for listed equity rebuys—but sham/round-trip trades risk anti-avoidance scrutiny."
  - "Always pair short-term losses against 20% STCG (or 30%+ slab gains) first rather than wasting them on 12.5% LTCG or the ₹1.25L exempt bucket."
  - "Unadjusted capital losses carry forward for up to 8 subsequent tax years only if you file your original ITR on or before the statutory due date."
  - "Do not forget STT, brokerage, GST, and bid-ask slippage—small harvests can cost more in friction than the tax saved."
faq:
  - q: "Does India have a 30-day wash-sale rule like the United States?"
    a: "No. Neither the Income-tax Act, 1961 nor the Income-tax Act, 2025 prescribes a rigid 30-day waiting period after selling a stock at a loss. However, General Anti-Avoidance Rules (GAAR) for large schemes and specific dividend/bonus stripping provisions can disallow artificial losses designed purely for tax avoidance with zero market risk."
  - q: "Can a long-term capital loss (LTCL) offset a short-term capital gain (STCG)?"
    a: "No. Under Section 108 and Section 111 of the Income-tax Act, 2025 (old Sections 70 and 74), a long-term capital loss can be set off only against long-term capital gains. A short-term capital loss is more versatile: it can offset both short-term and long-term capital gains."
  - q: "Should I harvest a ₹1 lakh loss if I already have only ₹1.2 lakh of LTCG?"
    a: "Usually no. Under Section 198, the first ₹1.25 lakh of listed equity LTCG is already exempt from tax each year. Harvesting a loss inside that year absorbs the gain *before* the exemption applies, wasting both your loss and that year's free exemption headroom."
  - q: "What happens if I file my ITR late after incurring capital losses?"
    a: "Filing your original return after the statutory due date under Section 263 (old Section 139(1)) permanently forfeits your right to carry forward current-year capital losses to future tax years. Only house-property losses historically retained belated-return carry-forward relief."
cta:
  heading: "Running a pre-March 31 tax-loss harvest across multiple brokers?"
  body: "Goldfib models lot-level FIFO impact, friction drag, and STCL/LTCL pairing scenarios for your chartered accountant to review before year-end. This guide is educational and not tax advice."
  subject: "Pre-March 31 tax-loss harvest audit"
sources:
  - title: "Income Tax Department — Set-off & Carry Forward of Losses"
    url: "https://incometaxindia.gov.in"
  - title: "Income Tax Department — Income-tax Act, 2025 Return Filing"
    url: "https://incometaxindia.gov.in"
  - title: "National Stock Exchange of India — STT & Settlement Cycle"
    url: "https://www.nseindia.com"
---

Realised losses are an economic asset inside a taxable brokerage account. Executed thoughtfully before **31 March**, **tax-loss harvesting** converts paper drawdowns into immediate tax savings under **Sections 108 and 111 of the Income-tax Act, 2025** (succeeding old Sections 70 and 74)—freeing cash without abandoning long-term asset allocation.

## The golden pairing rules: STCL vs LTCL

Not every harvested rupee carries equal tax value. Indian law treats short-term and long-term capital losses asymmetrically, meaning order of execution matters enormously when balancing a mixed portfolio of stocks, equity funds, debt instruments, and unlisted shares.

| Loss Type (2025 Act) | Offset Against STCG (20% / Slab) | Offset Against LTCG (12.5%) | Offset Against Salary / Business | Carry-Forward Limit |
|---|---|---|---|---|
| **Short-Term Capital Loss (STCL)** | **Yes** (highest priority) | Yes | No | **8 tax years** |
| **Long-Term Capital Loss (LTCL)** | No | **Yes** | No | **8 tax years** |
| **Crypto / VDA Loss (Sec 194)** | No | No | No | **0 years (expires)** |
| **Intraday Equity (Speculative)** | No (speculative only) | No | No | **4 tax years** |

*Rule of thumb:* Every ₹1 lakh of STCL paired against 20% listed STCG saves **₹20,800** (with 4% cess) or up to **₹23,920** at the peak 15% surcharge cap. Pairing that exact same loss against 12.5% LTCG saves only **₹13,000** (with 4% cess).

```viz
type: waterfall
title: "Illustrative tax-loss harvest on ₹4L realised STCG (no surcharge)"
steps:
  - ["Gross STCG Tax (20%)", 80000]
  - ["Harvest ₹2.5L STCL (−20%)", -50000]
  - ["STT, Brokerage & Impact", 2200]
  - ["4% Cess Impact (Net)", -2000]
  - ["=Net Cash Outflow", 30200]
prefix: "₹"
caption: "Illustrative only (assumes ₹5L notional sold & rebought at ~0.44% round-trip cost including STT, stamp duty, GST, and spread). Net tax + friction drops by ₹53,000."
```

## Does India have a wash-sale rule?

Investors who read US personal finance blogs often ask whether they must stay out of a stock for 30 days after harvesting a loss. **India has no fixed 30-day statutory wash-sale rule** for ordinary listed shares. You can legally sell an underwater stock on the exchange and buy a replacement—or re-enter after settlement—so long as the trade carries genuine market execution and risk.

Still, prudence matters. Never execute synchronized circular trades between family accounts on the same second or price (which violate SEBI's manipulative-trade regulations and risk tax disallowance as sham transactions). Waiting at least **1–3 trading sessions**—or rotating into an ETF or peer stock with a similar factor exposure—cleanly separates market exposure from tax-driven execution.

```viz
type: quadrant
title: "When to harvest vs hold: tax benefit vs friction & risk"
x_label: "Tax Rate Shielded (12.5% LTCG → 30%+ Slab)"
y_label: "Net Benefit After Round-Trip Friction"
quadrants: ["LOW PRIORITY", "HARVEST FIRST", "SKIP / FRICTION TRAP", "MONITOR SIZE"]
points:
  - {label: "STCL vs 30% Unlisted STCG", x: 0.88, y: 0.88, hl: true}
  - {label: "STCL vs 20% Listed STCG", x: 0.65, y: 0.78, hl: true}
  - {label: "LTCL vs 12.5% LTCG (>₹1.25L)", x: 0.42, y: 0.56}
  - {label: "Micro loss (<₹5,000) high spread", x: 0.28, y: 0.16}
  - {label: "Loss vs ₹1.25L exempt LTCG", x: 0.12, y: 0.10}
  - {label: "Dividend / Bonus stripping", x: 0.72, y: 0.18}
caption: "Prioritise short-term losses against high-rate slab or 20% STCG gains. Skip harvests that merely erase your free ₹1.25L annual LTCG exemption."
```

## Watch-outs: Bonus stripping, FIFO, and the ₹1.25L trap

Three statutory rules routinely surprise DIY investors during March harvesting sprints. Check every line against your demat-level lot history before pressing sell:

::: example Illustrative ₹1.25 lakh exemption trap
Suppose you realise **₹1,20,000** in listed equity LTCG and decide to harvest **₹1,20,000** in LTCL on a laggard fund. Net LTCG drops to ₹0—saving **₹0** in tax because the ₹1.25 lakh gain was already tax-free under Section 198! Worse, you permanently burned ₹1,20,000 of loss basis that could have saved **₹15,000+** in a future high-gain year.
:::

1. **FIFO applies per demat account:** Selling shares from a demat account removes your **oldest purchased lots first**—even if your latest purchase sits at a loss. If you want to isolate newer underwater lots while keeping older compounding lots untouched, consult your broker/CA about lot management rules or separate holdings beforehand.
2. **Bonus & dividend stripping bars:** Special anti-abuse rules (see [bonus stripping and dividend stripping rules](/blog/bonus-stripping-dividend-stripping-india-rules/)) disallow losses engineered by buying units/shares within **3 months prior** to a record date and selling within **9 months after**.
3. **Zero margin for late ITR filing:** To lock in 8-year carry-forward status, submit your original return before the statutory deadline under Section 263 (old Section 139(1)). Read our full breakdown in [set-off and carry-forward of losses](/blog/set-off-and-carry-forward-losses-india/) and double-check [equity LTCG and STCG tax rules](/blog/equity-ltcg-stcg-tax-rules-india-2026/).

::: warn Crypto / VDA losses cannot be harvested
Unlike equities or mutual funds, losses on crypto and Virtual Digital Assets cannot be offset against anything or carried forward. See [crypto and VDA taxation in India](/blog/crypto-vda-taxation-india-30-percent-tds/) for details.
:::

Tax rates, STT charges, and anti-avoidance thresholds can change via Finance Acts. Always confirm exact loss-lot workings and AIS reconciliation with a practising chartered accountant before 31 March.
