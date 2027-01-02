# Nine-week plan

Assumes one developer, part time. Each week ends with passing tests, a short note on
limitations, and a merge to `main`.

| Week | Focus | Deliverables | Done when |
|---|---|---|---|
| 1 | Foundation | Package layout, data models, ground-truth schema, PDF/TXT/MD/HTML ingestion, tests | A folder of mixed files becomes validated records; bad files are reported, not fatal |
| 2 | Synthetic data | Seeded generator: originals, copies, light edits, paraphrases, multi-hop summaries, citations, independent and contradicting observations, hidden provenance. A small hand-written challenge set | 300–500 documents, 30–50 propositions, byte-identical on rerun; no lineage leaks through filenames, dates or order |
| 3 | Claims | Replaceable extractor (rule-based first, LLM optional), normalization, embedding matcher with guards for numbers, negation, time and place | Extraction and matching precision/recall reported, including hard negatives |
| 4 | Provenance detection | Signals: shingle overlap, attribution phrases, shared references, chronology, similarity. Calibrated classifier with UNKNOWN abstention | Per-class precision/recall on a held-out split |
| 5 | Lineage graph | NetworkX graph, origin bounds, "why grouped?" paths, export | Lineage accuracy and origin estimation error measured; every edge shows its evidence |
| 6 | Retrieval | FAISS Top-K, deduplication baseline, provenance-aware reranker with configurable scoring; evidence-aware answers (template first, LLM optional) | All three run on the same queries through one interface |
| 7 | Experiments | Metrics module, false-consensus and independent-sources experiments, ablations, several seeds, timing | One command regenerates the report; results labelled synthetic |
| 8 | API and interface | FastAPI, Streamlit: upload, claims, graph, side-by-side comparison, metrics | The end-to-end flow works from the browser |
| 9 | Hardening and write-up | End-to-end tests, clean-machine setup, README with measured results and limitations, slack | Every item in the brief's definition of done is checked off |

## Decisions that shape later weeks

- **Data before detectors.** The generator comes in week 2, not phase 5, so every later
  component is measured from its first day.
- **Held-out data.** Thresholds are tuned on development seeds only. Test seeds use
  paraphrase templates the detectors never saw.
- **A strong baseline.** Deduplication gets the same tuning effort as the provenance method.
- **Provenance metrics.** Report direct edges and ancestor pairs separately, so finding
  A→C while missing B is visible and not silently counted as right.

## Riskiest research assumptions

1. **Lineage is recoverable from text.** A heavy paraphrase with no attribution may be
   indistinguishable from an independent observation. The correct output is UNKNOWN.
2. **Synthetic results transfer.** A detector can learn the generator's habits. Held-out
   templates and the hand-written set only partly address this.
3. **Claim matching respects fine distinctions.** Embeddings often score "rose 20%" and
   "fell 20%" as near neighbours, so similarity alone cannot merge claims.
4. **Direction is knowable.** Overlap shows that two texts are related, not which came
   first, and both may copy a third source that is not in the corpus.
