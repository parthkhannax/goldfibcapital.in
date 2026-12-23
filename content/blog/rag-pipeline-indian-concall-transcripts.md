---
slug: rag-pipeline-indian-concall-transcripts
title: "Designing a RAG Search Engine Over Indian Earnings Call Transcripts"
seo_title: "RAG Pipeline for Indian Earnings Call Transcripts"
short: "RAG search over Indian concalls"
description: "Build a high-precision RAG search engine over Indian earnings call transcripts with speaker chunking, hybrid search, and page citations."
cluster: automation
level: advanced
order: 28
date: '2026-12-23'
keywords: [rag pipeline earnings call transcripts, financial rag architecture python, indian concall search engine, hybrid retrieval bm25 vector, pgvector transcripts india, equity research rag citations]
answer: "A production RAG search engine over Indian earnings call transcripts preserves speaker roles, Q&A turn boundaries, ticker codes, and fiscal quarters as structured metadata before embedding. Pairing dense vector embeddings with BM25 keyword retrieval, metadata pre-filtering, and a cross-encoder reranker ensures analysts retrieve exact management guidance with verbatim page and quarter citations."
takeaways:
  - "Naive 500-token fixed-size chunking destroys Q&A attribution by splitting analyst questions away from management answers."
  - "Hybrid search (BM25 + dense vectors) is mandatory for Indian equities because tickers, product codes, and abbreviations like NIM, EBITDA, or PLI fail pure semantic matching."
  - "Strict metadata pre-filtering by ticker, sector, and fiscal quarter prevents old FY24 guidance from leaking into FY27 investment memos."
  - "Every synthesised answer must return inline verbatim quotes linked to the exact filing ID, speaker name, and PDF page."
faq:
  - q: "Why does generic ChatGPT-style RAG hallucinate on Indian concall transcripts?"
    a: "Standard document loaders strip speaker tags, merge tables into garbled text, and retrieve chunks solely by cosine similarity without filtering by fiscal period. When asked about margin guidance, the LLM blends statements from three different quarters or attributes an analyst's hypothetical question to the CFO."
  - q: "Which vector database works best for a mid-sized Indian research desk?"
    a: "For 10,000 to 100,000 transcript PDFs (roughly 5–30 million chunks), PostgreSQL with `pgvector` plus full-text `tsvector` keeps metadata joins, relational access control, and hybrid search inside one transactional database—avoiding extra infrastructure sprawl."
  - q: "How should transcripts be chunked to keep Q&A context intact?"
    a: "Chunk by semantic turn: keep the entire Question–Answer pair together as one parent chunk (typically 400–1,000 tokens), attach `speaker_role` (`management` vs `analyst`), `firm`, `topic_tag`, and `quarter`, and embed smaller child windows if needed while always returning the full parent turn to the LLM."
  - q: "How do you handle Indian accents or transcription typos in automated audio transcripts?"
    a: "Normalize company names, brand aliases, and financial acronyms (e.g., `ebitda`, `roce`, `nim`, `gnpa`, `capex`, `pli`) via a domain synonym map during ingestion, and prefer the company-filed official PDF transcript once published under SEBI LODR disclosure rules."
cta:
  heading: "Want instant cited search across 5 years of concalls?"
  body: "Goldfib Capital deploys private, citation-locked RAG research assistants indexed on Indian concall transcripts, DRHPs, and annual reports."
  subject: "Concall RAG engine enquiry"
sources:
  - title: "PostgreSQL Documentation — Full Text Search (tsvector)"
    url: "https://www.postgresql.org/docs/current/textsearch.html"
  - title: "pgvector — Open-Source Vector Similarity Search for Postgres"
    url: "https://github.com/pgvector/pgvector"
  - title: "SEBI — LODR Disclosure of Transcripts of Earnings Calls"
    url: "https://www.sebi.gov.in/legal/regulations/aug-2023/securities-and-exchange-board-of-india-listing-obligations-and-disclosure-requirements-regulations-2015-last-amended-on-august-16-2023-_75425.html"
---

Indian listed companies generate thousands of earnings-call transcripts every quarter. Analysts rarely lack text; they lack **cross-quarter recall**—for example, comparing what management guided for gross margins in Q1 FY25 versus what they conceded in Q3 FY27, or pulling every mention of *China+1 pricing pressure* across 18 specialty-chemical peers. A properly engineered **Retrieval-Augmented Generation (RAG)** pipeline turns that archive into a searchable institutional memory.

For sentiment scoring and linguistic tone metrics layered onto this corpus, also read our guide on [earnings call Q&A sentiment and NLP](/blog/earnings-call-qa-sentiment-nlp/).

## End-to-end architecture for transcript RAG

Generic RAG tutorials skip document structure. Financial transcripts have rigid anatomy: operator intro, prepared remarks by CEO/CFO, and repeating Q&A blocks introduced by analyst name and brokerage. Preserving that hierarchy during ingestion drives far larger accuracy gains than upgrading the underlying embedding model.

```viz
type: flow
title: "Hybrid RAG ingestion and retrieval pipeline for Indian concalls"
steps:
  - title: "Speaker-Aware Transcript Parser"
    sub: "Detect Prepared Remarks vs Q&A boundaries; extract speaker name, role (Management / Analyst / Moderator), brokerage firm, and PDF page number."
    tag: "Ingest"
  - title: "Parent-Child Semantic Chunking"
    sub: "Group full Q&A exchanges as parent records (400–1,000 tokens); create indexed sub-chunks enriched with ticker, sector, and FY quarter headers."
    tag: "Chunk"
  - title: "Dual Indexing (Dense + BM25)"
    sub: "Store embedding vectors in pgvector alongside PostgreSQL tsvector lexical indexes and strict JSONB metadata (isin, fiscal_quarter, call_date)."
    tag: "Index"
  - title: "Metadata Filter & Hybrid Fusion"
    sub: "Pre-filter by ticker/sector/date window, fetch top-50 candidates from vector and BM25 channels, and fuse rankings via Reciprocal Rank Fusion (RRF)."
    tag: "Retrieve"
  - title: "Reranker & Cited Synthesis"
    sub: "Cross-encoder reranks top-8 passages; LLM answers strictly from context blocks and renders clickable inline [TICKER Q2FY27 p.11] citations."
    tag: "Answer"
caption: "Combining structural chunking, lexical + vector retrieval, and cross-encoder reranking eliminates most attribution and staleness errors."
```

## Speaker-turn chunking vs naive token slicing

Imagine an analyst asking, *"Can you sustain 22% EBITDA margins if crude rises 15%?"* followed by the CFO replying, *"We see 150 bps of cushion before passing costs through."* A fixed 400-token sliding window often slices between those two sentences—losing either the condition or the speaker.

| Design choice | Naive fixed-size RAG | Institutional transcript RAG |
|---|---|---|
| Chunk boundary | Arbitrary 500-token window | Complete Q&A turn (question + follow-up + reply) |
| Search mechanism | Dense vectors only | Hybrid BM25 + dense vectors via RRF |
| Temporal control | Unfiltered cosine similarity | Strict `fiscal_quarter` & `call_date` pre-filters |
| Attribution guard | Plain text blobs | `speaker_role` tags (`mgmt` vs `analyst`) |
| Citation format | File name only | Exact `[SYMBOL \| FY-Q \| Speaker \| Page]` + quote |

## Hybrid retrieval funnel in practice

On a realistic research query—such as *"What did management say about USFDA observations or remediation spend in FY26–FY27?"*—retrieval quality collapses rapidly if any stage skips filtering.

```viz
type: funnel
title: "Illustrative: candidate passage funnel per analyst query"
stages:
  - ["Indexed Q&A turns (5 yrs, 500 cos)", 180000, "Full research archive"]
  - ["Metadata pre-filter (sector + FY26–27)", 4200, "Removes stale guidance"]
  - ["Hybrid BM25 + Vector top-K (RRF)", 60, "Combines exact terms & semantics"]
  - ["Cross-encoder reranked context", 8, "Highest precision passages"]
  - ["Cited quotes returned in memo", 4, "Verified verbatim claims"]
caption: "Illustrative funnel across a 500-company Indian coverage archive. Metadata pre-filtering eliminates over 97% of irrelevant historical noise before vector similarity even runs."
```

In PostgreSQL, combining lexical rank (`ts_rank_cd`) and cosine distance (`<=>`) via Reciprocal Rank Fusion (`1 / (60 + rank)`) requires no external microservice:

    WITH vec AS (
      SELECT id, ROW_NUMBER() OVER (ORDER BY embedding <=> :q_emb) AS r_vec
      FROM transcript_chunks
      WHERE isin = ANY(:isins) AND fiscal_year >= :min_fy
      LIMIT 40
    ),
    kw AS (
      SELECT id, ROW_NUMBER() OVER (ORDER BY ts_rank_cd(tsv, plainto_tsquery('english', :q_txt)) DESC) AS r_kw
      FROM transcript_chunks
      WHERE isin = ANY(:isins) AND fiscal_year >= :min_fy
        AND tsv @@ plainto_tsquery('english', :q_txt)
      LIMIT 40
    )
    SELECT c.id, c.speaker_name, c.speaker_role, c.page_no, c.parent_text,
           COALESCE(1.0 / (60 + v.r_vec), 0) + COALESCE(1.0 / (60 + k.r_kw), 0) AS rrf_score
    FROM transcript_chunks c
    LEFT JOIN vec v USING (id)
    LEFT JOIN kw k USING (id)
    WHERE v.id IS NOT NULL OR k.id IS NOT NULL
    ORDER BY rrf_score DESC
    LIMIT 12;

::: warn Block hallucinated silence
When retrieval scores drop below your calibrated reranker threshold, force the assistant to respond: *"No matching commentary found in the selected filings."* Institutional CIOs forgive an honest abstention instantly; they rarely forgive a fabricated CFO quote.
:::

## Operational checks before trusting the assistant

Deploy retrieval recall and groundedness metrics continuously using a curated test suite of Indian equity questions—detailed in our [LLM hallucination eval harness for research desks](/blog/llm-hallucination-evals-equity-research/). When running multi-company comparisons across sectors, enforce **per-ticker quota balancing** (for example, at least 2 top chunks per company) so a single verbose transcript never crowds out quieter peers. Pair this archive with [automated earnings-result flashes](/blog/automated-earnings-flash-generator-pipeline/) so every newly filed call becomes searchable within minutes of landing on NSE and BSE.

## Indexing scale, latency, and cost planning

Many teams overestimate the infrastructure needed to run institutional transcript search. Five years of quarterly calls across the entire NSE 500 represents roughly 10,000 PDF transcripts—around 180,000 to 250,000 full Q&A turn chunks. Modern PostgreSQL with an `HNSW` index inside `pgvector` and a `GIN` index on `tsvector` fits that entire corpus comfortably in under 8–12 GB of RAM (illustrative footprint for 1,536-dimensional embeddings).

End-to-end query latency typically breaks down into 40–80 ms for embedding the query string, 30–100 ms for the pre-filtered hybrid SQL search, 150–300 ms for cross-encoder reranking of the top 40–60 passages, and 1.5–4 seconds for streaming the final cited synthesis. Keeping everything inside one PostgreSQL cluster avoids running separate vector SaaS databases, simplifies role-based access control when desks add proprietary meeting notes alongside public calls, and keeps illustrative monthly hosting costs predictable—typically ₹8,000–₹20,000 per month for a mid-sized family office or PMS research desk, excluding token usage.

## Adding guidance tracking and contradiction alerts

Beyond reactive Q&A search, a structured transcript archive enables automated **management accountability tracking**. After each newly published call lands, execute a scheduled extraction job asking for explicit forward numeric statements (*revenue growth*, *EBITDA margin band*, *FY capex budget*, *debt reduction target*, *plant commissioning quarter*) along with speaker name, filing date, and exact PDF quote.

Save those commitments inside a `management_guidance` table indexed by `(isin, metric, target_period)`. When the subsequent quarter's transcript arrives, retrieve the prior commitment automatically and compare it against updated commentary. Analysts immediately spot quiet goalpost shifts—such as a margin target drifting from *"18–20% by Q4"* to *"high teens over the medium term"*—and arrive on the next analyst call with pointed, historically cited questions rather than generic follow-ups.
