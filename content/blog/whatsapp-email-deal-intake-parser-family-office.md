---
slug: whatsapp-email-deal-intake-parser-family-office
title: "WhatsApp and Email Deal-Intake Parser for Indian Family Offices"
seo_title: "WhatsApp & Email Deal-Intake Parser for FOs"
short: "Deal-intake parser for family offices"
description: "Turn messy WhatsApp forwards and email pitch-deck threads into structured CRM deal rows for Indian family offices and angel syndicates."
cluster: automation
level: beginner
order: 53
date: '2026-12-23'
keywords: [family office deal intake automation, WhatsApp pitch deck parser python, email deal flow parser VC India, startup CRM intake pipeline, investor teaser extraction LLM, angel syndicate deal tracker]
answer: "A WhatsApp and email deal-intake parser captures forwarded pitch decks, teasers, and intro blurbs via a dedicated inbox or approved webhook, hashes attachments to deduplicate repeat forwards, extracts structured deal fields (sector, round size, valuation ask, ARR, referrer), and creates a cleanly tagged draft card inside your CRM or Notion tracker for analyst triage."
takeaways:
  - "Create one dedicated deal-flow email address (`deals@...`) and approved forwarding habit before writing any parser code."
  - "Deduplicate deals aggressively by `(normalised_company_domain, founder_email, deck_sha256)`—hot startups arrive from four brokers in one week."
  - "Always record the **intro referrer** first; relationship attribution determines follow-up etiquette and co-investment tracking."
  - "Stage parsed deals in a `Needs Triage` inbox view rather than overwriting live pipeline statuses automatically."
faq:
  - q: "How do family offices legally capture WhatsApp deal forwards?"
    a: "Use an opt-in workflow: principals forward teasers to an official WhatsApp Business API intake number (or export a shared deal group periodically) with clear privacy disclosure. Never use grey-market session-scraping tools on personal phones containing confidential family messages."
  - q: "What fields should be extracted automatically from a pitch email or teaser PDF?"
    a: "Target 10 high-leverage fields: company name, website domain, sector, stage (Seed/Series A/Pre-IPO), revenue/ARR, EBITDA status, round size, valuation ask, headquarters, and intro referrer. Leave qualitative thesis notes blank for human judgement."
  - q: "How do you prevent confidential founder decks from leaking to public AI models?"
    a: "Route PDFs exclusively through zero-data-retention enterprise API tiers or self-hosted open-weight models inside your private cloud/VPC. Strip personal phone numbers when unnecessary and enforce strict folder permissions."
  - q: "What if the same startup sends an updated deck three months later?"
    a: "Match against the canonical company domain in your CRM. Instead of creating a duplicate card, attach the new PDF as `Deck v2`, log the delta in ARR and valuation ask, and alert the assigned associate."
cta:
  heading: "Drowning in scattered pitch decks across email and WhatsApp?"
  body: "Goldfib Capital builds private, deduplicated deal-intake pipelines feeding Notion, Airtable, Affinity, or HubSpot for Indian family offices."
  subject: "Deal-intake parser enquiry"
sources:
  - title: "Python Documentation — email.parser Package"
    url: "https://docs.python.org/3/library/email.parser.html"
  - title: "Python Documentation — hashlib Secure Hashing"
    url: "https://docs.python.org/3/library/hashlib.html"
  - title: "SEBI — AIF & Private Market Regulatory Framework"
    url: "https://www.sebi.gov.in/legal/master-circulars"
---

At most Indian family offices, half of incoming private-market deal flow never starts inside a clean web form. It arrives as a forwarded WhatsApp PDF from a banker, a terse Gmail intro (*"FYI — interesting D2C brand raising ₹25 Cr"*), or a DocSend link buried inside a CC chain. A **deal-intake parser** turns that inbox chaos into a searchable, deduplicated pipeline automatically.

## Funnel from noisy forwards to IC-ready deals

Structured intake stops good companies from vanishing inside chat scrollback while freeing principals from repetitive CRM typing. Even filtering out duplicate broker forwards saves hours every month across active angel and PE desks.

```viz
type: funnel
title: "Illustrative: monthly private deal-flow funnel at a mid-sized family office"
stages:
  - ["Raw forwards (email + WhatsApp)", 180, "Intros, teasers, broker blasts"]
  - ["Deduplicated unique startups", 124, "31% duplicate broker forwards"]
  - ["Parsed & enriched CRM cards", 112, "Mandate-tagged + referrer logged"]
  - ["Analyst first-screen calls", 28, "Fit with cheque size & sector"]
  - ["IC deep-dive memos", 6, "Data room & valuation review"]
unit: ""
caption: "Illustrative monthly volumes. Deduplicating repeat forwards and auto-tagging mandate fit filters out noise before analyst time is spent."
```

## Five-step automated intake workflow

Keep the pipeline intentionally simple so anyone on the family-office team can forward a message in two seconds without learning new software.

```viz
type: flow
title: "Privacy-safe deal-intake architecture for family offices"
steps:
  - title: "Unified intake dropbox"
    sub: "IMAP/Gmail alias (`deals@office.in`) plus opt-in WhatsApp Business forwarding webhook capture text blurbs and PDF/PPTX attachments."
    tag: "Ingestion"
  - title: "Hashing & entity deduplication"
    sub: "Hashes attachment bytes and extracts sender domain; checks CRM for existing company record or repeat broker forward."
    tag: "Dedup gate"
  - title: "Structured teaser extraction"
    sub: "Parses first 15 slides + email body via zero-retention LLM schema into JSON (stage, ARR, ask, margin, referrer, geography)."
    tag: "Extraction"
  - title: "Mandate-fit scoring tag"
    sub: "Deterministic rule check flags alignment against office cheque size (e.g. ₹2–15 Cr), sector exclusions, and geography."
    tag: "Rule engine"
  - title: "Draft CRM card & digest"
    sub: "Creates `Needs Triage` row in Notion/Airtable/HubSpot with PDF link and sends one clean Slack summary per unique deal."
    tag: "Review"
caption: "Principals never lose a referral trail, and associates start every morning reviewing a ranked table instead of three crowded inboxes."
```

| Extracted CRM field | Typical source | Fallback if missing | Why principals care |
|---|---|---|---|
| `company_name` & `domain` | Deck cover / email signature | Flag `MANUAL_NAME` | Core dedup key across brokers |
| `referrer_name` | Forwarded-message header / text | Sender email address | Preserves warm-intro attribution |
| `round_size_inr_cr` | Email blurb or "The Ask" slide | `null` (never guess) | Instant cheque-size mandate filter |
| `valuation_ask_cr` | Teaser financial slide | `null` (`Unpriced`) | Sanity check vs sector comps |
| `revenue_arr_latest` | Traction slide (annualised) | Most recent FY figure | Tracks YoY traction on v2 decks |
| `confidential_tier` | Keyword check (`NDA`, `Blind`) | Default `INTERNAL_ONLY` | Controls cloud/local LLM routing |

## Standard-library Python email & attachment parser

Connecting to an IMAP inbox or parsing raw `.eml` exports needs zero heavyweight frameworks to get started. Hash every PDF immediately so repeat forwards from multiple advisors collapse into one timeline entry showing *every* referrer who sent the deal.

    import email, hashlib
    from email import policy

    def extract_deal_envelope(raw_eml_bytes: bytes) -> dict:
        msg = email.message_from_bytes(raw_eml_bytes, policy=policy.default)
        body_part = msg.get_body(preferencelist=("plain", "html"))
        attachments = []
        for part in msg.iter_attachments():
            fname = part.get_filename() or "attachment.bin"
            data = part.get_payload(decode=True) or b""
            if fname.lower().endswith((".pdf", ".pptx")):
                attachments.append({
                    "filename": fname,
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "size_kb": len(data) // 1024,
                })
        return {
            "subject": msg.get("Subject", "").strip(),
            "sender": msg.get("From", ""),
            "date": msg.get("Date", ""),
            "body_preview": (body_part.get_content() if body_part else "")[:1500],
            "attachments": attachments,
        }

::: note Protect founder confidentiality automatically
Blind teasers and signed-NDA deals should never hit consumer chat apps. Route sensitive intake PDFs exclusively through zero-retention enterprise APIs—or keep everything on-premise using [local open-weight LLMs for confidential deal rooms](/blog/local-open-weight-llms-confidential-deal-rooms/).
:::

## Connecting intake to relationship CRM enrichment

Once clean draft cards land in your tracker, run automated background enrichment via [investor CRM enrichment automation](/blog/investor-crm-enrichment-automation-python/) to verify founder LinkedIn roles, MCA/CIN corporate status, and prior co-investors, and pair scanned pitch teasers with our [PDF OCR pipeline](/blog/pdf-ocr-scanned-annual-reports-pipeline/).
