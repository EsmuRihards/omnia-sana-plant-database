# Research-deepening batch 35 (2026-12-01)

**Plants:** red clover, white clover, fenugreek, coltsfoot, stinging nettle.

**Sources searched:** PubMed (5 query families plus direct searches for fenugreek's gap conditions), Europe PMC, ClinicalTrials.gov and OpenAlex.
- **Name overrides:** added for all five plants (including the extract names Promensil, Rimostil, Testofen, Furosap, Fenfuro and Bazoton).
- **Traps avoided:**
  - Coltsfoot's trial hits were 1970s marijuana studies that used coltsfoot cigarettes as a placebo.
  - "Grasp the nettle", "nettle rash", *Urtica urens* and *Dendrocnide* are not this record.
  - "Hedge nettle" is *Stachys*, a different plant.

**Outcome:**
- **Search volume:** about 2,100 PubMed hits (fenugreek about 980, red clover about 520, nettle about 420) and about 70 abstracts or full texts read.
- **New references:** 18 (REF-5692..5709).
- **Symptom-tool pairs:** 1,524 -> 1,528.
- **Checks:** validate passes, with refs cited 4,484 / declared 4,484. The species audit raised no flags on the new references (105 suspects, unchanged).
- **Files:** change log `r35_changes.tsv`; fixer `../fix_r35.py`.

## Score changes

| Plant | Symptom | Before | After | Why |
| --- | --- | --- | --- | --- |
| Red clover | arthritis | 2 (inferred) | 5 (verified) | 2020 triple-blind RCT in 80 people with knee osteoarthritis: red clover oil beat plain olive oil on pain, function and WOMAC total |
| Fenugreek | menstrual cramps | new | 7 | 2024 meta-analysis of 4 trials: less period pain than placebo, similar to mefenamic acid (low-certainty evidence) |
| Nettle | high blood pressure | new | 7 | 2022 meta-analysis in type 2 diabetes (already held): systolic about -5 mmHg; diastolic unchanged |
| Nettle | menopause | new | 5 | 2023 triple-blind RCT: 5% nettle vaginal cream eased vaginal dryness, burning and itching more than placebo |
| Nettle | low libido | new | 5 | 2026 triple-blind RCT in 60 menopausal women: nettle capsules raised sexual desire and satisfaction scores more than placebo |

**No-effect study recorded:** red clover cognitive function (2009 12-month RCT, no effect on any cognitive measure).

## Safety and other tool data

- **Fenugreek:**
  - New bleeding caution: severe clotting failure in a person with cirrhosis who ate large amounts of fenugreek porridge, reversed with vitamin K.
  - **New DRAFT interactions:**
    - Anticoagulants, severity "caution": a warfarin INR rise with boldo + fenugreek, which recurred on rechallenge, plus the cirrhosis case.
    - Chemotherapy agents, severity "insufficient": a ribociclib liver injury that settled only after fenugreek was also stopped.
  - A paediatric anaphylaxis case has been added to the WHO allergy note.
  - New info notes from a 2026 side-effects scoping review (mild digestive upset, low blood sugar, possible low potassium, maple-syrup odour) and a 2026 meta-analysis (no change in ALT or AST).
- **Coltsfoot:**
  - New cancer-risk caution: rats fed coltsfoot flowers developed liver tumours (8 of 12 at the highest dose), and root-extract supplements formed alkaloid DNA adducts.
  - New product-quality info note: Chinese coltsfoot-flower batches were 17-41% stalk and rhizome, and at least 80% were judged a safety risk.
- **Nettle:**
  - Two new cautions: galactorrhoea in a woman taking nettle capsules (resolved on stopping), and hives in a newborn after the mother applied nettle water to her nipples.
- **Red clover:**
  - New info note: no change in CYP1A2, CYP2C9, CYP2D6 or CYP3A4 probe drugs in 15 women.
  - New info note: the 3-year Powles RCT in 401 women with a family history of breast cancer found no change in breast density or endometrium. The existing hormone-sensitive breast cancer caution stays.
- **White clover and dandelion (cross-plant):** new skin cautions from the 2003 erythema multiforme patch-test case already cited for chickweed, which names both plants.

**Draft interactions:** 2 new (fenugreek × anticoagulants, fenugreek × chemotherapy agents). Fourteen are now pending.

## For the owner (queued for the end-of-campaign review)

1. **Fenugreek menstrual cramps scores 7 from one meta-analysis whose own authors call the effect "highly uncertain"** (low-quality GRADE). This is the same situation as oregano sinusitis in batch 23.
2. **Fenugreek and breast-milk supply: no pair.**
   - A 2018 network meta-analysis (4 studies) found more milk than placebo.
   - The 2020 Cochrane review rated the galactagogue evidence very uncertain, and a 2021 letter disputed the network analysis.
   - A 2025 RCT in mothers of preterm babies was positive on day 7 but not day 15.
   - Tell me if you want a lactation pair with a low-certainty note.
3. **Red clover and mood: no pair.** The 2010 MF11RCE crossover reported 76-80% falls in anxiety and depression scores (about 22% on placebo). A 2017 systematic review found red clover's mood effects ranged from significant to non-significant. The same 109-woman trial produced at least four papers.
4. **Red clover and libido: no pair.** Oral red clover was null in a 2018 meta-analysis and in a 12-month RCT, but a 2019 vaginal-cream RCT reported large gains in sexual function.
5. **Nettle menopause and libido pairs each rest on one Iranian RCT** (the two trials share a co-author). The vaginal-cream trial also produced a 2026 sexual-quality-of-life paper, which is not cited separately.
6. **Two new draft interactions** (fenugreek × anticoagulants "caution", fenugreek × chemotherapy agents "insufficient"). The warfarin case involved boldo as well as fenugreek.

## Gaps and settled plants

- **Red clover:**
  - Menopause, hot flushes, cholesterol (9) and cardiovascular support (8) were not padded.
  - Blood pressure had conflicting trials, so no pair.
  - Overactive bladder was null, with no pair to record it on.
  - The bone trials have no vocabulary condition.
- **White clover:** no human study; settled.
- **Fenugreek:**
  - Blood sugar and cholesterol (9) were not padded.
  - Testosterone meta-analyses measure a surrogate, and the 2026 review says the evidence does not support testosterone claims.
  - PCOS has no vocabulary condition.
- **Coltsfoot:** no efficacy trial; settled.
- **Nettle:**
  - Allergic rhinitis: the 2017 RCT improved equally with placebo, and the 1990 study had no statistics.
  - The cholesterol meta-analysis was null.
  - Four trials (two BPH trials, an osteoarthritis cream trial and a haemodialysis sleep trial) have no retrievable abstract.

## Rejected or not added (main reasons)

- **Combinations:**
  - Red clover + probiotics, black cohosh, pomegranate.
  - Honey + fenugreek, galactagogue teas.
  - Sabal + urtica (Prostagutt), pygeum + urtica, urtica + evening primrose.
  - A multi-herb DVT case (coltsfoot, kava, vervain and others).
- **Active comparators:** cumin vs nettle drops.
- **Surrogate outcomes:** bone markers, IGF, arterial stiffness, testosterone, vaginal cytology.
- **Other species or plants:** *Petasites japonicus*, *Urtica urens*, *Dendrocnide*, *Stachys* ("hedge nettle").
- **No abstract:** several Iranian nettle trials, a fenugreek IgE anaphylaxis letter, and a letter disputing the fenugreek galactagogue meta-analysis.
