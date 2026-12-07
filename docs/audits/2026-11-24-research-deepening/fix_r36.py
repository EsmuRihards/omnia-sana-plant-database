"""Research-deepening batch 36 (vaccinium-macrocarpon, vaccinium-myrtillus, valeriana-officinalis, verbascum-densiflorum,
verbascum-thapsus). Run from the repo root (worktree). Same rules as fix_r01.py. New refs REF-5710.. (reserved)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-10-symptom-audit'))
import fixlib, deep_lib, rd_fix  # noqa: E402
from fix_r02 import pubmed_urls  # noqa: E402

fixlib.DATE = '2026-12-07'
LABEL = 'research-deepening batch 36'

SPEC = [
    # cranberry
    ('REF-5710', '26049866', 'cranberryflowensluts', 'rct'),
    ('REF-5711', '35662954', 'cranberrymemoryolder', 'rct'),
    ('REF-5712', '15865497', 'cranberryjuicecognitionnull', 'rct'),
    ('REF-5713', '18516070', 'warfarincranberrycrossover', 'clinical'),
    ('REF-5714', '19553405', 'warfarincranberrynointeraction', 'rct'),
    ('REF-5715', '17392729', 'cranberrycypprobes', 'clinical'),
    ('REF-5716', '32398461', 'cranberrysurgicalbleeding', 'clinical'),
    ('REF-5717', '34015833', 'cranberryuspsafety', 'narrative-review'),
    ('REF-5718', '20525061', 'thrombocytopeniacam', 'systematic-review'),
    ('REF-5719', '27335715', 'cranberrytacrolimus', 'clinical'),
    ('REF-5720', '18204103', 'cranberrypregnancyreview', 'systematic-review'),
    ('REF-5721', '26535612', 'cranberrypregnancypilot', 'rct'),
    ('REF-5722', '38334389', 'betalactamfoodinteractions', 'systematic-review'),
    # bilberry
    ('REF-5723', '35385209', 'bilberryanthocyaninsldlnull', 'rct'),
    ('REF-5724', '33599340', 'bilberryt2dcrossover', 'rct'),
    ('REF-5725', '38022748', 'bilberrychildanaphylaxis', 'clinical'),
    # valerian
    ('REF-5726', '32523884', 'valeriantensionheadache', 'rct'),
    ('REF-5727', '25173770', 'valerianpostopcognition', 'rct'),
    ('REF-5728', '24741279', 'valeriandentalanxiety', 'rct'),
    ('REF-5729', '15328251', 'valeriancyp3a4alprazolam', 'clinical'),
    ('REF-5730', '25093031', 'valerianinteractionsreview', 'narrative-review'),
    ('REF-5731', '39013429', 'valerianmidazolamrat', 'preclinical'),
    ('REF-5732', '27110643', 'valeriandriving', 'rct'),
    ('REF-5733', '14696021', 'valerianpsychomotor', 'rct'),
    ('REF-5734', '8540231', 'valerianoverdose', 'clinical'),
    ('REF-5735', '39128798', 'valeriansafetytox', 'preclinical'),
    ('REF-5736', '17992658', 'herbaldrugspregnancysweden', 'clinical'),
    # great mullein
    ('REF-5737', '21834240', 'mulleingenotox', 'preclinical'),
]


def bib_new():
    return deep_lib.newrefs(SPEC)


PLAN, POST, NOTES = {}, {}, {}

# ================================================================== cranberry
PLAN['vaccinium_macrocarpon'] = [
    ('newpair', 'prostate-support', ['REF-5710', 'REF-3830'],
     'A cranberry fruit powder (Flowens) lowered urinary symptom scores (IPSS) more than placebo over 6 months in men over '
     '45 with lower urinary tract symptoms, with a larger effect at the higher dose (2016 RCT); dried cranberry powder also '
     'improved symptom scores in men with chronic non-bacterial prostatitis compared with no treatment (2010 controlled '
     'trial)'),
    ('newpair', 'memory', ['REF-5711'],
     'In a 2022 RCT in 60 healthy older adults, freeze-dried cranberry (about one small cup of berries a day) for 12 weeks '
     'improved visual episodic memory compared with placebo; a 2005 six-week cranberry juice trial in older adults found no '
     'effect once multiple testing was accounted for'),
    ('nulladd', 'memory', ['REF-5712']),
]
POST['vaccinium_macrocarpon'] = [
    ('dciadd', 'anticoagulants-antiplatelets', ['REF-5713', 'REF-5714', 'REF-5715', 'REF-5716', 'REF-5717']),
    ('cinew', {'note': 'Surgery: a 74-year-old woman had severe bleeding at the start of aortic surgery from an aspirin-like '
                       'effect of cranberry supplements on her platelets; it stopped once she stopped cranberry and the '
                       'operation went ahead (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5716']}),
    ('cinew', {'note': 'Platelets: a systematic review of published case reports found definite evidence that cranberry '
                       'juice can cause a low platelet count (thrombocytopenia) in rare cases (review).',
               'severity': 'caution', 'reference_ids': ['REF-5718']}),
    ('dcinew', {'drug_class': 'immunosuppressants', 'severity': 'insufficient',
                'mechanism': 'A 40-year-old kidney-transplant patient taking cranberry extract capsules for recurrent '
                             'cystitis had low tacrolimus blood levels that barely rose with a higher dose and returned to '
                             'the target range after cranberry was stopped (case report).',
                'reference_ids': ['REF-5719']}),
    ('ciadd', 'High in oxalates', ['REF-5717']),
    ('cinew', {'note': 'Pregnancy: a systematic review found no direct evidence of harm, and a survey of 400 pregnant women '
                       'found no adverse events with regular cranberry; in a pilot RCT, pregnant women took cranberry '
                       'capsules as reliably as placebo capsules. Safety in breastfeeding is unknown (review and pilot '
                       'RCT).',
               'severity': 'info', 'reference_ids': ['REF-5720', 'REF-5721']}),
    ('cinew', {'note': 'Drug metabolism: in 10 volunteers, cranberry juice three times a day did not change blood levels of '
                       'warfarin, tizanidine or midazolam (test drugs for CYP2C9, CYP1A2 and CYP3A4), and cranberry juice '
                       'did not significantly change absorption of the antibiotics amoxicillin or cefaclor (human studies; '
                       'systematic review).',
               'severity': 'info', 'reference_ids': ['REF-5715', 'REF-5722']}),
]
NOTES['vaccinium_macrocarpon'] = (
    'Searched PubMed (Vaccinium macrocarpon / American cranberry / cranberry juice, extract, capsules, products or '
    'supplement(s) tiab, "cranberry/cranberries" in titles: 373 HT (listing capped at 200), 92 SR, 222 SAFE hits) plus '
    'direct searches for prostate/LUTS, memory and cardiometabolic meta-analyses, Europe PMC, ClinicalTrials.gov (103) and '
    'OpenAlex. UTI (10) and infection (9) were not padded (e.g. JAMA 2023 summary, 2020 spinal-cord-injury meta-'
    'analysis). Added: NEW prostate-support pair (2016 Flowens RCT + the held 2010 trial); NEW memory pair (2022 RCT) with '
    'the 2005 juice trial as a NULL; two warfarin trials (INR AUC +30% in a crossover; no clinically important change in '
    'a double-blind RCT), the CYP probe study, a surgical-bleeding case and the 2021 USP safety review to the approved '
    'anticoagulants interaction (status unchanged); surgical-bleeding and thrombocytopenia cautions; DRAFT '
    'immunosuppressants interaction (tacrolimus case, insufficient); USP review on the oxalate caution; pregnancy and '
    'drug-metabolism info notes. GAPS: high-blood-pressure - a 2020 meta-analysis found lower systolic pressure but a 2026 '
    'meta-analysis of 12 RCTs found no significant change (and a letter questioned its methods), so no pair; cholesterol '
    'and blood sugar - 2020 and 2024 meta-analyses found no change in total or LDL cholesterol, glucose or HbA1c, so no '
    'pair; mood - the 2026 CRANMOOD RCT was null for mood, stress, anxiety and depression (its memory gains were '
    'exploratory, not cited). Not added: radiation cystitis trials in prostate cancer (2015 pilot borderline, 2020 phase '
    'III worse than placebo), CRP/IL-6 and body-weight/liver-enzyme meta-analyses (surrogates), cranberry + D-mannose, '
    'probiotics or other combinations, 2014 atorvastatin case and 2002 juice-poisoning case (no abstract), CYP studies '
    'in rodents or in vitro, Vaccinium oxycoccos studies (other species).')

# ================================================================== bilberry
PLAN['vaccinium_myrtillus'] = [
    ('nulladd', 'high-cholesterol', ['REF-5723', 'REF-5724']),
    ('note', 'high-cholesterol',
     'Reviews describe benefits on blood lipids, but a 2025 meta-analysis found bilberry lowered triglycerides and HbA1c, '
     'not cholesterol, and two placebo-controlled trials (bilberry extract in type 2 diabetes; purified bilberry '
     'anthocyanins in people with high cholesterol) found no change in LDL or other blood lipids'),
]
POST['vaccinium_myrtillus'] = [
    ('cinew', {'note': 'Allergy: a 12-year-old girl sensitised to pollen and lipid transfer proteins had anaphylaxis after '
                       'eating blueberries, which the authors identify as Vaccinium myrtillus; skin tests were also positive '
                       'to cherry, kiwi and pear (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5725']}),
]
NOTES['vaccinium_myrtillus'] = (
    'Searched PubMed (Vaccinium myrtillus / bilberry / bilberries / Myrtilli fructus / European blueberry tiab: 107 HT, 15 '
    'SR, 114 SAFE hits), Europe PMC, ClinicalTrials.gov (24) and OpenAlex (re-run by hand after a network failure). Eye-'
    'strain (6) and cardiovascular support (5) were not changed. Added: 2022 purified-anthocyanin RCT (compound evidence) '
    'and 2021 type 2 diabetes crossover as NULLS on high-cholesterol; 2023 paediatric anaphylaxis case as an allergy '
    'caution. Not added: ulcerative colitis - the 2024 Swiss anthocyanin-extract RCT missed its primary endpoint (50% vs '
    '38% response, p = 0.28) and the 2013 study was an open pilot, so no IBD pair; 2015 gingivitis study (between-group '
    'significance not reported), 2018 half-marathon juice RCT (no benefit, possibly harmful), 2017 Mirtoselect dry-eye and '
    '2013 fermented-extract myopia studies (within-group changes only), a 2021 no-PMID VDT eye-fatigue RCT (positive only '
    'in a per-eye subgroup), Difrarel myopia study (not randomized), Aronia + Lonicera + bilberry, grape seed + bilberry '
    'and Mirtogenol (combinations), uncontrolled lipid studies (2016, 2025), Vaccinium uliginosum (bog bilberry, other '
    'species), norovirus outbreaks from frozen berries.')

# ================================================================== valerian
PLAN['valeriana_officinalis'] = [
    ('newpair', 'headache', ['REF-5726'],
     'In a 2020 double-blind RCT in people with tension-type headache, valerian capsules for a month reduced headache '
     'severity, disability and impact on daily life more than placebo'),
    ('newpair', 'cognitive-function', ['REF-5727'],
     'In a 2015 RCT in people having heart bypass (CABG) surgery, valerian root extract lowered the odds of early '
     'postoperative cognitive dysfunction compared with placebo'),
    ('add', 'anxiety', ['REF-5728']),
    ('note', 'anxiety',
     'Valerian reduced anxiety in haemodialysis patients in a randomized crossover trial, and taken before wisdom-tooth '
     'surgery it kept patients calmer than placebo in a 2014 randomized trial; a Cochrane review found too little evidence '
     'to judge it for anxiety disorders'),
]
POST['valeriana_officinalis'] = [
    ('cinew', {'note': 'Drug metabolism: in 12 volunteers, 14 nights of valerian (1,000 mg) did not change CYP2D6 activity '
                       'and only slightly raised peak alprazolam levels (CYP3A4); a 2014 review of clinical studies judged '
                       'its interaction potential low, although in rats a valerian extract tripled midazolam exposure by '
                       'blocking CYP3A in the gut (human study, review, animal study).',
               'severity': 'info', 'reference_ids': ['REF-5729', 'REF-5730', 'REF-5731']}),
    ('cinew', {'note': 'Driving: a single 1,600 mg dose did not impair simulated driving or field sobriety tests, and single '
                       'doses did not affect cognitive or psychomotor performance in healthy volunteers, unlike triazolam '
                       '(RCTs). Effects after higher or repeated doses, or with alcohol, are not covered.',
               'severity': 'info', 'reference_ids': ['REF-5732', 'REF-5733']}),
    ('cinew', {'note': 'Overdose: a person who took about 20 times the usual dose had only mild symptoms, which resolved '
                       'within 24 hours (case report).',
               'severity': 'info', 'reference_ids': ['REF-5734']}),
    ('cinew', {'note': 'Toxicity tests: an aqueous valerian root extract showed no genotoxicity, no toxicity in 90-day rat '
                       'studies and no birth defects in pregnant rats at high doses (animal studies).',
               'severity': 'info', 'reference_ids': ['REF-5735']}),
    ('cinew', {'note': 'Pregnancy: in the Swedish Medical Birth Register (1995-2004), use of herbal drugs in early pregnancy '
                       '(most often iron-rich herbs, ginseng and valerian) was not linked to prematurity, birth weight, '
                       'Apgar score or malformations (registry study).',
               'severity': 'info', 'reference_ids': ['REF-5736']}),
]
NOTES['valeriana_officinalis'] = (
    'Searched PubMed (Valeriana officinalis / valerian / Valerianae radix tiab: 191 HT, 57 SR, 247 SAFE hits), Europe '
    'PMC, ClinicalTrials.gov (9) and OpenAlex. Insomnia (10, needs-review because of mixed evidence) and menstrual cramps '
    '(8) were not padded (e.g. a 2021 CABG sleep RCT, the 2010 insomnia meta-analysis). Added: NEW headache pair (2020 '
    'Iranian tension-type headache RCT; no flagged-group authors); NEW cognitive-function pair (2015 Iranian CABG RCT); '
    '2014 dental-surgery placebo RCT to anxiety; info notes on drug metabolism (2004 human CYP study, 2014 interaction '
    'review, 2024 rat midazolam study), driving (2016 driving-simulator RCT, 2003 psychomotor RCT), overdose, animal '
    'toxicity and the Swedish pregnancy register. Not added: a 2018 haemodialysis cognition crossover (between-group '
    'comparison unclear), 2011 OCD RCT (no vocabulary condition), valerian vs gabapentin (RLS) and vs midazolam (dental '
    'sedation) - active comparators, fennel-valerian, Euphytose, Neurexan (homeopathic), Sominex and passionflower/hops/'
    'lemon-balm combinations, Valeriana edulis and V. wallichii (other species), valerian acupressure, a complete AV block '
    'with a seven-ingredient supplement and a liver injury with a multi-product sleep aid (not separable), a 2016 '
    'steroid-responsive hepatitis letter and a 2020 withdrawal-delirium case (no abstract; the withdrawal caution and REF-'
    '0092 remain as before).')

# ================================================================== dense-flowered mullein
PLAN['verbascum_densiflorum'] = []
NOTES['verbascum_densiflorum'] = (
    'Searched PubMed (Verbascum densiflorum / V. thapsiforme / dense-flowered mullein / Verbasci flos tiab: 1 HT, 1 SR, 2 '
    'SAFE hits, all already held), Europe PMC, ClinicalTrials.gov (0) and OpenAlex (19 hits, none human). Nothing new; a '
    '2026 physician survey on cough syrups is not a study of this plant. Settled.')

# ================================================================== great mullein
PLAN['verbascum_thapsus'] = []
POST['verbascum_thapsus'] = [
    ('cinew', {'note': 'Genotoxicity: a methanolic great mullein extract given to mice at up to 500 mg/kg did not damage bone '
                       'marrow cells in a micronucleus test (animal study).',
               'severity': 'info', 'reference_ids': ['REF-5737']}),
]
NOTES['verbascum_thapsus'] = (
    'Searched PubMed (Verbascum thapsus / great or common mullein / mullein tiab: 6 HT, 2 SR, 10 SAFE hits), Europe PMC, '
    'ClinicalTrials.gov (2) and OpenAlex (re-run by hand). Wounds (5) were not changed. Added: 2011 mouse micronucleus '
    'study as an info note. Not added: the 2001/2003 naturopathic ear-drop trials for children\'s ear pain (Otikon: garlic, '
    'mullein, calendula and St John\'s wort - combination), a 2021 homoeopathic mullein-oil otitis report, mullein + '
    'thyme saline and hyssop + mullein tea (combinations), 1985 and 2017 contact-dermatitis letters (no abstract), feed-'
    'additive opinions, Trichomonas lab studies.')


if __name__ == '__main__':
    log = []
    tsv = os.path.join(HERE, 'batches', 'r36_changes.tsv')
    stems = set(PLAN) | set(POST)
    snap = {p: open(p, 'rb').read() for p in ['bibliography.bibtex'] + [f'plants/{s}.yaml' for s in stems]}
    try:
        fixlib.main_with_bib(PLAN, NOTES, LABEL, tsv, new=bib_new())
        for stem, ops in POST.items():
            rd_fix.apply(stem, ops, log)
        print('pubmed urls added:', pubmed_urls())
    except BaseException:
        for p, b in snap.items():
            open(p, 'wb').write(b)
        raise
    open(tsv, 'a', encoding='utf-8').write('\n'.join(log) + '\n')
    print(len(log), 'post ops')
