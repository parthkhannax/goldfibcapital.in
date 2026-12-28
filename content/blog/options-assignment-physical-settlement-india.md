---
slug: options-assignment-physical-settlement-india
title: "Physical Settlement of Indian Stock Options: Delivery Margins and ITM Traps"
seo_title: "Physical Settlement of Stock Options in India: ITM Traps"
short: "Physical Settlement & ITM Traps"
description: "Guide to physical settlement of NSE stock options: E-4 delivery margin escalation, 0.15% ITM exercise STT, short-delivery auctions, and square-off rules."
cluster: options-fno
level: intermediate
order: 12
date: '2026-12-23'
keywords:
  - physical settlement stock options india
  - nse delivery margin escalation e-4
  - itm option exercise stt 2026
  - short delivery penalty fno india
  - stock option expiry trap nse
  - physical delivery cash requirement
answer: "All single-stock futures and in-the-money stock options on NSE and BSE settle physically—meaning contracts convert into mandatory share delivery or cash payment for the full F&O lot at monthly expiry (last Tuesday). Starting four sessions before expiry, clearing corporations impose escalating delivery margins, while exercised ITM options attract 0.15% STT on intrinsic value effective 1 April 2026."
takeaways:
  - "Unlike cash-settled Nifty or Sensex index options, every ITM single-stock option held through expiry triggers full-value equity share delivery (often ₹6–₹10 lakh+ per lot)."
  - "NSE Clearing escalates physical delivery margin progressively starting from E-4 (four trading days before expiry) up to 100% of contract obligation—or brokers force-square off positions early."
  - "Effective 1 April 2026, exercised ITM options incur 0.15% STT on intrinsic value; deep ITM options closed in the secondary market avoid accidental exercise surprises."
  - "Failing to deliver shares owed on a short call or long put triggers exchange short-delivery auction penalties that can far exceed the option's original value."
faq:
  - q: "Do Nifty 50 or Sensex options have physical settlement?"
    a: "No. Index options and index futures on NSE (Nifty, Bank Nifty, FinNifty) and BSE (Sensex) are strictly cash-settled. Physical settlement applies solely to single-stock futures and options."
  - q: "When do physical delivery margins start rising before monthly expiry?"
    a: "NSE Clearing begins ramping up delivery margin for ITM stock options starting on E-4 (four trading days prior to the last-Tuesday monthly expiry), rising incrementally each session toward expiry day. Many brokers enforce even tighter square-off cutoffs on expiry afternoon."
  - q: "What happens if I hold a ₹1-ITM long stock call into expiry without enough cash?"
    a: "Because exercising a long call obligates you to buy the full lot of shares at the strike price, brokers require 100% purchase funds beforehand. Without funds, brokers normally square off the position before close—or liquidate shares afterward with penalty fees and potential 0.15% intrinsic-value STT if exercised."
  - q: "Does NSE allow 'Do Not Exercise' instructions for barely ITM stock options?"
    a: "No. NSE abolished discretionary exercise exemptions for standard retail/institutional stock options—meaning any contract expiring even ₹0.05 in-the-money goes automatically into physical settlement unless squared off prior to market close."
cta:
  heading: "Managing multi-stock F&O books into monthly expiry week?"
  body: "Goldfib Capital builds automated expiry-week trackers flagging ITM proximity, E-4 delivery-margin jumps, pin-risk alerts, and corporate-action adjustments."
  subject: "Physical settlement & expiry ops enquiry"
sources:
  - title: "NSE India — Physical Settlement Framework for Equity Derivatives"
    url: "https://www.nseindia.com/"
  - title: "NSE Clearing — Delivery Margin & Settlement Guarantee Mechanics"
    url: "https://www.nseclearing.in/"
  - title: "Zerodha Support — Physical Settlement Policy & Delivery Margins"
    url: "https://support.zerodha.com/"
---

Since India transitioned all single-stock derivatives to **mandatory physical settlement**, holding a stock option into expiry week stopped being a harmless cash-difference bet. A single contract finishing **₹0.50 in-the-money** on the month's **last Tuesday** transforms into an obligation to buy or deliver **hundreds of thousands of rupees worth of actual shares**. *Educational only; not investment advice. All prices, margins, and rupee figures below are illustrative.*

## What Physical Settlement Requires for Each Option Leg

On expiry close, every **in-the-money (ITM)** NSE stock option converts automatically into an equity cash-segment trade at its strike price:

| ITM Option Position at Expiry | Mandatory Physical Obligation | What You Must Hold Before Close |
| --- | --- | --- |
| **Long Call (`CE`)** | **Buy** full lot of shares @ Strike | 100% cash value (`Strike × Lot Size`) |
| **Short Call (`CE`)** | **Deliver** full lot of shares @ Strike | Full demat share lot (unpledged & free) |
| **Long Put (`PE`)** | **Deliver** full lot of shares @ Strike | Full demat share lot (unpledged & free) |
| **Short Put (`PE`)** | **Buy** full lot of shares @ Strike | 100% cash value (`Strike × Lot Size`) |

Notice the crucial symmetry: **even option buyers** face full delivery obligations if they forget to close an ITM option before the closing bell! **Close-to-ATM (CTM)** options—options hovering near the strike price during expiry afternoon—create intense uncertainty because a 0.2% final-minute tick flips a worthless option straight into a ₹7 lakh delivery obligation.

## The E-4 Delivery Margin Escalation Timeline

Clearing corporations do not wait until Tuesday at 3:30 PM to demand full funding. **NSE Clearing** progressively replaces standard SPAN + Exposure margin with steep **physical delivery margins** across the final week—detailed alongside [2026 F&O settlement & expiry rules](/blog/nse-bse-t1-t0-settlement-fno-expiry-rules-2026/).

```viz
type: timeline
title: "Illustrative NSE single-stock expiry-week physical delivery margin timeline"
events:
  - when: "E-4 (Thu)"
    title: "Delivery Margin Phase Begins"
    sub: "Clearing corporation initiates incremental delivery margin (typically 10–25% of VaR/ELM escalating upward) on ITM & near-ITM options."
    hl: true
  - when: "E-3 to E-2"
    title: "Rapid Margin Ramp & Broker Warnings"
    sub: "Delivery margins climb sharply each session (approaching 40–50%+); pledged collateral may need conversion to free cash or unpledged shares."
  - when: "E-1 (Mon)"
    title: "Pre-Expiry Cash & Demat Check"
    sub: "Institutional desks square off unwanted stock legs, roll covered calls/CSPs to next month, or pre-position exact demat holdings."
    hl: true
  - when: "E-Day (Tue)"
    title: "Mandatory Cutoff & Closing Settlement"
    sub: "Brokers often auto-square off unfunded ITM positions 1–2 hours before close. Remaining ITM legs enter compulsory T+1 physical settlement."
    hl: true
  - when: "E+1 (Wed)"
    title: "Pay-in / Pay-out & Short-Delivery Risk"
    sub: "Shares and cash settle via clearing corporation. Missing shares trigger exchange auction penalties plus brokerage charges."
caption: "Exact delivery margin percentages depend on stock VaR + ELM + Adhoc margins set by NSE Clearing and individual broker risk policies."
source: "NSE Clearing physical settlement framework (illustrative schedule)."
```

## Illustrative Cash Jump and 2026 STT Exercise Trap

Consider an illustrative NSE stock trading at **₹1,020** (lot size **500 shares**, notional **₹5.10 lakh**) where a trader owns one **₹1,000 CE** expiring today. Instead of holding ₹10,000 of option value, expiry forces a **₹5,00,000** equity purchase!

```viz
type: columns
title: "Illustrative required funding spike vs option premium value (₹ lakhs, 500-share lot)"
prefix: "₹"
unit: "L"
decimals: 2
highlight: ["Full Physical Obligation", "Broker E-1 Margin Req."]
data:
  - ["Option Premium Value", 0.12]
  - ["Normal SPAN Margin", 1.05]
  - ["Broker E-1 Margin Req.", 2.60]
  - ["Full Physical Obligation", 5.00]
caption: "Even though the long call costs only ₹12,000 in remaining value, holding it into expiry demands ₹5.00 lakh in actual equity settlement funds."
source: "Illustrative comparison for a ₹1,000 ITM single-stock call option (500-share lot)."
```

::: warn Trap: Effective 1 Apr 2026 STT on Exercised ITM Options (0.15%)
When an ITM option expires exercised, statutory **STT jumps to 0.15% of intrinsic value**—not just the small premium difference you expected! On deeply ITM stock options, intrinsic-value STT plus physical delivery brokerage (`0.1%–0.25%` at many brokers) can dwarf closing the option in the secondary market minutes before expiry bell. Check our full [2026 STT & trading cost breakdown](/blog/stt-stamp-duty-gst-trading-cost-india-2026/).
:::

## Operational Checklist to Never Get Caught in Physical Delivery

Institutional desks enforce zero-surprise expiry governance across every single-stock derivative position—whether running [covered calls](/blog/covered-call-strategy-indian-equities-tax/), [cash-secured puts](/blog/cash-secured-put-stock-options-india/), or hedged spreads:

- **Exit or roll by E-2 / E-1 unless delivery is intentional**: Avoid waiting until Tuesday afternoon when bid-ask spreads widen and broker RMS desks run forced liquidation batches.
- **Unpledge delivery shares early**: Shares pledged as collateral for F&O margin are **not** automatically available for physical delivery pay-in—submit unpledging instructions at least 1–2 sessions ahead!
- **Watch broken spreads ("pin risk")**: If you hold a vertical call spread (`Long ₹1,000 CE / Short ₹1,050 CE`) and the stock closes at **₹1,049**, your long leg delivers shares into demat while your short leg expires worthless—leaving you holding unhedged stock risk overnight!
- **Track F&O ban status before expiry week**: Rolling becomes restricted to position-reducing orders only if the underlying crosses **95% MWPL** ([F&O ban rules](/blog/fno-ban-list-mwpl-95-percent-rules/)).

## Short-Delivery Auctions, Closing-Price Drift, and Spread Pin Risk

Even experienced derivatives traders underestimate what happens inside the **final 30 minutes of last-Tuesday expiry** on single stocks. Option settlement uses the underlying equity's **weighted average closing price (last 30 minutes VWAP)**—not the single last-traded tick flashing on your screen at 3:29 PM! A stock oscillating right near your ₹1,000 strike can finish at ₹1,000.60 on VWAP even while your terminal briefly shows ₹999.80, silently pushing an option you assumed expired worthless straight into **compulsory physical settlement**.

Two knock-on settlement hazards hit institutional and retail desks hardest:

- **Short-delivery auction penalties**: If you finish expiry obligated to deliver shares on a short ITM call (or long ITM put) without holding free, unpledged shares inside your demat account on pay-in day (`E+1`), NSE Clearing buys the missing shares on your behalf through an **exchange auction market**—often at steep penalty mark-ups plus up to 20% price-band risk if the stock rallies the following morning.
- **Asymmetric tax & brokerage shock**: Delivery settlements attract higher cash-equity brokerage tariffs, stamp duty, demat DP charges, **and** statutory **0.15% STT on exercised ITM intrinsic value** (eff. 1 Apr 2026) where applicable. Closing any unwanted ITM or close-to-ATM stock option manually before **1:30–2:30 PM on expiry Tuesday** almost always saves both capital and operational headaches.

In single-stock options, **the cheapest trade is often the early exit**—treating E-4 as your firm operational alarm clock rather than racing broker auto-square-off algorithms on expiry afternoon.

Institutional operations desks also keep a simple **expiry-week blotter** listing every stock derivative sorted by absolute distance from strike (e.g., within ±3% of spot = Red Alert). Reviewing that sheet every morning from E-4 onward lets portfolio managers pre-fund cash obligations, trigger unpledging requests smoothly on T-2, and roll active overlays into the next monthly cycle before expiry-day bid-ask spreads widen and RMS desks execute forced liquidation batches at punitive prices.

Respecting physical settlement turns stock-option expiry from a margin-call emergency into a clean, predictable monthly operational routine.
