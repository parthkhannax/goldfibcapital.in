---
slug: aif-cat-1-2-3-taxation-pass-through-india
title: "AIF Category I, II and III Taxation in India: Pass-Through vs Fund-Level Tax"
seo_title: "AIF Cat 1, 2 & 3 Taxation India | Sec 224 Pass-Through Rules"
short: "AIF Cat I, II & III taxation guide"
description: "How AIF Category I, II and III funds are taxed under Section 224 of the Income-tax Act, 2025: pass-through status, loss rules, TDS and Form 64C."
cluster: investor-tax
level: advanced
order: 29
date: '2026-12-23'
keywords:
  - AIF Category 1 2 3 taxation India
  - section 224 income tax act 2025 AIF
  - section 115UB equivalent pass through AIF
  - AIF Category 3 fund level tax MMR
  - Form 64C Form 64D AIF investor tax
  - AIF loss pass through 12 months rule
answer: "Under Section 224 of the Income-tax Act, 2025 (replacing Section 115UB), Category I and II AIFs enjoy statutory tax pass-through: non-business income is taxed directly in investors' hands retaining its original character, while business income is taxed at the fund level. Category III AIFs lack pass-through and are taxed at the fund level, often at MMR."
takeaways:
  - "Statutory pass-through (Sec 224) covers Category I and II AIFs only—NOT Category III hedge/long-short strategies."
  - "Business income earned by a Cat I/II AIF is taxed at the fund level at 30% (+ surcharge/cess) for companies/firms or MMR for trusts, making subsequent distributions exempt to investors."
  - "Investors can claim pass-through capital losses from Cat I/II AIFs ONLY if they held those units for at least 12 months."
  - "Always reconcile Form 64C (annual investor income statement issued by the fund) against your ITR—and verify TDS withheld at 10% for residents."
faq:
  - q: "What replaced Section 115UB for AIF pass-through under the Income-tax Act, 2025?"
    a: "Section 224 of the Income-tax Act, 2025 carries forward the tax pass-through regime previously housed in Section 115UB of the 1961 Act. Category I and II AIFs remain transparent conduits for capital gains, interest, and dividends, while business income continues to be taxed at the fund level."
  - q: "Are distributions from a Category III AIF taxed again when I receive them?"
    a: "No—when a Category III AIF pays tax at the fund level (which is standard for indeterminate/discretionary trusts and business-income funds), net post-tax distributions received by unit-holders are generally exempt in the investor's hands, though investors see lower headline NAV compounding due to annual tax drag."
  - q: "Why does a Category II AIF deduct 10% TDS on my payout?"
    a: "Under statutory withholding rules for investment funds, Cat I and II AIFs generally withhold 10% TDS on income (other than exempt income) credited or paid to resident unit-holders, and rates-in-force / DTAA rates for non-resident investors. That credit shows up against your PAN via Form 26AS/AIS and offsets your final ITR liability."
  - q: "Can an investor set off a Category II AIF capital loss against personal stock market gains?"
    a: "Yes—provided the loss is NOT a business loss AND the investor has held the AIF units for at least 12 months. Losses incurred within the first 12 months of holding remain trapped at the fund level for the fund to carry forward against future fund income."
cta:
  heading: "Comparing post-tax returns across PMS, AIF Cat II/III and mutual funds?"
  body: "Goldfib models after-fee, after-tax IRRs across AIF Category I/II/III wrappers—including annual NAV tax drag, TDS cash flow, and surcharge caps—for family offices and HNIs. Not tax or investment advice."
  subject: "AIF wrapper tax-drag analysis"
sources:
  - title: "Income Tax Department — Income-tax Act, 2025 (Investment Funds)"
    url: "https://incometaxindia.gov.in"
  - title: "SEBI — Alternative Investment Funds (AIF) Regulations"
    url: "https://www.sebi.gov.in"
  - title: "Income Tax Department — Legacy Sec 115UB / Form 64C Reference"
    url: "https://incometaxindia.gov.in"
---

Indian HNIs committing ₹1 crore+ to **Alternative Investment Funds (AIFs)** often compare headline gross IRRs across PMS, Category II private credit, and Category III long-short funds without adjusting for **who pays the tax and when**. A 15% pre-tax strategy inside a Category III AIF can easily deliver less cash to an investor than a 12.5% strategy inside a mutual fund or pass-through Category II fund.

Under the **Income-tax Act, 2025** (effective 1 April 2026), statutory pass-through moved from Section 115UB to **Section 224**.

## AIF Category I, II and III taxation matrix (2026)

Tax treatment hinges on two things: SEBI registration category and whether the underlying profit is legally characterised as **capital gains** or **business income**.

| Parameter | Category I & II AIF (VC, PE, Private Credit, Real Estate) | Category III AIF (Long-Short, Hedge, Listed Quant) |
|---|---|---|
| **Legal pass-through?** | **Yes** — Sec 224, ITA 2025 (old Sec 115UB) | **No** statutory pass-through |
| **Capital gains (listed/unlisted)** | Passed to investor; keeps character (12.5% / 20% / slab) | Taxed at **fund level** (often 12.5%/20% + peak surcharge/cess) |
| **Interest & dividend income** | Passed to investor; taxed at **investor's slab** | Taxed at **fund level** (MMR up to 39%–42.74% if discretionary) |
| **Business income (e.g. F&O, high churn)** | Taxed at **fund level** (MMR if trust; 30%+ if firm/co.) | Taxed at **fund level** (MMR up to 39%–42.74%) |
| **Loss pass-through to investor?** | Yes (non-business losses, if units held **≥12m**) | **No** — losses stay trapped inside fund |
| **TDS on payouts (Resident)** | 10% on taxable income credited/paid | Generally none (already post-tax) |
| **Annual tax statement** | **Form 64C** (by fund) & **Form 64D** (to IT dept) | Usually NAV-adjusted; verify trust tax statement |
| **Re-taxation of distribution?** | Exempt if already taxed on accrual basis | Exempt once taxed at fund level |

```viz
type: stacked
title: "Illustrative tax drag on ₹1 Cr profit: Cat II private equity vs Cat III business income"
series: ["Investor Keeps", "Tax (Fund or Investor)"]
rows:
  - label: "Cat II PE (LTCG, 15% surch. cap)"
    values: [8505000, 1495000]
  - label: "Cat III Equity LTCG (fund MMR cap)*"
    values: [8505000, 1495000]
  - label: "Cat III Debt/F&O (39.0% MMR)"
    values: [6100000, 3900000]
  - label: "Cat III Debt/F&O (42.74% MMR)"
    values: [5725600, 4274400]
prefix: "₹"
label_width: 245
caption: "*Illustrative assuming 100% HNI surcharge band and no fees. Actual Cat III effective tax depends on determinate vs discretionary trust deed and character of gains—check each fund's PPM tax opinion."
```

## Worked example: gross IRR vs post-tax net return across wrappers

Suppose a family office commits ₹2 crore to two competing credit/absolute-return strategies, each generating **14% pre-tax, post-fee annual return** (₹28 lakh profit in Year 1), entirely taxed as ordinary income (debt coupon / active trading profits).

::: example Illustrative Year-1 comparison on ₹2 Cr commitment (₹28L profit, investor in 30% slab + 25% surcharge = 39% new regime)
- **Category II Private Credit AIF (pass-through, Sec 224):** Fund deducts 10% TDS (₹2.80L) and issues Form 64C showing ₹28L interest. Investor pays 39% total tax = **₹10.92L** (₹2.80L TDS already paid, ₹8.12L balance via advance tax). Net investor profit = **₹17.08L** (8.54% post-tax).
- **Category III Long-Short / Quant AIF (discretionary trust, business income):** Fund pays **39%–42.74% MMR** directly at fund level (**₹10.92L–₹11.97L**) out of NAV. Post-tax distribution is exempt to the investor, leaving **₹16.03L–₹17.08L** (8.02%–8.54% post-tax).
- **Critical twist — 15%-slab retired family member:** Inside the **Cat II pass-through**, that investor pays only **~15.6%** effective tax (**₹4.37L**), keeping **₹23.63L (11.82%)**. Inside the **Cat III discretionary trust**, they STILL suffer **39%–42.74% MMR** at the fund level—losing ₹6.5L–₹7.6L purely to wrapper mismatch!
:::

## How NRIs and foreign investors are taxed inside Indian AIFs

Non-resident investors participating in domestic Category I and II AIFs generally remain eligible for **Double Taxation Avoidance Agreement (DTAA)** benefits when submitting a valid **Tax Residency Certificate (TRC)**, **Form 10F**, and PAN—allowing the fund to withhold tax at treaty-capped rates on interest or dividends rather than punitive domestic maximum rates.

By contrast, when non-residents invest via **GIFT City (IFSC) Category III or inbound feeder vehicles**, different statutory exemptions apply (such as Section 10(4D) equivalents carried into the 2025 Act for specified fund income streams). Always verify whether the fund holds a clean legal opinion covering your exact residency jurisdiction.

## Five operational rules investors miss in Form 64C

Because Section 224 taxes pass-through income on an **accrual (earned) basis**—even if the fund retains cash for reinvestment or holds back distributions for expenses—cash flow and tax liability often diverge.

```viz
type: timeline
title: "Annual Cat I / II AIF tax reporting cycle"
events:
  - {when: "31 Mar", title: "Fund closes Tax Year 2026-27 books", sub: "Income is deemed credited to unit-holders even if zero cash was physically distributed."}
  - {when: "15 Jun", title: "Fund files Form 64D with IT Department", sub: "Discloses exact investor-wise breakup across STCG, LTCG, interest, dividends, and losses."}
  - {when: "30 Jun", title: "Investor receives Form 64C", sub: "Your official schedule detailing each head of income, exemption, TDS deducted, and net loss eligible for pass-through.", hl: true}
  - {when: "31 Jul / Oct", title: "Investor reports in ITR-2 / ITR-3", sub: "Must report line-by-line by income head—NOT as a single lump-sum figure—and match Form 26AS/AIS TDS."}
caption: "Waiting until late July to check Form 64C is risky; AIFs occasionally revise statements if portfolio-company audits close late."
```

1. **Phantom (accrued) tax liability.** If a private-credit Cat II AIF accrues ₹25 lakh of interest income in March but distributes only ₹15 lakh (holding ₹10 lakh as reserves/fees), you still owe slab tax on the full ₹25 lakh allocated in Form 64C. Keep liquidity buffers for advance tax instalments.
2. **12-month unit holding rule for losses.** Non-business losses earned by a Cat I/II AIF pass through *only* if you held the units for **at least 12 months** on the last day of the tax year. Early-year write-downs stay inside the fund.
3. **Management-fee deductibility.** Fund management fees and carry structures are notoriously disputed between "expense against investment income" vs "capitalised cost". Check whether your Form 64C reports **gross** income or **net-of-fee** income—and get CA confirmation before double-deducting fees.
4. **Determinate Category III trusts.** Some Cat III AIFs are structured as **determinate** trusts (see [private trust taxation rules](/blog/private-trust-taxation-determinate-discretionary-india/)) to try securing beneficiary-specific slabs, though active F&O/trading income still triggers fund-level MMR.
5. **Reconciling with AIS & legacy losses.** Always cross-check [AIS and Form 26AS](/blog/ais-form-26as-capital-gains-india/) so TDS deducted by the AIF matches your ITR, and apply [loss set-off rules](/blog/set-off-and-carry-forward-losses-india/) carefully against personal equities.

::: note Pre-investment due diligence question for every AIF pitch
Never compare an AIF's headline gross return directly to a mutual fund's NAV return. Ask the AMC for **three numbers in writing**: (a) historical tax-head split (LTCG vs STCG vs business vs interest), (b) effective tax-drag in basis points per year, and (c) exact Form 64C fee-deduction treatment.
:::

AIF taxation involves complex interplay between SEBI regulations, trust law, and CBDT circulars (especially for NRIs and offshore feeder funds). Always review the Private Placement Memorandum's tax section with an independent chartered accountant before signing a contribution agreement.
