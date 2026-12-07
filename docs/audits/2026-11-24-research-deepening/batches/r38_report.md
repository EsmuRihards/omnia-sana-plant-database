# Research-deepening batch 38 (2026-12-07), the last batch

**Plants:** chasteberry, ashwagandha, corn silk, ginger.

**Sources searched:** PubMed (5 query families plus direct searches for gap conditions), Europe PMC, ClinicalTrials.gov and OpenAlex.
- **Name overrides:** added for all four plants.
- **Corn silk:** searched only by "corn silk / Maydis stigma", because the binomial *Zea mays* returns maize-crop literature.
- **Traps avoided:**
  - Black ginger (*Kaempferia parviflora*), torch ginger (*Etlingera*).
  - Combination "testosterone booster" products.
  - The SCIENCEDOMAIN (Beall-listed) publisher.

**Outcome:**
- **Search volume:** about 3,400 PubMed hits (ginger about 1,870, ashwagandha about 1,230) and about 70 abstracts or full texts read.
- **New references:** 23 (REF-5745..5767).
- **Symptom-tool pairs:** 1,534 -> 1,543.
- **Checks:** validate passes, with refs cited 4,542 / declared 4,542. The species audit raised no flags on the new references (105 suspects, unchanged).
- **Files:** change log `r38_changes.tsv`; fixer `../fix_r38.py`.

## Score changes

| Plant | Symptom | Before | After | Why |
| --- | --- | --- | --- | --- |
| Chasteberry | menopause | 2 (inferred) | 6 (verified) | Placebo RCTs in Iran (2019, 52 women) and India (2026, 60 women): lower menopausal symptom scores |
| Chasteberry | hot flushes | new | 6 | Same two RCTs: lower vasomotor scores |
| Ashwagandha | low libido | new | 7 | Placebo RCTs in healthy men (2025, 2026) and women (2022): sexual desire improved in each |
| Ashwagandha | menopause | new | 6 | 2025 and 2026 placebo RCTs: lower menopausal symptom scores |
| Ashwagandha | hot flushes | new | 5 | 2025 placebo RCT: fewer hot-flush episodes |
| Corn silk | high blood pressure | new | 7 | 2019 meta-analysis of 5 RCTs: corn-silk tea added to drugs improved control (poor-quality trials) |
| Corn silk | blood sugar | new | 5 | 2024 placebo RCT in new type 2 diabetes: lower HbA1c and fasting glucose |
| Ginger | high cholesterol | new | 8 | 2023 and 2018 meta-analyses (lower triglycerides in both; total cholesterol in one, LDL in the other) |
| Ginger | metabolic support | new | 8 | 2024 GRADE meta-analysis of 27 RCTs (weight about -1.5 kg, low certainty) and a 2019 meta-analysis |
| Ginger | heavy menstrual bleeding | new | 5 | 2015 placebo RCT: less menstrual blood loss over three cycles |
| Ginger | indigestion | 2 (inferred) | 6 (verified) | 2025 steamed-ginger RCT in functional dyspepsia and 2023 ginger-powder RCT; the 2011 trial is recorded as no effect |

## Safety and other tool data

- **Chasteberry:** two new cautions:
  - In an unstimulated IVF cycle, hormones were disordered and mild hyperstimulation symptoms appeared.
  - Swallowed seeds caused a colonic obstruction.
- **Ashwagandha:** new info note from a 2026 RCT in 1,002 adults. There were no serious adverse events, and fewer adverse events than with placebo (5.6% vs 9.2%). The liver-injury caution stays.
- **Corn silk:** new info note. No toxicity in mice.
- **Ginger:**
  - The approved anticoagulant interaction now also cites a phenprocoumon case: INR up to 10 with nosebleeds, causality probable.
  - New liver caution: drug-induced liver injury from a ginger dietary supplement.

**Draft interactions:** none new. Fifteen are still pending.

## For the owner (queued for the end-of-campaign review)

1. **Ashwagandha low libido scores 7 from three Indian RCTs,** all in healthy volunteers (the 2025 men's trial shares its senior author with a 2015 women's pilot that was not cited).
2. **Corn silk blood pressure scores 7 from one meta-analysis** in which corn-silk tea was added to blood-pressure drugs. The meta-analysis's own authors rate the trials as poor quality.
3. **Ginger cholesterol (8) rests on meta-analyses that disagree on which lipid falls.** Both found lower triglycerides; total cholesterol fell in one and LDL in the other.
4. **Ginger now has a heavy-bleeding pair alongside its approved anticoagulant caution.** They are not contradictory (one trial found less menstrual blood loss; the caution concerns blood thinners), but you may want to review how they read together.
5. **Fatty liver was not paired for ginger** (a meta-analysis of 4 RCTs showed ALT and insulin-resistance changes only), consistent with the ajwain decision in batch 34.

## Gaps and settled plants

- **Chasteberry:**
  - PMS (10) and pain (8) were not padded.
  - The sexual-function trials improved only total FSFI scores, not desire, so no libido pair.
  - The depression trial reported only a within-group change.
- **Ashwagandha:**
  - Fertility rests on sperm surrogates and uncontrolled studies.
  - Fatigue trials showed no clear between-group benefit.
  - Anxiety, stress, cognitive function and memory were not padded.
- **Corn silk:** the lipid meta-analysis mixes in multi-herb "modified" decoctions and mostly unblinded trials. A hypertension trial is registered (NCT06624423).
- **Ginger:**
  - Nausea, pain and arthritis (9) were not padded.
  - IBS: a pilot RCT was no better than placebo.
  - The crizotinib interaction letter gives no details and its full text is closed.

## Rejected or not added (main reasons)

- **Combinations:**
  - PREMEN-CALM, Fertilityblend, Phyto-Female, Menohelp.
  - Reishi + ashwagandha.
  - Mulberry + corn silk, five-herb urolithiasis products.
  - Ginger + artichoke, ginger + curcumin, brewer's yeast + ginger.
  - Turmeric + curry + ginger with tacrolimus.
- **Active comparators:** vitex vs St John's wort, vitex vs vitamin E.
- **Surrogate outcomes:** sperm counts, hormones, ALT, PCOS markers.
- **Other species:** *Kaempferia parviflora*.
- **No abstract:** ginger bradycardia, allergy and antiplatelet letters, a corn silk enuresis letter.
