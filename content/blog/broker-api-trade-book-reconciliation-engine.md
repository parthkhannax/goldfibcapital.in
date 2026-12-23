---
slug: broker-api-trade-book-reconciliation-engine
title: "Reconciling Multi-Broker Trade Books, Contract Notes, and Clearing Files"
seo_title: "Multi-Broker Trade Book Reconciliation Engine Guide"
short: "Multi-broker trade book recon engine"
description: "How Indian prop desks, PMS, and AIFs reconcile multi-broker API trade books against official PDF contract notes and NCL/ICCL clearing files automatically."
cluster: automation
level: advanced
order: 37
date: '2026-12-23'
keywords: [trade book reconciliation engine python, multi broker reconciliation india, ncl iccl clearing file parser, contract note vs tradebook recon, stt gst brokerage check python, pms aif trade recon automation]
answer: "A multi-broker trade book reconciliation engine performs a daily three-way match between internal EMS/broker API executions, evening exchange-stamped PDF contract notes, and clearing corporation (NCL/ICCL) obligation files. Verifying execution quantities, VWAP fills, brokerage, STT, stamp duty, and exchange transaction fees catches dropped fills, duplicate API webhooks, and silent fee overcharges before T+1 settlement."
takeaways:
  - "Broker REST/WebSocket APIs report *order execution* snapshots; evening contract notes and clearing files remain the legal record of cost and settlement."
  - "Match trades on exchange `trade_number` (not internal broker `order_id`) to prevent duplicate ingestion across partial fills and reconnects."
  - "Independent statutory-charge calculators catch misconfigured brokerage plans, excess STT, or wrong state stamp-duty rates immediately."
  - "Quarantine any unmatched T+0 fill before overnight risk limits and shadow NAV jobs execute."
faq:
  - q: "Why aren't live broker API trade books sufficient on their own?"
    a: "Live WebSocket/REST APIs occasionally drop packets during volatile opening ticks, emit duplicate callbacks on reconnection, and omit final statutory levies (STT, stamp duty, SEBI turnover fee, GST, and clearing charges). Evening contract notes and exchange clearing files reconcile both fills and cash obligations authoritatively."
  - q: "How do partial fills complicate multi-broker matching?"
    a: "One 10,000-share parent order may execute across 14 exchange trades—while the broker's contract note aggregates them into a single weighted-average line per security and side. Your matcher must support both **trade-level matching** (via clearing CSV `trade_no`) and **bucketed VWAP matching** (`(date, isin, side, total_qty, vwap ± ₹0.01)`)."
  - q: "Which Indian statutory charges should the reconciliation engine recompute independently?"
    a: "Recompute Brokerage (per contracted bps or flat rate), Securities Transaction Tax (STT—distinct rates for delivery, intraday, futures, and options premium/exercise), Stamp Duty (buyer-side, segment-specific), Exchange Transaction Charges, SEBI Turnover Fee, and 18% GST on `(brokerage + exchange + SEBI charges)`."
  - q: "What is the acceptable cash variance on a single contract note?"
    a: "Due to statutory rounding (STT and stamp duty rounded to the nearest rupee per contract note), institutional desks enforce a tolerance of **₹1.00 to ₹2.00 per contract note**. Any larger discrepancy flags an unexpected fee or missed fill."
cta:
  heading: "Reconciling multiple brokers by hand every evening?"
  body: "Goldfib Capital builds automated multi-broker trade-recon engines linking Kite/Dhan/IBKR APIs, contract-note PDFs, clearing files, and shadow ledgers."
  subject: "Trade book recon engine enquiry"
sources:
  - title: "NSE Clearing Limited (NCL) — Settlement & Obligation Files"
    url: "https://www.nseclearing.in/"
  - title: "Indian Clearing Corporation Limited (ICCL)"
    url: "https://www.icclindia.com/"
  - title: "Python Documentation — csv & hashlib Modules"
    url: "https://docs.python.org/3/library/hashlib.html"
---

When a family office, quant prop desk, or PMS executes across three to five brokers—say Zerodha, ICICI Securities, Nuvama, and an offshore IBKR sleeve—**"what did we trade today?"** has three competing answers: live API logs, evening PDF contract notes, and clearing-corporation obligation files. If you only read one source, dropped webhooks, unbooked partial fills, or misconfigured brokerage tiers quietly corrupt positions and P&L.

If you are still building the PDF extractor for broker bills, start with our guide on [automated broker contract note parsing](/blog/automated-broker-contract-note-parser/). Here we wire all three sources into one automated **T+0 reconciliation engine**.

## Three-way trade reconciliation pipeline

Run this pipeline nightly around **19:30–21:00 IST**, after brokers dispatch digitally signed contract notes and NCL/ICCL publish final obligation reports—before shadow NAV finalisation.

```viz
type: flow
title: "Nightly three-way Indian trade & fee reconciliation workflow"
steps:
  - title: "1. Broker API / EMS Capture"
    sub: "Pull real-time fills via REST/WebSocket (order_id, exchange trade_no, qty, price, timestamp) into raw_api_fills using idempotent keys."
    tag: "15:35 IST"
  - title: "2. Contract Note Ingestion"
    sub: "Auto-fetch password-protected PDFs from ops inbox, unlock & extract line items plus STT, GST, stamp duty, brokerage, and SEBI fees."
    tag: "19:30 IST"
  - title: "3. Clearing File Import"
    sub: "Load custodian/NCL/ICCL trade & net-obligation CSVs (TM/CP code, ISIN, side, settled value) as the settlement ground truth."
    tag: "20:00 IST"
  - title: "4. Three-Way Match & Fee Audit"
    sub: "Match exact trade_no first, fall back to (ISIN, side, sum_qty, VWAP), and independently recompute statutory levies to catch overcharges."
    tag: "20:15 IST"
  - title: "5. Break Triage & Ledger Post"
    sub: "Auto-post matched clean batches to the double-entry shadow ledger; freeze & Slack-alert any unmatched fill or fee break > ₹2.00."
    tag: "20:30 IST"
caption: "Three-way reconciliation guarantees that internal API books, legal broker invoices, and clearing obligations agree before T+1 settlement."
```

## Two-tier matching logic in Python

Because APIs expose individual fills while contract notes frequently roll them up into one security-side summary line, implement **two matching tiers**: exact `trade_id` match first, followed by aggregated bucket matching per `(trade_date, broker, account, isin, side)`.

    def reconcile_trade_buckets(api_df, cn_df, price_tol=0.02, qty_tol=0):
        # Aggregate API fills to contract-note granularity when notes summarize partial fills
        api_agg = (
            api_df.assign(notional=lambda d: d["qty"] * d["price"])
            .groupby(["trade_date", "account_id", "isin", "side"], as_index=False)
            .agg(api_qty=("qty", "sum"), api_notional=("notional", "sum"))
            .assign(api_vwap=lambda d: d["api_notional"] / d["api_qty"])
        )
        merged = api_agg.merge(
            cn_df,
            on=["trade_date", "account_id", "isin", "side"],
            how="outer",
            indicator=True,
        )
        merged["qty_diff"] = merged["api_qty"].fillna(0) - merged["cn_qty"].fillna(0)
        merged["vwap_diff"] = (merged["api_vwap"].fillna(0) - merged["cn_vwap"].fillna(0)).abs()

        def classify(row):
            if row["_merge"] == "left_only": return "MISSING_IN_CN"
            if row["_merge"] == "right_only": return "UNBOOKED_API_FILL"
            if abs(row["qty_diff"]) > qty_tol: return "QTY_BREAK"
            if row["vwap_diff"] > price_tol: return "PRICE_BREAK"
            return "MATCHED"

        merged["status"] = merged.apply(classify, axis=1)
        return merged

```viz
type: stacked
title: "Illustrative: monthly recon break sources across a 4-broker Indian desk"
series: ["Exact / rounding auto-cleared", "Partial-fill rollup mismatch", "API dropped fill", "Statutory fee / brokerage drift"]
rows:
  - label: "Cash Equities"
    values: [91, 4, 2, 3]
  - label: "Index & Stock F&O"
    values: [82, 9, 4, 5]
  - label: "Block / Institutional"
    values: [95, 2, 0, 3]
unit: "%"
caption: "Illustrative share of trades/notes by reconciliation outcome. F&O experiences higher partial-fill rollup breaks due to multi-lot slicing."
```

## Common Indian statutory-charge audit traps

Don't blindly trust the fee footer on a broker contract note—even large brokers occasionally apply stale tariff tables after account renegotiations or budget-day tax changes. Recompute every charge programmatically from a **date-effective tariff table** (`valid_from`, `valid_to`).

| Statutory charge | Segment nuance to encode | Typical bug caught automatically |
|---|---|---|
| Brokerage | Flat ₹20/order vs bps cap on institutional mandates | Wrong bps tier applied after renegotiation |
| STT | Delivery (0.1% buy+sell) vs intraday/futures/options rates | Intraday trade accidentally tagged delivery or expired ITM option rate |
| Stamp Duty | Uniform buyer-side rates (segment-specific) | Duplicate legacy state stamp-duty charge |
| Exchange Turnover | NSE vs BSE cash and F&O slabs | Outdated exchange fee circular applied post-revision |
| GST (18%) | Calculated strictly on `brokerage + exchange + SEBI` | GST mistakenly charged on STT or stamp duty |

::: warn Deduplicate WebSocket reconnect storms carefully
During brief NSE/broker disconnects, streaming clients routinely re-deliver the last 5–10 fills. Enforcing `UNIQUE (exchange, trade_date, trade_number)` in PostgreSQL inside `raw_api_fills` rejects replays silently at the database layer before they ever skew positions or trigger false `MISSING_IN_CN` breaks.
:::

## Handling F&O expiries, physical delivery, and corporate actions

Cash equity trades settle smoothly under T+1—yet Indian equity **Futures & Options (F&O)** introduce three recurring reconciliation headaches on monthly expiry Thursdays. First, **daily futures mark-to-market (MTM)** creates cash debits and credits inside clearing obligations even when zero new trades occurred; book those strictly from the NCL/ICCL settlement file rather than trying to mimic them off last-traded ticks.

Second, **in-the-money (ITM) stock options** trigger compulsory physical share delivery alongside elevated STT rates calculated on intrinsic or notional value depending on recent SEBI/Budget circulars. Tag expiry exercise and assignment rows distinctly (`source_type = 'FO_EXERCISE'`) so downstream capital-gains FIFO lots pick up accurate cost bases. Third, handle **trade-busts, custodial DVP rejections, and UCC reallocations** cleanly via append-only reversing entries linked to the original trade ID—preserving a spotless audit trail for internal auditors and clearing-member queries.

## Alerting, SLA cut-offs, and ops dashboard design

Automating ingestion helps only if unresolved exceptions surface early enough to fix before the next morning's pre-open risk check at 09:00 IST. Structure your operations SLA into three crisp checkpoints: **20:30 IST** (confirm all broker contract notes arrived and unlocked cleanly—flag missing PDFs immediately), **21:00 IST** (complete three-way trade & statutory-charge recon; dispatch concise Slack summary showing `MATCHED`, `ROUNDING_OK`, and `BREAKS`), and **08:15 IST** (block automated strategy margin sizing for any account still carrying an unresolved quantity break).

Across a typical 4-broker family office or PMS executing 150–400 trades daily, this automated engine trims evening back-office reconciliation from roughly 90–120 manual minutes down to a 5-minute exception scan (illustrative operational saving), while catching subtle brokerage or stamp-duty overcharges the very evening they occur.

Once reconciled, post clean net cash and position legs straight into your [shadow NAV & cash reconciliation SQL schema](/blog/shadow-nav-reconciliation-sql-schema/), and extend foreign-currency fills through our [multi-currency INR/USD/AED ledger](/blog/multi-currency-inr-usd-aed-ledger-automation/).
