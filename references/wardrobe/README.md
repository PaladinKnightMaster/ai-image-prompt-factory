# Wardrobe authoring references

Authoring-only resources. There is **no** wardrobe runtime pack loader and no GarmentPack family.

Discovery entry points: [`docs/CREATIVE_CAPABILITY_DISCOVERY.md`](../../docs/CREATIVE_CAPABILITY_DISCOVERY.md),
`references/discovery/manual_authoring_index.json`, and `aipf capabilities --heian-garment`.

| Resource | Role |
|---|---|
| `assembly_rules.json` | Generic construction/layering order and historical-precedence reminders for outfit authoring. |
| `heian_court_garment_layering.json` | Heian-specific nested garment, textile/color, occasion, and optional partition guidance. Complements native EraPack `heian@1.0.0`; does not replace it. |

## How to use

1. Keep period selection in the semantic spec as `historical.packs: ["heian"]` when Heian anchors are required.
2. Open the Heian wardrobe reference when the brief needs relationship-aware garment instructions (layer order, visible edges, layering≠stripes, formal vs less-ceremonial, optional blinds).
3. Put actionable visual language into `request` / `director` (and true interpretive boundaries into `intentional_hybrids`).
4. Do not expect the compiler to load these JSON files automatically.

## Distribution note

`heian_court_garment_layering.json` is allowlisted for installed-package knowledge distribution. Generic `assembly_rules.json` remains repository authoring guidance and is not itself a claim of Heian historical completeness.
