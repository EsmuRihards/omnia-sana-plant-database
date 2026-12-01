"""Research-deepening batch 35 (trifolium-pratense, trifolium-repens, trigonella-foenum-graecum, tussilago-farfara,
urtica-dioica), plus a cross-plant skin caution on dandelion from the 2003 erythema multiforme case (REF-5667).
Run from the repo root (worktree). Same rules as fix_r01.py. New refs REF-5692.. (reserved)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-10-symptom-audit'))
import fixlib, deep_lib, rd_fix, rd_doi  # noqa: E402
from fix_r01 import _initials, _ascii  # noqa: E402
from fix_r02 import pubmed_urls  # noqa: E402

fixlib.DATE = '2026-12-01'
LABEL = 'research-deepening batch 35'

SPEC = [
    # red clover
    ('REF-5692', '32162741', 'redcloveroilkneeoa', 'rct'),
    ('REF-5693', '19590458', 'redclovercognitionnull', 'rct'),
    ('REF-5694', '33197178', 'redclovercypinteractions', 'clinical'),
    ('REF-5695', '18380954', 'redcloverbreastsafety', 'rct'),
    # fenugreek
    ('REF-5696', '37594100', 'fenugreekdysmenorrheama', 'meta-analysis'),
    ('REF-5697', '29330279', 'fenugreekcoagulopathy', 'clinical'),
    ('REF-5698', '11310527', 'warfarinboldofenugreek', 'clinical'),
    ('REF-5699', '40388649', 'fenugreekribociclibliver', 'clinical'),
    ('REF-5700', '29977649', 'fenugreekpediatricanaphylaxis', 'clinical'),
    ('REF-5701', '41625343', 'fenugreekadverseeffects', 'systematic-review'),
    ('REF-5702', '42558777', 'fenugreekliverenzymesma', 'meta-analysis'),
    # coltsfoot
    ('REF-5703', '1269853', 'coltsfootcarcinogenicity', 'preclinical'),
    ('REF-5704', '17120530', 'pyrrolizidinednaadducts', 'preclinical'),
    ('REF-5705', '35866688', 'farfaraeflospaquality', 'preclinical'),
    # nettle
    ('REF-5706', '37044017', 'nettlevaginalcream', 'rct'),
    ('REF-5707', '34876549', 'nettlegalactorrhea', 'clinical'),
    ('REF-5708', '20953796', 'nettleneonateurticaria', 'clinical'),
]
DOI_SPEC = [  # (rid, doi, slug, study_type, field overrides)
    ('REF-5709', '10.22038/ijogi.2026.91182.6551', 'nettlecapsulesdesire', 'rct',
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
SKIN = ('Skin: a gardener with 13 years of recurrent erythema multiforme after weeding had eczema-like patch-test '
        'reactions to fresh {what} leaves{extra} (case report).')

# ================================================================== red clover
PLAN['trifolium_pratense'] = [
    ('add', 'arthritis', ['REF-5692']),
    ('note', 'arthritis',
     'Biochanin A, a red clover isoflavone, eased arthritis in mice (preclinical); in a 2020 triple-blind RCT in 80 people '
     'with knee osteoarthritis, red clover oil rubbed on the knee for 4 weeks eased pain and improved function and total '
     'WOMAC scores more than plain olive oil (both groups also took meloxicam)'),
    ('status', 'arthritis', 'verified'),
    ('nulladd', 'cognitive-function', ['REF-5693']),
    ('note', 'cognitive-function',
     'Red clover isoflavones protected nerve cells in lab and animal studies (preclinical); two randomized trials in '
     'postmenopausal women (2004, and a 12-month trial in 2009) found no effect on memory or other cognitive measures'),
]
POST['trifolium_pratense'] = [
    ('cinew', {'note': 'Drug metabolism: in 15 peri- and postmenopausal women, two weeks of a standardized red clover '
                       'supplement (120 mg isoflavones a day) did not change blood levels of caffeine, tolbutamide, '
                       'dextromethorphan or alprazolam, test drugs for the liver enzymes CYP1A2, CYP2C9, CYP2D6 and CYP3A4 '
                       '(human study).',
               'severity': 'info', 'reference_ids': ['REF-5694']}),
    ('cinew', {'note': 'Breast and womb safety: in a 3-year RCT in 401 healthy women with a family history of breast '
                       'cancer, red clover isoflavones (40 mg a day) did not change breast density, bone density or '
                       'cholesterol, or endometrial thickness after menopause, compared with placebo (RCT). This does not '
                       'remove the caution for people with hormone-sensitive breast cancer.',
               'severity': 'info', 'reference_ids': ['REF-5695']}),
]
NOTES['trifolium_pratense'] = (
    'Searched PubMed (Trifolium pratense / red clover / Promensil / Rimostil tiab: 156 HT, 48 SR, 171 SAFE hits, many '
    'agricultural), Europe PMC, ClinicalTrials.gov (14) and OpenAlex. Menopause, hot flashes, cholesterol (9) and '
    'cardiovascular support (8) were not padded (e.g. 2014-2016 hot-flush meta-analyses, a 2022 lipid meta-analysis). '
    'Added: 2020 topical red clover oil knee-OA RCT (arthritis, now verified); 2009 Maki 12-month RCT as a NULL on '
    'cognitive function; 2020 CYP probe-drug study and the 2008 Powles 3-year safety RCT as info notes. GAPS (owner '
    'flags): depression/anxiety - the 2010 Lipovac/Chedraui crossover RCT (MF11RCE) reported 76-80% falls in HADS/SDS '
    'scores vs about 22% on placebo, but a 2017 systematic review found red clover effects on mood varied from significant '
    'to non-significant, so no pair; low-libido - a 2018 meta-analysis of 2 oral red clover trials and the 2010 del '
    'Giorno 12-month RCT found no effect on sexual function, while a 2019 Ahvaz vaginal-cream RCT (no PMID) reported large '
    'FSFI gains, so no pair; high-blood-pressure - a 2003 crossover in 16 diabetic women lowered daytime BP, but a 2003 '
    'RCT in 80 adults (biochanin/formononetin isoflavones) found no BP effect, so no pair. Not added: 2023 fermented red '
    'clover overactive-bladder RCT (null; no urinary pair), 2015 bone RCT and other bone/IGF/homocysteine/arterial-'
    'stiffness studies (no vocabulary condition or surrogate), the MF11RCE skin/endometrium papers (same 109-woman '
    'trial), soy + red clover breast-density meta-analysis (not red-clover specific), combinations with probiotics, '
    'black cohosh, pomegranate or other botanicals, phytoestrogen safety reviews without red-clover data, 2015 '
    'psychological-symptoms conference abstract.')

# ================================================================== white clover
PLAN['trifolium_repens'] = []
POST['trifolium_repens'] = [
    ('cinew', {'note': SKIN.format(what='white clover', extra=' (and to chickweed, dandelion and sow thistle)'),
               'severity': 'caution', 'reference_ids': ['REF-5667']}),
]
NOTES['trifolium_repens'] = (
    'Searched PubMed (Trifolium repens / white or Dutch clover tiab: 20 HT, 6 SR, 74 SAFE hits, all agricultural, '
    'ecotoxicology or plant physiology), Europe PMC, ClinicalTrials.gov (0) and OpenAlex (89 records without a PMID, '
    'none human). No human study was found. Added: the 2003 erythema multiforme patch-test case (REF-5667, already cited '
    'for chickweed), which names white clover, as a skin caution. Settled.')

# ================================================================== dandelion (cross-plant)
PLAN['taraxacum_officinale'] = []
POST['taraxacum_officinale'] = [
    ('cinew', {'note': SKIN.format(what='dandelion', extra=', made worse by light (and to chickweed, sow thistle and '
                                                           'white clover)'),
               'severity': 'caution', 'reference_ids': ['REF-5667']}),
]
NOTES['taraxacum_officinale'] = (
    'Cross-plant addition from batch 35: the 2003 erythema multiforme patch-test case (REF-5667, cited for chickweed) '
    'names dandelion, with photoaggravation; added as a skin caution.')

# ================================================================== fenugreek
PLAN['trigonella_foenum_graecum'] = [
    ('newpair', 'menstrual-cramps', ['REF-5696'],
     'In a 2024 meta-analysis of 4 trials, fenugreek seed eased period pain from primary dysmenorrhea more than placebo '
     'and about as much as mefenamic acid, but the evidence was low quality and the true size of the effect is highly '
     'uncertain'),
]
POST['trigonella_foenum_graecum'] = [
    ('cinew', {'note': 'Bleeding: a person with compensated cirrhosis developed severe clotting failure (raised INR) '
                       'from eating large amounts of fenugreek milk porridge; it reversed after stopping fenugreek and '
                       'taking vitamin K (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5697']}),
    ('dcinew', {'drug_class': 'anticoagulants-antiplatelets', 'severity': 'caution',
                'mechanism': 'A woman on warfarin had a raised INR while taking boldo and fenugreek products; it returned '
                             'to normal within a week of stopping them and rose again when both were restarted (Naranjo '
                             'probable; the two herbs cannot be separated). Separately, large amounts of fenugreek porridge '
                             'caused severe clotting failure in a person with cirrhosis, reversed with vitamin K (case '
                             'reports).',
                'reference_ids': ['REF-5698', 'REF-5697']}),
    ('dcinew', {'drug_class': 'chemotherapy-agents', 'severity': 'insufficient',
                'mechanism': 'A woman with metastatic breast cancer developed grade 3 liver injury on the CDK4/6 inhibitor '
                             'ribociclib that did not settle until a fenugreek supplement was also stopped; the Drug '
                             'Interaction Probability Scale rated a herb-drug interaction probable (case report).',
                'reference_ids': ['REF-5699']}),
    ('ciadd', 'Allergic reactions after eating or inhaling the seed have been reported', ['REF-5700']),
    ('cinew', {'note': 'Side effects: a 2026 scoping review of 60 human studies found mostly mild digestive upset; other '
                       'reports included low blood sugar, possible low potassium, allergic reactions, a maple-syrup smell '
                       'of the urine, sweat or skin in mothers and babies, and drug interactions, with no deaths attributed '
                       'to fenugreek (review).',
               'severity': 'info', 'reference_ids': ['REF-5701']}),
    ('cinew', {'note': 'Liver tests: in a 2026 meta-analysis of 16 trials (1,171 people), fenugreek did not change ALT or '
                       'AST (meta-analysis).',
               'severity': 'info', 'reference_ids': ['REF-5702']}),
]
NOTES['trigonella_foenum_graecum'] = (
    'Searched PubMed (Trigonella foenum-graecum / fenugreek / Foenugraeci semen / Testofen / Furosap / Fenfuro tiab: 225 '
    'HT (listing capped at 200), 69 SR, 413 SAFE hits) plus direct searches for lactation, dysmenorrhea, testosterone, '
    'PCOS and bleeding/liver/allergy reports, Europe PMC, ClinicalTrials.gov (56) and OpenAlex. Blood sugar and '
    'cholesterol (9) and metabolic support (8) were not padded (e.g. 2024 T2D meta-analysis). Added: NEW menstrual-cramps '
    'pair (2024 meta-analysis, low-certainty - owner flag); cirrhosis coagulopathy case as a bleeding caution; DRAFT '
    'interactions anticoagulants-antiplatelets (caution; boldo-fenugreek warfarin rechallenge case + coagulopathy case) '
    'and chemotherapy-agents (insufficient; ribociclib liver case); paediatric anaphylaxis case to the WHO allergy note; '
    '2026 adverse-effects scoping review and 2026 liver-enzyme meta-analysis as info notes. GAP (owner flag): lactation-'
    'support - a 2018 network meta-analysis (4 studies) found more breast milk than placebo, but the 2020 Cochrane review '
    'of galactagogues rated the evidence very uncertain, a 2021 letter disputed the meta-analysis and a 2025 Tabriz RCT '
    'in mothers of preterm babies was positive on day 7 only, so no pair. Not added: testosterone meta-analyses (2020, '
    '2026; surrogate, and the 2026 review says the evidence does not support testosterone claims), PCOS trials of '
    'Furocyst (no vocabulary condition), honey + fenugreek and multi-herb galactagogue teas (combinations), a 2001 '
    'review listing fenugreek among herbs that may affect warfarin, galactagogue surveys, rodent studies.')

# ================================================================== coltsfoot
PLAN['tussilago_farfara'] = []
POST['tussilago_farfara'] = [
    ('cinew', {'note': 'Cancer risk in animals: rats fed young coltsfoot flowers for up to 600 days developed liver '
                       'tumours (haemangioendothelial sarcoma in 8 of 12 at the highest dose and 1 of 10 at a lower dose), '
                       'attributed to the pyrrolizidine alkaloid senkirkine; coltsfoot root extract supplements formed '
                       'alkaloid-derived DNA adducts in rat liver (animal studies).',
               'severity': 'caution', 'reference_ids': ['REF-5703', 'REF-5704']}),
    ('cinew', {'note': 'Product quality: in 20 batches of Chinese coltsfoot flower (Farfarae Flos) pieces, 17-41% was '
                       'stalk and rhizome material with higher pyrrolizidine alkaloid levels, and at least 80% of samples were '
                       'judged a safety risk (product analysis).',
               'severity': 'info', 'reference_ids': ['REF-5705']}),
]
NOTES['tussilago_farfara'] = (
    'Searched PubMed (Tussilago farfara / coltsfoot / Farfarae folium or flos tiab: 5 HT - all 1970s marijuana studies '
    'that used coltsfoot cigarettes as a placebo, 2 SR, 45 SAFE hits), Europe PMC, ClinicalTrials.gov (2) and OpenAlex. '
    'No efficacy trial was found. Added: 1976 rat carcinogenicity study and 2006 DNA-adduct study as a cancer-risk '
    'caution; 2022 Farfarae Flos pyrrolizidine/adulteration analysis as an info note. Not added: a 2012 DVT/pulmonary '
    'embolism case in a man taking more than ten herbs including kava and blue vervain (cause not separable), tussilagone '
    'and Farfarae Flos lab and animal studies, Petasites japonicus (a different plant) carcinogenicity. Settled.')

# ================================================================== stinging nettle
PLAN['urtica_dioica'] = [
    ('newpair', 'high-blood-pressure', ['REF-3822'],
     'In a 2022 meta-analysis of trials in type 2 diabetes, nettle lowered systolic blood pressure by about 5 mmHg '
     'compared with control; diastolic pressure did not change significantly'),
    ('newpair', 'menopause', ['REF-5706'],
     'In a 2023 triple-blind RCT in 84 postmenopausal women with vaginal atrophy, a 5% nettle vaginal cream used for 8 '
     'weeks eased vaginal dryness, burning and itching more than placebo'),
    ('newpair', 'low-libido', ['REF-5709'],
     'In a 2026 triple-blind RCT in 60 menopausal women with low sexual desire, nettle capsules (500 mg a day for 4 weeks) '
     'raised sexual desire and satisfaction scores more than placebo; 4 weeks after stopping, only the satisfaction '
     'difference remained'),
]
POST['urtica_dioica'] = [
    ('cinew', {'note': 'Hormonal effects: a 30-year-old woman developed breast milk discharge (galactorrhoea) after a month '
                       'of nettle 500 mg for allergies; prolactin was normal and it resolved within a week of stopping '
                       'nettle (she also used echinacea now and then and a contraceptive implant) (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5707']}),
    ('cinew', {'note': 'Breastfeeding: a 17-day-old baby developed widespread hives after the mother applied water boiled '
                       'with stinging nettle to her cracked nipples; the baby had nettle-specific IgE and a positive skin '
                       'test (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5708']}),
]
NOTES['urtica_dioica'] = (
    'Searched PubMed (Urtica dioica / stinging or common nettle / nettle root, leaf or leaves / Urticae radix, folium or '
    'herba / Bazoton tiab, "nettle" in titles - many "grasp the nettle" and "nettle rash" false hits: 105 HT, 16 SR, 185 '
    'SAFE hits), Europe PMC, ClinicalTrials.gov (17) and OpenAlex. Blood sugar (8) and prostate support (7) were not '
    'changed. Added: NEW high-blood-pressure pair from the already-held 2022 T2D meta-analysis REF-3822 (systolic -5 '
    'mmHg); NEW menopause pair (2023 vaginal-cream RCT); NEW low-libido pair (2026 Sabzevar oral-capsule RCT, no PMID); '
    'galactorrhoea and neonatal urticaria cases as cautions. The 2026 sexual-quality-of-life paper from the same '
    'vaginal-cream trial was not cited separately. Not added: allergic rhinitis - the 2017 Mashhad RCT found SNOT-22 '
    'improved equally with placebo and the 1990 freeze-dried nettle study reported only a global preference with no '
    'statistics, so no allergy pair; high-cholesterol - the 2022 meta-analysis found no change in total or LDL '
    'cholesterol; a 2019 Lebanese 29-person, four-arm BP trial (full text unavailable, between-group comparison unclear); '
    '2013 BPH RCT, 2009 nettle-cream OA trial, 2020 haemodialysis sleep RCT and 2022 nettle-root BPH RCT (no abstract); '
    'Prostagutt/sabal + urtica, pygeum + urtica, urtica + evening primrose and other combinations; galactagogue teas; '
    'cumin vs nettle drops (active comparator); a 2026 retrospective OA cohort; the NUTS trial (treatments for nettle '
    'stings); Urtica urens and Dendrocnide (other species).')


if __name__ == '__main__':
    log = []
    tsv = os.path.join(HERE, 'batches', 'r35_changes.tsv')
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
