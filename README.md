# Information Retrieval Project 3

**Ranked document retrieval over the Reuters corpus using the Vector Space Model, TF–IDF weighting, and cosine similarity.**

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-3.9.4-154f5b)
![Corpus](https://img.shields.io/badge/Corpus-NLTK%20Reuters%20(10%2C788%20docs)-4B8BBE)
![Model](https://img.shields.io/badge/Model-TF--IDF%20%2B%20Cosine%20Similarity-2E8B57)
![Status](https://img.shields.io/badge/Status-Academic%20Project-lightgrey)

---

## Overview

This repository contains the implementation of **Project 3** for the *Fundamentals of Information Retrieval and Web Search* course. The project builds a complete, from-scratch **ranked retrieval system** over the NLTK **Reuters** news corpus (10,788 documents).

The system follows the classical **Vector Space Model (VSM)**:

1. The corpus is loaded as pre-tokenized documents and stored in an inverted index.
2. Every term is weighted with **TF–IDF**, computed as `log10(1 + tf) * log10(N / df)`.
3. Document and query vectors are **L2-normalized**.
4. Documents are ranked by **cosine similarity** with the query, and the **top 10** results are reported.
5. **Query latency** is measured for each of ten predefined queries and reported in human-readable units.

The repository also ships the evaluation artifacts: a saved retrieval log (`اسناد بازیابی شده.txt`), console screenshots of every query, and the Persian project report (`گزارش/Report.pdf`).

---

## Objectives

The implementation is driven by the project specification (`IR_Project3.pdf`):

| # | Objective | Where it is implemented |
|---|-----------|-------------------------|
| 1 | Load and prepare the Reuters corpus | `data.pkl` generation block + `pickle.load` at module level |
| 2 | Build an inverted index with term/document statistics | `build_inverted_index()` |
| 3 | Compute TF, IDF, and the final TF–IDF weight | `build_wt_matrix()` |
| 4 | Normalize document and query vectors | `normalization()` |
| 5 | Implement the retrieval function (query vector → ranking) | `main()` |
| 6 | Rank documents by cosine similarity | `cosine_simularity()` + `deque(maxlen=10)` |
| 7 | Measure response time for ten queries | `time.perf_counter()` inside `main()`, formatted by `format_time()` |
| 8 | Analyze retrieval quality and latency | `گزارش/Report.tex` / `Report.pdf` (Precision@10 and timing tables) |

---

## Key Features

- **Inverted index with sorted posting lists** — postings are kept in lexicographic document-ID order using `bisect.insort`, so posting lists stay ordered without a final sort pass.
- **TF–IDF weighting** — `log10(1 + tf) * log10(N / df)`, where `df` accounts for occurrences of the term inside the query as well, so query terms are scored against the same collection statistics as documents.
- **L2 vector normalization** — both document vectors and the query vector are divided by their Euclidean norm, which makes the cosine similarity a pure dot product of normalized weights.
- **Top-10 ranking** — scores for all 10,788 documents are computed, sorted ascending, and the ten highest-scoring documents are extracted with a `deque(maxlen=10)`.
- **Per-query latency measurement** — timing starts immediately before index/weight construction for the query and stops after ranking; results are auto-formatted as µs, ms, s, or min.
- **Batch evaluation of ten queries** — ten domain-diverse queries (oil, banking, interest rates, agriculture, macroeconomics, gold, electronics, equities, FX, trade) are executed sequentially, each printing its result list, latency, and query length.
- **Reproducible corpus snapshot** — the tokenized corpus is cached to `data.pkl` so repeated runs skip tokenization entirely.
- **Documented experiments** — the script retains commented-out blocks for lowercasing, stopword removal, stemming, lemmatization, lossy pruning, top-k term truncation, punctuation/number removal, and index-size profiling with `pympler`. These are *not* part of the active pipeline (see [Limitations](#limitations)).

---

## How It Works

### Data structures

| Variable | Type | Purpose |
|----------|------|---------|
| `data` | `list[tuple[str, list[str]]]` | Corpus: `(doc_id, tokens)` pairs loaded from `data.pkl` |
| `doc_dict` | `dict[str, list[str]]` | Forward index: `doc_id → tokens` |
| `invertedIndex` | `dict[str, dict]` | `term → {"Doc_List": [doc_id, ...]}` (sorted posting list) |
| `wt` | `dict[str, dict[str, float]]` | Raw TF–IDF weights: `term → {doc_id or query: weight}` |
| `normalize` | `dict[str, dict[str, float]]` | L2-normalized weights per document and per query |

### Pipeline

```
data.pkl ──► build_doc_dictionary() ──► build_inverted_index()
                                              │
query ──────────────► build_wt_matrix(query) ─┤
                                              ▼
                                      normalization(query)
                                              │
                                              ▼
                       cosine_simularity(query, doc) for every doc
                                              │
                                              ▼
                        sort scores ──► top-10 (deque) ──► print + timing
```

### Function reference

| Function | Description |
|----------|-------------|
| `build_doc_dictionary()` | Populates `doc_dict` with the token list of every document. |
| `build_inverted_index()` | Builds `invertedIndex`, inserting each document ID into the term's posting list with `bisect.insort`. |
| `build_wt_matrix(query)` | Computes `tf`, `df` (including query occurrences) and the TF–IDF weight for every (term, document) pair, plus the query's own weights. |
| `normalization(query)` | Computes the Euclidean length of every document vector and of the query vector, then stores normalized weights in `normalize`. |
| `cosine_simularity(query, doc)` | Dot product of the normalized query and document vectors over the query's terms. |
| `format_time(seconds)` | Formats a duration as µs / ms / s / min. |
| `main(query)` | Runs the full retrieval pipeline for one query, prints the top-10 documents, the latency, and the query length. |

---

## Technologies Used

| Category | Technology |
|----------|------------|
| Language | Python 3 (verified on CPython 3.14.3) |
| NLP / corpus | NLTK 3.9.4 — `nltk.corpus.reuters`, `nltk.corpus.stopwords`, `nltk.tokenize.word_tokenize` |
| Retrieval model | Vector Space Model, TF–IDF weighting, cosine similarity |
| Standard library | `os`, `math`, `time`, `pickle`, `bisect`, `string`, `collections.deque` |
| Data format | Python pickle (`data.pkl`) |
| Reporting | LaTeX + XePersian (`گزارش/Report.tex`) compiled to `Report.pdf` |
| IDE config | VS Code Python environment settings (`.vscode/settings.json`) |

---

## Project Structure

```
Project3/
├── IR_Project3.py              # Main script: index construction, TF-IDF, cosine ranking, timing
├── data.pkl                    # Pickled tokenized Reuters corpus (10,788 docs) — not tracked by Git
├── requirements.txt            # Currently empty; dependencies are listed below
├── IR_Project3.pdf             # Project specification / assignment statement
├── README.md                   # This file
├── .gitignore                  # Ignores project3_venv/, *.pkl, *.pyc, __pycache__/, logs/
├── .vscode/
│   └── settings.json           # VS Code Python project / venv configuration
├── اسناد بازیابی شده.txt        # Saved retrieval log: top-10 documents per query with scores
└── گزارش/                       # Persian project report and its assets
    ├── Report.tex              # LaTeX source of the report
    ├── Report.pdf              # Compiled report (methodology, tables, charts)
    ├── Report.aux / Report.log / Report.synctex.gz   # LaTeX build artifacts
    ├── 1.png … 4.png           # Console screenshots of the ten queries
    ├── logo_birjand.png        # University logo used in the report
    └── Niloofar.ttf / NiloofarBd.ttf                 # Persian fonts for XePersian
```

> `data.pkl` is **excluded from version control** by `.gitignore` (`*.pkl`). A fresh clone therefore does not contain the corpus cache — see [Preparing the corpus](#4-preparing-the-corpus-datapkl).

---

## Installation and Setup

### Prerequisites

- **Python 3.10+** (the bundled environment uses CPython 3.14.3)
- **pip**
- **~15 MB of disk space** for the corpus cache and NLTK data
- A terminal. The script calls `os.system('cls')` to clear the screen, which is **Windows-specific**; on Linux/macOS the call is harmless (it prints a "command not found" message) and execution continues.

### 1. Clone the repository

```bash
git clone https://github.com/AlirezaVaghei85/Information-Retrieval-Project3.git
cd Information-Retrieval-Project3
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv project3_venv

# Windows
project3_venv\Scripts\activate

# Linux / macOS
source project3_venv/bin/activate

pip install nltk==3.9.4
```

> `requirements.txt` in this repository is currently empty, so `pip install -r requirements.txt` installs nothing. Install `nltk` directly with the command above (or add `nltk==3.9.4` to `requirements.txt` yourself).

### 3. Download the required NLTK data

```bash
python -m nltk.downloader stopwords reuters punkt punkt_tab
```

| Resource | Required by |
|----------|-------------|
| `stopwords` | Loaded at module import time (`stopwords.words('english')`), so it is needed for **every** run |
| `reuters` | Only needed to regenerate `data.pkl` |
| `punkt`, `punkt_tab` | Only needed for `word_tokenize` when regenerating `data.pkl` |

### 4. Preparing the corpus (`data.pkl`)

`data.pkl` is not committed to the repository. Regenerate it once with the block that is already present (commented out) at the top of `IR_Project3.py` — equivalent standalone command:

```python
import pickle
import nltk
from nltk.corpus import reuters
from nltk.tokenize import word_tokenize

nltk.download("reuters")
nltk.download("punkt")
nltk.download("punkt_tab")

data = []
for doc_id in reuters.fileids():
    text = reuters.raw(doc_id)          # raw document text
    tokens = word_tokenize(text)        # NLTK tokenization
    data.append((doc_id, tokens))       # (doc_id, tokens)

with open("data.pkl", "wb") as f:
    pickle.dump(data, f)

print("Total number of documents:", len(data))   # 10788
```

Run it from the project root so that `data.pkl` is written next to `IR_Project3.py`. The generated file is ~11 MB and contains 10,788 `(doc_id, tokens)` pairs.

---

## Usage

Run the script from the project root:

```bash
python IR_Project3.py
```

The script:

1. loads `data.pkl`,
2. builds the forward index and the inverted index,
3. executes the ten predefined queries one after another,
4. prints, for each query, the ten highest-scoring documents, the search latency, and the query length.

### Changing the queries

Queries are hard-coded at the bottom of `IR_Project3.py`:

```python
print("Query 1: oil price increase in international markets")
main("oil price increase in international markets")
```

To evaluate your own query, call `main()` with a whitespace-separated query string, e.g.:

```python
main("crude oil prices OPEC")
```

> **Note:** the TF–IDF weights are rebuilt from scratch for every query (`build_wt_matrix` + `normalization` iterate over the whole vocabulary and collection), which is why each query costs several seconds. See [Limitations](#limitations).

---

## Example Output

Actual console output of the first query on a test machine:

```text
Query 1: oil price increase in international markets
docID: test/15939  Score: 0.12922306030277791
docID: test/18213  Score: 0.13087260423905286
docID: training/834  Score: 0.13778269956358527
docID: test/15607  Score: 0.13789827602713833
docID: test/20032  Score: 0.14707519050107892
docID: training/4474  Score: 0.14965327180254942
docID: training/127  Score: 0.15781620399973378
docID: test/16649  Score: 0.16405009637328338
docID: test/16607  Score: 0.17348591228756471
docID: test/18746  Score: 0.18205931232668332
time of search: 4.7011 s
Query Length: 6
```

Each block reports:

- `docID` — Reuters document identifier (`training/…` or `test/…` split),
- `Score` — cosine similarity between the query vector and the document vector,
- `time of search` — wall-clock latency for that query,
- `Query Length` — number of whitespace-separated terms in the query.

Because scores are collected with an ascending sort and the last ten items are kept, the printed list is ordered **from lowest to highest** similarity — the last line is the best match.

The same run is archived in `اسناد بازیابی شده.txt` (100 result lines = 10 queries × 10 documents) and in the screenshots below.

---

## Results

### Corpus and index statistics

Measured on the bundled `data.pkl` (NLTK Reuters, all 10,788 documents):

| Structure | Size / Count |
|-----------|--------------|
| Documents | 10,788 |
| Vocabulary size (unique terms) | 62,856 |
| Number of postings (term–document pairs) | 896,619 |
| Average document length | 143.62 tokens |

### Retrieval quality — Precision@10

Reported in `گزارش/Report.tex`:

| Query | Precision@10 |
|-------|--------------|
| oil price increase in international markets | 0.7 |
| bank mergers and acquisition news | 0.5 |
| U.S. interest rate policy changes | 0.2 |
| agricultural wheat production forecasts | 0.3 |
| economic growth in Asia during 1980s | 0.1 |
| gold trading and mining companies | 1.0 |
| export regulations for electronics industry | 0.2 |
| stock market crash predictions | 0.2 |
| currency exchange fluctuations in Europe | 0.3 |
| trade agreements between Japan and the U.S. | 0.3 |

### Response time

The report records ~2.80–2.92 s per query (mean ≈ 2.84 s) on the author's machine; the same script measured ≈4.6–4.8 s per query on the verification machine. Latency is dominated by rebuilding the TF–IDF weight matrix and normalizing all 10,788 document vectors for every query, so absolute numbers are hardware-dependent.

### Console screenshots

**Queries 1–3** — oil prices, bank mergers, U.S. interest rates

![Query results 1-3](%DA%AF%D8%B2%D8%A7%D8%B1%D8%B4/1.png)

**Queries 4–6** — wheat production, Asian growth, gold mining

![Query results 4-6](%DA%AF%D8%B2%D8%A7%D8%B1%D8%B4/2.png)

**Queries 7–9** — electronics exports, market crashes, European currencies

![Query results 7-9](%DA%AF%D8%B2%D8%A7%D8%B1%D8%B4/3.png)

**Query 10** — Japan–U.S. trade agreements

![Query result 10](%DA%AF%D8%B2%D8%A7%D8%B1%D8%B4/4.png)

The full write-up — methodology, index-size table, timing table, Precision@10 table, and the *Query Length vs. Response Time* chart — is in [`گزارش/Report.pdf`](%DA%AF%D8%B2%D8%A7%D8%B1%D8%B4/Report.pdf).

---

## Dependencies

| Package | Version | Role |
|---------|---------|------|
| `nltk` | 3.9.4 (verified) | Corpus access (`reuters`), tokenization (`word_tokenize`), English stopword list |
| `joblib` | 1.5.3 | Transitive dependency of NLTK |
| `regex` | 2026.5.9 | Transitive dependency of NLTK |
| `tqdm` | 4.68.3 | Transitive dependency of NLTK |
| `click` | 8.4.1 | Transitive dependency of NLTK |
| `colorama` | 0.4.6 | Transitive dependency of NLTK |

Everything else (`os`, `math`, `time`, `pickle`, `bisect`, `string`, `collections`) ships with the Python standard library.

---

## Limitations

These are properties of the current implementation, not of the model in general:

- **No preprocessing in the active pipeline.** Documents are indexed as the raw `word_tokenize` output, so case, punctuation, and inflections are not normalized. `PorterStemmer`, `WordNetLemmatizer`, and the stopword list are imported/loaded but only used in the commented-out experiment blocks.
- **Weights are recomputed per query.** `build_wt_matrix()` and `normalization()` rebuild the full weight matrix and every document norm on each call instead of being computed once at index time — the main source of the multi-second latency.
- **In-memory only.** No index is persisted to disk; the inverted index is rebuilt from `data.pkl` on every run.
- **Fixed result depth.** The top-10 cut-off is hard-coded via `deque(maxlen=10)`.
- **Hard-coded queries.** There is no CLI argument parsing or interactive prompt in the active code path (an interactive `input()` block exists but is commented out).
- **Windows-oriented console handling.** `os.system('cls')` is used to clear the screen.

---

## Future Improvements

- Compute TF–IDF weights and document norms **once at index time**, and persist the index (e.g. pickle or SQLite) so queries become near-instant.
- Enable and benchmark the existing preprocessing blocks (lowercasing, stopword removal, Porter stemming, WordNet lemmatization) and compare Precision@10 across the variants.
- Add `argparse` / interactive query input and a configurable result depth (`-k`).
- Support ranked retrieval over arbitrary query sets with automatic Precision@k evaluation.
- Replace the pure-Python scoring loop with `numpy`/`scipy` sparse matrices for large collections, or move to a dedicated engine (Elasticsearch, Lucene) for production scale.
- Add unit tests for `build_wt_matrix`, `normalization`, and `cosine_simularity`, and populate `requirements.txt` with pinned versions.

---

## References

- Salton, G., Wong, A., & Yang, C. S. (1975). *A Vector Space Model for Automatic Indexing.* Communications of the ACM, 18(11).
- Bird, S., Klein, E., & Loper, E. *Natural Language Processing with Python* — NLTK documentation for the Reuters corpus: <https://www.nltk.org/book/ch02.html>
- Project specification: [`IR_Project3.pdf`](IR_Project3.pdf)

---

## Author

**Alireza Vaghei** — Fundamentals of Information Retrieval and Web Search, University of Birjand.

Repository: <https://github.com/AlirezaVaghei85/Information-Retrieval-Project3>
