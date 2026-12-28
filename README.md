# RE:ALITY

## PART I — BORROWED TRUTH

### The Echoes of Truth

> Ten voices. One source. A thousand repetitions.

Imagine finding ten documents that confirm the same fact.

Would you call that ten independent pieces of evidence?

What if nine simply repeated the first?

And what if an AI system retrieved all ten, mistook repetition for corroboration, and confidently presented a conclusion backed by just one original source?

**This is borrowed truth.**

Most Retrieval-Augmented Generation (RAG) systems focus on finding relevant information. But relevance does not establish independence. Similarity does not establish origin. And repetition does not establish truth.

RE:ALITY begins with a different question:

**Can an AI system understand not just what its evidence says, but where that evidence comes from?**

---

### Your next favorite trilogy: The Truth Protocol

<p align="center">
  <img src="https://raw.githubusercontent.com/sindhuja-tiwari/The-Echoes-of-Truth/main/assets/images/Screenshot%20%2815%29.png" alt="The Truth Protocol — Evidence Lineage" width="100%">
</p>

# The Research

## 1. The Problem: Relevance Isn't Independence

Two documents can express the same claim for fundamentally different reasons:

- One copied the other.
- Both paraphrased a common source.
- One summarized another summary.
- Both independently observed the same event.

A conventional similarity-based retrieval system may treat these documents as separate supporting evidence.

The result? **False consensus.**

The research question is whether retrieval systems can distinguish repeated information from genuinely independent corroboration.

## 2. The Proposed Solution

Build a **Provenance-Aware Retrieval-Augmented Generation System** that traces claims across documents, reconstructs their origins, and incorporates source relationships into evidence ranking.

### Core Pipeline

```mermaid
flowchart TD
    A[Document Collection] --> B[Claim Extraction]
    B --> C[Claim Normalization]
    C --> D[Provenance Detection]
    D --> E[Evidence Lineage Graph]
    F[User Query] --> G[Semantic Retrieval]
    G --> H[Provenance-Aware Reranking]
    E --> H
    H --> I[Evidence-Aware Response]
```

### Five Core Components

| Component | Responsibility |
|---|---|
| Claim Extraction | Extract atomic factual claims with document locations and metadata. |
| Claim Matching | Identify equivalent claims despite differences in wording. |
| Provenance Detection | Estimate copying, paraphrasing, summarization, citation and independent observation relationships. |
| Lineage Reconstruction | Build connections between documents, claims and identifiable sources. |
| Provenance-Aware Retrieval | Combine semantic relevance with source lineage during evidence ranking. |

An important constraint: **similar wording does not prove copying.** Uncertain relationships must remain uncertain.

## 3. The Evidence Lineage Graph

The central data structure of this project.

Instead of treating every document as an isolated source, represent the relationships through a graph.

**Nodes**
- Documents
- Atomic claims
- Original observations
- Identifiable sources

**Relationships**
- Contains
- Repeats
- Paraphrases
- Summarizes
- Cites
- Independently observes

This allows the system to distinguish ten documents from ten independent origins.

It also makes provenance uncertainty explicit rather than inventing relationships.

## 4. Experimental Design

### The False Consensus Experiment

Construct a controlled dataset designed to challenge conventional retrieval.

The experiment will contain:

1. An original document presenting a false claim.
2. Multiple documents copying or paraphrasing that claim.
3. Further documents summarizing those repetitions.
4. Two genuinely independent observations providing contradictory evidence.

**Objective:** Determine whether the system can reconstruct the shared lineage instead of mistaking repeated documents for independent support.

### Initial Dataset

| Element | Target |
|---|---|
| Documents | 300–500 |
| Original claims | 30–50 |
| Document types | Originals, copies, paraphrases, summaries and independent observations |
| Source relationships | Known ground truth |

### Evaluation Metrics

| Metric | What it measures |
|---|---|
| Provenance Precision | Correctness of inferred source relationships |
| Provenance Recall | Ability to detect genuine relationships |
| Lineage Reconstruction Accuracy | Correct reconstruction of document origins |
| Independent-Source Estimation Error | Accuracy of independent-origin estimation |
| False Consensus Rate | Frequency of repeated evidence being mistaken for independent corroboration |

### Baseline Comparison

Three retrieval strategies will be evaluated:

1. **Standard Top-K RAG** — Semantic relevance-based retrieval.
2. **Deduplication-Based RAG** — Removes exact and near-duplicate documents.
3. **Provenance-Aware RAG** — Uses claim relationships and source lineages during retrieval.

The central hypothesis is that provenance reasoning can offer measurable improvements beyond ordinary deduplication.

## 5. Initial Technology Stack

| Layer | Technology |
|---|---|
| Language | Python |
| Document Processing | PyMuPDF, BeautifulSoup |
| Embeddings | Sentence Transformers |
| Claim Extraction | LLM with structured output |
| Vector Retrieval | FAISS |
| Graph Representation | NetworkX |
| API | FastAPI |
| Evaluation | pandas, scikit-learn |

These are initial technology choices and may evolve as experiments reveal bottlenecks.

## 6. Development Roadmap

- [ ] Define document, claim and source data models.
- [ ] Build a controlled dataset with known provenance.
- [ ] Implement claim extraction and normalization.
- [ ] Implement provenance relationship detection.
- [ ] Construct the evidence lineage graph.
- [ ] Build the standard Top-K RAG baseline.
- [ ] Implement provenance-aware retrieval and reranking.
- [ ] Run false-consensus experiments.
- [ ] Compare against both baselines.
- [ ] Publish evaluation results and reproducible experiments.

## 7. What This Project Does Not Assume

Independent evidence is not necessarily true.

Repeated evidence is not necessarily false.

The objective is not to determine truth by counting sources. It is to establish where evidence originates, how sources relate, and how much independent support a claim actually has.

---

# RE:ALITY — A Three-Part Series

| Part | Title | Central Question |
|---|---|---|
| I | Borrowed Truth | Are these really independent sources? |
| II | The Unobservable | What can we actually know from the evidence? |
| III | Same Name, New Meaning | What if meaning changes while data stays the same? |

Three projects. Three weaknesses in how intelligent systems interpret information.

First, question the evidence. Then question what can be known. Finally, question what the information means.

---

*RE:ALITY — Part I: Borrowed Truth*

*An investigation into provenance, evidence, and false consensus.*
