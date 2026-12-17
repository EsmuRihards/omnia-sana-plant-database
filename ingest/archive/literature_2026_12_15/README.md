# Literature ingestion - 2026-12-15 workbook (2,315 papers)

Source: `outputs/plant-literature-2026-12-15/Omnia-Sana-research-consolidated.xlsx`
Applied: 2026-12-17. REF-5811 .. REF-8125.

## What was added

- 2,315 `@article` entries appended to `bibliography.bibtex` as a sorted block
  (pure addition; the existing 4,585 entries are untouched).
- Each new REF id merged into its plant's `references[]` bucket, across all 189
  plants.

## What was deliberately NOT added

No `indications`, `actions`, `contraindications`, `drug_class_interactions` or
`pairings` wiring. `build/symptoms.json` is byte-identical before and after, and
no indication's `evidence` value moved. Claim wiring needs per-claim provenance
and second-model verification (DATA_PRINCIPLES section 2); a screen over the
workbook's free-text `Health topic` column was built, inspected and rejected as
unsafe. See `reports/research-integration-2026-12-17.md` section 11 and
`reports/indication-candidates-2026-12-17.json`.

## Files

| File | What it is |
| --- | --- |
| `verify_metadata.py` | row-by-row check against NCBI `efetch` (title, year, journal, authors, DOI, PMC, species, publication type, corrections) |
| `generate_entries.py` | builds the BibTeX block and the plant wiring map |
| `apply.py` | appends the block and patches each `references:` list textually (never a yaml round-trip, which would reflow `internal_notes`) |
| `manifest.json` | one row per paper: workbook id -> REF id -> citation key -> plant -> study_type |
| `study_type_map.json` | the assigned tier per workbook paper id |
| `hold_adjudication.json` | the 12 `Hold` papers, each with verdict, basis and caveat |
| `shared_registrations.json` | the 8 trial registrations carrying more than one paper |

## Gotchas worth keeping

- **`.//ArticleIdList/ArticleId` in PubMed efetch XML also matches each paper's
  cited reference list.** Scoping to `PubmedData/ArticleIdList` is required, or
  you compare a row against the DOIs of other papers' references. Unscoped, this
  reported 1,639 false DOI mismatches and 2,230 false PMC mismatches.
- Crossref `container-title` is the cleanest journal name, but Crossref titles
  carry publisher markup (`&lt;i&gt;`, `&amp;`, non-breaking hyphens) and in one
  case (`10.3332/ecancer.2013.290`) the journal name in place of the article
  title. Title precedence is PubMed > workbook > Crossref.
- `study_type` drives base score AND the human-volume bonus, so every `rct` tag
  was corroborated against NLM publication type or the paper's own abstract.
  P119 was downgraded to `clinical` because neither exists for it.
- 18 papers share 8 trial registrations. The score bonus counts the NUMBER of
  human sources, so wiring two reports of one trial to one indication inflates
  it. Check `shared_registrations.json` before wiring.
