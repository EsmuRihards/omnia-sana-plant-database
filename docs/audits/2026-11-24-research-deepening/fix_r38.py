"""Research-deepening batch 38, the last (vitex-agnus-castus, withania-somnifera, zea-mays, zingiber-officinale).
Run from the repo root (worktree). Same rules as fix_r01.py. New refs REF-5745.. (reserved)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-10-symptom-audit'))
import fixlib, deep_lib, rd_fix  # noqa: E402
from fix_r02 import pubmed_urls  # noqa: E402

fixlib.DATE = '2026-12-07'
LABEL = 'research-deepening batch 38'

SPEC = [
    # chasteberry
    ('REF-5745', '31067851', 'vitexmenopausekermanshah', 'rct'),
    ('REF-5746', '42894752', 'vitexmenopauseindia', 'rct'),
    ('REF-5747', '7989506', 'vitexivffollicles', 'clinical'),
    ('REF-5748', '36210666', 'vitexseedbezoar', 'clinical'),
    # ashwagandha
    ('REF-5749', '41766918', 'ashwagandhamensexual2026', 'rct'),
    ('REF-5750', '40582043', 'ashwagandhamensexual2025', 'rct'),
    ('REF-5751', '36447681', 'ashwagandhawomensexual', 'rct'),
    ('REF-5752', '41561822', 'ashwagandhamenopause2025', 'rct'),
    ('REF-5753', '42742071', 'ashwagandhapostmenopause2026', 'rct'),
    ('REF-5754', '41943502', 'ashwagandhasafety1002', 'rct'),
    # corn silk
    ('REF-5755', '30792743', 'cornsilkteahypertensionma', 'meta-analysis'),
    ('REF-5756', '39151489', 'cornsilkt2drct', 'rct'),
    ('REF-5757', '29662850', 'cornsilktoxicity', 'preclinical'),
    # ginger
    ('REF-5758', '36786398', 'gingerlipidsma2023', 'meta-analysis'),
    ('REF-5759', '29747751', 'gingerlipidsma2018', 'meta-analysis'),
    ('REF-5760', '38261398', 'gingerweightma2024', 'meta-analysis'),
    ('REF-5761', '29393665', 'gingerweightma2019', 'meta-analysis'),
    ('REF-5762', '25298352', 'gingerheavybleeding', 'rct'),
    ('REF-5763', '40878144', 'steamedgingerdyspepsia', 'rct'),
    ('REF-5764', '37690779', 'gingerpowdergisymptoms', 'rct'),
    ('REF-5765', '21218090', 'gingerdyspepsiamotility', 'rct'),
    ('REF-5766', '14742762', 'gingerphenprocoumon', 'clinical'),
    ('REF-5767', '25744927', 'gingersupplementdili', 'clinical'),
]


def bib_new():
    return deep_lib.newrefs(SPEC)


PLAN, POST, NOTES = {}, {}, {}

# ================================================================== chasteberry
PLAN['vitex_agnus_castus'] = [
    ('add', 'menopause', ['REF-5745', 'REF-5746']),
    ('note', 'menopause',
     'In two placebo-controlled RCTs in menopausal women (Iran 2019, 52 women for 8 weeks; India 2026, 60 women for 60 '
     'days), vitex extract lowered menopausal symptom scores more than placebo, including vasomotor and anxiety scores'),
    ('status', 'menopause', 'verified'),
    ('newpair', 'hot-flashes', ['REF-5745', 'REF-5746'],
     'In two small placebo-controlled RCTs in menopausal women (2019, 2026), vitex extract reduced vasomotor (hot-flush) '
     'symptom scores more than placebo'),
]
POST['vitex_agnus_castus'] = [
    ('cinew', {'note': 'Fertility treatment: a woman who took chasteberry at the start of an unstimulated IVF cycle had '
                       'disordered reproductive hormones and symptoms of mild ovarian hyperstimulation; her cycles before '
                       'and after were normal (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5747']}),
    ('cinew', {'note': 'Seeds: a mass of swallowed chasteberry seeds (phytobezoar) caused a blocked colon (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5748']}),
]
NOTES['vitex_agnus_castus'] = (
    'Searched PubMed (Vitex agnus-castus / chasteberry / chaste tree / Agni casti fructus / Ze 440 / BNO 1095 tiab: 88 '
    'HT, 25 SR, 97 SAFE hits), Europe PMC, ClinicalTrials.gov (8) and OpenAlex. PMS (10) and pain (8, mastalgia) were not '
    'padded. Added: 2019 Kermanshah and 2026 Indian placebo RCTs to menopause (now verified) and as a NEW hot-flashes pair; '
    'IVF hyperstimulation and seed-bezoar cases as cautions. Not added: sexual function - a 2021 Rasht RCT improved only '
    'the overall FSFI score (no single domain, including desire) and a 2023 Vitagnus RCT reported only total FSFI, so no '
    'low-libido pair; a 2021 Shiraz depression trial (within-group change only); a 1993 luteal-phase RCT (hormone '
    'outcomes); PCOS inflammatory and lipid RCTs (surrogates); vitex vs St John\'s wort or vitamin E (active comparators); '
    'Phyto-Female Complex, Fertilityblend, PREMEN-CALM, seed cycling and Menohelp (combinations); a 2011 SCIENCEDOMAIN '
    '(Beall-listed publisher) menopause trial; a 2026 adolescent Ze 440 case series.')

# ================================================================== ashwagandha
PLAN['withania_somnifera'] = [
    ('newpair', 'low-libido', ['REF-5749', 'REF-5750', 'REF-5751'],
     'In placebo-controlled RCTs, 8 weeks of ashwagandha root extract improved sexual desire and overall sexual function '
     'in healthy men (2025, 2026) and healthy women (2022); all three trials were conducted in India'),
    ('newpair', 'menopause', ['REF-5752', 'REF-5753'],
     'In 2025 and 2026 placebo-controlled RCTs in menopausal and postmenopausal women, ashwagandha root extract reduced '
     'menopausal symptom scores more than placebo'),
    ('newpair', 'hot-flashes', ['REF-5752'],
     'In a 2025 placebo-controlled RCT in women with menopausal symptoms, ashwagandha root extract reduced hot-flash '
     'episodes and Menopause Rating Scale scores more than placebo'),
]
POST['withania_somnifera'] = [
    ('cinew', {'note': 'Safety: in a 2026 RCT in 1,002 adults with stress and anxiety, 8 weeks of ashwagandha root extract '
                       '(600 mg a day) caused no serious adverse events, and fewer adverse events were reported than with '
                       'placebo (5.6% vs 9.2%) (RCT). This does not remove the caution about rare liver injury.',
               'severity': 'info', 'reference_ids': ['REF-5754']}),
]
NOTES['withania_somnifera'] = (
    'Searched PubMed (Withania somnifera / ashwagandha / KSM-66 / Sensoril / Shoden tiab: 230 HT (listing capped at 200), '
    '80 SR, 561 SAFE hits) plus direct searches for sexual function, fertility and fatigue, Europe PMC, ClinicalTrials.gov '
    '(89) and OpenAlex. Anxiety and stress (9), cognitive function and memory (8) were not padded. Added: NEW low-libido '
    'pair (2025 and 2026 men\'s RCTs and the 2022 women\'s RCT - desire improved in each; the 2015 women\'s pilot did not '
    'report a desire effect and was not added); NEW menopause pair (2025 and 2026 RCTs) and hot-flashes pair (2025 RCT); '
    '2026 1,002-person safety RCT as an info note. Not added: fertility - the 2018 meta-analysis rests on one RCT and '
    'uncontrolled before-after studies of sperm counts (surrogates); fatigue - a 2026 RCT reported mental-fatigue gains '
    'only from baseline and the Ashwa.30 RCT found no between-group difference beyond stress; testosterone and hormone '
    'meta-analyses (surrogates); reishi + ashwagandha and other combinations; Parkinson\'s registration; veterinary trials.')

# ================================================================== corn silk
PLAN['zea_mays'] = [
    ('newpair', 'high-blood-pressure', ['REF-5755'],
     'In a 2019 meta-analysis of 5 RCTs (567 people), adding corn silk tea to blood-pressure medicines controlled blood '
     'pressure more often than the medicines alone; the trials were of poor methodological quality'),
    ('newpair', 'blood-sugar', ['REF-5756'],
     'In a 2024 RCT in people newly diagnosed with type 2 diabetes, a corn silk water extract for 3 months lowered HbA1c '
     'and fasting blood glucose more than placebo'),
]
POST['zea_mays'] = [
    ('cinew', {'note': 'Toxicity tests: a corn silk extract caused no toxicity in mice at a single 2,000 mg/kg dose or at 500 '
                       'mg/kg a day for 4 weeks (animal study).',
               'severity': 'info', 'reference_ids': ['REF-5757']}),
]
NOTES['zea_mays'] = (
    'Searched PubMed (corn silk / cornsilk / Maydis stigma / Zea mays stigma tiab - the binomial alone was not used because '
    'it returns maize-crop literature: 12 HT, 3 SR, 34 SAFE hits), Europe PMC, ClinicalTrials.gov (4) and OpenAlex. Added: '
    'NEW high-blood-pressure pair (2019 meta-analysis; add-on to drugs, poor-quality trials - owner flag); NEW '
    'blood-sugar pair (2024 placebo RCT); 2018 mouse toxicity study as an info note. Not added: the 2019 lipid meta-'
    'analysis in angina (4 mostly unblinded trials that mix corn silk with "modified" multi-herb decoctions), mulberry '
    'leaf + corn silk and five-herb urolithiasis products (combinations), a 2012 uncontrolled UTI study, a 2015 '
    'intraocular-pressure study (no vocabulary condition), a 2016 enuresis letter (no abstract), preclinical diabetes and '
    'liver studies. Registered, not yet published: NCT06624423 (corn silk tea for hypertension).')

# ================================================================== ginger
PLAN['zingiber_officinale'] = [
    ('newpair', 'high-cholesterol', ['REF-5758', 'REF-5759'],
     'Meta-analyses of RCTs found ginger lowered blood lipids, though not consistently: a 2023 analysis found lower total '
     'cholesterol and triglycerides (LDL unchanged), and a 2018 analysis of 12 trials found lower LDL and triglycerides '
     '(total cholesterol unchanged)'),
    ('newpair', 'metabolic-support', ['REF-5760', 'REF-5761'],
     'In a 2024 GRADE-assessed meta-analysis of 27 RCTs (1,309 people), ginger reduced body weight (about 1.5 kg), BMI, '
     'waist size and body fat (low to very low certainty); a 2019 meta-analysis of 14 RCTs in overweight people found a '
     'similar effect on weight'),
    ('newpair', 'heavy-bleeding', ['REF-5762'],
     'In a 2015 placebo-controlled RCT in young women with heavy menstrual bleeding, ginger capsules over three cycles '
     'reduced menstrual blood loss more than placebo'),
    ('add', 'indigestion', ['REF-5763', 'REF-5764']),
    ('nulladd', 'indigestion', ['REF-5765']),
    ('note', 'indigestion',
     'Traditional remedy for dyspepsia and mild spasmodic stomach complaints (EU herbal monograph; Grieve, A Modern '
     'Herbal); in a 2025 placebo-controlled RCT in 80 people with functional dyspepsia, a steamed ginger extract improved '
     'indigestion, abdominal pain and reflux scores, and in a 2023 RCT ginger root powder improved indigestion symptoms; a '
     '2011 trial in functional dyspepsia sped stomach emptying but did not improve symptoms'),
    ('status', 'indigestion', 'verified'),
]
POST['zingiber_officinale'] = [
    ('dciadd', 'anticoagulants-antiplatelets', ['REF-5766']),
    ('cinew', {'note': 'Liver: a 70-year-old woman developed drug-induced liver injury with jaundice after two months of a '
                       'ginger dietary supplement; it improved slowly with supportive care after stopping (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5767']}),
]
NOTES['zingiber_officinale'] = (
    'Searched PubMed (Zingiber officinale / ginger extract, powder, supplement(ation), root or capsule(s) tiab, "ginger" in '
    'titles: 560 HT (listing capped at 200), 153 SR, 776 SAFE hits) plus direct searches for lipids, weight, dyspepsia/IBS, '
    'fatty liver and heavy menstrual bleeding, Europe PMC, ClinicalTrials.gov (100) and OpenAlex. Nausea, pain and '
    'arthritis (9), blood sugar and menstrual cramps (8) were not padded (e.g. CINV, PONV and dysmenorrhoea meta-analyses, '
    '2026 T2D meta-analysis). Added: NEW high-cholesterol pair (2023 and 2018 lipid meta-analyses, inconsistent '
    'components); NEW metabolic-support pair (2024 and 2019 weight meta-analyses); NEW heavy-bleeding pair (2015 '
    'placebo RCT); 2025 steamed-ginger and 2023 ginger-powder RCTs to indigestion (now verified) with the 2011 functional-'
    'dyspepsia trial as a NULL; the 2004 phenprocoumon over-anticoagulation case to the approved anticoagulants '
    'interaction; a 2015 Japanese supplement liver-injury case as a caution. Not added: fatty liver - a 2023 meta-analysis '
    'of 4 RCTs found lower ALT and insulin resistance only (surrogates), so no liver pair; IBS - 2014 pilot RCT no better '
    'than placebo (no pair to record it on); a 2022 women\'s sexual-function RCT (within-group FSFI change only); 2020 '
    'crizotinib interaction letter (abstract gives no details; full text not open); turmeric + curry + ginger with '
    'tacrolimus (several spices), black ginger (Kaempferia parviflora) anaphylaxis (other species); 2012 bradycardia, 2018 '
    'GP-I allergy and 2025 antiplatelet letters (no abstract); a 2018 dysuria case (no causality assessment); ginger + '
    'artichoke, ginger + curcumin, brewer\'s yeast + ginger and other combinations; frankincense + ginger HMB trial '
    '(already held).')


if __name__ == '__main__':
    log = []
    tsv = os.path.join(HERE, 'batches', 'r38_changes.tsv')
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
