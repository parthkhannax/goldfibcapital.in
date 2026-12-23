---
slug: shadow-nav-reconciliation-sql-schema
title: "Designing a Shadow NAV and Cash Reconciliation SQL Schema for PMS and AIF Desks"
seo_title: "Shadow NAV & Cash Reconciliation SQL Schema Guide"
short: "Shadow NAV & cash recon SQL schema"
description: "Production PostgreSQL schema design for PMS and AIF shadow NAV accounting: double-entry journals, lot-level cost basis, corporate accruals, and break logs."
cluster: automation
level: advanced
order: 34
date: '2026-12-23'
keywords: [shadow nav sql schema postgresql, fund accounting database schema, pms aif cash reconciliation sql, double entry ledger postgresql, custodian break reconciliation schema, high water mark database design]
answer: "A shadow NAV and cash reconciliation SQL schema uses an immutable double-entry ledger, explicit numeric precision (`NUMERIC(20,6)`), bitemporal timestamps (`effective_date` vs `recorded_at`), and investor-series capital tables. Storing raw custodian statements alongside internal accruals enables reproducible historical NAV strikes and line-by-line automated break isolation down to ₹0.01 per unit."
takeaways:
  - "Never store balances as mutable `UPDATE` columns; derive positions, cash, and NAV deterministically from append-only double-entry journal lines."
  - "Use PostgreSQL `NUMERIC(20,6)` (never `FLOAT` or `DOUBLE PRECISION`) for quantities, unit NAVs, FX rates, and rupee accruals."
  - "Bitemporal keys (`effective_date` and `posted_at`) let you reproduce yesterday's exact NAV even after back-dated corporate actions or audit adjustments."
  - "Separate custodian/administrator imports into staging tables so three-way cash, unit, and valuation breaks remain auditable permanently."
faq:
  - q: "Why should a fund accounting database be append-only instead of updating holdings rows?"
    a: "If you overwrite a holdings row when a dividend adjustment or back-dated trade arrives, you lose the ability to prove what NAV was published on T-1 during a SEBI inspection or investor query. Append-only reversal-and-repost journal entries preserve complete lineage and make every historical NAV reproducible."
  - q: "How do you enforce double-entry balancing directly in PostgreSQL?"
    a: "Group related debit and credit legs under a shared `journal_id` inside a `journal_entries` table, enforce signed `amount_inr` (positive = debit, negative = credit) or explicit `dr_cr` columns, and verify `SUM(signed_amount) = 0` per `journal_id` using a deferred constraint trigger before transaction commit."
  - q: "What causes the majority of daily shadow-versus-administrator breaks in India?"
    a: "Most daily breaks stem from T+1 trade settlement timing versus trade-date accounting, F&O mark-to-market clearing cash debits, TDS withholding on dividend receivables, and valuation method mismatches on thinly traded corporate bonds or unlisted equity rounds."
  - q: "How does this SQL schema handle multi-class AIF performance fees?"
    a: "Track investor subscriptions in a `capital_lots` table linked to `unit_class_id`, storing individual allotment date, hurdle baseline, and high-water mark (HWM) per series or equalization lot so carry accrues accurately across heterogeneous fee schedules."
cta:
  heading: "Need a rock-solid shadow accounting database?"
  body: "Goldfib Capital architects PostgreSQL shadow NAV schemas, automated custodian break engines, and audit-grade fund ops pipelines for Indian PMS and AIF desks."
  subject: "Shadow NAV SQL schema enquiry"
sources:
  - title: "PostgreSQL Documentation — Arbitrary Precision Numeric Types"
    url: "https://www.postgresql.org/docs/current/datatype-numeric.html"
  - title: "PostgreSQL Documentation — Constraint Triggers & Deferrable Checks"
    url: "https://www.postgresql.org/docs/current/sql-createtrigger.html"
  - title: "SEBI — Alternative Investment Funds Regulations & Reporting"
    url: "https://www.sebi.gov.in/"
---

Spreadsheets handle a ₹5 crore personal account; they collapse silently inside a multi-strategy **PMS or Category 3 AIF** running daily subscriptions, F&O mark-to-market settlements, dividend accruals, and series-wise high-water marks. For operational context on *why* desks run parallel books, read our overview on [designing a shadow NAV engine for Indian AIFs](/blog/shadow-nav-and-accounting-system/). Here, we focus squarely on the **PostgreSQL data model** that makes it mathematically airtight.

## Core tables and double-entry relationships

An institutional shadow ledger separates **reference masters**, **immutable accounting journals**, **external admin imports**, and **reconciliation break logs**. Nothing is ever deleted or silently edited; corrections enter as explicit reversing entries.

```viz
type: flow
title: "Data flow across the shadow NAV PostgreSQL schema"
steps:
  - title: "Event Sources & Staging"
    sub: "Broker trades, NSE/BSE EOD prices, corporate action feeds, and custodian CSVs load untouched into raw staging tables with batch hashes."
    tag: "Staging"
  - title: "Double-Entry Journal Engine"
    sub: "Trades, STT/GST charges, MTM cash flows, dividend accruals, and TER provisions post balanced DR/CR legs inside journal_lines."
    tag: "Core GL"
  - title: "Valuation & Series Snapshot"
    sub: "Materialised views combine latest positions, closing prices, and class-wise HWM hurdle watermarks into nav_strikes (4–6 decimals)."
    tag: "NAV"
  - title: "Three-Way Admin Recon"
    sub: "Outer-join internal shadow positions, cash balances, and unit NAV against administrator drafts to isolate breaks > ₹0.01/unit."
    tag: "Recon"
  - title: "Exception Resolution & Sign-Off"
    sub: "Every break receives a root_cause_code, owner, adjusting journal link (if internal), and immutable sign-off timestamp."
    tag: "Audit"
caption: "Clean separation between raw external imports, immutable general ledger legs, and computed reconciliation breaks eliminates silent overwrites."
```

## Minimal production PostgreSQL DDL

Notice three deliberate choices in the snippet below: `NUMERIC` everywhere, explicit `effective_date` vs `recorded_at` bitemporal columns, and strict foreign keys anchoring every ledger leg to an instrument or cash account.

    CREATE TABLE ledger_accounts (
      account_id    UUID PRIMARY KEY,
      fund_id       UUID NOT NULL,
      account_code  TEXT NOT NULL,          -- e.g., 'CASH_CUSTODIAN', 'EQ_POSITION', 'DIV_RECV'
      account_type  TEXT CHECK (account_type IN ('ASSET','LIABILITY','EQUITY','INCOME','EXPENSE')),
      currency      CHAR(3) NOT NULL DEFAULT 'INR',
      UNIQUE (fund_id, account_code)
    );

    CREATE TABLE journal_headers (
      journal_id      UUID PRIMARY KEY,
      fund_id         UUID NOT NULL,
      effective_date  DATE NOT NULL,        -- Trade / accrual / valuation date
      recorded_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
      source_type     TEXT NOT NULL,        -- 'TRADE','MTM','DIVIDEND','FEE_ACCRUAL','REVERSAL'
      source_ref      TEXT NOT NULL,        -- External contract note or filing ID
      reverses_id     UUID REFERENCES journal_headers(journal_id),
      UNIQUE (fund_id, source_type, source_ref)
    );

    CREATE TABLE journal_lines (
      line_id         BIGSERIAL PRIMARY KEY,
      journal_id      UUID NOT NULL REFERENCES journal_headers(journal_id),
      account_id      UUID NOT NULL REFERENCES ledger_accounts(account_id),
      isin            CHAR(12),             -- NULL for pure cash/expense lines
      quantity        NUMERIC(20,6) DEFAULT 0,
      amount_base     NUMERIC(20,4) NOT NULL, -- Signed: DR +, CR - (base INR)
      memo            TEXT
    );

    CREATE INDEX idx_jlines_isin_acct ON journal_lines (account_id, isin);

For strict accounting integrity, attach a `DEFERRABLE INITIALLY DEFERRED` constraint trigger on `journal_lines` verifying `SUM(amount_base) = 0` per `journal_id` at transaction commit. An unbalanced trade or accrual literally cannot persist.

## Break classification taxonomy and tolerances

Your daily reconciliation query compares `shadow_snapshot` against `admin_statement_staging` on **cash balance**, **ISIN share quantity**, **market value**, and **NAV per unit**.

| Break category | Join key | Hard tolerance | Typical Indian root cause |
|---|---|---|---|
| Quantity / Position break | `(fund_id, as_of_date, isin)` | `0.0000` shares | Unbooked split/bonus, pending T+1 payout, trade rejection |
| Cash balance break | `(fund_id, as_of_date, bank_acct)` | `₹1.00` | F&O MTM settlement cut-off, bank sweep interest, STT rounding |
| Security valuation break | `(fund_id, as_of_date, isin)` | `₹0.05` price / `1 bp` | NSE close vs VWAP mismatch, unlisted/debt FIMMDA matrix lag |
| Accrual / Liability break | `(fund_id, as_of_date, fee_code)` | `₹100` (or `0.5 bps` NAV) | Act/365 vs Act/366 day-count convention, TDS on dividend |
| Unit NAV headline break | `(fund_id, class_id, as_of_date)` | `₹0.01` per unit | Aggregate effect of any break above |

```viz
type: donut
title: "Illustrative: daily reconciliation breaks resolved automatically vs escalated"
center: "84%"
center_sub: "auto-explained"
data:
  - ["T+1 settlement timing lag", 36]
  - ["Rounding / day-count rules", 24]
  - ["TDS / dividend timing", 15]
  - ["Derivative MTM cut-off", 9]
  - ["Genuine break (escalated)", 16]
caption: "Illustrative breakdown of reconciliation variances once rule-based classifiers tag known timing differences, leaving only genuine discrepancies for fund controllers."
```

::: warn Never net opposite breaks to claim "zero variance"
A `+₹4.2 lakh` dividend accrual omission paired with a `-₹4.2 lakh` bond valuation error yields a spotless headline NAV difference—and two broken records underneath. Always evaluate reconciliation tolerances **at the individual ISIN and ledger-account grain** before allowing aggregate NAV sign-off.
:::

## Supporting investor-series HWM and performance fees

Beyond position and cash reconciliation, Indian Category 3 AIFs require accurate **investor-series fee accounting**. Avoid stuffing performance-fee state into mutable columns on an `investors` table. Instead, introduce a `capital_lots` table storing `(lot_id, investor_id, unit_class_id, subscription_date, units_issued, cost_nav, hwm_nav, hurdle_rate_bps)` alongside a `fee_accrual_snapshots` table computed nightly.

On each valuation date, compute gross GAV per unit class, deduct daily pro-rata management fees, trustee fees, custody retainers, and audit provisions to reach pre-carry NAV, and then measure excess return above each lot's compounded hurdle baseline and peak HWM. If NAV dips below the HWM, performance-fee accrual reverses cleanly down to zero—never negative—keeping both the general ledger and administrator comparison crystal clear during volatile drawdown months.

## Reconciliation query pattern and operational locking

Generate daily variance reports using a `FULL OUTER JOIN` between your shadow position snapshot and the imported administrator statement—never a `LEFT JOIN`, which silently hides phantom securities or unbooked corporate-action credits present only on the custodian's side. Persist every break row inside `recon_breaks` with `detected_date`, `severity`, `variance_amount`, `root_cause_code`, `resolution_journal_id`, and `signed_off_by`.

Enforce a database-level lock table (`nav_period_locks`) marking each finalised `as_of_date` as `CLOSED` once zero unresolved breaks exceed tolerance. After closing, triggers reject accidental insertions carrying back-dated `effective_date <= last_closed_date`—forcing late audit adjustments cleanly onto today's open period as explicit prior-period adjustment entries with full narrative transparency.

Extend this core INR schema to offshore GIFT City or USD/AED mandates using our [multi-currency ledger & FX mark-to-market design](/blog/multi-currency-inr-usd-aed-ledger-automation/), and feed trade legs cleanly from the [multi-broker trade book reconciliation engine](/blog/broker-api-trade-book-reconciliation-engine/).
