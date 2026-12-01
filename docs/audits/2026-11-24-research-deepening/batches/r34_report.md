# Research-deepening batch 34 (2026-12-01)

**Plants:** wild thyme, thyme, linden, ajwain, turkey tail.

**Sources searched:** PubMed (5 query families), Europe PMC, ClinicalTrials.gov and OpenAlex.
- **Name overrides:** added for all five plants.
- **Species traps avoided:**
  - Shirazi thyme (*Zataria multiflora*) and *Thymus saturoides*.
  - Silver linden (*Tilia tomentosa*).
  - Turkey tail's "PSK" acronym (phase-shift keying in engineering).
- **Network:** two Europe PMC requests and the turkey tail OpenAlex query failed on network drops. Europe PMC was re-run for both thymes (identical results), and the OpenAlex query was repeated by hand.

**Outcome:**
- **Search volume:** about 1,100 PubMed hits (turkey tail about 520, thyme about 430) and about 50 abstracts or full texts read.
- **New references:** 13 (REF-5679..5691).
- **Symptom-tool pairs:** 1,524 (unchanged; one existing pair re-scored).
- **Checks:** validate passes, with refs cited 4,466 / declared 4,466. The species audit dropped from 111 to 105 suspects after the chamomile synonym fix below; none of the new references are flagged.
- **Files:** change log `r34_changes.tsv`; fixer `../fix_r34.py`.

## Score changes

| Plant | Symptom | Before | After | Why |
| --- | --- | --- | --- | --- |
| Ajwain | indigestion | 2 (inferred) | 5 (verified) | 2021 triple-blind, placebo-controlled RCT in 90 adults with fatty liver disease (IRCT-registered): ajwain-seed extract lowered dyspepsia scores more than placebo (P = 0.048) |

## Safety and other tool data

- **Turkey tail:**
  - New drug-metabolism info note. In human studies, a Coriolus product did not change CYP3A4 activity, and PSK did not change tegafur conversion to 5-FU. In lab tests, PSP inhibited CYP1A2, CYP3A4 and CYP2C9 only at high concentrations.
  - New toxicity info note. Rat tests showed no toxicity (including OECD genotoxicity tests); one lab study of samples from Mexico found DNA-damage markers in lymphocyte cultures.
  - The existing "used safely alongside standard cancer treatments" note now cites a 2020 systematic review.
  - **New DRAFT interaction:** chemotherapy agents, severity "insufficient". It cites the systematic review, the tegafur pharmacokinetic study, rat cyclophosphamide levels (AUC up 44-50%) and the lab CYP studies.
- **Thyme:** new newborn caution. A 14-day-old given sweetened thyme juice for colic developed lactic acidosis that revealed a fructose-metabolism disorder; the authors mainly blamed the added sugar.
- **Ajwain:** new info note. A standardized fruit extract showed no toxicity in acute and sub-acute rat tests.
- **Iron absorption (cross-plant):** a 1999 radio-iron study measured how much each drink, taken with a bread meal, cut the iron absorbed from it.
  - New info notes: linden (52%), chamomile (47%), peppermint (84%), vervain (59%) and cacao (71%).
  - Black tea's existing iron caution now cites the same study.
- **Chamomile synonyms:** added *Matricaria recutita* and *Chamomilla recutita* as botanical synonyms (schema field `synonyms`). The EU monograph and most chamomile trials use *M. recutita*, so the species audit had been flagging six correct papers as congeners.

**Draft interactions:** 1 new (turkey tail × chemotherapy agents). Twelve are now pending.

## For the owner (queued for the end-of-campaign review)

1. **Turkey tail × chemotherapy agents (new draft, "insufficient").** Human pharmacokinetic data exist only for PSK with tegafur (no interaction), and the review found no reported harms from combined use. You could argue for "likely-safe". I chose "insufficient" because injected PSP raised cyclophosphamide levels in rats and no other drug has been tested.
2. **Ajwain indigestion now scores 5 on a single RCT.** The trial was in fatty-liver patients, dyspepsia was a secondary outcome, and the difference was borderline (P = 0.048, 68 of 90 analysed). It is not from the flagged research group.
3. **Two thyme-oil inhalation RCTs were excluded on quality grounds,** although both state randomisation (COVID-19 inpatients, 2024; COPD inpatients, 2026; same Turkish nursing group).
   - The controls received nothing.
   - The two registry entries are near-identical templates, and both describe an oregano oil.
   - They report blood pH and CO2 changes from aromatherapy.
   - The 2026 paper's PubMed title says COVID-19 although its abstract describes COPD.
   - Tell me if you want them counted for thyme cough.

## Gaps and settled plants

- **Wild thyme:** indigestion stays at 5. The 2022 pilot RCT of the same extract showed only non-significant trends (GSRS total p = 0.07), so it was not added. A wild-thyme obesity trial is registered (NCT07939425).
- **Thyme:** all 5-level pairs unchanged.
  - The 2023 Iraqi blood-pressure study was not randomized.
  - The 2026 dysmenorrhea synthesis was narrative, built on NSAID comparisons.
  - A placebo-controlled thyme-oil asthma trial (NCT06664671, completed 2025) is not yet published.
- **Linden:** no single-herb efficacy trial found; settled.
- **Ajwain:**
  - A 2026 Indian RCT adding ajwain to blood-pressure medicines found no between-group difference. It is recorded in the notes; no blood-pressure pair exists.
  - Liver support was not created, because the fatty-liver trial's liver results were ALT and ultrasound grade only.
- **Turkey tail:** cancer (9) was not padded. Immune support (2) has no clinical-outcome trial of turkey tail alone.

## Rejected or not added (main reasons)

- **Combinations:**
  - Thyme: Bronchipret, thyme + ivy, thyme + primula, thyme honey.
  - Linden: linden + hawthorn + melatonin, and a linden/elderberry/willow/mullein syrup.
  - Ajwain: Zataria + Trachyspermum capsules, Persian formulas.
  - Turkey tail: Papilocare vaginal gel, polypore mixtures, Trametes + Ganoderma, yun zhi + danshen, UFT + PSK (JFMC38).
  - Ajwain + ginger (heart-block case).
- **Other species:** *Zataria multiflora*, *Thymus saturoides*, *Tilia tomentosa*.
- **Uncontrolled or observational:** a wild-thyme syncope pilot, the linden syrup cohort, a single-case turkey tail cholesterol report.
- **Surrogate outcomes:** PSP microbiome and cytokine studies.
- **No abstract:** thyme and linden contact-dermatitis letters, an ajwain bloating trial.
