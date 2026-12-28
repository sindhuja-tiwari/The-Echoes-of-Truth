# RE:ALITY
## PART I — BORROWED TRUTH
### *The Echoes of Truth*

![RE:ALITY — Borrowed Truth](assets/reality-borrowed-truth.webp)

> **Ten voices. One source. A thousand repetitions.**

Imagine finding ten documents that all confirm the same fact.

Would you trust it?

What if nine of them simply repeated the first?

What if an AI system retrieved all ten, interpreted their agreement as corroboration, and confidently presented a conclusion supported by just one original source?

This is the problem of **borrowed truth**.

Most Retrieval-Augmented Generation (RAG) systems measure how relevant retrieved information is. Far fewer ask whether apparently separate pieces of evidence are actually independent.

**RE:ALITY begins by questioning the evidence itself.**

---

## The Research Problem

Semantic similarity is not source independence.

Two documents can express the same claim because:
- One copied the other.
- Both paraphrased a common source.
- One summarized another summary.
- Both independently observed the same event.

These relationships matter. Repetition can create the illusion of consensus, while genuine independent observations may be overlooked.

**Research question:** Can we make retrieval systems distinguish repeated information from independent corroboration?

## The Proposed Approach

Build a provenance-aware retrieval system that traces claims across documents and uses their origins to influence evidence ranking.

The system will have five core stages:

1. **Claim extraction** — Extract atomic factual claims from documents, preserving their locations and metadata.
2. **Claim matching** — Identify equivalent or closely related claims despite differences in wording.
3. **Provenance detection** — Estimate whether claims are copied, paraphrased, summarized, cited, independently observed, or of unknown origin.
4. **Lineage reconstruction** — Build a graph connecting documents, claims, and their identifiable sources.
5. **Provenance-aware retrieval** — Combine semantic relevance with source-lineage information to avoid treating dependent repetitions as independent evidence.

An important constraint: similar wording does not prove copying. The system must represent uncertainty rather than invent source relationships.

## System Architecture

```text
        DOCUMENT COLLECTION
                 |
                 v
          CLAIM EXTRACTION
                 |
                 v
         CLAIM NORMALIZATION
                 |
                 v
        PROVENANCE DETECTION
                 |
                 v
        EVIDENCE LINEAGE GRAPH
                 |
           USER QUERY
                 |
                 v
         SEMANTIC RETRIEVAL
                 |
                 v
      PROVENANCE-AWARE RERANKING
                 |
                 v
        EVIDENCE-AWARE RESPONSE
```

## The Evidence Lineage Graph

The graph is the central data structure of the project.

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

This representation allows the system to distinguish ten documents from ten independent origins.

It also allows uncertain relationships to remain uncertain.

## Experimental Design

The first experiment will deliberately create a false consensus.

Construct a dataset where:
- One original document makes a false claim.
- Multiple documents copy or paraphrase it.
- Further documents summarize those repetitions.
- Two genuinely independent observations provide contradictory evidence.

The system must identify the shared lineage instead of mistaking repeated documents for independent support.

### Dataset

| Element | Initial target |
|---|---:|
| Documents | 300–500 |
| Original claims | 30–50 |
| Document types | Originals, copies, paraphrases, summaries, independent observations |
| Source relationships | Known ground truth for controlled experiments |

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| Provenance precision | Are inferred source relationships correct? |
| Provenance recall | Are genuine relationships detected? |
| Lineage reconstruction accuracy | Are documents grouped under the correct origins? |
| Independent-source estimation error | How accurately are independent origins estimated? |
| False consensus rate | How often are repetitions mistaken for corroboration? |

### Baselines

Compare three retrieval strategies:

1. **Standard Top-K RAG** — Retrieves by semantic relevance.
2. **Deduplication-based RAG** — Removes exact and near-duplicate documents.
3. **Provenance-aware RAG** — Uses claim relationships and source lineages during retrieval.

The objective is to establish whether provenance reasoning offers measurable improvements beyond ordinary deduplication.

## Initial Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Document processing | PyMuPDF, BeautifulSoup |
| Embeddings | Sentence Transformers |
| Claim extraction | LLM with structured output |
| Vector retrieval | FAISS |
| Graph representation | NetworkX |
| API | FastAPI |
| Evaluation | pandas, scikit-learn |

These are initial choices and can change as experiments reveal bottlenecks.

## Development Roadmap

- [ ] Define document, claim, and source data models.
- [ ] Build a controlled dataset with known provenance.
- [ ] Implement claim extraction and normalization.
- [ ] Implement provenance relationship detection.
- [ ] Construct the evidence lineage graph.
- [ ] Build the standard Top-K RAG baseline.
- [ ] Implement provenance-aware retrieval and reranking.
- [ ] Run false-consensus experiments.
- [ ] Compare against both baselines.
- [ ] Publish evaluation results and reproducible experiments.

## What This Project Does Not Assume

Independent evidence is not necessarily true. Repeated evidence is not necessarily false.

The system does not attempt to decide truth by counting sources. It attempts to establish **where evidence comes from, how it is related, and how much independent support a claim actually has.**

---

## RE:ALITY — A Three-Part Series

| Part | Title | The question |
|---|---|---|
| I | **Borrowed Truth** | Are these really independent sources? |
| II | **The Unobservable** | What can we actually know from the evidence? |
| III | **Same Name, New Meaning** | What if the meaning changes while the data stays the same? |

Three projects. Three weaknesses in how intelligent systems interpret information.

**First, question the evidence. Then question what can be known. Finally, question what the information means.**

---

*RE:ALITY — Part I: Borrowed Truth*  
*An investigation into provenance, evidence, and false consensus.*
