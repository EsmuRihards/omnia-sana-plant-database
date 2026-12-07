# Research-deepening campaign (started 2026-11-24)

Owner request (2026-11-24): work through the plants in batches of 5, find further scientific research on each
plant (medicinal properties and everything else the interactive tools use), read the papers properly so that a
source is only wired where it really supports the claim, add them to the database and make sure they reach the
tools. "Never force information - if there is none, there isn't."

Batch N = plants sorted by id, slice `[(N-1)*5, N*5)`; 189 plants = 38 batches.

## Method (per batch)

1. `rd_profile.py N` - what each record already holds, field by field, with the study_type of every ref.
2. `rd_search.py N` - multi-seam search; every hit marked HELD / SEEN / new.
   - PubMed families: human trials incl. untagged ones (HT), SR/MA (SR), safety and interactions (SAFE),
     observational (OBS), narrative reviews (REV).
   - ClinicalTrials.gov registrations with result PMIDs.
   - OpenAlex trial-worded works with no PMID (journals PubMed does not index; this is where most Iranian and
     Indian trials are).
   - `rd_epmc.py N` reruns Europe PMC separately (it returns 503 under load): non-MEDLINE records + full text.
   - Name clauses come from `batches/names_override.json` when the binomial alone misses the literature
     (black cohosh is mostly published as *Cimicifuga racemosa*; sweet flag as Vacha).
3. Read: `../2026-11-10-symptom-audit/deep_efetch.py PMID...` (verbatim PubMed abstracts) and `rd_doi.py DOI...`
   (Crossref / OpenAlex abstract for non-PubMed papers); blocked pages via the web-fetch agent; PDFs via pypdf.
4. Judge every candidate on the osdb-source-citations sequence (held? species? single herb? claim? direction?
   identity?), the DATA_PRINCIPLES invariants and the owner rules:
   - a new symptom pair needs an SR/MA or RCT of the species that names the symptom and finds benefit (12a);
   - lab-only evidence never makes a pair (owner direction 2026-11-16: pairs need human evidence); it goes to
     actions, constituents or safety;
   - no-effect studies go to `null_result_ids` (7); superseded review versions are not cited (11);
   - a pair the plant's own safety note forbids is not added (12d); signature compounds count, labelled (10);
   - duplicate publications of one trial are cited once;
   - new herb-drug interactions are always `draft` (owner sign-off).
5. `fix_rNN.py` (fixlib ops for indications/actions/bucket + `rd_fix.py` ops for constituents, safety, dosage,
   preparations, interactions, monograph blocks), all-or-nothing; then validate, `audit_species.py`, build,
   compare scores, commit, push, sync the site, verify live.

REF ids for this campaign come from a reserved block starting at **REF-5001** (a parallel session allocates
4029+, 4201+, 4301+). Work happens in the worktree `wt/osdb-research-deepening` (branch `research-deepening`),
rebased onto `osdb/main` before each push, because another session edits the main checkout.

## Batch log

| Batch | Plants | New refs | Pairs | Report |
| --- | --- | --- | --- | --- |
| 1 | yarrow, sweet flag, black cohosh, ground elder, horse chestnut | REF-5001..5082 (82; 1 retracted ref deleted) | 1,405 -> 1,409 | `batches/r01_report.md` |
| 2 | agrimony, lady's mantle, garlic, aloe, lemon verbena | REF-5083..5131 (49) | 1,409 -> 1,415 | `batches/r02_report.md` |
| 3 | marshmallow, andrographis, dill, angelica, burdock | REF-5132..5168 (37) | 1,415 -> 1,417 | `batches/r03_report.md` |
| 4 | lesser burdock, bearberry, arnica, wormwood, mugwort (+ andrographis follow-up) | REF-5169..5186 (18) | 1,417 -> 1,420 | `batches/r04_report.md` |
| 5 | pleurisy root, astragalus, bacopa, birch, bistort | REF-5187..5204 (18) | 1,420 -> 1,422 | `batches/r05_report.md` |
| 6 | borage, boswellia, calendula, tea, peach-leaved bellflower | REF-5205..5230 (26) | 1,422 -> 1,428 | `batches/r06_report.md` |
| 7 | hemp, shepherd's purse, chili pepper, caraway, centaury | REF-5231..5249 (19) | 1,428 -> 1,434 | `batches/r07_report.md` |
| 8 | gotu kola, fireweed, greater celandine, cassia, true cinnamon | REF-5250..5269 (20) | 1,434 -> 1,439 | `batches/r08_report.md` |
| 9 | blessed thistle, coffee, cordyceps, coriander, midland hawthorn | REF-5270..5286 (17) | 1,439 -> 1,441 | `batches/r09_report.md` |
| 10 | common hawthorn, saffron, cumin, turmeric, artichoke | REF-5287..5314 (28) | 1,441 -> 1,453 | `batches/r10_report.md` |
| 11 | wild carrot, wild yam, echinacea, cardamom, eleuthero | REF-5315..5341 (27) | 1,453 -> 1,455 | `batches/r11_report.md` |
| 12 | couch grass, small-flowered willowherb, field, shady and wood horsetail | REF-5342..5345 (4) | 1,455 -> 1,455 | `batches/r12_report.md` |
| 13 | California poppy, eucalyptus, eyebright, meadowsweet, dropwort | REF-5346..5355 (10) | 1,455 -> 1,459 | `batches/r13_report.md` |
| 14 | fennel, birch polypore, white bedstraw, cleavers, lingzhi | REF-5356..5373 (18) | 1,459 -> 1,463 | `batches/r14_report.md` |
| 15 | gentian, water avens, ginkgo, licorice, gymnema | REF-5374..5390 (17) | 1,463 -> 1,467 | `batches/r15_report.md` |
| 16 | witch hazel, devil's claw, ivy leaf, lion's mane, hibiscus | REF-5391..5403 (13) | 1,467 -> 1,468 | `batches/r16_report.md` |
| 17 | sea buckthorn, hops, goldenseal, St John's wort, hyssop | REF-5404..5420 (17) | 1,468 -> 1,472 | `batches/r17_report.md` |
| 18 | chaga, elecampane, juniper, field scabious, wild lettuce | REF-5421..5425 (5) | 1,472 -> 1,472 | `batches/r18_report.md` |
| 19 | white dead-nettle, bay laurel, lavender, shiitake, motherwort | REF-5426..5466 (41) | 1,472 -> 1,482 | `batches/r19_report.md` |
| 20 | flaxseed, yellow loosestrife, Oregon grape, mallow, horehound | REF-5467..5482 (16) | 1,482 -> 1,484 | `batches/r20_report.md` |
| 21 | chamomile, lemon balm, peppermint, bitter melon, noni | REF-5483..5520 (38) | 1,484 -> 1,489 | `batches/r21_report.md` |
| 22 | catnip, black seed, holy basil, evening primrose, olive | REF-5521..5544 (24) | 1,489 -> 1,498 | `batches/r22_report.md` |
| 23 | field restharrow, marjoram, oregano, yellow woodsorrel, European cranberry | REF-5545..5547 (3) | 1,498 -> 1,499 | `batches/r23_report.md` |
| 24 | Asian ginseng, passionflower, guarana, pelargonium, butterbur | REF-5548..5569 (22) | 1,499 -> 1,503 | `batches/r24_report.md` |
| 25 | parsley, anise, Scots pine, kava, ribwort plantain | REF-5570..5597 (28) | 1,503 -> 1,511 | `batches/r25_report.md` |
| 26 | greater plantain, oyster mushroom, tormentil, cowslip, selfheal | REF-5598..5611 (14) | 1,511 -> 1,516 | `batches/r26_report.md` |
| 27 | pygeum, wild cherry, psilocybin mushroom, lungwort, Japanese knotweed | REF-5612..5626 (15) | 1,516 -> 1,516 | `batches/r27_report.md` |
| 28 | rhodiola, marsh Labrador tea, blackcurrant, dog rose, Japanese rose | REF-5627..5635 (9) | 1,516 -> 1,519 | `batches/r28_report.md` |
| 29 | blackberry, raspberry leaf, sorrel, butcher's broom, white willow | REF-5636..5643 (8) | 1,519 -> 1,519 | `batches/r29_report.md` |
| 30 | chia, sage, rosemary, elder, soapwort | REF-5644..5654 (11) | 1,519 -> 1,522 | `batches/r30_report.md` |
| 31 | schisandra, figwort, American skullcap, saw palmetto, milk thistle | REF-5655..5666 (12) | 1,522 -> 1,523 | `batches/r31_report.md` |
| 32 | Canadian goldenrod, European goldenrod, wood betony, chickweed, comfrey | REF-5667..5669 (3) | 1,523 -> 1,523 | `batches/r32_report.md` |
| 33 | clove, feverfew, tansy, dandelion, cacao | REF-5670..5678 (9) | 1,523 -> 1,524 | `batches/r33_report.md` |
| 34 | wild thyme, thyme, linden, ajwain, turkey tail | REF-5679..5691 (13) | 1,524 -> 1,524 | `batches/r34_report.md` |
| 35 | red clover, white clover, fenugreek, coltsfoot, stinging nettle | REF-5692..5709 (18) | 1,524 -> 1,528 | `batches/r35_report.md` |
| 36 | American cranberry, bilberry, valerian, dense-flowered mullein, great mullein | REF-5710..5737 (28) | 1,528 -> 1,532 | `batches/r36_report.md` |
| 37 | vervain, speedwell, cramp bark, sweet violet, heartsease | REF-5738..5744 (7) | 1,532 -> 1,534 | `batches/r37_report.md` |
| 38 | chasteberry, ashwagandha, corn silk, ginger | REF-5745..5767 (23) | 1,534 -> 1,543 | `batches/r38_report.md` |
