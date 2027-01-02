# Architecture (as of week 1)

    files -> ingestion -> [claims -> matching -> provenance -> graph -> retrieval -> answer]

Only ingestion is built. Bracketed stages are planned in PLAN.md.

## Data models

- `models.py`: `Document`, `Claim`, `Relationship`, `OriginEstimate`.
- `ground_truth.py`: per document, the propositions it asserts, its stance and true origins,
  plus direct parent edges. It lives apart from pipeline inputs.

## Decisions

- **`src/reality/` package** instead of top-level folders under `src/`, so imports are
  unambiguous.
- **Document ID = hash(location + bytes).** Identical copies remain separate documents.
  Renaming a file changes its ID.
- **No invented metadata.** PDF creation dates and file times are not publication dates.
  Non-ISO dates are kept as raw text.
- **Citation signals are preserved** (links, footers, front matter).
- **Relationships need evidence** unless they are UNKNOWN; the schema enforces it.
- **Origins are a range.** Unresolved documents raise the upper bound, never the confirmed
  count.

## Known limitations

- No OCR: scanned PDFs are reported as failures.
- PDF text follows the file's internal order, which can scramble multi-column layouts.
- HTML boilerplate removal only drops scripts, styles and `<nav>`.
- Author and date come only from declared metadata, not from bylines in the body text.
- Relative links are stored as written.
