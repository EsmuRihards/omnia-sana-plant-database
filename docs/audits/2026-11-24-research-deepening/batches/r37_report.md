# Research-deepening batch 37 (2026-12-07)

**Plants:** vervain, speedwell, cramp bark, sweet violet, heartsease.

**Sources searched:** PubMed (5 query families), Europe PMC, ClinicalTrials.gov and OpenAlex.
- **Name overrides:** added for all five plants (including the Turkish "gilaburu" and Persian "Banafsheh" names).
- **Traps avoided:**
  - Blue vervain (*Verbena hastata*) and lemon verbena (*Aloysia*).
  - Ivy-leaved speedwell.
  - *Viola verecunda*.
  - Homoeopathic *Viburnum opulus* dilutions.

**Outcome:**
- **Search volume:** about 130 PubMed hits (sweet violet about 55, vervain about 35) and about 25 abstracts read.
- **New references:** 7 (REF-5738..5744).
- **Symptom-tool pairs:** 1,532 -> 1,534.
- **Checks:** validate passes, with refs cited 4,519 / declared 4,519. The species audit raised no flags on the new references (105 suspects, unchanged).
- **Files:** change log `r37_changes.tsv`; fixer `../fix_r37.py`.

## Score changes

| Plant | Symptom | Before | After | Why |
| --- | --- | --- | --- | --- |
| Vervain | oral health | new | 5 | 2016 multicentre RCT in 260 people with gingivitis: a vervain decoction rinse plus brushing and flossing lowered gum and plaque scores more than brushing and flossing alone |
| Sweet violet | skin irritation | 1 (inferred) | 5 (verified) | 2019 RCT in 57 haemodialysis patients: massage with violet oil eased itch and dry skin more than massage alone |
| Sweet violet | anxiety | new | 5 | 2021 triple-blind RCT in 84 postmenopausal women: violet syrup lowered anxiety scores more than placebo (same trial as the held sleep paper) |

## Safety and other tool data

- **Vervain:**
  - New pregnancy caution (animal data): in a 2019 OECD study in pregnant rats, fetal weight fell, embryo loss rose and fetal bones formed incompletely at high doses. This supports the existing "avoid in pregnancy" caution.
  - New genotoxicity info note: mutagenic in a bacterial test, but no DNA damage in rats.
- **Cramp bark:**
  - New info note: the fruit-juice extract harmed kidney, liver and fat tissue in mice at 2,000 mg/kg a day for 28 days (no-adverse-effect level 500 mg/kg).
  - New info note: a commercial preparation inhibited some CYP enzymes in lab tests.

**Draft interactions:** none new. Fifteen are still pending.

## For the owner (queued for the end-of-campaign review)

1. **The sweet violet anxiety pair rests on a journal record with no PMID or DOI** (Hayat, 2021; DOAJ link). Its abstract exists only as an OpenAlex reconstruction, so the bibliography carries an editorial summary instead. It reports the same 84-woman Mashhad trial as the held sleep paper.
2. **Vervain's anxiety, insomnia and nervous-tension pairs still rest only on animal data.** No human trial of vervain alone was found.

## Gaps and settled plants

- **Vervain:** only the gingivitis trial is human evidence for vervain alone. Sinupret and other products are combinations.
- **Speedwell:** no human study; settled.
- **Cramp bark:**
  - The gilaburu ureteral-stone studies were retrospective or used an active comparator (tamsulosin), so no kidney or urinary pair.
  - Menstrual cramps still rest on traditional use; only homoeopathic studies exist.
- **Sweet violet:**
  - Insomnia (9, needs-review) and cough (6) were not padded.
  - Four further Iranian RCTs (allergic rhinitis, hot flushes, vaginal atrophy, children's fever) have no retrievable abstract.
- **Heartsease:** only combination products; settled.

## Rejected or not added (main reasons)

- **Combinations:**
  - Sinupret.
  - Violet + rose + coriander (migraine), violet + Echium + Physalis (BPH), saffron + lettuce + violet (insomnia).
  - Mahonia + heartsease ointment, elder + violet + calendula.
- **Active comparators:** violet vs metronidazole gel, violet syrup vs PEG, gilaburu vs tamsulosin.
- **Homoeopathic:** *Viburnum opulus* 3X and Q/30C.
- **No abstract:** the vervain contact-dermatitis letter, four sweet violet RCTs.
