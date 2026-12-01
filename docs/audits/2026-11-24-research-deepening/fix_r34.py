"""Research-deepening batch 34 (thymus-serpyllum, thymus-vulgaris, tilia-cordata, trachyspermum-ammi,
trametes-versicolor), plus a cross-plant iron-absorption note from the 1999 herb-tea study (chamomile, peppermint,
vervain, cacao, black tea). Run from the repo root (worktree). Same rules as fix_r01.py. New refs REF-5679.. (reserved)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-10-symptom-audit'))
import fixlib, deep_lib, rd_fix, rd_doi  # noqa: E402
from fix_r01 import _initials, _ascii  # noqa: E402
from fix_r02 import pubmed_urls  # noqa: E402

fixlib.DATE = '2026-12-01'
LABEL = 'research-deepening batch 34'

SPEC = [
    # thyme
    ('REF-5679', '24600990', 'thymejuicenewbornacidosis', 'clinical'),
    # linden (and the other teas in the same study)
    ('REF-5680', '10999016', 'herbteasironabsorption', 'clinical'),
    # ajwain
    ('REF-5682', '32957888', 'ajwainrattoxicity', 'preclinical'),
    # turkey tail
    ('REF-5683', '17594986', 'imyunitycyp3a4', 'clinical'),
    ('REF-5684', '1802023', 'psktegafur', 'clinical'),
    ('REF-5685', '22305191', 'pspcyp1a2cyp3a4', 'preclinical'),
    ('REF-5686', '21757329', 'pspcyp2c9', 'preclinical'),
    ('REF-5687', '16297519', 'pspcyclophosphamiderat', 'preclinical'),
    ('REF-5688', '32724333', 'yunzhichemointeractions', 'systematic-review'),
    ('REF-5689', '41230556', 'turkeytailpowdertoxicity', 'preclinical'),
    ('REF-5690', '21767625', 'coriolusextractrattoxicity', 'preclinical'),
    ('REF-5691', '37947062', 'turkeytailmexicogenotox', 'preclinical'),
]
DOI_SPEC = [  # (rid, doi, slug, study_type, field overrides)
    ('REF-5681', '10.5812/hepatmon.110488', 'ajwainfattyliverrct', 'rct', {'journal': 'Hepatitis Monthly'}),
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

# ================================================================== wild thyme
PLAN['thymus_serpyllum'] = []
NOTES['thymus_serpyllum'] = (
    'Searched PubMed (Thymus serpyllum / wild or creeping thyme / Serpylli herba tiab: 3 HT, 1 SR, 12 SAFE hits), Europe '
    'PMC, ClinicalTrials.gov (3) and OpenAlex (70 records without a PMID). Indigestion (5) was not changed. Not added: the '
    '2022 pilot RCT of the same wild-thyme extract in 40 healthy overweight adults (Food and Nutrition Sciences; full text '
    'read: symptom scores improved more than placebo only as non-significant trends, e.g. GSRS total p = 0.07, and stool-'
    'frequency differences appeared only in subgroups, overall p = 0.59), a 2026 uncontrolled 15-patient syncope study of wild-thyme oil capsules (autonomic and blood '
    'markers only), a 2014 case of a psychotic patient smoking thyme (no abstract; species not given), feed-additive '
    'opinions, root-canal irrigant lab tests and in silico studies. Registered and not yet published: NCT07939425 (wild '
    'thyme extract for overweight). Settled for now.')

# ================================================================== thyme
PLAN['thymus_vulgaris'] = []
POST['thymus_vulgaris'] = [
    ('cinew', {'note': 'Newborns: a 14-day-old baby given 50 mL of thyme juice sweetened with table sugar for colic developed '
                       'low blood sugar and lactic acidosis, which revealed an inherited fructose-metabolism disorder '
                       '(fructose-1,6-bisphosphatase deficiency); the authors thought the added sugar was the likely trigger '
                       'but could not rule out a role for thyme phenolics (case report).',
               'severity': 'caution', 'reference_ids': ['REF-5679']}),
]
NOTES['thymus_vulgaris'] = (
    'Searched PubMed (Thymus vulgaris / common or garden thyme / thyme extract, oil or essential oil / Thymi herba tiab, '
    '"thyme" in titles: 91 HT, 20 SR, 210 SAFE, 19 OBS, 87 REV hits), Europe PMC, ClinicalTrials.gov (63) and OpenAlex. '
    'Existing pairs (cough, anxiety, insomnia, depression, memory, menstrual cramps, oral health 5) were not changed. '
    'Added: 2014 newborn case (thyme juice with added sugar for colic, metabolic acidosis) as a caution. Not added: two '
    'open-label thyme-oil inhalation RCTs from one Turkish nursing group (COVID-19 inpatients, Explore 2024, NCT05197569; '
    'COPD inpatients, Holist Nurs Pract 2026, NCT06156449 - its PubMed title says COVID-19 but the abstract describes COPD), '
    'whose controls received nothing, whose registry entries are near-identical templates that describe an oregano oil, '
    'and which report implausibly broad effects including blood pH and CO2 changes from aromatherapy; a 2023 Iraqi thyme '
    'and blood-pressure study (questionnaire-based, not randomized, not significant vs control); a 2026 qualitative '
    'evidence synthesis on dysmenorrhea (narrative, 6 Iranian studies, comparisons with NSAIDs); Shirazi thyme (Zataria '
    'multiflora, a different plant) trials; thyme honey, Bronchipret, thyme + ivy, thyme + primula and other combinations; '
    'thyme vs chlorhexidine mouthwash (active comparator); a 2013 case of a knee injected with a mix of turpentine, '
    'eucalyptus, mint and thyme oils (combination, injection); rosemary/thyme contact-dermatitis and sanitary-pad '
    'dermatitis letters (no abstract); a Thymus saturoides CYP study (other species); a retracted doxorubicin paper. '
    'Registered, not yet published: NCT06664671 (thyme-oil inhaler in asthma, placebo-controlled, completed 2025), '
    'NCT06609746 (thyme extract in IBS).')

# ================================================================== linden (+ cross-plant iron note)
IRON = ('Iron: in adults given a bread meal, {what} drunk with the meal reduced the iron absorbed from it by about {pct}; '
        'in the same study black tea (79-94%), cocoa and the other herb teas tested also reduced it (radio-iron study).')
PLAN['tilia_cordata'] = []
POST['tilia_cordata'] = [
    ('cinew', {'note': IRON.format(what='lime-flower tea', pct='52%'), 'severity': 'info', 'reference_ids': ['REF-5680']}),
]
NOTES['tilia_cordata'] = (
    'Searched PubMed (Tilia cordata / small-leaved lime or linden / linden or lime flower(s) / Tiliae flos tiab, "linden" in '
    'titles: 6 HT, 1 SR, 23 SAFE hits), Europe PMC, ClinicalTrials.gov (5) and OpenAlex. No efficacy trial of linden alone '
    'was found. Added: 1999 radio-iron study (lime-flower tea cut iron absorption from a meal by 52%) as an info note; the '
    'same reference was added to chamomile, peppermint, vervain, cacao and black tea, which were tested in the same study. '
    'Not added: linden + hawthorn + vitamin B1 + melatonin sleep product and a 2026 linden + elderberry + willow + mullein '
    'syrup observational study (combinations), Tilia tomentosa insomnia registration (other species), contact-dermatitis '
    'case letters (no abstract), a fruit-fly genotoxicity test, self-medication surveys, linden pollen allergen reviews.')

POST['matricaria_chamomilla'] = [
    ('cinew', {'note': IRON.format(what='chamomile tea', pct='47%'), 'severity': 'info', 'reference_ids': ['REF-5680']}),
]
POST['mentha_piperita'] = [
    ('cinew', {'note': IRON.format(what='peppermint tea', pct='84%'), 'severity': 'info', 'reference_ids': ['REF-5680']}),
]
POST['verbena_officinalis'] = [
    ('cinew', {'note': IRON.format(what='vervain tea', pct='59%'), 'severity': 'info', 'reference_ids': ['REF-5680']}),
]
POST['theobroma_cacao'] = [
    ('cinew', {'note': ('Iron: in adults given a bread meal, a cocoa drink taken with the meal reduced the iron absorbed from '
                        'it by about 71%; in the same study black tea (79-94%) and herb teas also reduced it (radio-iron '
                        'study).'),
               'severity': 'info', 'reference_ids': ['REF-5680']}),
]
POST['camellia_sinensis'] = [
    ('ciadd', 'May reduce iron absorption if consumed with meals', ['REF-5680']),
]
for _stem, _what in [('matricaria_chamomilla', 'chamomile'), ('mentha_piperita', 'peppermint'),
                     ('verbena_officinalis', 'vervain'), ('theobroma_cacao', 'cocoa'), ('camellia_sinensis', 'black tea')]:
    PLAN[_stem] = []
    NOTES[_stem] = (f'Cross-plant addition from batch 34 (linden): the 1999 radio-iron study (Hurrell et al.) tested {_what} '
                    'alongside lime flower and other drinks; added as an iron-absorption note.')

# ================================================================== ajwain
PLAN['trachyspermum_ammi'] = [
    ('add', 'indigestion', ['REF-5681']),
    ('note', 'indigestion',
     'Traditional digestive (review); ajwain essential oil healed stomach ulcers in rats (preclinical); in a 2021 '
     'triple-blind, placebo-controlled RCT in 90 adults with fatty liver disease (68 analysed), an aqueous ajwain-seed '
     'extract (500 mg capsules, 8 weeks) lowered dyspepsia scores more than placebo (Leeds questionnaire; a modest '
     'difference, P = 0.048)'),
    ('status', 'indigestion', 'verified'),
]
POST['trachyspermum_ammi'] = [
    ('cinew', {'note': 'Animal toxicity: a standardized ajwain fruit extract showed no toxicity in acute and sub-acute tests in '
                       'rats (animal study).',
               'severity': 'info', 'reference_ids': ['REF-5682']}),
]
NOTES['trachyspermum_ammi'] = (
    'Searched PubMed (Trachyspermum ammi / T. copticum / Carum copticum / Ammi copticum / ajwain / ajowan tiab: 29 HT, 6 SR, '
    '45 SAFE hits), Europe PMC, ClinicalTrials.gov (0) and OpenAlex (72 records without a PMID). Pain (6) and respiratory '
    'support (3) were not changed. Added: 2021 Hepatitis Monthly triple-blind placebo RCT in fatty liver disease (IRCT-'
    'registered; randomized triple-blind design stated in the full-text methods; Leeds dyspepsia score P = 0.048, ALT and '
    'triglycerides also lower) to indigestion, now verified; 2021 rat toxicity study as an info note. Liver-support was '
    'not created from that trial (ALT and ultrasound grade are surrogate measures, single trial). Not added: a 2026 '
    'Indian RCT of ajwain 3 g twice daily added to blood-pressure medicines (no between-group difference in blood '
    'pressure or heart-rate variability; recorded here as a null, no pair exists), the 2026 systematic review of topical '
    'herbs for chemotherapy neuropathy (its ajwain result rests on the pilot RCT already recorded as no-effect), '
    'Zataria + Trachyspermum IBS capsule and Persian multi-herb formulas (combinations), a 2018 complete-heart-block case '
    'in a man taking ajwain and ginger products (two herbs, cause not separable), a 2014 bloating RCT in the International '
    'Journal of Biosciences (no abstract), a heavy-metals review (ajwain data were nutrients only), mouthwash and root-'
    'canal studies (polyherbal or active comparators), insecticidal and lab studies.')

# ================================================================== turkey tail
PLAN['trametes_versicolor'] = []
POST['trametes_versicolor'] = [
    ('cinew', {'note': 'Drug metabolism: in 12 healthy volunteers, 14 days of a Coriolus versicolor product (1,200 mg three '
                       'times daily) did not change CYP3A4 activity, and in 10 people with gastric cancer, PSK 3 g daily for '
                       '8-14 months did not change how the chemotherapy drug tegafur was converted to 5-fluorouracil; in lab '
                       'tests the PSP fraction inhibited CYP1A2, CYP3A4 and CYP2C9 only at high concentrations, which the '
                       'authors judged a low interaction risk (human and lab studies).',
               'severity': 'info', 'reference_ids': ['REF-5683', 'REF-5684', 'REF-5685', 'REF-5686']}),
    ('cinew', {'note': 'Toxicity tests: a standardized water extract caused no toxicity in rats at up to 5,000 mg/kg a day for '
                       '28 days, and a commercial mycelium powder showed no toxicity at up to 2,000 mg/kg a day and no '
                       'genotoxicity in lab or animal tests; one lab study of turkey tail samples from Mexico found more '
                       'micronuclei (a sign of DNA damage) in human lymphocyte cultures (preclinical).',
               'severity': 'info', 'reference_ids': ['REF-5690', 'REF-5689', 'REF-5691']}),
    ('ciadd', 'The PSK pharmaceutical form is used safely alongside standard cancer treatments', ['REF-5688']),
    ('dcinew', {'drug_class': 'chemotherapy-agents', 'severity': 'insufficient',
                'mechanism': 'Turkey tail extracts (PSK, PSP) are widely used alongside chemotherapy in Asia. A 2020 '
                             'systematic review found only two clinical pharmacokinetic studies, both of PSK with tegafur, '
                             'showing no significant interaction, and no adverse effects reported from combined use. In rats, '
                             'injected PSP raised cyclophosphamide blood levels (AUC up 44-50%), and in lab tests PSP inhibited '
                             'CYP1A2, CYP3A4 and CYP2C9 only at high concentrations. Data for other chemotherapy drugs are lacking.',
                'reference_ids': ['REF-5688', 'REF-5684', 'REF-5687', 'REF-5685', 'REF-5686']}),
]
NOTES['trametes_versicolor'] = (
    'Searched PubMed (Trametes / Coriolus versicolor / turkey tail / polysaccharide-K / Krestin / polysaccharopeptide / yun '
    'zhi tiab, "PSK" in titles: 145 HT, 26 SR, 226 SAFE hits, many of them wood-decay and bioremediation studies), Europe '
    'PMC, ClinicalTrials.gov (113) and OpenAlex (827 hits, 66 without a PMID; re-run by hand after a network failure). '
    'Cancer (9) was not padded (e.g. the 1990 PSK vs placebo colorectal RCT was not added). Added: human pharmacokinetic '
    'studies (CYP3A4 breath test, PSK + tegafur), in vitro CYP inhibition, rat cyclophosphamide pharmacokinetics and the '
    '2020 systematic review of Yunzhi/Lingzhi interactions with cytotoxic drugs, as an info note and a DRAFT chemotherapy-'
    'agents interaction (insufficient; owner sign-off needed); rat toxicity and genotoxicity studies as an info note. Not '
    'added: Coriolus-based multi-ingredient vaginal gel (Papilocare) HPV trials and reviews, polypore mixtures for COVID-19 '
    'vaccination, Trametes + Ganoderma oral HPV and yun zhi + danshen studies (combinations), the 2018 JFMC38 trial (UFT + '
    'PSK vs surgery alone; PSK not separable), a 2014 PSP + amoxicillin microbiome RCT and cytokine studies (surrogates), a '
    '2019 Meniere\'s disease paper (rationale, no trial data), a 2025 single-case report of cholesterol lowering, Japanese '
    'oncology case reports.')


if __name__ == '__main__':
    log = []
    tsv = os.path.join(HERE, 'batches', 'r34_changes.tsv')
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
