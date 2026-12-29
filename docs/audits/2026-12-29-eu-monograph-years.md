# EU herbal monographs: year of every record checked against the document (2026-12-29)

All 83 records in `bibliography.bibtex` whose title is a Community or European Union herbal monograph.
They stand for 71 documents (12 are on file twice, once for the plant pages and once for the tincture
calculator). Each document was opened at EMA and read: adoption date, document number, uses, doses, age
limits, warnings, interactions, pregnancy. One row per record: `2026-12-29-eu-monograph-years.tsv`.

## Result

| | Records |
|---|---|
| Read in the document | 83 |
| Not reachable | 0 (one address was dead, the text was found at its new EMA address) |
| Year right | 61 (3 of them corrected on 2026-12-25) |
| Year wrong, corrected | 10 |
| Year missing, added | 12 |

Corrected: yarrow 2020 (was 2019), burdock 2010 (2011), arnica 2014 (2012), birch 2014 (2015), shepherd's
purse 2011 (2010), caraway 2015 (2014), gotu kola 2022 (2018), lemon verbena 2021 (2018), comfrey 2015
(2011), liquorice 2026 (2013).
Added: mullein flower, gentian, artichoke, mallow 2018; tormentil 2010; willow bark 2017; witch hazel bark
2009; marshmallow root, sage 2016; passionflower 2014; ribwort plantain 2025; thyme 2013.

Every record now carries document number and adoption date: in the note, or in the edition line for the 17
calculator records (all 17 editions and tincture ratios agree with the documents).

## Rule used for the year

The year is the year of adoption by the HMPC. Five texts carry a later date on the cover because of a
correction; both dates are in the note. The year follows the adoption, with one exception: fresh echinacea
herb (REF-5809) stays 2015, the date of the corrected version, because the correction (Corr. 1) changed the
single dose that the page cites. The others: wormwood 2017 (cover 2020), dandelion root with herb 2009
(2019), comfrey 2015 (2024), witch hazel bark 2009 (2019).

## Versions

- **Liquorice (REF-3081)** held the first version of 2012. EMA replaced it in July 2026 with Revision 1,
  adopted 4 March 2026, and the old address now opens a document stamped "Superseded". Everything cited from
  it stands in Revision 1, so the record now points to Revision 1.
- **Ginger (REF-0077)** is the first version of 2012; the current one is on file as REF-3142. Its address was
  dead and is replaced. Everything cited from it stands in the current version.
- **Ribwort plantain (REF-0499)**: the address leads to Revision 1 of 9 July 2025; the dose on the page had
  already been taken from it.
- All other records lead to the version EMA lists as current on 2026-12-29.

## Differences between our pages and the texts: NOT changed, waiting for the owner

Rosemary and lemon balm are left out, the owner has them since 2026-12-25. The tormentil under-18 advice is
left out too (owner on 2026-12-25: not now).

### Warnings that are missing or milder than the EU text (5 pages)

| Page | Our page | EU text |
|---|---|---|
| Willow bark | not for children or teenagers with a viral illness; caution in asthma | not for anyone under 18; not with asthma set off by salicylates, G6PD deficiency, severe liver or kidney dysfunction, clotting disorders |
| Horehound | caution with stomach ulcer; heart rhythm and blood pressure at large amounts | not with a blocked bile duct, cholangitis, liver disease or ileus; ulcer, gallstones: ask a doctor first. Heart rhythm and blood pressure are not in the text |
| Artichoke | not with blocked bile ducts; gallstones only under supervision; liver support listed as a use | not with liver disease or cholangitis either; from 12 years |
| Liquorice | pregnancy named, breastfeeding not | not recommended while breastfeeding, nor for women who can become pregnant and use no contraception; caution with medicines broken down by CYP3A4 (new in 2026) |
| Juniper | breastfeeding: ask first; "contraindicated" in severe kidney disease | breastfeeding: not recommended; severe kidney disease: not recommended |

### Doses that differ (8 pages)

| Page | Our page | EU text |
|---|---|---|
| Hawthorn, both species | 570-1750 mg a day for "one quantified extract" | that amount is the powdered herb; dry extracts 240-900 mg a day |
| Cowslip | 0.5-1 g of root per cup (Duke), citing the EU text | 0.2-0.5 g in 150 ml, 3 times daily, from 12 years |
| Tormentil | 4-6 g a day | infusion 1.4-4 g per dose, at most 12 g a day; decoction 1.4-3 g, at most 6 g a day |
| Passionflower | 0.5-2 g per cup | tea 1-2 g, 1-4 times daily; 0.5-2 g is the powdered herb |
| Couch grass | 6-9 g a day | 3-6 g, 2-4 times daily (6-24 g a day), from 12 years |
| Dense-flowered mullein | up to three times daily | three to four times daily, 4.5-8 g a day |
| Horehound | 1.5-2 g per cup | 1-2 g in 250 ml, 3 times daily, from 12 years |

### Statements the cited text does not make (7 pages)

- Burdock, yarrow: "the monograph states no drug-extract ratio". It does: burdock 1:10 (ethanol 45%) and 1:5
  (25%), yarrow 1:5 for both tinctures.
- Horsetail: one caution says adults only; the text covers people from 12 years, as the dose on the page says.
- Ribwort plantain: accepted for "minor skin wounds"; the text says minor inflammation of the skin. Allergy to
  its pollen is a contraindication.
- Gentian (stomach ulcer), marshmallow (blood sugar), sage (epilepsy, breast milk, culinary amounts): the
  remarks cite only the EU text, which does not contain them. They need a source of their own. The gentian and
  sage warnings should not simply go.

## Found on the way, not touched

- 54 text blocks on 17 plants (appearance, habitat, harvest, constituents) cite only an EU monograph. These
  documents do not describe such things. They need botanical sources.
- Six titles say "European Union herbal monograph" where the document says "Community herbal monograph":
  REF-0077, 0468, 0491, 0519, 0520, 0531.
- `compounds/coumarin.yaml` (not public) says the cinnamon monograph mentions cassia and coumarin. It does not.
- Corn silk: EMA lists its monograph as final since 3 December 2026. Our record still says only a draft exists.
