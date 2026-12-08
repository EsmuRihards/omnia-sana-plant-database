"""Owner decisions of 2026-12-08, part 1 (see OWNER_REVIEW.md, section "Owner decisions"). Run from the repo root.
B2 (a positive qualifying study creates the pair; no-effect and harm studies are recorded as neutral), B6 (no infused or
injected products as evidence), B7 (surrogate-marker meta-analyses may create pairs), drafts A7/A8/A13 approved, F8, F13,
F14, F15, F17, F18, F19, F20, F21, F22. New refs REF-5768.. (reserved)."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-10-symptom-audit'))
import fixlib, deep_lib, rd_fix, rd_doi  # noqa: E402
from fix_r01 import _initials, _ascii  # noqa: E402
from fix_r02 import pubmed_urls  # noqa: E402

fixlib.DATE = '2026-12-08'
LABEL = 'owner decisions 2026-12-08'

SPEC = [
    ('REF-5768', '23663341', 'remifeminparoxetinedepression', 'rct'),
    ('REF-5769', '33970709', 'cocoamoodma', 'meta-analysis'),
    ('REF-5770', '40886195', 'cocoalipidst2ddoseresponse', 'meta-analysis'),
    ('REF-5771', '19948385', 'redclovermoodcrossover', 'rct'),
    ('REF-5772', '12940870', 'redcloverbpdiabetic', 'rct'),
    ('REF-5773', '12714433', 'isoflavonesarterialstiffness', 'rct'),
    ('REF-5774', '31023488', 'cranberrycardiometabolicma', 'meta-analysis'),
    ('REF-5775', '42003421', 'cranberrybpma2026', 'meta-analysis'),
    ('REF-5776', '29193352', 'fenugreekgalactagoguenma', 'meta-analysis'),
    ('REF-5777', '41239794', 'fenugreekpretermmilk', 'rct'),
    ('REF-5778', '39364521', 'flaxseedperimenopause', 'rct'),
    ('REF-5779', '23571524', 'flaxmenopausesr', 'systematic-review'),
    ('REF-5780', '21900849', 'flaxseedhotflashesn08c7', 'rct'),
    ('REF-5781', '20007337', 'flaxseedbreadclimacteric', 'rct'),
    ('REF-5782', '23947690', 'arnicadomsdownhill', 'rct'),
    ('REF-5783', '20807867', 'arnicamusclepainincrease', 'rct'),
    ('REF-5784', '37545930', 'gingernafldma', 'meta-analysis'),
    ('REF-5785', '36414647', 'ivyea575ipdma', 'meta-analysis'),
    ('REF-5786', '30123125', 'prunellabreastcancerchemo', 'clinical'),
]
DOI_SPEC = [
    ('REF-5787', '10.22038/ijogi.2019.13917', 'redclovervaginalcreamsexual', 'rct',
     {'journal': 'Iranian Journal of Obstetrics, Gynecology and Infertility'}),
]


def bib_new():
    new = deep_lib.newrefs(SPEC)
    for rid, doi, slug, st, over in DOI_SPEC:
        _, (r, fields) = rd_doi.newref_doi(doi, rid, 'x', st)
        f = dict(fields)
        au = [_initials(a.strip()) for a in rd_doi.fetch(doi)['authors']]
        f['author'] = au[0] if len(au) == 1 else ', '.join(au[:-1]) + ' and ' + au[-1]
        f.update(over)
        order = ['author', 'title', 'journal', 'year', 'volume', 'number', 'pages', 'doi', 'pmid', 'note', 'study_type', 'abstract']
        new[_ascii(f['author'].split(',')[0]) + f['year'] + slug] = (rid, [(k, f[k]) for k in order if k in f])
    return new


PLAN, POST, NOTES = {}, {}, {}
OWN = 'Owner decision 2026-12-08 (OWNER_REVIEW.md): '

# ---------------------------------------------------------------- B2: positive evidence makes the pair; nulls neutral
PLAN['actaea_racemosa'] = [
    ('newpair', 'depression', ['REF-5768'],
     'In a 2013 Chinese RCT in perimenopausal depression, adding a black cohosh extract (Remifemin) to paroxetine gave '
     'higher response rates than paroxetine alone; a 2023 meta-analysis of black cohosh trials found no effect on '
     'depression scores'),
    ('nulladd', 'depression', ['REF-3404']),
]
NOTES['actaea_racemosa'] = OWN + ('B2 - NEW depression pair from the 2013 Remifemin + paroxetine add-on RCT; the 2023 '
                                   'pairwise meta-analysis REF-3404 recorded as a no-effect study (neutral).')

PLAN['theobroma_cacao'] = [
    ('newpair', 'depression', ['REF-5769'],
     'In a 2022 meta-analysis of 9 studies, cocoa-rich products lowered depressive symptoms (medium effect); most studies '
     'were single doses or lasted a few days, so long-term effects are unknown'),
    ('newpair', 'anxiety', ['REF-5769'],
     'In a 2022 meta-analysis of 9 studies, cocoa-rich products lowered anxiety symptoms (medium effect); most studies were '
     'single doses or lasted a few days, so long-term effects are unknown'),
    ('newpair', 'high-cholesterol', ['REF-5670'],
     'In a 2022 meta-analysis of 12 RCTs in type 2 diabetes, long-term cocoa products lowered LDL cholesterol; a 2025 '
     'dose-response meta-analysis in type 2 diabetes found only triglycerides changed'),
    ('nulladd', 'high-cholesterol', ['REF-5770']),
]
NOTES['theobroma_cacao'] = OWN + ('B2/F22 - NEW depression and anxiety pairs (2022 mood meta-analysis) and NEW high-'
                                   'cholesterol pair (2022 T2D meta-analysis, REF-5670) with the 2025 dose-response '
                                   'meta-analysis as a no-effect study.')

PLAN['trifolium_pratense'] = [
    ('newpair', 'depression', ['REF-5771'],
     'In a 2010 randomized placebo-controlled crossover in 109 postmenopausal women, red clover isoflavones (MF11RCE, 80 mg '
     'a day) lowered depression scores far more than placebo; a 2017 systematic review found red clover effects on mood '
     'varied between trials'),
    ('newpair', 'anxiety', ['REF-5771'],
     'In a 2010 randomized placebo-controlled crossover in 109 postmenopausal women, red clover isoflavones (MF11RCE, 80 mg '
     'a day) lowered anxiety scores far more than placebo'),
    ('newpair', 'low-libido', ['REF-5787'],
     'In a 2019 triple-blind RCT in 76 postmenopausal women, a red clover vaginal cream for 8 weeks improved all sexual-'
     'function domains, including desire, more than placebo; oral red clover showed no effect on sexual function in a '
     '2018 meta-analysis of 2 trials'),
    ('newpair', 'high-blood-pressure', ['REF-5772'],
     'In a 2003 randomized crossover in 16 postmenopausal women with type 2 diabetes, red clover isoflavones lowered '
     'daytime blood pressure (about 8/4 mmHg) compared with placebo; a 2003 trial of red clover isoflavones in 80 adults '
     'found no change in blood pressure'),
    ('nulladd', 'high-blood-pressure', ['REF-5773']),
]
NOTES['trifolium_pratense'] = OWN + ('B2/F24 - NEW depression, anxiety (2010 Lipovac crossover), low-libido (2019 vaginal-'
                                      'cream RCT, no PMID) and high-blood-pressure (2003 Howes crossover; 2003 Teede '
                                      'trial as a no-effect study) pairs.')

PLAN['vaccinium_macrocarpon'] = [
    ('newpair', 'high-blood-pressure', ['REF-5774'],
     'In a 2020 meta-analysis of RCTs, cranberry lowered systolic blood pressure; a 2026 meta-analysis of 12 RCTs found no '
     'significant change'),
    ('nulladd', 'high-blood-pressure', ['REF-5775']),
]
NOTES['vaccinium_macrocarpon'] = OWN + ('B2 - NEW high-blood-pressure pair (2020 meta-analysis) with the 2026 meta-analysis '
                                         'as a no-effect study.')

PLAN['trigonella_foenum_graecum'] = [
    ('newpair', 'lactation-support', ['REF-5776', 'REF-5777'],
     'In a 2018 network meta-analysis of 4 studies, fenugreek increased breast-milk volume compared with placebo, and in a '
     '2025 triple-blind RCT in mothers of preterm babies milk volume was higher on day 7 (not day 15); a 2020 Cochrane '
     'review rated the evidence for herbal galactagogues very uncertain'),
]
NOTES['trigonella_foenum_graecum'] = OWN + ('B2 - NEW lactation-support pair (2018 network meta-analysis, 2025 preterm RCT).')

PLAN['linum_usitatissimum'] = [
    ('newpair', 'menopause', ['REF-5778'],
     'In a 2024 single-blind placebo-controlled RCT in perimenopausal women in India, 10 g of flaxseed a day for 3 months '
     'lowered menopausal symptom scores far more than placebo; earlier placebo-controlled trials, a 2013 systematic review '
     'and a 2016 meta-analysis found no clear benefit for hot flushes'),
    ('nulladd', 'menopause', ['REF-5779', 'REF-5780', 'REF-5781']),
]
NOTES['linum_usitatissimum'] = OWN + ('B2 - NEW menopause pair (2024 Cureus RCT) with the 2013 systematic review, 2012 phase '
                                       'III and 2010 trials as no-effect studies.')

PLAN['arnica_montana'] = [
    ('newpair', 'muscle-soreness', ['REF-5782'],
     'In a 2014 placebo-controlled RCT in 20 trained men, arnica gel after downhill running eased muscle pain and '
     'tenderness at 72 hours; in a 2010 placebo-controlled trial in 53 adults, arnica cream increased leg pain at 24 '
     'hours'),
    ('nulladd', 'muscle-soreness', ['REF-5783']),
]
NOTES['arnica_montana'] = OWN + ('B2 (harm treated as neutral) - NEW muscle-soreness pair (2014 Pumpa RCT) with the 2010 '
                                  'Adkison RCT (more pain at 24 h) recorded as a no-effect study.')

# ---------------------------------------------------------------- B7: surrogate-marker meta-analysis
PLAN['zingiber_officinale'] = [
    ('newpair', 'liver-support', ['REF-5784'],
     'In a 2023 meta-analysis of 4 RCTs in non-alcoholic fatty liver disease, ginger lowered the liver enzyme ALT and '
     'insulin resistance (surrogate markers); AST, cholesterol and BMI did not change'),
]
NOTES['zingiber_officinale'] = OWN + 'B7 - NEW liver-support pair from the 2023 NAFLD meta-analysis (surrogate markers).'

# ---------------------------------------------------------------- F items
PLAN['rhodiola_rosea'] = [
    ('newpair', 'stress', ['REF-1530'],
     'In a 2015 randomized trial in 80 mildly anxious adults, rhodiola reduced self-reported stress and anxiety compared '
     'with no treatment (no placebo; the authors could not establish cause and effect)'),
]
NOTES['rhodiola_rosea'] = OWN + 'F21 - NEW stress pair from the 2015 Cropley trial (REF-1530; vs no treatment).'

PLAN['hyssopus_officinalis'] = [
    ('newpair', 'asthma', ['REF-5420'],
     'In a 2024 triple-blind placebo-controlled RCT of hyssop syrup added to asthma treatment, people with a productive '
     'cough improved in a post-hoc analysis, but lung function worsened in those with a dry cough'),
]
NOTES['hyssopus_officinalis'] = OWN + 'F15 - NEW asthma pair from the 2024 RCT (post-hoc subgroup benefit; caution kept).'

PLAN['prunella_vulgaris'] = [
    ('add', 'cancer', ['REF-5786']),
    ('note', 'cancer',
     'Extracts and compounds slowed several cancer types in cell and animal studies (preclinical); a 2018 Chinese trial in '
     '424 breast-cancer patients reported better response and survival when a selfheal preparation was added to '
     'chemotherapy (randomisation and blinding not described)'),
    ('status', 'cancer', 'verified'),
]
NOTES['prunella_vulgaris'] = OWN + 'F19 - 2018 breast-cancer trial (PMID 30123125) added to cancer.'

PLAN['hedera_helix'] = [
    ('add', 'cough', ['REF-5785']),
    ('add', 'bronchitis', ['REF-5785']),
    ('rm', 'cough', ['REF-0575', 'REF-5395']),
    ('rm', 'bronchitis', ['REF-0575', 'REF-5395']),
    ('refadd', ['REF-0575', 'REF-5395']),
]
NOTES['hedera_helix'] = OWN + ('F14 - the 2022 EA 575 IPD meta-analysis (PMID 36414647) now cited for cough and '
                                'bronchitis in place of the two trials it pools (REF-0575, REF-5395, kept in references).')

PLAN['ginkgo_biloba'] = [
    ('rm', 'cardiovascular-support', ['REF-5382']),
    ('refadd', ['REF-5382']),
    ('note', 'cardiovascular-support',
     'Used for intermittent claudication (WHO monograph); a Cochrane review found no clinically significant benefit for '
     'walking distance'),
]
NOTES['ginkgo_biloba'] = OWN + ('F13 - the borderline 2026 claudication meta-analysis REF-5382 withheld from '
                                 'cardiovascular-support (kept in references); the Cochrane review prevails.')

PLAN['crataegus_monogyna'] = [('drop', 'high-blood-pressure')]
NOTES['crataegus_monogyna'] = OWN + 'F8 - genus-level Crataegus blood-pressure pair removed (REF-5282 stays on C. laevigata).'

PLAN['pimpinella_anisum'] = [('drop', 'diarrhea'), ('drop', 'appetite-loss'), ('refadd', ['REF-5579'])]
NOTES['pimpinella_anisum'] = OWN + ('F18 - diarrhea and appetite-loss pairs from the COVID-19 trial REF-5579 removed '
                                     '(confusing risk ratios); the study stays in references.')

# ---------------------------------------------------------------- record edits done as text (below)
for _s, _n in [('petroselinum_crispum', 'A7 - immunosuppressants interaction approved.'),
               ('psilocybe_cubensis', 'A8 - antidepressants-serotonergic interaction approved; F20 - the "physiologically '
                                      'non-toxic" wording replaced.'),
               ('matricaria_chamomilla', 'F17 - anticoagulants interaction re-graded caution -> insufficient (one case; two '
                                         'small RCTs in people not on warfarin found little or no effect).'),
               ('astragalus_membranaceus', 'B6 - infused astragalus-polysaccharide trial REF-3451 removed from fatigue '
                                           'no-effect studies (injected/infused products are not evidence); kept in '
                                           'references.')]:
    PLAN.setdefault(_s, [])
    NOTES[_s] = OWN + _n
PLAN['trigonella_foenum_graecum'].append(('note', 'lactation-support', PLAN['trigonella_foenum_graecum'][0][3]))
NOTES['trigonella_foenum_graecum'] += ' A13 - anticoagulants-antiplatelets interaction approved.'
PLAN['astragalus_membranaceus'].append(('refadd', ['REF-3451']))

APPROVE = [('petroselinum_crispum', 'immunosuppressants'), ('psilocybe_cubensis', 'antidepressants-serotonergic'),
           ('trigonella_foenum_graecum', 'anticoagulants-antiplatelets')]


def block_span(text, drug_class):
    m = re.search(r'^- drug_class: ' + re.escape(drug_class) + r'\n', text, re.M)
    assert m, drug_class
    end = re.search(r'^(- drug_class: |[a-z_]+:)', text[m.end():], re.M)
    return m.start(), m.end() + (end.start() if end else len(text) - m.end())


def text_edits():
    for stem, dc in APPROVE:
        p = f'plants/{stem}.yaml'; t = open(p, encoding='utf-8', newline='').read()
        a, b = block_span(t, dc); blk = t[a:b]
        assert blk.count('  status: draft\n') == 1, (stem, dc)
        blk = blk.replace('  status: draft\n', "  status: approved\n  reviewed_by: Omnia Sana (owner-authorized)\n"
                                               "  reviewed_date: '2026-12-08'\n")
        open(p, 'w', encoding='utf-8', newline='').write(t[:a] + blk + t[b:])
    # F17 chamomile re-grade
    p = 'plants/matricaria_chamomilla.yaml'; t = open(p, encoding='utf-8', newline='').read()
    a, b = block_span(t, 'anticoagulants-antiplatelets')
    new = ('- drug_class: anticoagulants-antiplatelets\n  severity: insufficient\n'
           '  mechanism: Chamomile contains natural coumarin constituents and one case report linked it to increased\n'
           '    bleeding with warfarin; in two small studies in healthy volunteers not taking warfarin, chamomile tea or\n'
           '    extract did not change clotting tests or changed them only slightly. Evidence is too limited to judge the\n'
           '    risk with blood thinners.\n'
           '  reference_ids:\n  - REF-2447\n  - REF-5489\n  - REF-5490\n  status: approved\n'
           '  reviewed_by: Omnia Sana (owner-authorized)\n'
           "  reviewed_date: '2026-12-08'\n")
    open(p, 'w', encoding='utf-8', newline='').write(t[:a] + new + t[b:])
    # F20 psilocybin wording
    p = 'plants/psilocybe_cubensis.yaml'; t = open(p, encoding='utf-8', newline='').read()
    old = 'Psilocybin is physiologically non-toxic and non-addictive in clinical contexts. Psychological'
    assert t.count(old) == 1
    t = t.replace(old, 'In clinical trials psilocybin has shown low physical toxicity and is not considered addictive, but\n'
                       '    serious physical reactions have been reported (see the kidney, heart and catatonia notes). Psychological')
    open(p, 'w', encoding='utf-8', newline='').write(t)
    # B6 astragalus
    p = 'plants/astragalus_membranaceus.yaml'; t = open(p, encoding='utf-8', newline='').read()
    old = '  null_result_ids:\n  - REF-3451\n'
    assert t.count(old) == 1
    open(p, 'w', encoding='utf-8', newline='').write(t.replace(old, ''))


if __name__ == '__main__':
    log = []
    tsv = os.path.join(HERE, 'batches', 'owner1_changes.tsv')
    stems = set(PLAN) | set(POST)
    snap = {p: open(p, 'rb').read() for p in ['bibliography.bibtex'] + [f'plants/{s}.yaml' for s in stems]}
    try:
        text_edits()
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
