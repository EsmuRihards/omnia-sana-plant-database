# Controlled vocabularies

The canonical lists that plant records reference by id. Keeping these closed and
curated is what prevents the free-text sprawl the old `medicinal_actions` field had
(338 distinct strings for ~860 entries).

- **`actions.yaml`** — pharmacological actions / mechanisms (e.g. `anti-inflammatory`,
  `antimicrobial`, `vulnerary`). Validated against `../schema/action.schema.json`.
- **`conditions.yaml`** — symptoms / conditions / indications, consumer-facing, with
  the free-text synonyms a user might search. Validated against
  `../schema/condition.schema.json`. This is the source of truth for the
  Symptom-to-Plant Lookup (replaces the in-page `META` map).

- **`name_exclusions.yaml`** - names that the automatic sources list for a plant but that must
  not be published under that language: foreign names filed under English, and names that belong
  to another, harmful plant (angelica as "wild parsnip"). `../scripts/verify_names.py` skips
  them, so the monthly refresh cannot bring them back; `../scripts/validate.py` fails if one
  stands in `../names/`. To take a wrong name out for good, add it here and delete it from
  `../names/<plant>.yaml`.

Populated in migration **Phase 2**.
