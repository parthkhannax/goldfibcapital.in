---
slug: hybrid-bm25-vector-search-financial-filings
title: "Hybrid BM25 and Vector Search for Indian Financial Filings"
seo_title: "Hybrid BM25 + Vector Search for Financial Filings"
short: "Hybrid search for financial filings"
description: "Combine PostgreSQL BM25-style lexical search with dense vectors and Reciprocal Rank Fusion to retrieve exact clauses in filings."
cluster: automation
level: advanced
order: 47
date: '2026-12-23'
keywords: [hybrid search financial filings, BM25 vector search equity research, Reciprocal Rank Fusion PostgreSQL, financial RAG retrieval accuracy, Ind AS footnote search python, pgvector tsvector filings]
answer: "Hybrid search combines lexical keyword scoring (BM25 or PostgreSQL `tsvector`) with dense vector embeddings using Reciprocal Rank Fusion (RRF). On financial filings, pure vector search frequently misses exact note numbers, SEBI regulation codes, covenant ratios, and ticker acronyms, while pure lexical search misses paraphrased risks. Blending both dramatically improves top-k retrieval recall and citation precision."
takeaways:
  - "Pure dense embeddings underperform on exact accounting identifiers such as `Note 34(b)`, `Ind AS 116`, and `CARO Clause (vii)`."
  - "Reciprocal Rank Fusion (RRF) merges lexical and semantic rankings cleanly without fragile score-normalisation tuning."
  - "Always pre-filter by metadata (`isin`, `fiscal_year`, `doc_type`, `section`) before scoring so FY23 risk clauses never leak into FY26 answers."
  - "Measure retrieval separately using Recall@10 and MRR before tweaking downstream LLM synthesis prompts."
faq:
  - q: "Why not just use a vector database alone for annual reports?"
    a: "Dense embeddings compress sentences into meaning vectors, which blurs rare alphanumeric tokens like ISINs, subsidiary names, exact INR figures, or covenant thresholds (e.g. `DSCR > 1.25x`). Lexical search catches those exact strings immediately."
  - q: "Can PostgreSQL run hybrid search without a separate vector database?"
    a: "Yes. For desks indexing thousands to low millions of filing chunks, PostgreSQL with built-in full-text search (`tsvector` + GIN index) and `pgvector` (HNSW index) handles transactional updates, metadata filtering, and RRF merging in one ACID store."
  - q: "What chunk size works best for financial footnotes and DRHPs?"
    a: "Use structure-aware chunks of roughly 350 to 600 tokens aligned to heading and table boundaries, never splitting a financial table mid-row. Always prepend document title, company, fiscal year, and section heading to each chunk before embedding."
  - q: "Does adding a cross-encoder reranker justify its latency?"
    a: "Yes for high-stakes analyst Q&A and memo citations. Fetching the top 40 candidates via hybrid RRF and reranking to the top 8 with a compact cross-encoder typically adds 150 to 400 milliseconds (illustrative) while cutting irrelevant context sharply."
cta:
  heading: "Struggling with missed footnotes in your financial RAG?"
  body: "Goldfib Capital implements hybrid BM25 + vector retrieval engines inside PostgreSQL tailored to Indian annual reports, DRHPs, and concalls."
  subject: "Hybrid financial search enquiry"
sources:
  - title: "PostgreSQL Documentation — Full Text Search"
    url: "https://www.postgresql.org/docs/current/textsearch.html"
  - title: "PostgreSQL Documentation — Numeric & Indexing Overview"
    url: "https://www.postgresql.org/docs/current/datatype-numeric.html"
  - title: "Python Documentation — Regular Expression Operations"
    url: "https://docs.python.org/3/library/re.html"
---

When an equity analyst asks, *"What changed in related-party guarantees under Note 38 between FY25 and FY26?"*, naive vector RAG often returns generic related-party boilerplate from the wrong note—or the wrong subsidiary. **Hybrid search** fixes that failure mode by pairing exact-term lexical matching with semantic vector similarity inside one metadata-filtered query.

## Why pure vector search misses critical financial evidence

Dense embedding models excel at paraphrases—matching *"margin pressure from freight inflation"* to *"logistics costs eroded gross profitability"*. However, institutional due diligence constantly relies on rare tokens: `CARO clause (xi)`, `CCPS conversion formula`, `Section 186 loans`, or exact customer names. Lexical search locks onto exact strings while embeddings capture conceptual intent.

```viz
type: columns
title: "Illustrative: Recall@10 across Indian filing query categories"
data:
  - ["Exact note / reg ID", 88]
  - ["Covenant / ratio clause", 86]
  - ["Paraphrased risk theme", 84]
  - ["Subsidiary entity lookup", 91]
  - ["Guidance tone shift", 79]
unit: "%"
highlight: ["Exact note / reg ID", "Subsidiary entity lookup"]
caption: "Illustrative benchmark for hybrid BM25 + dense vector + RRF retrieval across 200 analyst evaluation queries; individual corpora vary by chunking quality."
```

Compare retrieval modes across the query shapes an Indian research desk runs daily:

| Query category | Lexical (BM25 / `tsvector`) | Dense vector only | Hybrid (RRF + filter) |
|---|---|---|---|
| Exact section / `Note 34(b)` | Strong (exact match) | Weak (note ID blurred) | Best (exact + context) |
| Paraphrased governance risk | Weak (misses synonyms) | Strong (semantic match) | Best (full recall) |
| Rare subsidiary / promoter name | Strong (literal token) | Moderate (OOV drift) | Best (entity locked) |
| Specific number (`₹420 Cr pledge`) | Strong (numeric token) | Weak (digit noise) | Best (paired prose) |
| Multi-year variance check | Requires metadata filter | Requires metadata filter | Best (filter-first SQL) |

## Reciprocal Rank Fusion in a single SQL query

Rather than guessing weights between raw BM25 scores (unbounded) and cosine similarity (0 to 1), **Reciprocal Rank Fusion (RRF)** combines **rank positions** directly. With constant `k = 60`, a document ranked #1 in both lists dominates cleanly without fragile min-max rescaling.

    WITH lex AS (
        SELECT chunk_id,
               ROW_NUMBER() OVER (
                   ORDER BY ts_rank_cd(tsv_body, websearch_to_tsquery('english', :q)) DESC
               ) AS r_lex
        FROM filing_chunks
        WHERE isin = :isin AND fiscal_year = :fy
          AND tsv_body @@ websearch_to_tsquery('english', :q)
        LIMIT 50
    ),
    vec AS (
        SELECT chunk_id,
               ROW_NUMBER() OVER (ORDER BY embedding <=> :q_emb) AS r_vec
        FROM filing_chunks
        WHERE isin = :isin AND fiscal_year = :fy
        LIMIT 50
    )
    SELECT c.chunk_id, c.page_no, c.section_title, c.body,
           COALESCE(1.0 / (60 + l.r_lex), 0)
           + COALESCE(1.0 / (60 + v.r_vec), 0) AS rrf_score
    FROM lex l
    FULL OUTER JOIN vec v ON l.chunk_id = v.chunk_id
    JOIN filing_chunks c ON c.chunk_id = COALESCE(l.chunk_id, v.chunk_id)
    ORDER BY rrf_score DESC
    LIMIT 10;

Notice the `WHERE isin = :isin AND fiscal_year = :fy` predicate pushed into **both** CTEs. Never filter after retrieval—if you retrieve top 50 globally and filter later, a single giant conglomerate filing crowds out smaller mid-caps completely.

```viz
type: line
title: "Illustrative: Recall@k curve comparing retrieval strategies"
x: ["Top 1", "Top 3", "Top 5", "Top 10", "Top 20"]
ymin: 30
series:
  - name: "Hybrid + rerank"
    values: [56, 76, 85, 92, 95]
  - name: "Dense vector only"
    values: [41, 58, 67, 74, 81]
  - name: "BM25 / tsvector"
    values: [45, 61, 69, 75, 80]
    dashed: true
unit: "%"
caption: "Illustrative cumulative recall curves across mixed factual and thematic filing questions. Adding a reranker lifts top-3 precision where LLM citations matter most."
```

## Contextual headers and financial table preservation

Even the strongest retrieval math fails on broken chunks. Indian annual reports pack dense footnotes inside multi-column layouts where table headers vanish two pages below. Before embedding or tokenising any chunk, prepend a structured breadcrumb header—`[Company: X | Doc: FY26 Annual Report | Section: Note 38 Related Parties | Page: 214]`—so standalone numbers carry their unit and scope inside both indices.

::: note Guard numeric abbreviations during tokenisation
Standard English stemmers occasionally split Indian currency strings (`₹1,450.5 Cr`, `FY26E`, `Ind-AS 115`) awkwardly. Normalise unit aliases (`crores` → `cr`, `lakhs` → `lakh`) in a custom preprocessing step and keep raw text intact for display citations.
:::

## Measuring retrieval before tuning generation

Build a compact 100-question evaluation set derived from real past analyst IC questions—each mapped to its exact ground-truth `(doc_id, page_no)`. Track **Recall@10** and **Mean Reciprocal Rank (MRR)** automatically on every chunking or embedding upgrade. If the right page is absent from the top 10, no frontier LLM prompt can rescue the final answer.

Pair this retrieval core directly with our [RAG pipeline for Indian concall transcripts](/blog/rag-pipeline-indian-concall-transcripts/), feed scanned PDFs through an [OCR pipeline for scanned annual reports](/blog/pdf-ocr-scanned-annual-reports-pipeline/), and enforce groundedness checks with an [LLM hallucination eval harness](/blog/llm-hallucination-evals-equity-research/).
