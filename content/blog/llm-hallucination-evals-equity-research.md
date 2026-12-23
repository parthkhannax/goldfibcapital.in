---
slug: llm-hallucination-evals-equity-research
title: "Testing LLMs for Financial Hallucinations: Building an Eval Harness for Research Desks"
seo_title: "LLM Hallucination Evals for Equity Research Desks"
short: "LLM eval harness for equity research"
description: "How buy-side research desks build deterministic LLM evaluation harnesses to catch numeric drift, fake citations, stale guidance, and calculation errors."
cluster: automation
level: advanced
order: 29
date: '2026-12-23'
keywords: [llm hallucination evaluation finance, equity research llm eval harness, test rag financial accuracy, groundedness citation check python, financial ai benchmark india, llm guardrails buy side]
answer: "An LLM evaluation harness for equity research scores AI outputs automatically against verified primary filings before deployment and after every prompt or model change. It pairs deterministic numeric and citation checks with curated golden question-answer sets, catching unit mix-ups, wrong fiscal quarters, fabricated quotes, and ungrounded arithmetic before any memo reaches a portfolio manager."
takeaways:
  - "General-purpose LLM leaderboards tell you nothing about whether a model confuses standalone PAT with consolidated PAT or FY26 lakhs with crores."
  - "Split evaluations into three separate layers: retrieval recall, numeric/citation fidelity, and abstention when evidence is missing."
  - "Automate regression evals inside CI whenever you swap prompts, chunking sizes, embedding models, or LLM vendors."
  - "Track silent failure rates (plausible-sounding wrong numbers) far more aggressively than formatting glitches or refusals."
faq:
  - q: "How big should an initial equity research golden evaluation set be?"
    a: "Start with 100 to 150 real analyst questions drawn across your core sectors—covering numeric lookups, YoY comparisons, management guidance checks, tricky standalone/consolidated traps, and at least 20 unanswerable questions that test honest abstention. Expand the set whenever analysts catch a real production error."
  - q: "Can we use an LLM-as-a-Judge to grade financial hallucinations?"
    a: "Use LLM-as-a-Judge only for qualitative rubric checks such as completeness or tone. For numbers, percentages, basis tags, fiscal periods, and verbatim quote matching, use deterministic Python string, regex, and numeric-tolerance checks—judges frequently miss subtle ₹10 crore rounding or sign errors."
  - q: "What constitutes a passing threshold for deployment to a live IC desk?"
    a: "Institutional desks typically enforce 98%+ exactness on numeric/unit extraction, 99%+ citation existence (every cited quote literally present on the cited page), and 90%+ abstention on unanswerable traps before allowing human-in-the-loop analyst drafts."
  - q: "What triggers silent model regressions after initial launch?"
    a: "Common culprits include silent upstream model-snapshot updates, changes to PDF chunk overlap, new Ind AS accounting formats, and prompt edits intended to make answers 'more concise' that inadvertently drop caveats like `standalone` or `excluding exceptional items`."
cta:
  heading: "Deploying AI research tools without blind faith?"
  body: "Goldfib Capital audits AI research pipelines and builds domain-specific hallucination evaluation suites for family offices, PMS desks, and AIFs."
  subject: "LLM eval harness enquiry"
sources:
  - title: "NIST — AI Risk Management Framework (AI RMF 1.0)"
    url: "https://www.nist.gov/itl/ai-risk-management-framework"
  - title: "Python Documentation — unittest Automated Testing"
    url: "https://docs.python.org/3/library/unittest.html"
  - title: "XBRL International — Data Quality & Validation Concepts"
    url: "https://www.xbrl.org/"
---

In software engineering, nobody ships code without automated tests. Yet many investment teams plug an LLM directly into concalls, annual reports, and earnings flashes based on three impressive demo prompts. Financial hallucinations are uniquely dangerous because they read smoothly: a fabricated **EBITDA margin of 18.4%** looks indistinguishable from an audited fact unless your pipeline proves it came verbatim from a source filing.

## A taxonomy of financial LLM failures

Not all hallucinations carry equal investment risk. Formatting quirks annoy analysts; **numeric, basis, and temporal errors** break valuation models and poison IC discussions.

```viz
type: donut
title: "Illustrative: breakdown of financial AI failures found in internal audits"
center: "100%"
center_sub: "audited defects"
data:
  - ["Wrong period / stale quarter", 27]
  - ["Unit or scale drift (lakh/crore)", 22]
  - ["Basis mix-up (SA vs Consol)", 19]
  - ["Fabricated / mismatched quote", 14]
  - ["Bad arithmetic / growth calc", 11]
  - ["Failure to abstain", 7]
caption: "Illustrative distribution across early-stage equity research copilots before deterministic post-checks and eval harnesses are introduced."
```

Notice that nearly 70% of defects involve **structured metadata** (period, unit, basis) rather than creative fiction—which means deterministic Python checks catch the majority cheaply.

## Three layers of an institutional eval harness

Build your harness like a testing pyramid, running fast deterministic verifiers on every single output in production while executing the full golden dataset on every model or prompt change.

| Eval layer | What it tests | Primary method | Gate frequency |
|---|---|---|---|
| Layer 1: Retrieval recall | Did the retriever pull the exact page holding the answer? | Hit@K / MRR against annotated `(filing_id, page_no)` | Every chunking or index change |
| Layer 2: Claim & numeric fidelity | Does every number, unit, and quoted string exist inside retrieved context? | Exact substring, fuzzy quote match, `Decimal` tolerance (`±0.5%`) | Every live response + CI |
| Layer 3: Reasoning & abstention | Did the model answer "not disclosed" when data is absent, and respect caveats? | Golden rubric + curated adversarial trap prompts | Pre-release & weekly cron |

```viz
type: bars
title: "Illustrative: eval pass rate across prompt & guardrail iterations"
data:
  - ["Baseline prompt (no grounding)", 64]
  - ["+ Hybrid RAG with FY filters", 81]
  - ["+ Python arithmetic offload", 91]
  - ["+ Verbatim quote & unit verifier", 97]
highlight: ["+ Verbatim quote & unit verifier"]
unit: "%"
caption: "Illustrative end-to-end factual pass rate on a 120-question Indian equity golden benchmark. Combining structured retrieval with deterministic verification closes the reliability gap."
```

## Deterministic claim and citation verifier in Python

Even after adopting a [speaker-aware RAG pipeline over concall transcripts](/blog/rag-pipeline-indian-concall-transcripts/), run a lightweight post-generation gate that strips fabricated citations and flags unsupported figures before displaying the answer to an analyst.

    import re
    from decimal import Decimal

    CITE_RE = re.compile(r"\[(?P<doc>[A-Z0-9_-]+)\s+p\.(?P<page>\d+)\]")
    NUM_RE = re.compile(r"(?<![A-Za-z0-9])\d{1,3}(?:,\d{2,3})*(?:\.\d+)?%?")

    def verify_response(answer: str, context_by_page: dict[tuple[str, int], str]) -> dict:
        citations = CITE_RE.findall(answer)
        missing_pages = [
            (doc, int(pg)) for doc, pg in citations
            if (doc, int(pg)) not in context_by_page
        ]
        all_ctx_nums = set()
        for txt in context_by_page.values():
            all_ctx_nums.update(n.replace(",", "").rstrip("%") for n in NUM_RE.findall(txt))

        ans_nums = [n.replace(",", "").rstrip("%") for n in NUM_RE.findall(answer)]
        ungrounded_nums = [n for n in ans_nums if n not in all_ctx_nums and len(n) > 1]

        return {
            "citation_ok": len(missing_pages) == 0 and len(citations) > 0,
            "missing_pages": missing_pages,
            "ungrounded_nums": sorted(set(ungrounded_nums)),
        }

::: warn Treat ungrounded numbers as blockers, not warnings
If `ungrounded_nums` flags a material rupee figure, percentage, or basis-point claim that did not appear in either the retrieved source chunk or an explicitly logged Python tool output, suppress auto-distribution and highlight that span in amber for analyst inspection.
:::

## Building adversarial Indian equity traps

Generic benchmarks miss local accounting pitfalls. Ensure at least 25% of your golden test suite covers Indian-market traps:

- **Merged/demerged comparables:** Asking for YoY revenue growth when the prior-year quarter excludes an acquired subsidiary.
- **Exceptional items disguised as PAT:** Checking whether the AI notes tax reversals, land-sale gains, or PLI catch-up credits.
- **Fiscal-year calendar mismatches:** Confirming the model never confuses calendar Q1 2026 with Indian **Q1 FY27** (April–June 2026).
- **Silent non-disclosure:** Asking for *brand-wise gross margin* on a multi-product FMCG player that does not report segment-level margins.
- **Banking vs corporate vocabulary:** Confirming models do not fabricate EBITDA for scheduled commercial banks or NBFCs where NII and PPOP apply.

## Integrating evals into continuous CI and production monitoring

An eval harness fails if it runs only once during initial launch. Treat every prompt template, chunking rule, reranker threshold, and upstream LLM model ID as versioned software artifacts inside Git. Whenever an engineer proposes a change, run the full 120–150 question golden dataset automatically inside CI and block deployment if numeric fidelity drops below 98%, citation existence falls below 99%, or unanswerable abstention dips below 90%.

In live production, complement offline CI gates with **continuous shadow sampling**. Capture a privacy-compliant audit log linking every analyst query, retrieved chunk IDs, generated citations, and thumbs-up/down feedback. Whenever an analyst edits an automated flash draft or flags a wrong figure inside Slack, convert that real mistake into a new permanent regression test case the same week. Over two or three quarters, your golden suite evolves into a sharp institutional moat reflecting the exact accounting quirks of your coverage universe.

## Selecting metrics that match investment risk

Avoid vanity composite scores that average formatting politeness with hard numeric accuracy—an average of 90% hides fatal 1-in-10 wrong margin numbers. Report four separate scorecard numbers to CIOs and partners every month: **Numeric Exactness Rate** (within ±0.5% tolerance and exact unit), **Basis/Period Precision** (correct standalone vs consolidated and FY quarter), **Citation Grounding Rate** (quote substring literally verified on cited page), and **Clean Abstention Rate** on missing data. Separating those metrics lets engineering diagnose immediately whether to fix retrieval, prompt instructions, or deterministic Python post-processing.

By wiring these regression gates directly into your [automated earnings-result flash pipeline](/blog/automated-earnings-flash-generator-pipeline/) and broader [AI investment research automation stack](/blog/ai-investment-research-automation-india/), research desks trade blind AI optimism for audited, institutional reliability.
