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

---

## Phase 2 (2026-12-18): audit, corrections and claim wiring

Phase 1 published all 2,315 papers to the bibliography and to plant-level
`references[]`, deliberately wiring no claims. Phase 2 audited that work for
factual faults and then wired the claims that survived reading.

### Audit of what Phase 1 published

- **`study_type` vs MeSH.** Every tag was checked against NLM's `Humans` /
  `Animals` headings (1,012 papers are MeSH-indexed; 1,303 are too recent).
  **Eight tags were wrong and are corrected here.** Seven were inflated to a human
  tier, one understated. The cause was a mapping that treated NLM's `Case Reports`
  publication type as human evidence: it describes the *form* of a paper, not the
  species of its subjects, and it promoted a two-dog veterinary case report
  (REF-6556) and a tortoise case report (REF-6964) to `clinical`. The rest are
  formulation or cosmetic papers whose human component is a tolerability test on
  8 to 16 volunteers.
- **No under-tagging.** No preclinical/traditional/narrative entry turned out to
  be a human trial.
- **207 preclinical entries carry MeSH `Humans`** without `Animals`. All are in
  vitro work on human cell lines, correctly tagged.
- **`summary` vs abstract.** All 818 editorial summaries were checked for a
  positive claim contradicted by the paper's own abstract. **None was wrong.** The
  19 flagged were secondary-outcome nulls, and the summaries state their own
  caveats.
- **Corrections.** Seven published corrections are now recorded in
  `integrity_note`. One (REF-6188) was not flagged in the workbook and was found
  via Crossref update relations. REF-6180's corrigendum was read in full: the
  route of administration is **oral**, not subcutaneous as first printed.

### Candidate review

121 of the 140 screened candidates would create or move a public evidence score,
and each was read against its abstract: **50 wired, 71 rejected.** The dominant
failure modes were null results read as benefit, multi-ingredient products,
outcome substitution (a biomarker measured where the topic column named a
disease), and condition homonyms. Full verdicts in
`reports/candidate-review-2026-12-18.md`.

### What was wired

- 34 references added to 28 existing indications.
- 13 new indications, all `status: needs-review` (DATA_PRINCIPLES section 2: a
  claim-bearing edit stays unverified until a different model re-derives it).
- **13 no-effect studies recorded in `null_result_ids`.** Three of these would
  otherwise have pushed a pair to 10/10 on a trial that found nothing
  (REF-7391 bronchitis, REF-6212 pain, REF-8100 pain).
- 3 indication notes rewritten where the new evidence made them stale: two pairs
  read "inferred from anti-inflammatory action" and now carry a real human study.

Net effect: 24 scores moved (all upward, all reconstructable from the refs
added), 13 pairs became visible in the Symptom tool, none disappeared.

### Why `internal_notes` was not touched

Appending to an existing wrapped `internal_notes` scalar means re-emitting it,
and PyYAML re-wraps it. CLAUDE.md forbids that reflow. Provenance for this batch
lives in the commit message, this file, and the two reports.

### Gotchas added in phase 2

- **Locate BibTeX entries before matching inside them.** A pattern like
  `@\w+\{ (?:[^\n]*\n)*? note = \{REF-x\}` crosses entry boundaries and silently
  reads a *different* entry. Find `(start,end)` spans first, then select by ref.
- **`yaml.safe_dump` does not round-trip these files.** 0 of 189 survive it
  unchanged since the `summary: >-` blocks landed. Patch indications textually;
  render only the new fragment with `safe_dump(..., width=100)`.
- **`reference_ids: []` exists.** Two inferred-only pairs store an empty *inline*
  list; a patcher that only matches the block form will append a second
  `reference_ids:` key and drop the original.
