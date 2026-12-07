"""Research-deepening batch 37 (verbena-officinalis, veronica-officinalis, viburnum-opulus, viola-odorata, viola-tricolor).
Run from the repo root (worktree). Same rules as fix_r01.py. New refs REF-5738.. (reserved)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-10-symptom-audit'))
import fixlib, deep_lib, rd_fix  # noqa: E402
from fix_r02 import pubmed_urls  # noqa: E402

fixlib.DATE = '2026-12-07'
LABEL = 'research-deepening batch 37'

SPEC = [
    # vervain
    ('REF-5738', '26824082', 'vervaingingivitisrct', 'rct'),
    ('REF-5739', '30807743', 'vervainprenataltoxicity', 'preclinical'),
    ('REF-5740', '30738113', 'vervaingenotoxicity', 'preclinical'),
    # cramp bark
    ('REF-5741', '37783419', 'crampbarkjuicetoxicity', 'preclinical'),
    ('REF-5742', '21213356', 'womensherbscyp', 'preclinical'),
    # sweet violet
    ('REF-5743', '31331569', 'violetoilpruritus', 'rct'),
]
# No PMID or DOI; OpenAlex W3166958804 (abstract only as a reconstructed index, so a summary is given instead).
WEB = {'lotfi2021violetanxiety': ('REF-5744', [
    ('author', 'Lotfi, F., Karimi, F.Z., Mazloum, S.R., Yousefi, M. and Rakhshande, H.'),
    ('title', 'The effect of viola odorata syrup on anxiety in postmenopausal women: A randomized clinical trial'),
    ('journal', 'Hayat'), ('year', '2021'), ('volume', '27'), ('number', '1'), ('pages', '45--58'),
    ('url', 'https://doaj.org/article/8304f8f5e8d44abc8ed80d43f4f0e5ed'), ('note', 'REF-5744'), ('study_type', 'rct'),
    ('summary', 'Triple-blind randomized trial in 84 postmenopausal women in Mashhad (2019): 5 ml Viola odorata or placebo '
                'syrup twice daily for one month. DASS-21 anxiety scores were lower with violet syrup than placebo after '
                'the intervention (adjusted mean 3.61 vs 7.63, P = 0.004). Same trial population as the sleep-quality '
                'report (REF-3854).')])}


def bib_new():
    new = deep_lib.newrefs(SPEC)
    new.update(WEB)
    return new


PLAN, POST, NOTES = {}, {}, {}

# ================================================================== vervain
PLAN['verbena_officinalis'] = [
    ('newpair', 'oral-health', ['REF-5738'],
     'In a 2016 multicentre RCT in 260 people with chronic gingivitis, rinsing with a vervain decoction for 4 weeks '
     'alongside brushing and flossing lowered gum inflammation and plaque scores more than brushing and flossing alone'),
]
POST['verbena_officinalis'] = [
    ('cinew', {'note': 'Pregnancy (animal data): in pregnant rats given vervain extract from day 6 to day 20 of gestation, '
                       'fetal weight fell and embryo loss rose, and at the highest doses (2,000-3,000 mg/kg) maternal '
                       'weight gain slowed and fetal bones formed incompletely (animal study).',
               'severity': 'caution', 'reference_ids': ['REF-5739']}),
    ('cinew', {'note': 'Genotoxicity: an aqueous vervain leaf extract was mutagenic in a bacterial (Ames) test but caused no '
                       'DNA damage in rat bone marrow (lab and animal study).',
               'severity': 'info', 'reference_ids': ['REF-5740']}),
]
NOTES['verbena_officinalis'] = (
    'Searched PubMed (Verbena officinalis / vervain / common vervain / Verbenae herba tiab: 8 HT, 1 SR, 16 SAFE hits), '
    'Europe PMC, ClinicalTrials.gov (1) and OpenAlex. Added: NEW oral-health pair (2016 multicentre gingivitis '
    'RCT; control was brushing and flossing alone, not a placebo rinse); 2019 OECD prenatal toxicity study in rats as a '
    'pregnancy caution; 2019 Ames/micronucleus study as an info note. Not added: Sinupret (BNO 101; gentian, primrose, '
    'sorrel, elder, vervain) and the olfactory-function combination, Shi-Bi-Lin and other Chinese formulas (combinations), '
    'blue vervain (Verbena hastata) and lemon verbena (Aloysia) - other species, a 1994 contact-dermatitis letter (no '
    'abstract), CLL cell and liver-fibrosis lab studies. Anxiety, insomnia and nervous tension still rest on animal data.')

# ================================================================== speedwell
PLAN['veronica_officinalis'] = []
NOTES['veronica_officinalis'] = (
    'Searched PubMed (Veronica officinalis / heath or common speedwell / Veronicae herba tiab: 0 HT, 0 SR, 1 SAFE hit, a '
    'Mongolian multi-herb formula), Europe PMC, ClinicalTrials.gov (0) and OpenAlex (78 records without a PMID, none '
    'a human study of this plant). No human study found. Settled.')

# ================================================================== cramp bark
PLAN['viburnum_opulus'] = []
POST['viburnum_opulus'] = [
    ('cinew', {'note': 'Toxicity tests: a European cranberrybush (cramp bark) fruit juice extract caused no toxicity in rats '
                       'at a single 2,000 mg/kg dose, but 28 days at 2,000 mg/kg a day harmed the kidney, liver and fat '
                       'tissue in mice; the no-adverse-effect level was 500 mg/kg a day (animal study).',
               'severity': 'info', 'reference_ids': ['REF-5741']}),
    ('cinew', {'note': 'Drug metabolism: in lab tests, a commercial cramp bark preparation inhibited some drug-metabolising '
                       'liver enzymes (CYPs); whether this matters in people is unknown (lab study).',
               'severity': 'info', 'reference_ids': ['REF-5742']}),
]
NOTES['viburnum_opulus'] = (
    'Searched PubMed (Viburnum opulus / cramp bark / guelder rose / European cranberrybush / gilaburu / Viburni opuli '
    'cortex tiab: 5 HT, 0 SR, 6 SAFE hits), Europe PMC, ClinicalTrials.gov (2) and OpenAlex. No pair change. Added: '
    '2023 fruit-juice toxicity study and 2011 CYP-inhibition screen as info notes. Not added: gilaburu extract for '
    'ureteral stones - the 2019 study was retrospective and the 2021 trial (already held) compared it with tamsulosin '
    '(active comparator), so no kidney or urinary pair; Viburnum opulus 3X and other homoeopathic dysmenorrhoea studies; '
    'Neorenal Forte and other combinations; rodent colitis and colorectal cell studies. Menstrual cramps still rest on '
    'traditional use only (no clinical trial of the bark found).')

# ================================================================== sweet violet
PLAN['viola_odorata'] = [
    ('add', 'skin-irritation', ['REF-5743']),
    ('note', 'skin-irritation',
     'Traditionally used for eczema and inflamed skin (Herbal Reality); in a 2019 RCT in 57 haemodialysis patients with '
     'uraemic itch, massage with violet oil eased itching and dry skin more than massage alone'),
    ('status', 'skin-irritation', 'verified'),
    ('newpair', 'anxiety', ['REF-5744'],
     'In a 2021 triple-blind RCT in 84 postmenopausal women, violet syrup (5 ml twice a day for a month) lowered anxiety '
     'scores more than placebo; the same trial reported better sleep'),
]
NOTES['viola_odorata'] = (
    'Searched PubMed (Viola odorata / sweet violet / Banafsheh / banafsha / violet oil tiab: 18 HT, 3 SR, 24 SAFE hits), '
    'Europe PMC, ClinicalTrials.gov (0) and OpenAlex (61 records without a PMID). Insomnia (9, needs-review), cough (6) and '
    'the other existing pairs were not padded (e.g. 2018 violet-oil insomnia RCT, 2018 nasal-drop sleep study). Added: '
    '2019 violet-oil pruritus RCT to skin-irritation (now verified); NEW anxiety pair from the 2021 Mashhad syrup RCT (no '
    'PMID/DOI; DOAJ link, summary only; same trial as REF-3854). Not added - no abstract available: 2020 violet-oil '
    'allergic rhinitis RCT, 2024 syrup hot-flush RCT, 2024 vaginal-suppository atrophy RCT, 2025 children\'s fever-syrup '
    'RCT; 2025 cancer-fatigue tablet pilot (18 patients, between-group comparison not reported); violet vs metronidazole '
    'gel and violet syrup vs PEG (active comparators); violet + rose + coriander migraine, violet + Echium + Physalis BPH, '
    'saffron + lettuce + violet insomnia, liquorice + violet + Operculina asthma and Unani formulas (combinations); dry-eye '
    'nasal oil (no vocabulary match); a 2019 Lebanese four-arm BP trial (full text unavailable).')

# ================================================================== heartsease
PLAN['viola_tricolor'] = []
NOTES['viola_tricolor'] = (
    'Searched PubMed (Viola tricolor / heartsease / wild pansy / Violae tricoloris herba tiab: 6 HT, 0 SR, 10 SAFE hits), '
    'Europe PMC, ClinicalTrials.gov (0) and OpenAlex. Nothing new: a Mahonia + Viola tricolor + other herbs ointment trial '
    'and an elder + violet + calendula COPD trial (combinations), ultra-diluted veterinary complexes, a Viola verecunda '
    'cosmetic study (other species). Eczema and psoriasis (2) unchanged. Settled.')


if __name__ == '__main__':
    log = []
    tsv = os.path.join(HERE, 'batches', 'r37_changes.tsv')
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
