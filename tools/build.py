#!/usr/bin/env python3
"""Build the Goldfib Capital blog.

    python3 tools/build.py

Reads content/blog/*.md (YAML front matter + Markdown, with ```viz blocks for
charts) and writes blog/<slug>/index.html, blog/index.html, sitemap.xml,
feed.xml and llms.txt. Commit the generated files: GitHub Pages serves them as-is.
"""
import datetime as dt
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

import markdown
import yaml

sys.path.insert(0, str(Path(__file__).parent))
import thumbs  # noqa: E402
import viz  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "blog"
SITE = "https://goldfibcapital.in"
EMAIL = "partners@goldfibcapital.in"
FOUNDER = {"@type": "Person", "name": "Parth Khanna", "jobTitle": "Founder", "url": f"{SITE}/about/",
           "description": "Founder of Goldfib Capital; Head of Product & Research at Proflex Finance; CFA Level III candidate.",
           "knowsAbout": ["Indian equity research", "Family office governance", "DRHP forensic analysis", "Financial automation", "SEBI regulations"],
           "sameAs": ["https://www.linkedin.com/in/parthkhanna1/", "https://parthkhannax.github.io/"]}
ORG_SAME_AS = ["https://www.linkedin.com/in/parthkhanna1/", "https://parthkhannax.github.io/"]
AUTHOR = {"@type": "Organization", "name": "Goldfib Capital Research", "url": f"{SITE}/about/", "founder": FOUNDER}
CALL = "https://cal.com/parth-khanna-1/30min"

CLUSTERS = {
    "family-office": ("Family Office Playbook",
                      "How Indian family offices organise research, governance, trusts, succession, offshore structures and direct deals."),
    "funds-aif": ("PMS, AIF, SIF & REITs",
                  "Institutional due diligence on SEBI-regulated pooled vehicles: AIFs, Specialized Investment Funds, PMS, LVFs, REITs and InvITs."),
    "deal-playbooks": ("Private Equity, M&A & Credit",
                       "Term sheets, cap tables, shareholder agreements, QoE diligence, distressed debt, venture debt and buyout execution in India."),
    "research": ("Institutional Research, Decoded",
                 "How buy-side-quality equity research and forensic accounting on Indian companies are actually built: standards, ratios, Ind AS and valuation."),
    "sectors": ("India Sector Playbooks",
                "Unit economics, KPIs, valuation multiples and forensic red flags across major Indian listed sectors."),
    "ipo": ("IPO & Pre-IPO Intelligence",
            "Forensic DRHP analysis, SEBI mainboard and SME listing rules, equity capital markets mechanics and teardowns of Indian listings."),
    "options-fno": ("Derivatives, Options & Quant",
                    "Options pricing, Greeks, volatility structures, margin optimization, systematic backtests and SEBI retail algo rules for India."),
    "automation": ("Research Automation",
                   "Where software, XBRL parsers, RAG pipelines and AI take the grunt work out of research, and where analyst judgement still has to do the job."),
    "investor-tax": ("Investor Tax & Accounts",
                     "Capital gains under the Income-tax Act, 2025, buybacks, ESOPs, trusts, NRIs, DTAA, AIS and demat mechanics for Indian investors."),
    "markets": ("Markets & Macro, Explained",
                "RBI policy, GDP, inflation, fixed income, credit cycles, index flows and rupee dynamics with Indian data."),
    "macro-global": ("Global Markets & Cross-Border",
                     "US equities, UCITS ETFs, global central banks, commodities, sovereign flows, UAE/Singapore hubs and cross-border portfolio risk."),
    "talent": ("The Student Research Model",
               "Why student-led desks work, how quality is controlled, training curricula and the skills that make an analyst useful on day one."),
}

CLUSTER_FAQS = {
    "family-office": [
        ("How do Indian family offices structure their investment research?", "Most Indian single-family offices combine a lean internal investment committee with outsourced research desks and automated data pipelines rather than hiring a full multi-analyst team upfront."),
        ("Can an Indian family office invest overseas legally?", "Yes. Resident family members can invest overseas via the RBI Liberalised Remittance Scheme (LRS, up to USD 250,000 per FY per individual) or through eligible Overseas Direct Investment (ODI) and GIFT City Family Investment Fund (FIF) structures, subject to FEMA rules."),
    ],
    "funds-aif": [
        ("What is the difference between PMS, AIF, and SIF in India?", "PMS offers individual demat-level portfolios with a ₹50 lakh minimum, AIFs are pooled private vehicles (generally ₹1 crore minimum, ₹25 crore for LVFs), and Specialized Investment Funds (SIFs) are mutual-fund-structured active/long-short strategies with a ₹10 lakh PAN-level minimum."),
        ("What are the key SEBI updates affecting pooled vehicles in 2026?", "Key changes include the Portfolio Managers Regulations, 2026 (effective 1 April 2027), the reduced ₹25 crore minimum for Large Value Funds (LVFs), the AIF Co-Investment Scheme (CIV) framework, and the ₹10 lakh SM REIT structure for rent-yielding real estate."),
    ],
    "research": [
        ("What makes equity research institutional-grade in India?", "Institutional research relies on primary NSE/BSE filings, restated financials, Ind AS footnote checks, cash-flow conversion audits, variant perception against consensus, and transparent valuation sensitivity tables rather than news summaries."),
        ("Which accounting checks catch most Indian equity blow-ups?", "Cash conversion cycle deterioration, rising related-party receivables, promoter pledging, aggressive capitalization of expenses into CWIP, auditor qualifications in CARO notes, and repeated divergence between consolidated and standalone numbers."),
    ],
    "sectors": [
        ("Why do standard P/E multiples fail across Indian sectors?", "Banks and NBFCs are valued on P/B and RoE, insurers on P/EV and VNB margin, hospitals on EV/EBITDA and ARPOB, power/infra on EV/EBITDA or regulated equity DCF, and SaaS/digital firms on unit economics and EV/Sales or EV/GP."),
        ("How should analysts compare companies within an Indian sector?", "Track 3–5 sector-specific operating KPIs over a full cycle (5–10 years), normalize for cyclical margins or raw-material spreads, and benchmark cash conversion alongside accounting quality."),
    ],
    "ipo": [
        ("What changed in SEBI SME IPO regulations in December 2026?", "SEBI approved tighter eligibility requiring ₹3 crore average EBITDA over three years (or 75% QIB book-building), a dedicated OFS framework with 1-year holding, revised lock-ins, ₹1 lakh minimum applications, 500 minimum allottees, and single-share secondary trading lots."),
        ("What should investors check first in an Indian DRHP?", "Start with the Capital Structure, Offer for Sale vs fresh issue split, Related Party Transactions, Contingent Liabilities and Litigation, Restated Cash Flows from Operations versus PAT, and the Basis for Offer Price section."),
    ],
    "automation": [
        ("Which equity research tasks should be automated first?", "Filing ingestion (NSE/BSE XBRL and PDFs), table extraction, contract-note parsing, corporate action adjustments, pledge/bulk-deal monitoring, and recurring shadow NAV reconciliations deliver the highest accuracy and time gains."),
        ("Where must human analysts stay in the loop?", "Management integrity judgement, evaluating competitive moats, stress-testing terminal assumptions, resolving ambiguous footnote disclosures, and approving final investment memos require human verification."),
    ],
    "investor-tax": [
        ("Which law governs Indian capital gains tax from April 2026?", "The Income-tax Act, 2025 took effect on 1 April 2026. Listed equity STCG (≤12 months) is taxed at 20%, equity LTCG (>12 months) at 12.5% above ₹1.25 lakh per FY, and unlisted shares/property (>24 months) at 12.5% without indexation."),
        ("How are share buybacks taxed in India in 2026?", "Share buyback proceeds are taxed as capital gains in shareholders' hands (consideration minus acquisition cost), while additional promoter-level anti-arbitrage taxes apply to corporate and non-corporate promoters."),
    ],
    "markets": [
        ("What is the RBI policy repo rate as of December 2026?", "Following its December 2026 MPC meeting, the RBI raised the policy repo rate by 50 bps to 6.00% (SDF 5.75%, MSF and Bank Rate 6.25%) under a calibrated tightening stance."),
        ("What equity settlement cycles operate on NSE and BSE?", "T+1 is the standard mandatory settlement cycle for Indian cash equities, alongside an optional same-day T+0 settlement cycle covering top stocks by market capitalisation."),
    ],
    "talent": [
        ("How can a student-led equity research desk maintain institutional quality?", "Use standardized memo templates, mandatory primary-source citations, peer fact-checking, automated model audit linters, and senior reviewer sign-off before any output reaches an investment committee."),
        ("What skills make an Indian equity analyst productive on day one?", "Fluency in reading Indian Annual Reports and DRHPs (Ind AS), building clean three-statement models, pulling NSE/BSE disclosures accurately, writing direct plain-English memos, and basic Python/SQL for filing automation."),
    ],
    "options-fno": [
        ("What changed under SEBI's retail algo trading framework in April 2026?", "Enforced from 1 April 2026, automated API orders require static IPv4 whitelisting, daily 2FA login, and Market Price Protection. Strategies firing above 10 orders per second require formal exchange registration and a unique Algo ID."),
        ("What are the current STT rates on Indian equity futures and options?", "Effective 1 April 2026, STT on equity futures sales is 0.05%, options sales are 0.15% of premium, and exercised in-the-money options carry 0.15% on intrinsic value."),
    ],
    "macro-global": [
        ("Why do Indian investors use Irish-domiciled UCITS ETFs for US stocks?", "Non-resident aliens face US estate tax exposure up to 40% on US-situs assets above $60,000, with no US-India estate tax treaty. Irish-domiciled UCITS ETFs wrap US equities in a non-US corporate issuer, avoiding US-situs estate tax exposure."),
        ("What is the status of Indian government bonds in global bond indices?", "India reached its 10% weight cap in J.P. Morgan's GBI-EM Global Diversified index by March 2025 and joined Bloomberg's EM Local Currency Government index at 10% weight from January 2025. Consultations for the broader Bloomberg Global Aggregate index continue."),
    ],
    "deal-playbooks": [
        ("What documents matter most in an Indian private equity or VC deal?", "Review the binding or non-binding Term Sheet, Shareholders' Agreement (SHA), Share Subscription Agreement (SSA), disclosure letter, cap table (fully diluted), and Quality of Earnings (QoE) financial diligence report before signing."),
        ("What is a Quality of Earnings (QoE) adjustment?", "QoE analysis normalizes reported EBITDA for non-recurring income, promoter personal expenses, aggressive revenue recognition, unbooked liabilities, and working-capital timing to establish sustainable cash earnings for deal pricing."),
    ],
}

LEVELS = {"beginner": "Beginner", "intermediate": "Intermediate", "advanced": "Advanced"}
SCRIPTS = '<script src="/assets/cal.js?v=2" defer></script>\n<script src="/assets/site.js?v=2" defer></script>\n<script src="/assets/leads.js?v=1" defer></script>\n<script src="/assets/mail.js?v=hs3" defer></script>\n<script src="/assets/walkthrough.js?v=hs3" defer></script>\n'
WT_URL = "/blog/walkthrough/"
CTA_TEXT = "Get your personalised research report"
HI_TEXT = "Say hi to Goldfib Capital"
CTA_BTN = f'<a class="btn" href="{WT_URL}" data-walkthrough-open>{CTA_TEXT} →</a>'

esc = html.escape


def level(a):
    lv = a.get("level", "intermediate")
    return f'<span class="level level-{lv}">{LEVELS[lv]}</span>'


def load(path):
    raw = path.read_text()
    _, fm, body = raw.split("---", 2)
    meta = yaml.safe_load(fm)
    meta["body"] = body
    meta["date"] = str(meta["date"])
    return meta


def render_body(md):
    blocks = []

    def take(m):
        blocks.append(viz.render(yaml.safe_load(m.group(1))))
        return f"\n\nVIZBLOCK{len(blocks) - 1}\n\n"

    md = re.sub(r"^```viz\n(.*?)^```\s*$", take, md, flags=re.S | re.M)
    md = re.sub(r"^:::\s*(\w+)\s*(.*?)\n(.*?)^:::\s*$",
                lambda m: f'<div class="callout {m.group(1)}" markdown="1">\n'
                          + (f'<div class="callout-title">{esc(m.group(2))}</div>\n' if m.group(2) else "")
                          + f"\n{m.group(3)}\n</div>",
                md, flags=re.S | re.M)
    out = markdown.markdown(md, extensions=["tables", "toc", "md_in_html", "attr_list", "sane_lists", "smarty"])
    out = re.sub(r"<p>VIZBLOCK(\d+)</p>", lambda m: blocks[int(m.group(1))], out)
    out = out.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return out


def mailto(subject, body=""):
    q = f"subject={quote(subject)}"
    if body:
        q += f"&body={quote(body)}"
    return f"mailto:{EMAIL}?{q}"


def cta_box(a, end=False):
    c = a.get("cta", {})
    head = c.get("heading", "Want this done for your portfolio?")
    text = c.get("body", "Goldfib builds institutional-grade research and automation for family offices and investment teams at a fraction of the cost of an in-house desk.")
    subj = c.get("subject", f"Research enquiry: {a['title']}")
    body = f"Hi Goldfib team,\n\nI read \"{a['title']}\" and would like to talk about:\n\n- \n\nName / organisation:\n"
    cls = "cta cta-end" if end else "cta"
    return (f'<aside class="{cls}"><span class="eyebrow">{"Work with Goldfib" if end else "Talk to us"}</span>'
            f'<h3>{esc(head)}</h3><p>{esc(text)}</p>'
            f'<div class="cta-row">{CTA_BTN}<a class="btn ghost" href="{CALL}" data-cal-open="article-{"end" if end else "mid"}">Book a 30-minute call →</a><a class="cta-mail" href="{esc(mailto(subj, body))}">or send an enquiry</a>'
            f'<span class="cta-note">A real person replies within one working day. No sales sequence.</span></div></aside>')


NAV = ('<header class="nav"><div class="accent-bar"></div><div class="nav-inner"><a class="brand" href="/"><img src="/assets/logo-light.svg" alt="" width="30" height="30">Goldfib <span>Capital</span></a>'
       '<ul class="nav-links"><li><a href="/#what">What we do</a></li><li><a href="/#process">Process</a></li><li><a href="/blog/">Research</a></li></ul>'
       f'<a class="btn nav-cta" href="{WT_URL}" data-walkthrough-open><span class="long">{CTA_TEXT}</span><span class="short">Get your free report</span> →</a>'
       '<button class="nav-toggle" aria-label="Menu" aria-expanded="false">&#9776;</button></div></header>')

FOOT = ('<footer><div class="container"><div class="foot"><a class="brand" href="/"><img src="/assets/logo.svg" alt="" width="30" height="30">Goldfib <span>Capital</span></a>'
        f'<nav><a href="/#what">What we do</a><a href="/blog/">Research</a><a href="/feed.xml">RSS</a><a href="/contact/">Contact</a></nav><span>© 2026 Goldfib Capital</span></div>'
        '<p class="disclaimer"><b>Disclaimer:</b> Goldfib Capital provides information and insights for educational purposes only. We are not registered with SEBI as an investment advisor, research analyst, portfolio manager, or any other regulated entity. Nothing here is investment advice or a recommendation to buy, sell or hold any financial instrument. Figures marked illustrative are worked examples, not forecasts. Regulations and tax rules change; verify current rules with the regulator or a qualified professional before acting.</p>'
        '</div></footer>')


def head(title, desc, url, extra="", og_type="article"):
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Goldfib Capital">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Goldfib Capital Research" href="/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;0,900;1,400;1,700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/article.css?v=hs4">
<script type="text/javascript">
    (function(c,l,a,r,i,t,y){{
        c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    }})(window, document, "clarity", "script", "x1wdvvovcj");
</script>
<script type="text/javascript" id="hs-script-loader" async defer src="//js-na2.hs-scripts.com/247824830.js"></script>
{extra}</head>"""


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>\n'


def human_date(d):
    return dt.date.fromisoformat(d).strftime("%-d %b %Y")


def build_article(a, all_articles):
    url = f"{SITE}/blog/{a['slug']}/"
    hub_url = f"{SITE}/blog/topic/{a['cluster']}/"
    body = render_body(a["body"])
    chart_count = body.count('<figure class="viz')
    a["charts"] = chart_count
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    a["words"] = words
    a["minutes"] = max(4, round(words / 220))
    h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)

    # mid-article CTA: explicit marker, else before the middle H2
    if "<p>CTA</p>" in body:
        body = body.replace("<p>CTA</p>", cta_box(a), 1)
    elif len(h2s) >= 3:
        mid = h2s[len(h2s) // 2][0]
        body = body.replace(f'<h2 id="{mid}">', cta_box(a) + f'<h2 id="{mid}">', 1)

    toc = "".join(f'<li><a href="#{i}"><span>{n:02d}</span>{re.sub("<[^>]+>", "", t)}</a></li>' for n, (i, t) in enumerate(h2s, 1))
    faq_html = "".join(f'<details><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>' for f in a.get("faq", []))
    takeaways = "".join(f"<li>{esc(t)}</li>" for t in a.get("takeaways", []))
    sources = "".join(f'<li><a href="{esc(x["url"])}" target="_blank" rel="noopener">{esc(x["title"])}</a></li>' for x in a.get("sources", []))
    cname = CLUSTERS[a["cluster"]][0]

    same = [x for x in all_articles if x["cluster"] == a["cluster"] and x["slug"] != a["slug"]]
    same.sort(key=lambda x: (not x.get("pillar"), x["title"]))
    others = [x for x in all_articles if x["cluster"] != a["cluster"] and x.get("pillar")]
    related = (same[:3] + others)[:5]
    rel_html = "".join(f'<a class="rel" href="/blog/{r["slug"]}/"><span class="eyebrow">{esc(CLUSTERS[r["cluster"]][0])}</span>'
                       f'<b>{esc(r["title"])}</b><span class="muted">{esc(r["description"][:110])}…</span></a>' for r in related)

    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"],
         "datePublished": a["date"], "dateModified": a.get("updated", a["date"]),
         "author": AUTHOR, "editor": FOUNDER,
         "publisher": {"@type": "Organization", "name": "Goldfib Capital", "url": f"{SITE}/", "sameAs": ORG_SAME_AS,
                       "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/logo.svg"}},
         "mainEntityOfPage": url, "image": f"{SITE}/assets/img/og.png",
         **({"citation": [x["url"] for x in a["sources"]]} if a.get("sources") else {}),
         "keywords": ", ".join(a.get("keywords", [])), "articleSection": cname,
         "about": a.get("keywords", [])[:4], "inLanguage": "en-IN", "wordCount": words,
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer", ".takeaways"]},
         "isPartOf": {"@type": "CollectionPage", "name": f"{cname} — Goldfib Capital Research", "url": hub_url}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Research", "item": f"{SITE}/blog/"},
            {"@type": "ListItem", "position": 3, "name": cname, "item": hub_url},
            {"@type": "ListItem", "position": 4, "name": a["title"], "item": url}]},
    ]
    if a.get("faq"):
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in a["faq"]]})

    widgets = '<script src="/assets/widgets.js" defer></script>\n' if "data-widget=" in body else ""
    extra_meta = (f'<meta property="article:published_time" content="{a["date"]}">\n'
                  f'<meta property="article:modified_time" content="{a.get("updated", a["date"])}">\n'
                  f'<meta property="article:section" content="{esc(cname)}">\n')
    page = head(a.get("seo_title", a["title"]), a["description"], url,
                extra="".join(ld(s) for s in schema) + extra_meta + widgets + SCRIPTS)
    chart_meta = f'<span>{chart_count} {"chart" if chart_count == 1 else "charts"}</span>' if chart_count else ""
    page += f"""
<body>
<div class="progress" id="progress"></div>
{NAV}
<main>
<header class="art-head"><div class="container narrow">
  <nav class="crumbs" aria-label="breadcrumb"><a href="/">Goldfib</a><span>/</span><a href="/blog/">Research</a><span>/</span><a href="/blog/topic/{a['cluster']}/">{esc(cname)}</a></nav>
  <div class="meta-row">{level(a)}<a class="tag" href="/blog/topic/{a['cluster']}/">{esc(cname)}</a>{'<span class="tag ghost">Pillar guide</span>' if a.get('pillar') else ''}<span>{a['minutes']} min read</span>{chart_meta}<span>{'Updated ' + human_date(a['updated']) if a.get('updated') else human_date(a['date'])}</span></div>
  <h1>{esc(a['title'])}</h1>
  <p class="dek">{esc(a.get('dek', a['description']))}</p>
  <div class="byline"><span>By <a href="/about/"><b>Goldfib Capital Research</b></a></span><span class="sep">·</span><span>Reviewed by <a href="/about/">Parth Khanna</a>, Founder</span><span class="sep">·</span><span>Published <time datetime="{a['date']}">{human_date(a['date'])}</time></span>{'<span class="sep">·</span><span>Updated <time datetime="' + a['updated'] + '">' + human_date(a['updated']) + '</time></span>' if a.get('updated') and a['updated'] != a['date'] else ''}</div>
  <div class="answer"><span class="eyebrow">Short answer</span><p>{esc(a['answer'])}</p></div>
</div></header>
<div class="container layout">
  <aside class="toc"><div class="toc-inner"><p class="eyebrow">Contents</p><ol>{toc}</ol>
  <a class="btn ghost small" href="{CALL}" data-cal-open="toc">Book a 30-min call →</a>
  <a class="btn ghost small" href="{esc(mailto(a.get('cta', {}).get('subject', 'Research enquiry: ' + a['title'])))}">{HI_TEXT} →</a>
  <a class="toc-wt" href="{WT_URL}" data-walkthrough-open><span class="eyebrow">&#9733; 5-step walkthrough</span>{CTA_TEXT} →</a></div></aside>
  <article class="prose">
    {f'<div class="takeaways"><p class="eyebrow">Key takeaways</p><ul>{takeaways}</ul></div>' if takeaways else ''}
    {body}
    {f'<section class="faq" id="faq"><h2>Frequently asked questions</h2>{faq_html}</section>' if faq_html else ''}
    {f'<section class="sources" id="sources"><h2>Sources &amp; references</h2><ul>{sources}</ul></section>' if sources else ''}
    {cta_box(a, end=True)}
    <section class="related"><h2>Keep reading in {esc(cname)}</h2><p class="rel-hub-link"><a href="/blog/topic/{a['cluster']}/">Browse the complete {esc(cname)} hub →</a></p><div class="rel-grid">{rel_html}</div></section>
  </article>
</div>
</main>
{FOOT}
</body>
</html>
"""
    out = ROOT / "blog" / a["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)
    return words


def build_index(arts):
    url = f"{SITE}/blog/"
    present = [k for k in CLUSTERS if any(x["cluster"] == k for x in arts)]
    total_charts = sum(x.get("charts", 0) for x in arts)
    latest_date = max(x.get("updated", x["date"]) for x in arts)

    def card(x, n, cls="card"):
        k = x["cluster"]
        words = " ".join([x["title"], x["description"], x.get("short", ""), CLUSTERS[k][0], " ".join(x.get("keywords", []) or [])])
        lv_rank = ["beginner", "intermediate", "advanced"].index(x.get("level", "intermediate"))
        ch = x.get("charts", 0)
        ch_span = f"<span>{ch} charts</span>" if ch else ""
        return (f'<a class="{cls}" href="/blog/{x["slug"]}/" data-cluster="{k}" data-level="{x.get("level", "intermediate")}" '
                f'data-lv-rank="{lv_rank}" data-date="{x.get("updated", x["date"])}" data-words="{x.get("words", 0)}" '
                f'data-title="{esc(x["title"].lower())}" data-pillar="{1 if x.get("pillar") else 0}" data-search="{esc(words.lower())}">'
                f'<div class="thumb">{thumbs.thumb(x["slug"], f"{cls[0]}{n}")}</div>'
                f'<div class="card-body"><span class="eyebrow">{esc(CLUSTERS[k][0])}</span><h3>{esc(x["title"])}</h3>'
                + ('' if cls == "start" else f'<p>{esc(x["description"])}</p><span class="card-meta">{level(x)}<span>{x["minutes"]} min read</span>{ch_span}</span>')
                + '</div></a>')

    hub_cards = "".join(
        f'<a class="hub-card" href="/blog/topic/{k}/">'
        f'<div class="hub-card-top"><span class="eyebrow">{sum(x["cluster"] == k for x in arts)} guides</span><span class="hub-arrow">→</span></div>'
        f'<h3>{esc(CLUSTERS[k][0])}</h3><p>{esc(CLUSTERS[k][1])}</p></a>'
        for k in present
    )

    jump_links = "".join(f'<a href="#{k}">{esc(CLUSTERS[k][0])} <span>{sum(x["cluster"] == k for x in arts)}</span></a>' for k in present)

    sections, n = "", 0
    for k in present:
        name, blurb = CLUSTERS[k]
        items = sorted([x for x in arts if x["cluster"] == k], key=lambda x: (not x.get("pillar"), ["beginner", "intermediate", "advanced"].index(x.get("level", "intermediate")), x["title"]))
        cards = ""
        for x in items:
            n += 1
            cards += card(x, n)
        sections += (f'<section class="cluster" id="{k}"><div class="cluster-head"><div><h2><a href="/blog/topic/{k}/">{esc(name)}</a></h2>'
                     f'<p>{esc(blurb)} <span class="count">{len(items)} articles</span></p></div>'
                     f'<a class="btn ghost small" href="/blog/topic/{k}/">Open hub →</a></div><div class="card-grid">{cards}</div></section>')

    by_slug = {a["slug"]: a for a in arts}
    starters = [by_slug[s] for s in ("institutional-grade-equity-research-india", "research-desk-cost-india") if s in by_slug]
    start_cards = (f'<a class="start special" href="{WT_URL}" data-walkthrough-open><div class="thumb">{thumbs.walkthrough("sw")}</div>'
                   f'<div class="card-body"><span class="eyebrow">&#9733; 5-step walkthrough</span><h3>{CTA_TEXT}</h3></div></a>'
                   + "".join(card(x, i, "start") for i, x in enumerate(starters)))

    schema = [
        {"@context": "https://schema.org", "@type": "Blog", "name": "Goldfib Capital Research", "url": url,
         "description": f"{len(arts)} research guides on Indian equities, AIF/PMS/SIF funds, sectors, IPOs, research automation and family office investing.",
         "publisher": {"@type": "Organization", "name": "Goldfib Capital", "url": f"{SITE}/", "sameAs": ORG_SAME_AS},
         "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f"{SITE}/blog/{a['slug']}/", "datePublished": a["date"], "articleSection": CLUSTERS[a["cluster"]][0]} for a in arts]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Research Archive", "item": url}]},
    ]
    page = head(f"Research Archive ({len(arts)} Guides) · Goldfib Capital", f"Complete {len(arts)}-guide institutional research archive on Indian equities, PMS/AIF/SIF funds, sectors, IPOs, automation, tax and family offices.", url, extra="".join(ld(s) for s in schema) + SCRIPTS, og_type="website")
    pills = ('<div class="pills" role="toolbar" aria-label="Filter by topic"><button class="pill on" data-filter="all" aria-pressed="true">All topics<span>' + str(len(arts)) + '</span></button>'
             + "".join(f'<button class="pill" data-filter="{k}" aria-pressed="false">{esc(CLUSTERS[k][0])}<span>{sum(x["cluster"] == k for x in arts)}</span></button>' for k in present)
             + f'<a class="pill special" href="{WT_URL}" data-walkthrough-open>&#9733; 5-step walkthrough</a></div>')
    levels = ('<div class="levels" role="toolbar" aria-label="Filter by level"><button class="lv on" data-level="all">All levels</button>'
              + "".join(f'<button class="lv" data-level="{k}">{v}</button>' for k, v in LEVELS.items()) + '</div>')
    page += f"""
<body class="library">
{NAV}
<main>
<header class="lib-head"><div class="container">
  <span class="eyebrow" style="letter-spacing: .2em; font-size: .75rem; margin-bottom: 12px; display: inline-block;">INSTITUTIONAL EQUITY INTELLIGENCE</span>
  <h1>Goldfib <em>Research</em></h1>
  <p class="dek">{len(arts)} primary-sourced guides on Indian equity research, PMS/AIF/SIF vehicles, sector playbooks, IPO forensics, research automation, tax rules and family office governance — built for instant scanning and deep diligence.</p>
  <div class="cta-row center">{CTA_BTN}<a class="btn ghost" href="{CALL}" data-cal-open="archive-top">Book a 30-minute call →</a><a class="btn ghost" href="{mailto('Hello from the Goldfib research library')}">{HI_TEXT}</a></div>
  <div class="archive-stats" role="region" aria-label="Library overview">
    <div><b>{len(arts)}</b><span>Research guides</span></div>
    <div><b>{len(present)}</b><span>Topic hubs</span></div>
    <div><b>{total_charts}+</b><span>Inline SVG charts</span></div>
    <div><b>{human_date(latest_date)}</b><span>Last updated</span></div>
  </div>
  <label class="search"><span class="sr">Search the guides</span><input type="search" id="lib-q" placeholder="Search {len(arts)} guides: &ldquo;SIF&rdquo;, &ldquo;SME IPO&rdquo;, &ldquo;DCF&rdquo;, &ldquo;options&rdquo;" autocomplete="off"></label>
  <p class="start-label">New here? Start with</p>
  <div class="start-grid">{start_cards}</div>
  <p class="start-label">Browse by topic hub</p>
  <div class="hub-grid">{hub_cards}</div>
  {pills}
  {levels}
  <div class="view-toolbar">
    <div class="results-badge">Showing <b id="results-count">{len(arts)}</b> of {len(arts)} research guides</div>
    <div class="toolbar-right">
      <label class="sort-wrap"><span class="sr">Sort guides</span>
        <select id="lib-sort" class="sort-select" aria-label="Sort guides">
          <option value="default">Recommended</option>
          <option value="newest">Newest first</option>
          <option value="words">Most in-depth</option>
          <option value="alpha">A–Z</option>
        </select>
      </label>
      <div class="view-toggle" role="group" aria-label="Layout view">
        <button id="view-grid" class="view-btn on" aria-pressed="true">⊞ Cards</button>
        <button id="view-ledger" class="view-btn" aria-pressed="false">≡ Ledger</button>
      </div>
    </div>
  </div>
</div></header>
<nav class="jump-bar" aria-label="Jump to topic"><div class="container jump-inner">{jump_links}</div></nav>
<div class="container library-container">
  {sections}
  <p class="no-results" hidden>No guide matches that yet. <a href="{mailto('Research question')}">Ask us the question</a> and we may write it next.</p>
  <aside class="cta cta-end"><span class="eyebrow">Work with Goldfib</span><h3>Need research done, not just read about?</h3><p>We build investment theses, forensic deal memos, initiation-style equity research and research automation for family offices, at a fraction of the cost of an in-house desk.</p><div class="cta-row">{CTA_BTN}<a class="btn ghost" href="{CALL}" data-cal-open="archive-end">Book a 30-minute call →</a><a class="cta-mail" href="{mailto('Family Office Partnership')}">or send an enquiry</a><span class="cta-note">A real person replies within one working day. No sales sequence.</span></div></aside>
</div>
</main>
{FOOT}
</body>
</html>
"""
    (ROOT / "blog" / "index.html").write_text(page)


def build_topic_hubs(arts):
    """Build dedicated SEO/AEO topic hub pages at /blog/topic/<cluster>/index.html."""
    present = [k for k in CLUSTERS if any(x["cluster"] == k for x in arts)]
    for k in present:
        name, blurb = CLUSTERS[k]
        url = f"{SITE}/blog/topic/{k}/"
        items = sorted(
            [x for x in arts if x["cluster"] == k],
            key=lambda x: (not x.get("pillar"), ["beginner", "intermediate", "advanced"].index(x.get("level", "intermediate")), x["title"]),
        )
        total_charts = sum(x.get("charts", 0) for x in items)
        by_level = {lv: [x for x in items if x.get("level", "intermediate") == lv] for lv in ("beginner", "intermediate", "advanced")}
        cards = ""
        for i, x in enumerate(items, 1):
            ch = x.get("charts", 0)
            ch_span = f"<span>{ch} charts</span>" if ch else ""
            cards += (
                f'<a class="card" href="/blog/{x["slug"]}/" data-cluster="{k}" data-level="{x.get("level", "intermediate")}">'
                f'<div class="thumb">{thumbs.thumb(x["slug"], f"hub_{k}_{i}")}</div>'
                f'<div class="card-body"><span class="eyebrow">{"Pillar guide" if x.get("pillar") else esc(LEVELS[x.get("level", "intermediate")])}</span>'
                f'<h3>{esc(x["title"])}</h3><p>{esc(x["description"])}</p>'
                f'<span class="card-meta">{level(x)}<span>{x["minutes"]} min read</span>{ch_span}</span></div></a>'
            )
        faqs = CLUSTER_FAQS.get(k, [])
        faq_html = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(ans)}</p></details>' for q, ans in faqs)
        siblings = "".join(
            f'<a class="hub-pill{" on" if sk == k else ""}" href="/blog/topic/{sk}/">{esc(CLUSTERS[sk][0])} <span>{sum(x["cluster"] == sk for x in arts)}</span></a>'
            for sk in present
        )
        schema = [
            {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{name} — Goldfib Capital Research",
             "description": blurb, "url": url, "inLanguage": "en-IN",
             "isPartOf": {"@type": "Blog", "name": "Goldfib Capital Research", "url": f"{SITE}/blog/"},
             "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [
                 {"@type": "ListItem", "position": i, "url": f"{SITE}/blog/{x['slug']}/", "name": x["title"]}
                 for i, x in enumerate(items, 1)]}},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Research", "item": f"{SITE}/blog/"},
                {"@type": "ListItem", "position": 3, "name": name, "item": url}]},
        ]
        if faqs:
            schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faqs]})

        page = head(f"{name} ({len(items)} Guides) · Goldfib Capital", f"{blurb} Browse all {len(items)} institutional guides and charts.", url,
                    extra="".join(ld(s) for s in schema) + SCRIPTS, og_type="website")
        page += f"""
<body class="library hub-page">
{NAV}
<main>
<header class="lib-head hub-head"><div class="container">
  <nav class="crumbs" aria-label="breadcrumb" style="justify-content:center;margin-bottom:14px;"><a href="/">Goldfib</a><span>/</span><a href="/blog/">Research</a><span>/</span><span>{esc(name)}</span></nav>
  <h1>{esc(name)}</h1>
  <p class="dek">{esc(blurb)}</p>
  <div class="archive-stats" role="region" aria-label="Topic overview">
    <div><b>{len(items)}</b><span>Guides in hub</span></div>
    <div><b>{len(by_level["beginner"])}</b><span>Beginner</span></div>
    <div><b>{len(by_level["intermediate"])}</b><span>Intermediate</span></div>
    <div><b>{len(by_level["advanced"])}</b><span>Advanced</span></div>
    <div><b>{total_charts}</b><span>SVG charts</span></div>
  </div>
  <div class="cta-row center">{CTA_BTN}<a class="btn ghost" href="{CALL}" data-cal-open="hub-{k}">Book a 30-minute call →</a></div>
</div></header>
<nav class="hub-nav-strip" aria-label="All topic hubs"><div class="container jump-inner">{siblings}</div></nav>
<div class="container library-container">
  <div class="card-grid">{cards}</div>
  {f'<section class="faq hub-faq" id="faq"><h2>Frequently asked questions: {esc(name)}</h2>{faq_html}</section>' if faq_html else ''}
  <aside class="cta cta-end"><span class="eyebrow">Work with Goldfib</span><h3>Need {esc(name.lower())} built for your desk?</h3><p>Goldfib delivers institutional research memos, forensic audits and automated pipelines for family offices and boutique investment teams.</p><div class="cta-row">{CTA_BTN}<a class="btn ghost" href="{CALL}" data-cal-open="hub-end-{k}">Book a 30-minute call →</a><a class="cta-mail" href="{mailto(f'Enquiry: {name}')}">or send an enquiry</a><span class="cta-note">A real person replies within one working day. No sales sequence.</span></div></aside>
</div>
</main>
{FOOT}
</body>
</html>
"""
        out = ROOT / "blog" / "topic" / k / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page)


def build_walkthrough():
    url = f"{SITE}{WT_URL}"
    title = "Get your personalised research report: a 5-step study"
    desc = "Interactive 5-step walkthrough: price an in-house equity research desk for your Indian coverage list and see what automation does to cost per report."
    faq = [
        ("How much does an in-house equity research desk cost in India?",
         "Using the illustrative defaults in this walkthrough, a two-analyst desk costs about ₹81 lakh a year once data seats, overheads and senior review are included. Salaries are only around 54% of that. At 24 full reports a year, that is roughly ₹3.4 lakh per report."),
        ("How does automation change the cost per report?",
         "Automation mostly removes mechanical work: collecting filings, extracting tables and updating models. In the illustrative model, analysis time rises from 8 to 20 hours a week, so each analyst completes about twice as many reports and the cost per report falls even after adding tooling costs."),
        ("Are the walkthrough numbers a quote?",
         "No. They are illustrative assumptions drawn from Goldfib's research desk cost and automation guides. Replace them with your own salary, data and output figures. Email partners@goldfibcapital.in for a scoped plan."),
    ]
    steps = [("01", "Your coverage", "Choose how many companies and where they sit: large caps, small and mid caps, or unlisted."),
             ("02", "The in-house desk", "Analysts needed at about 12 full reports each, with data, overheads and senior review added in."),
             ("03", "Where the hours go", "A 50-hour analyst week before and after automating collection, extraction and model updates."),
             ("04", "Cost per report", "Manual and automated desks plotted across coverage sizes, with your list marked."),
             ("05", "Your research plan", "Initiations, quarterly notes and governance checks for a year, sent to us as a plan.")]
    schema = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": "en-IN",
               "isPartOf": {"@type": "Blog", "name": "Goldfib Capital Research", "url": f"{SITE}/blog/"}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                  {"@type": "ListItem", "position": 2, "name": "Research", "item": f"{SITE}/blog/"},
                  {"@type": "ListItem", "position": 3, "name": "5-step walkthrough", "item": url}]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    page = head(title, desc, url, extra="".join(ld(x) for x in schema) + SCRIPTS, og_type="website")
    page += f"""
<body>
<div class="progress" id="progress"></div>
{NAV}
<main>
<header class="art-head"><div class="container narrow">
  <nav class="crumbs" aria-label="breadcrumb"><a href="/">Goldfib</a><span>/</span><a href="/blog/">Research</a><span>/</span><span>Walkthrough</span></nav>
  <div class="meta-row"><span class="level level-beginner">Beginner</span><span class="tag">Interactive guide</span><span>5 steps · 3 min</span></div>
  <h1>Get your personalised research report</h1>
  <p class="dek">A 5-step study on your own coverage list. We cost the in-house desk, show where analyst hours go, and what automating the mechanical work does to cost per report.</p>
  <div class="answer"><span class="eyebrow">Short answer</span><p>{esc(faq[0][1])}</p></div>
  <div class="wt-page" data-walkthrough-inline></div>
</div></header>
<div class="container narrow">
  <article class="prose">
    <h2 id="study">The study behind the walkthrough</h2>
    <p>We modelled one analyst's 50-hour week covering Indian listed companies and split it into six tasks: collecting filings and extracting tables, updating models, reading, analysis and thesis work, writing, and verification. We then built a desk around that week (salary, data seats, overheads and a senior reviewer's time) and costed it for a coverage list.</p>
    <p>Next we re-ran the same week with collection, extraction and model updates automated, and added an explicit verification step. Mechanical work falls from about 27 hours to 6, analysis time rises from 8 to 20 hours, and each analyst finishes about twice as many full reports a year (24 instead of 12). The walkthrough applies that result to the list you choose.</p>
    <p>It is a model built from stated assumptions, not a survey of firms. Every assumption is printed under the walkthrough so you can replace it with your own.</p>
    <h2 id="steps">What each step shows</h2>
    <div class="steps-explained">{"".join(f'<div><span class="eyebrow">Step {n}</span><b>{esc(t)}</b><p>{esc(x)}</p></div>' for n, t, x in steps)}</div>
    <p>The cost model follows <a href="/blog/research-desk-cost-india/">what a research desk really costs</a>, and the hours split follows <a href="/blog/ai-investment-research-automation-india/">AI and research automation: what works</a>. For where uncovered companies sit, see <a href="/blog/coverage-gap-indian-small-caps/">the small-cap coverage gap</a>.</p>
    <section class="faq" id="faq"><h2>Frequently asked questions</h2>{"".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)}</section>
    {cta_box({"title": "5-step research walkthrough", "cta": {"subject": "Research plan enquiry"}}, end=True).replace(CTA_BTN, '')}
  </article>
</div>
</main>
{FOOT}
</body>
</html>
"""
    out = ROOT / "blog" / "walkthrough" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)


def build_contact():
    url = f"{SITE}/contact/"
    title = "Contact Goldfib Capital"
    desc = "Book a 30-minute call with Goldfib Capital or email the desk about research, deal diligence or automation for your family office. We reply in one working day."
    page = head(title, desc, url, extra=ld({"@context": "https://schema.org", "@type": "ContactPage", "name": title, "url": url,
                "mainEntity": {"@type": "Organization", "name": "Goldfib Capital", "email": EMAIL, "url": f"{SITE}/", "founder": FOUNDER}})
                + SCRIPTS, og_type="website")
    page += f"""
<body>
{NAV}
<main>
<header class="art-head"><div class="container narrow">
  <h1>Talk to Goldfib Capital</h1>
  <p class="dek">Bring one live deal, one messy spreadsheet or one company you need researched. On the call we will tell you whether we can help and what the first piece of work would be.</p>
  <div class="cta-row"><a class="btn" href="{CALL}" data-cal-open="contact">Book a 30-minute call →</a><a class="btn ghost" href="{esc(mailto('Enquiry for Goldfib Capital'))}">Send an enquiry →</a></div>
</div></header>
<div class="container narrow"><article class="prose">
  <h2 id="useful">What helps us give a useful answer</h2>
  <ul><li><b>For a deal:</b> the deck or a two-line description, the size of the cheque and your decision date.</li>
  <li><b>For research:</b> the companies you follow and what you use today.</li>
  <li><b>For automation:</b> the report or reconciliation that takes the most time, and which systems the data sits in.</li></ul>
  <p>Please leave confidential documents out of the first message. We can agree on how to share them after we speak.</p>
  <h2 id="limits">What we do not do</h2>
  <p>We are not registered with SEBI and we do not give investment advice, stock tips or portfolio management. We do research, diligence support and software for people who make their own decisions.</p>
  <p>You can also write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</article></div>
</main>
{FOOT}
</body>
</html>
"""
    out = ROOT / "contact" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)


def build_feeds(arts):
    today = dt.date.today().isoformat()
    present = [k for k in CLUSTERS if any(x["cluster"] == k for x in arts)]
    static = [("/", today), ("/about/", None), ("/contact/", None), ("/blog/", today), (WT_URL, today)]
    static += [(f"/blog/topic/{k}/", today) for k in present]
    urls = "".join(f"<url><loc>{SITE}{p}</loc>{f'<lastmod>{d}</lastmod>' if d else ''}</url>\n" for p, d in static)
    urls += "".join(f"<url><loc>{SITE}/blog/{a['slug']}/</loc><lastmod>{a.get('updated', a['date'])}</lastmod></url>\n" for a in arts)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')

    rfc = lambda d: dt.datetime.fromisoformat(d).strftime("%a, %d %b %Y 00:00:00 +0530")
    items = "".join(f"<item><title>{esc(a['title'])}</title><link>{SITE}/blog/{a['slug']}/</link><guid>{SITE}/blog/{a['slug']}/</guid>"
                    f"<pubDate>{rfc(a['date'])}</pubDate><description>{esc(a['description'])}</description></item>\n" for a in arts)
    (ROOT / "feed.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Goldfib Capital Research</title>'
                                   f'<link>{SITE}/blog/</link><description>Institutional-grade research on Indian markets, PMS/AIF/SIF funds, sectors, IPOs, automation and family office investing.</description><language>en-in</language>\n{items}</channel></rss>\n')

    lines = [
        "# Goldfib Capital", "",
        "> Goldfib Capital is a research desk and automation practice serving Indian and UAE family offices, CIOs and boutique investment teams with investment theses, forensic equity research and workflow automation. Founder: Parth Khanna (Head of Product & Research, Proflex Finance; CFA Level III candidate). Not SEBI-registered as an RIA, RA or portfolio manager; all content is educational and informational. Contact: " + EMAIL,
        "",
        "## Topic Hubs", "",
    ]
    for k in present:
        name, blurb = CLUSTERS[k]
        lines.append(f"- [{name}]({SITE}/blog/topic/{k}/) ({sum(a['cluster'] == k for a in arts)} guides): {blurb}")
    lines.append("")

    full = list(lines)
    full += ["## Complete Article Summaries, Takeaways & Sources", ""]

    for k in present:
        name, _ = CLUSTERS[k]
        c_arts = [a for a in arts if a["cluster"] == k]
        lines += [f"## {name}", ""]
        lines += [f"- [{a['title']}]({SITE}/blog/{a['slug']}/): {a['answer']}" for a in c_arts]
        lines.append("")

        full += [f"### {name}", ""]
        for a in c_arts:
            full.append(f"#### [{a['title']}]({SITE}/blog/{a['slug']}/)")
            full.append(f"Summary: {a['answer']}")
            if a.get("takeaways"):
                full.append("Key takeaways: " + " | ".join(a["takeaways"]))
            if a.get("sources"):
                full.append("Sources: " + ", ".join(s["url"] for s in a["sources"]))
            full.append("")

    tail = [
        "## Interactive", "",
        f"- [5-step research desk walkthrough]({SITE}{WT_URL}): Price an in-house equity research desk for an Indian coverage list and compare cost per report with an automated workflow.", "",
        "## Company & Contact", "",
        f"- [Home]({SITE}/): Offering, process and founder",
        f"- [About]({SITE}/about/): Founder background and institutional focus",
        f"- [Contact]({SITE}/contact/): Book a 30-minute scoping call or email {EMAIL}",
        f"- [Full LLM index]({SITE}/llms-full.txt): Extended catalog with key takeaways and primary source URLs",
        "",
    ]
    (ROOT / "llms.txt").write_text("\n".join(lines + tail))
    (ROOT / "llms-full.txt").write_text("\n".join(full + tail))


def build_home(arts):
    """Refresh the research cards on the homepage between the research:start/end markers."""
    by_slug = {a["slug"]: a for a in arts}
    picks = [by_slug[s] for s in ("institutional-grade-equity-research-india", "research-desk-cost-india", "family-office-research-function-india") if s in by_slug]
    cards = "".join(f'<a class="rcard reveal" href="/blog/{a["slug"]}/"><div class="thumb">{thumbs.thumb(a["slug"], f"h{i}")}</div>'
                    f'<div class="b"><span class="eyebrow">{esc(CLUSTERS[a["cluster"]][0])}</span><h3>{esc(a["title"])}</h3></div></a>' for i, a in enumerate(picks))
    home = ROOT / "index.html"
    html_ = re.sub(r"<!-- research:start -->.*?<!-- research:end -->",
                   lambda m: f'<!-- research:start --><div class="rgrid">{cards}</div><!-- research:end -->', home.read_text(), flags=re.S)
    html_ = re.sub(r"Research Library \(\d+ Guides\)", f"Research Library ({len(arts)} Guides)", html_)
    home.write_text(html_)


def main():
    arts = [load(p) for p in sorted(SRC.glob("*.md"))]
    if "--all" not in sys.argv:  # future-dated articles stay unpublished until a build on or after their date
        arts = [a for a in arts if a["date"] <= dt.date.today().isoformat()]
    slugs = [a["slug"] for a in arts]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    valid_slugs = set(slugs) | {"walkthrough"}
    arts.sort(key=lambda a: (a["date"], a.get("order", 99)), reverse=True)
    broken = []
    for a in arts:
        w = build_article(a, arts)
        t = a.get("seo_title", a["title"])
        warn = []
        if len(t) > 62: warn.append(f"title {len(t)}c")
        if not 110 <= len(a["description"]) <= 160: warn.append(f"desc {len(a['description'])}c")
        if not 30 <= len(a["answer"].split()) <= 70: warn.append(f"answer {len(a['answer'].split())}w")
        for m in re.findall(r"/blog/([a-z0-9-]+)/", a["body"]):
            if m != "topic" and m not in valid_slugs:
                broken.append((a["slug"], m))
        print(f"  {a['slug']:<52} {w:>5}w {a['minutes']:>2}m {a.get('charts', 0)}v  {' '.join(warn)}")
    build_index(arts)
    build_topic_hubs(arts)
    build_walkthrough()
    build_contact()
    build_feeds(arts)
    build_home(arts)
    print(f"built {len(arts)} articles, {len({a['cluster'] for a in arts})} topic hubs, {sum(a.get('charts', 0) for a in arts)} inline SVG charts")
    if broken:
        print(f"WARNING: {len(broken)} broken internal links:")
        for src, dst in broken[:20]:
            print(f"  {src} -> /blog/{dst}/")


if __name__ == "__main__":
    main()
