# Semantic RAG & Vector Search Assessment

## Overview

This project implements a local Retrieval-Augmented Generation (RAG) pipeline focused on:

- semantic embeddings
- vector similarity search
- query expansion
- retrieval benchmarking

The system compares two retrieval strategies:

1. Strategy A — Raw Vector Search
2. Strategy B — AI-Enhanced Retrieval using query expansion

The implementation simulates production-style retrieval workflows similar to Vertex AI Vector Search and Gemini-powered query enhancement.

---

# Architecture

```text
User Query
    ↓
Embedding Generation
    ↓
FAISS Vector Search
    ↓
Top-K Retrieval Results
```

Enhanced Retrieval Flow:

```text
User Query
    ↓
Query Expansion
    ↓
Embedding Generation
    ↓
FAISS Vector Search
    ↓
Improved Retrieval Results
```

---

# Tech Stack

| Component | Technology |
|---|---|
| Embeddings | sentence-transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Language | Python |
| Testing | Pytest |

---

# Project Structure

```text
semantic-rag-assessment/
│
├── app/
│   ├── benchmark.py
│   ├── dataset.py
│   ├── embeddings.py
│   ├── query_expander.py
│   ├── retriever.py
│   ├── vector_store.py
│
├── data/
│   └── technical_docs.txt
│
├── tests/
│   ├── test_embeddings.py
│   ├── test_query_expansion.py
│   └── test_retrieval.py
│
├── main.py
├── retrieval_benchmark.md
├── requirements.txt
└── README.md
```

---

# Features

- Local semantic embedding generation
- FAISS vector similarity search
- Query expansion for retrieval enhancement
- Benchmark comparison between retrieval strategies
- Modular architecture
- Automated pytest validation
- Mock Vertex AI-style query enhancement

---

# Installation

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

Windows:

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

```bash
python main.py
```

---

# Running Tests

```bash
pytest
```

---

# Retrieval Strategies

## Strategy A — Raw Vector Search

Uses the original user query directly for embedding generation and vector similarity retrieval.

## Strategy B — AI-Enhanced Retrieval

Uses semantic query expansion before embedding generation to improve retrieval relevance.

---

# Similarity Metric

The system uses cosine similarity.

Embeddings are L2-normalized before FAISS indexing, allowing Inner Product search to behave as cosine similarity search.

Cosine similarity is preferred because semantic meaning is represented more effectively by vector direction rather than vector magnitude.

---

# Production Migration

This architecture can be migrated to Google Cloud Vertex AI by replacing:

| Local Component | Production Equivalent |
|---|---|
| sentence-transformers | Vertex AI textembedding-gecko |
| FAISS | Vertex AI Matching Engine |
| MockGenerativeModel | Gemini via Vertex AI |

This would enable scalable low-latency retrieval for enterprise-scale datasets.

---

# Benchmark Results

Detailed benchmark comparisons are available in:

```text
retrieval_benchmark.md
```

The benchmark demonstrates improved retrieval quality using AI-enhanced query expansion.

---

# Author

Omkar Madale