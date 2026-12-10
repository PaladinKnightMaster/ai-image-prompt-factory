# Native StylePacks

Native StylePacks are an independent aesthetic-capability family. They are not
EraPacks, ArtMethods, or TransformationPacks.

## Selection surface

- Spec field: `style.packs` (array of `id` or `id@version` strings).
- Initial cardinality: **zero or one**. Multi-pack selection is rejected.
- Semantic-spec version **3.6** is required when a StylePack is selected.
- Recipes without `style` (or with empty `packs`) keep the established compiler
  **3.2.0** path and identities.
- Selected StylePack compilation uses compiler provenance **3.7.0**.
- Default compiler remains **3.2.0** unless separately authorized to change.

## Supported route (first land)

- `route=new_generation` only.
- Unsupported combinations fail closed (not silent omission):
  - TransformationPack
  - `attribute_contract` (APCC)
  - `art_method_emission_contract=state_aware_v1`
  - non-`new_generation` routes

## Registry and packaging

- Schema: `data/schemas/style_pack.schema.json`
- Registry: `references/styles/registry.json`
- Pack documents: `references/styles/*.json`
- Discovery API: `aipf.styles.list_style_packs()` / CLI `aipf stylepacks`
- Unified creative discovery (StylePack rows plus Era/Art/Transform/manual resources): `aipf.discovery.list_creative_capabilities()` / CLI `aipf capabilities` — see [CREATIVE_CAPABILITY_DISCOVERY.md](CREATIVE_CAPABILITY_DISCOVERY.md)
- Packaged via `aipf_packaging/resource_inventory.json`

## Emission and provenance

- Emitted section keys: `style_<id>` (foundation) and optional `style_avoid_<id>`.
- Compilation receipts include `style_packs` and `selected_style_pack_count`.
- Do not append StylePack prose after compilation.
- Do not overload `historical.packs` or ArtMethod identifiers for style.

## First production candidate

`fairytale_noir_foundation@1.0.0` — exploratory Fairytale Noir aesthetic
foundation. Not an authenticated historical art movement. Complements
subject-specific authorship; does not mandate roses, lanterns, castles, gothic
costume, palettes, photographic rendering, or emitter cardinality.

## Creative-constraint honesty

StylePack support does **not** automatically resolve conflicting request vs
director instructions. Explicit user mandatories remain superior to style
defaults. CCI lighting/topology guidance remains an authoring-layer capability.
Emission order alone does not guarantee semantic precedence.
