"""Owner decisions of 2026-12-08, part 2 (see OWNER_REVIEW.md, section "Owner decisions"). Run from the repo root.
D1 oleander lookalike for bay laurel, D2 foxglove lookalike for sorrel, D3 the fatal 2017 case on comfrey's foxglove entry,
F5 (birch wounds re-checked, bacopa memory/cognition status), F10 (horsetail hyponatraemia, willowherb oenothein refs),
F12 (fennel's unsourced safety notes). New refs REF-5788..REF-5798."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '2026-11-10-symptom-audit'))
import fixlib, deep_lib, rd_fix  # noqa: E402
import yamlsplice as Y  # noqa: E402
from fix_r02 import pubmed_urls  # noqa: E402

fixlib.DATE = '2026-12-08'
LABEL = 'owner decisions 2026-12-08 part 2'
OWN = 'Owner decision 2026-12-08 (OWNER_REVIEW.md): '
DATE = "'2026-12-08'"

SPEC = [
    ('REF-5788', '35273501', 'oleandrinsystematicreview', 'narrative-review'),
    ('REF-5789', '33237522', 'oleanderleafinfusionfatal', 'clinical'),
    ('REF-5795', '31387269', 'fennelfurocoumarin', 'preclinical'),
    ('REF-5796', '17709257', 'fennelantithrombotic', 'preclinical'),
    ('REF-5797', '6999244', 'fennelaniseestrogenic', 'narrative-review'),
    ('REF-5798', '34868790', 'fennelpropolisbleeding', 'clinical'),
]
# Web pages and records without a PubMed abstract: editorial summary, never an 'abstract'.
WEB = {
    'ncsu_nerium_oleander': ('REF-5790', [
        ('author', '{NC State Extension}'),
        ('title', 'Nerium oleander (Oleander, Rosebay, Rose Bay, Rose-bay, Rose Laurel)'),
        ('url', 'https://plants.ces.ncsu.edu/plants/nerium-oleander/'), ('note', 'REF-5790'), ('study_type', 'traditional'),
        ('summary', 'North Carolina Extension Gardener Plant Toolbox profile: leaves opposite or in whorls of 3 or 4, simple, '
                    'linear-lanceolate, sharply acute, entire, 4 to 7 inches long, with prominent midribs and short petioles, '
                    'leathery and dark green; funnel-shaped white, dark pink, salmon or apricot flowers in terminal clusters from '
                    'late spring to late summer; toxic principle cardiac glycosides; all parts poisonous.')]),
    'ncsu_laurus_nobilis': ('REF-5791', [
        ('author', '{NC State Extension}'),
        ('title', 'Laurus nobilis (Bay Laurel, Sweet Bay)'),
        ('url', 'https://plants.ces.ncsu.edu/plants/laurus-nobilis/'), ('note', 'REF-5791'), ('study_type', 'traditional'),
        ('summary', 'North Carolina Extension Gardener Plant Toolbox profile: sweet bay leaves are simple, alternate and ovate, '
                    'blue-green to silvery grey-green, with smooth margins; the foliage is listed as fragrant.')]),
    'wildfooduk_commonsorrel': ('REF-5792', [
        ('author', '{Wild Food UK}'),
        ('title', 'Common Sorrel'),
        ('url', 'https://www.wildfooduk.com/edible-wild-plants/common-sorrel/'), ('note', 'REF-5792'),
        ('study_type', 'traditional'),
        ('summary', 'Foraging profile of common sorrel (Rumex acetosa): leaves long and arrow-shaped, or shorter and more rounded '
                    'when young, but always with pointed "tails" at the leaf base, the key identifying feature; leaves shiny; '
                    'grows as a rosette with a flower stem only in summer, carrying spikes of many small red to yellow flowers; '
                    'sharp citrus taste. The pointed tails also separate it from the rounded lobes of lords-and-ladies.')]),
    'bates2021horsetailhyponatremia': ('REF-5793', [
        ('author', 'Bates, D., Duong, T.B., Kheyson, S. and Moore, K.'),
        ('title', 'Hyponatremia Secondary to Decreased Oral Intake and SIADH and Possibly Exacerbated by Horsetail (Equisetum '
                  'arvense)'),
        ('journal', 'Canadian Journal of Hospital Pharmacy'), ('year', '2021'), ('volume', '74'), ('number', '4'),
        ('pages', '386--389'), ('doi', '10.4212/cjhp.v74i4.3202'), ('pmid', '34602627'), ('note', 'REF-5793'),
        ('study_type', 'clinical'),
        ('summary', 'Case report (no PubMed abstract; read in full): a 70-year-old woman taking Equisetum arvense 15 mg daily for '
                    'about 10 years presented with nausea and fatigue after 2 days of poor oral intake; serum sodium 113 '
                    'mmol/L with laboratory findings suggesting SIADH. Hyponatremia was attributed to decreased intake and SIADH, '
                    'possibly exacerbated by the diuretic effect of horsetail (Naranjo score 4, possible). A table summarises '
                    'earlier cases, including a 32-year-old woman with sodium 118 mmol/L and a seizure after home-made horsetail '
                    'juice of unstated species.')]),
    'lactmed_fennel': ('REF-5794', [
        ('author', '{National Institute of Child Health and Human Development}'),
        ('title', 'Fennel. Drugs and Lactation Database (LactMed)'),
        ('year', '2006'), ('url', 'https://www.ncbi.nlm.nih.gov/books/NBK501793/'), ('pmid', '30000852'), ('note', 'REF-5794'),
        ('study_type', 'traditional'),
        ('summary', 'LactMed record (first published 2006, updated since): anethole, a phytoestrogen and the main component of '
                    'fennel oil, is excreted in breast milk; fennel has been used alone and with other herbs for infant colic; '
                    'excessive maternal use of a herbal tea containing fennel, anise and other herbs appeared to cause toxicity in '
                    '2 breastfed newborns; fennel can cause allergic reactions after oral or topical use affecting the respiratory '
                    'system or skin, including photosensitivity, and excessive sun or UV exposure should be avoided while using '
                    'it.')]),
}


def bib_new():
    new = deep_lib.newrefs(SPEC)
    new.update(WEB)
    return new


PLAN, POST, NOTES = {}, {}, {}

# ---------------------------------------------------------------- F5
PLAN['bacopa_monnieri'] = [('status', 'memory', 'verified'), ('status', 'cognitive-function', 'verified')]
NOTES['bacopa_monnieri'] = OWN + ('F5 - memory and cognitive-function status needs-review -> verified: every cited study is a '
                                   'Bacopa-only human RCT, systematic review or meta-analysis (REF-0283, REF-0740, REF-2107, '
                                   'REF-3456..3458, REF-5194, REF-5195; no-effect REF-5196), checked against the abstracts.')
PLAN['betula_pendula'] = []
NOTES['betula_pendula'] = OWN + ('F5 - wounds pair re-checked and kept: the EASE RCT, the donor-site RCTs and the EU product '
                                  'information all concern the licensed birch bark extract gel (Betula pendula, B. pubescens and '
                                  'hybrids), applied to the skin; no conflict with the record\'s cautions.')

# ---------------------------------------------------------------- F10
POST['equisetum_arvense'] = [
    ('cinew', {'note': 'Low blood sodium: a 70-year-old woman who had taken a field horsetail tablet every day for 10 years was '
                       'admitted with severe hyponatraemia (sodium 113 mmol/L). It was put down mainly to two days of poor '
                       'eating and drinking with SIADH, possibly made worse by horsetail\'s diuretic effect (case report, rated a '
                       'possible adverse reaction). The same report lists an earlier case of severe hyponatraemia with a seizure '
                       'in a 32-year-old woman after home-made horsetail juice (species not stated).',
               'severity': 'caution', 'reference_ids': ['REF-5793']}),
]
PLAN['equisetum_arvense'] = []
NOTES['equisetum_arvense'] = OWN + ('F10 - 2021 Can J Hosp Pharm case REF-5793 (no PubMed abstract; read in full) added as a '
                                     'hyponatraemia caution. The 2018 Annals letter (PMID 29809246, home-made horsetail juice, '
                                     'species not stated) and its two 2019 reply letters were not read directly (no abstract); the '
                                     '2018 case is described only as summarised in REF-5793. The 1996 Spanish letter (PMID '
                                     '8656776) concerns Equisetum telmateia (other species).')
PLAN['epilobium_parviflorum'] = []
NOTES['epilobium_parviflorum'] = OWN + ('F10 - REF-2297 and REF-2299 (oenothein B isolated from Epilobium angustifolium) removed '
                                         'from the oenothein B constituent and the references list (other species) and moved to '
                                         'Chamerion angustifolium. The constituent keeps REF-0403, REF-0618, REF-2298 and '
                                         'REF-2300.')
PLAN['chamerion_angustifolium'] = []
NOTES['chamerion_angustifolium'] = OWN + ('F10 - REF-2297 and REF-2299 (oenothein B isolated from E. angustifolium) moved here '
                                           'from small-flowered willowherb, on the tannins constituent.')

# ---------------------------------------------------------------- F12
PLAN['foeniculum_vulgare'] = []
NOTES['foeniculum_vulgare'] = OWN + (
    'F12 - the seven unsourced (WebMD-derived) safety notes replaced: the duplicate oral-plus-skin note removed; oral use, '
    'children, pregnancy and breast-feeding re-sourced to the EU monograph REF-3080 and LactMed REF-5794 (NCBI Bookshelf showed '
    'a browser check, so the LactMed text was read from Europe PMC); sun sensitivity to LactMed plus the 2019 furocoumarin '
    'analysis REF-5795; clotting to the 2007 animal study REF-5796 and the 2021 fennel-plus-propolis surgical bleeding case '
    'REF-5798 (PubMed fennel/foeniculum AND platelet/thrombosis/anticoagulant/bleeding: 20 hits, no other human clotting '
    'data); hormone-sensitive conditions to Albert-Puleo 1980 REF-5797, LactMed and the thelarche cases. The "possibly safe '
    'for a week in infant colic" wording was dropped: the EU monograph does not recommend fennel tea under 4 years.')

# ---------------------------------------------------------------- D1-D3
PLAN['laurus_nobilis'] = []
NOTES['laurus_nobilis'] = OWN + (
    'D1 - oleander (Nerium oleander) added as an approved fatal Dangerous Lookalike: leaf arrangement (bay alternate, oleander '
    'opposite or in whorls of 3-4; NC State Extension REF-5790/REF-5791), shape and size (Mantelli 2023 REF-5435; Malaspina 2022 '
    'REF-2657), flowers (REF-5790); fatal leaf-infusion case REF-5789. New vocab term nerium-oleander (REF-5435, REF-5788, '
    'REF-5789, REF-5790). The oleander caution now says external pacing (the case report), not a pacemaker, and points to the '
    'entry. eFloras returned 403 (not used).')
PLAN['rumex_acetosa'] = []
NOTES['rumex_acetosa'] = OWN + (
    'D2 - foxglove added as an approved fatal Dangerous Lookalike: pointed tails at the sorrel leaf base and shiny leaves (Wild '
    'Food UK REF-5792), oval hairy toothed foxglove leaf (Woodland Trust REF-2608), flowers; cases REF-5639 (sorrel) and REF-5668 '
    '(fatal, comfrey). Wildlife Trusts pages returned 403 (not used). The foxglove caution now points to the entry.')
PLAN['symphytum_officinale'] = []
NOTES['symphytum_officinale'] = OWN + 'D3 - fatal 2017 foxglove-for-comfrey case REF-5668 added to the approved foxglove entry.'

OLEANDER = {
    'dangerous_plant': 'nerium-oleander',
    'severity': 'fatal',
    'confused_part': 'Leaves picked for cooking or for a herbal tea; a single oleander leaf can pass for a bay leaf.',
    'confusion_context': (
        'Oleander (Nerium oleander) is an evergreen garden shrub, native to Asia and the Mediterranean region and now '
        'widespread; one of its common names is rose bay. Like bay, its leaves are leathery, dark green, glossy and elongated. '
        'An 84-year-old developed stomach symptoms about four hours after drinking a tea of oleander leaves mistaken for bay '
        'leaves, and later heart tracings showed complete heart block, treated with digoxin antibodies and external pacing. '
        'All parts of oleander contain heart poisons (cardiac glycosides, mainly oleandrin); one or a few leaves may be lethal '
        'in children, and a home-made oleander leaf infusion has caused a fatal heart-rhythm disturbance.'),
    'distinguishing_features': [
        'Leaf arrangement (most decisive; check the twig): bay leaves grow singly, alternating along the twig. Oleander leaves '
        'grow in opposite pairs or in rings (whorls) of 3 or 4 at the same point on the stem.',
        'Leaf shape: oleander leaves are long, narrow and lance-shaped, about 10-18 cm long, with a sharp tip and a prominent '
        'midrib. Bay leaves are shorter and broader, oval to oblong, tapering to a point.',
        'Stalk and edge: bay has a red leaf-stalk and a slightly wavy leaf edge. Oleander leaves sit on a short stalk.',
        'Smell: bay leaves are aromatic; oil cells in the leaf give the familiar bay smell when it is crushed. Use smell only '
        'as a supporting check, together with the twig.',
        'Flowers: oleander bears showy funnel-shaped flowers in white, pink, salmon or apricot at the branch tips from late '
        'spring to late summer.',
        'A loose leaf is not enough: both are leathery, dark green and glossy, so a single picked leaf is hard to identify on '
        'its own.'],
    'key_test': (
        'Look at the twig, not just the leaf. Leaves set singly, alternating along the twig, oval to oblong with a red stalk '
        'and a warm bay smell when crushed = bay. Long, narrow, sharply pointed leaves in pairs or rings of 3-4 around the '
        'stem, often on a shrub with showy pink or white funnel-shaped flowers = oleander - do not use it; it is a heart '
        'poison. If you cannot see how the leaves sit on the twig, do not use them.'),
    'reference_ids': ['REF-5435', 'REF-5790', 'REF-5791', 'REF-2657', 'REF-5788', 'REF-5789'],
    'status': 'approved', 'reviewed_by': 'Omnia Sana (owner-authorized)', 'reviewed_date': '2026-12-08',
}
FOXGLOVE_SORREL = {
    'dangerous_plant': 'digitalis-purpurea',
    'severity': 'fatal',
    'confused_part': 'Young leaves picked from the ground rosette for salads, smoothies or soup, before either plant flowers.',
    'confusion_context': (
        'Common sorrel grows as a ground rosette of leaves picked for their sharp, citrus taste. First-year foxglove also '
        'forms a ground rosette of leaves, and foxglove contains poisonous heart glycosides (digoxin, digitoxin and gitoxin). A '
        '43-year-old woman developed persistent vomiting and ECG changes after drinking a smoothie of wild plants picked in the '
        'woods, having mistaken foxglove for common sorrel. A normal digoxin blood test does not rule out foxglove poisoning, '
        'because the other foxglove glycosides show up only weakly in that test. Foxglove mistaken for comfrey has caused '
        'death.'),
    'distinguishing_features': [
        'Leaf base (most decisive): every sorrel leaf has two pointed "tails" (lobes) at its base, giving an arrow shape; even '
        'young sorrel leaves, which are shorter and more rounded, have them. Foxglove leaves are oval, with no tails at the base.',
        'Surface and edge: foxglove leaves are hairy, with a toothed edge. Sorrel leaves are shiny.',
        'In flower they are very different: sorrel sends up summer spikes of many small red to yellow flowers; foxglove has a '
        'tall spike of pink-purple, tube-shaped flowers with darker spots on the lower lip.',
        'Do not taste a leaf to identify it; check the leaf base instead.'],
    'key_test': (
        'Check the base of every leaf you pick. Two pointed tails at the leaf base, giving an arrow shape, on a shiny leaf = '
        'sorrel. An oval, hairy leaf with a toothed edge and no tails = foxglove - do not eat it; it is a heart poison. If any '
        'leaf in your bunch lacks the tails, throw the whole bunch away.'),
    'reference_ids': ['REF-5639', 'REF-5792', 'REF-2608', 'REF-5668'],
    'status': 'approved', 'reviewed_by': 'Omnia Sana (owner-authorized)', 'reviewed_date': '2026-12-08',
}

FENNEL = {  # note prefix -> replacement (None = delete)
    'When taken by mouth: Fennel is commonly consumed': {
        'note': 'Use as a medicine: the EU herbal monograph for bitter fennel fruit limits use to 2 weeks in adults and '
                'adolescents and lists allergic reactions of the skin or airways as possible side effects (frequency not '
                'known). It should not be used by people allergic to fennel, to other carrot-family plants (aniseed, caraway, '
                'celery, coriander, dill), to anethole or to mugwort pollen.',
        'severity': 'caution', 'reference_ids': ['REF-3080'], 'status': 'verified'},
    'When applied to the skin: Fennel is possibly safe. Fennel can make skin extra sensitive to the sun and make it easier '
    'to get a sunburn. Wear sunblock if you are light-skinned. Special Precautions': None,
    'When applied to the skin: Fennel is possibly safe.': {
        'note': 'Sun sensitivity: allergic reactions to fennel taken by mouth or applied to the skin can include sensitivity to '
                'sunlight, and LactMed advises avoiding excessive sun or UV light while using it. A 2019 lab analysis of 33 '
                'fennel fruit samples found that their sun-sensitising furocoumarins stayed below the strictest safety limits, '
                'even at the highest EU monograph dose.',
        'severity': 'info', 'reference_ids': ['REF-5794', 'REF-5795'], 'status': 'verified'},
    'Breast-feeding: Fennel is possibly unsafe.': {
        'note': 'Breast-feeding: anethole, the main component of fennel oil, passes into breast milk, and heavy use by mothers '
                'of a herbal tea containing fennel, anise and other herbs appeared to poison two breastfed newborns (LactMed '
                'review). The EU herbal monograph does not recommend medicinal fennel during pregnancy or breast-feeding '
                'because its safety has not been established.',
        'severity': 'caution', 'reference_ids': ['REF-5794', 'REF-3080'], 'status': 'verified'},
    'Children: Fennel is possibly safe': {
        'note': 'Children: fennel has been used alone and with other herbs to treat colic in babies (LactMed review), but the EU '
                'herbal monograph does not recommend fennel tea for children under 4 years because of a lack of data, and '
                'limits use in children aged 4 to 12 to less than a week, with a low estragole intake.',
        'severity': 'caution', 'reference_ids': ['REF-5794', 'REF-3080'], 'status': 'verified'},
    'Bleeding disorders: Fennel might slow blood clotting.': {
        'note': 'Blood clotting: fennel essential oil and anethole, its main component, reduced platelet clumping in lab tests '
                'and prevented blood clots in mice without causing bleeding (lab and animal study). In one case report, a '
                'healthy person who took fennel seeds together with bee propolis before eyebrow-lift surgery bled heavily '
                'during and after the operation; the report attributes the bleeding to the two products taken together.',
        'severity': 'caution', 'reference_ids': ['REF-5796', 'REF-5798'], 'status': 'verified'},
    'Hormone-sensitive condition such as breast cancer': {
        'note': 'Hormone-sensitive conditions (such as breast, womb or ovarian cancer, endometriosis or fibroids): fennel has '
                'been used as an oestrogen-like remedy for thousands of years, and anethole, the main component of its oil, is '
                'a plant oestrogen (historical review; LactMed). Long-term fennel use in babies and young girls has been '
                'linked to early breast development (case reports).',
        'severity': 'caution', 'reference_ids': ['REF-5797', 'REF-5794', 'REF-5360', 'REF-5361'], 'status': 'verified'},
}

NERIUM_VOCAB = '''
- id: nerium-oleander
  label: Oleander
  scientific_name: Nerium oleander
  family: Apocynaceae
  kingdom: plant
  synonyms: ["rosebay", "rose bay", "rose laurel", "common oleander"]
  toxic_principle: Cardiac glycosides, mainly oleandrin, with oleandrigenin, adynerin, digitoxigenin and others
  toxicity: All parts of the plant are poisonous. Ingestion causes stomach upset and digoxin-like heart-rhythm disturbances such as complete heart block; one or a few leaves may be lethal in children, and a home-made oleander leaf infusion has caused a fatal arrhythmia. Its leathery, dark green, glossy leaves have been brewed as a tea in mistake for bay leaves.
  toxicity_category: cardiotoxic
  onset: Hours (stomach symptoms about 4 hours after a leaf tea in the bay case); serious heart-rhythm changes can follow later, even in someone who feels well
  default_severity: fatal
  references:
  - REF-5435
  - REF-5788
  - REF-5789
  - REF-5790
'''


def _one(lst, key, sub):
    hit = [x for x in lst if (x.get(key) or '').startswith(sub) or sub in (x.get(key) or '')]
    assert len(hit) == 1, (sub, len(hit))
    return hit[0]


def splice(stem, fn):
    path = f'plants/{stem}.yaml'
    text, d = Y.load(path)
    import copy
    orig = copy.deepcopy(d)
    fn(d)
    Y.save(path, text, d, {k for k in set(d) | set(orig) if d.get(k) != orig.get(k)})


def custom_edits():
    # D1 bay laurel
    def bay(d):
        assert not any(x['dangerous_plant'] == 'nerium-oleander' for x in d['dangerous_lookalikes'])
        d['dangerous_lookalikes'].append(OLEANDER)
        c = _one(d['contraindications'], 'note', 'Identification: an 84-year-old developed complete heart block')
        old = 'and needed an antidote and a pacemaker (case report).'
        assert old in c['note']
        c['note'] = c['note'].replace(old, 'and needed an antidote and temporary external pacing (case report). See the '
                                           'oleander lookalike entry for how to tell them apart.')
    splice('laurus_nobilis', bay)

    # D2 sorrel
    def sorrel(d):
        assert not any(x['dangerous_plant'] == 'digitalis-purpurea' for x in d['dangerous_lookalikes'])
        d['dangerous_lookalikes'].append(FOXGLOVE_SORREL)
        c = _one(d['contraindications'], 'note', 'mistook foxglove (Digitalis')
        assert c['note'].endswith('(case report).')
        c['note'] += ' See the foxglove lookalike entry for how to tell them apart.'
    splice('rumex_acetosa', sorrel)

    # D3 comfrey
    def comfrey(d):
        e = [x for x in d['dangerous_lookalikes'] if x['dangerous_plant'] == 'digitalis-purpurea']
        assert len(e) == 1; e = e[0]
        old = "of nine people poisoned by 'comfrey' tea that was foxglove."
        assert old in e['confusion_context']
        e['confusion_context'] = e['confusion_context'].replace(
            old, old + " In a fatal case, a 55-year-old woman developed uncontrollable heart-rhythm disturbances after "
                       "drinking 'comfrey' tea that a botanist confirmed was foxglove, and died on her seventh day in hospital "
                       "despite antidote treatment and heart-lung support (ECMO).")
        assert 'REF-5668' not in e['reference_ids']
        e['reference_ids'].append('REF-5668')
        e['reviewed_date'] = '2026-12-08'
    splice('symphytum_officinale', comfrey)

    # F10 willowherb -> fireweed
    def willow(d):
        c = _one(d['constituents'], 'name', 'Macrocyclic ellagitannins')
        for r in ('REF-2297', 'REF-2299'):
            c['reference_ids'].remove(r); d['references'].remove(r)
    splice('epilobium_parviflorum', willow)

    def fireweed(d):
        c = _one(d['constituents'], 'name', 'Tannins (oenothein B')
        for r in ('REF-2297', 'REF-2299'):
            assert r not in c['reference_ids']
            c['reference_ids'].append(r)
            if r not in d['references']:
                d['references'].append(r)
    splice('chamerion_angustifolium', fireweed)

    # F12 fennel
    def fennel(d):
        out = []
        used = set()
        for c in d['contraindications']:
            hits = [k for k in FENNEL if c.get('note', '').startswith(k)]
            # the duplicate starts with the shorter skin prefix too: take the longest matching prefix
            if hits:
                k = max(hits, key=len)
                assert c.get('status') == 'needs-review' and not c.get('reference_ids'), k
                used.add(k)
                if FENNEL[k] is not None:
                    out.append(FENNEL[k])
            else:
                out.append(c)
        assert used == set(FENNEL), set(FENNEL) - used
        d['contraindications'] = out
    splice('foeniculum_vulgare', fennel)

    # vocabulary: new oleander term; foxglove gains the sorrel and fatal-comfrey cases
    p = 'vocabularies/dangerous_plants.yaml'
    t = open(p, encoding='utf-8', newline='').read()
    assert 'id: nerium-oleander' not in t and t.endswith('\n')
    old = '  - REF-2606\n  - REF-2607\n\n- id: convallaria-majalis'
    assert t.count(old) == 1
    t = t.replace(old, '  - REF-2606\n  - REF-2607\n  - REF-5639\n  - REF-5668\n\n- id: convallaria-majalis')
    old = 'easily mistaken for comfrey, mullein or borage, and'
    assert t.count(old) == 1
    t = t.replace(old, 'easily mistaken for comfrey, mullein, borage or sorrel, and')
    t += NERIUM_VOCAB
    open(p, 'w', encoding='utf-8', newline='').write(t)


def web_to_misc():
    p = 'bibliography.bibtex'
    t = open(p, encoding='utf-8', newline='').read()
    for key in ('ncsu_nerium_oleander', 'ncsu_laurus_nobilis', 'wildfooduk_commonsorrel', 'lactmed_fennel'):
        assert t.count('@article{' + key + ',') == 1, key
        t = t.replace('@article{' + key + ',', '@misc{' + key + ',')
    open(p, 'w', encoding='utf-8', newline='').write(t)


if __name__ == '__main__':
    log = []
    tsv = os.path.join(HERE, 'batches', 'owner2_changes.tsv')
    stems = set(PLAN) | set(POST)
    snap = {p: open(p, 'rb').read() for p in ['bibliography.bibtex', 'vocabularies/dangerous_plants.yaml']
            + [f'plants/{s}.yaml' for s in stems]}
    try:
        custom_edits()
        fixlib.main_with_bib(PLAN, NOTES, LABEL, tsv, new=bib_new())
        web_to_misc()
        for stem, ops in POST.items():
            rd_fix.apply(stem, ops, log)
        print('pubmed urls added:', pubmed_urls())
    except BaseException:
        for p, b in snap.items():
            open(p, 'wb').write(b)
        raise
    open(tsv, 'a', encoding='utf-8').write('\n'.join(log) + '\n')
    print(len(log), 'post ops')
