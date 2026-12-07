# Research-deepening batch 36 (2026-12-07)

**Plants:** American cranberry, bilberry, valerian, dense-flowered mullein, great mullein.

**Sources searched:** PubMed (5 query families plus direct searches for cranberry's gap conditions), Europe PMC, ClinicalTrials.gov and OpenAlex.
- **Name overrides:** added for all five plants.
- **OpenAlex re-run:** the OpenAlex pass failed for bilberry and both mulleins and was repeated by hand.
- **Traps avoided:**
  - European cranberry (*Oxycoccus*), bog bilberry (*Vaccinium uliginosum*) and highbush blueberry.
  - Indian and Mexican valerian (*Valeriana wallichii*, *V. edulis*).
  - The Otikon ear drops (garlic, mullein, calendula and St John's wort).

**Outcome:**
- **Search volume:** about 2,000 PubMed hits (cranberry about 930, valerian about 700) and about 75 abstracts or full texts read.
- **New references:** 28 (REF-5710..5737).
- **Symptom-tool pairs:** 1,528 -> 1,532.
- **Checks:** validate passes, with refs cited 4,512 / declared 4,512. The species audit raised no flags on the new references (105 suspects, unchanged).
- **Files:** change log `r36_changes.tsv`; fixer `../fix_r36.py`.

## Score changes

| Plant | Symptom | Before | After | Why |
| --- | --- | --- | --- | --- |
| Cranberry | prostate support | new | 6 | 2016 placebo RCT of cranberry powder (Flowens) in men over 45: lower urinary symptom scores, dose-related; 2010 controlled trial (already held) |
| Cranberry | memory | new | 5 | 2022 RCT in 60 adults aged 50-80: better visual episodic memory than placebo; 2005 juice trial recorded as no effect |
| Valerian | headache | new | 5 | 2020 double-blind RCT in tension-type headache: less severity, disability and daily-life impact than placebo |
| Valerian | cognitive function | new | 5 | 2015 RCT in heart-bypass surgery: lower odds of early post-operative cognitive dysfunction than placebo |
| Valerian | anxiety | 5 | 6 | 2014 placebo RCT: calmer patients during wisdom-tooth surgery |

**No-effect studies recorded:** cranberry memory (2005 juice trial); bilberry high cholesterol (2021 type 2 diabetes crossover and 2022 purified-anthocyanin RCT).

## Safety and other tool data

- **Cranberry:**
  - The approved warfarin interaction now cites:
    - Two trials: INR area under the curve +30% in a crossover, and no clinically important change in a double-blind RCT.
    - A CYP probe study (no change).
    - A surgical-bleeding case.
    - The 2021 US Pharmacopeia safety review (problems mainly at 1-2 L of juice a day).
  - New cautions: severe bleeding at the start of aortic surgery from an aspirin-like platelet effect, and thrombocytopenia (definite evidence in a systematic review of case reports).
  - **New DRAFT interaction:** immunosuppressants, severity "insufficient". A kidney-transplant patient had low tacrolimus levels that recovered after cranberry was stopped.
  - The oxalate caution now cites the USP review.
  - New pregnancy info note: no direct evidence of harm, and cranberry was taken as reliably as placebo in a pilot RCT.
  - New drug-metabolism info note: no change in warfarin, tizanidine or midazolam levels, and no change in amoxicillin or cefaclor absorption.
- **Bilberry:** new allergy caution. A child sensitised to lipid transfer proteins had anaphylaxis to berries that the authors identify as *V. myrtillus*.
- **Valerian:** new info notes on:
  - Drug metabolism: no CYP2D6 change in humans, a slight rise in alprazolam peak, a 2014 review judging interaction potential low, and a rat midazolam signal.
  - Driving: a single 1,600 mg dose did not impair simulated driving.
  - Overdose: about 20 times the usual dose caused only mild symptoms.
  - Animal toxicity: no genotoxicity and no birth defects.
  - The Swedish pregnancy register: no link to adverse birth outcomes.
- **Great mullein:** new info note. No genotoxicity in a mouse micronucleus test.

**Draft interactions:** 1 new (cranberry × immunosuppressants). Fifteen are now pending.

## For the owner (queued for the end-of-campaign review)

1. **Valerian's new headache and cognitive-function pairs each rest on one Iranian RCT** (no flagged-group authors). The cognitive pair concerns post-operative cognitive dysfunction after heart surgery, not everyday memory.
2. **Cranberry and blood pressure: no pair.** A 2020 meta-analysis found lower systolic pressure, but a 2026 meta-analysis of 12 RCTs found no significant change, and a letter questioned its methods.
3. **Valerian withdrawal has no withdrawal-specific source.** The existing "abrupt discontinuation" caution cites a sleep meta-analysis and herbal texts. The case reports that describe withdrawal (the 1998 JAMA letter REF-0092, a 2020 delirium case) and a 2016 hepatitis letter have no abstracts. Reading them in full would let the withdrawal and liver cautions be sourced properly.
4. **One new draft interaction** (cranberry × immunosuppressants, based on one tacrolimus case).

## Gaps and settled plants

- **Cranberry:**
  - UTI (10) and infection (9) were not padded.
  - Cholesterol and blood-sugar meta-analyses were null.
  - The CRANMOOD RCT was null for mood (its memory gains were exploratory).
  - Radiation cystitis trials were borderline or worse than placebo.
- **Bilberry:**
  - The ulcerative colitis RCT missed its primary endpoint (50% vs 38%, p = 0.28), so no IBD pair.
  - The eye and gingivitis studies were uncontrolled, within-group only, or positive in a subgroup only.
- **Valerian:** insomnia (10, deliberately needs-review because evidence is mixed) and menstrual cramps (8) were not padded.
- **Dense-flowered mullein:** settled.
- **Great mullein:** wounds (5) unchanged; settled.

## Rejected or not added (main reasons)

- **Combinations:**
  - Cranberry + D-mannose or probiotics.
  - Grape seed + bilberry, Aronia + Lonicera + bilberry.
  - Euphytose, Sominex, fennel-valerian, passionflower or hops blends.
  - Otikon ear drops, mullein + thyme saline.
- **Active comparators:** valerian vs gabapentin, valerian vs midazolam.
- **Homoeopathic:** Neurexan, mullein-oil otitis.
- **Surrogate outcomes:** CRP, IL-6 and liver enzymes for cranberry.
- **Other species:** *Vaccinium oxycoccos*, *V. uliginosum*, *V. arctostaphylos*, *Valeriana edulis*, *V. wallichii*.
- **No abstract:** valerian withdrawal and hepatitis letters, mullein dermatitis letters, the cranberry-atorvastatin case.
