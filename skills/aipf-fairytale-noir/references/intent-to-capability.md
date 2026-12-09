# Intent → AIPF capability playbook (Path A)

Use **actual installed identifiers only**. There is **no** Fairytale Noir StylePack. Empty packs are valid and often correct.

## Default FN skeleton (adjust per brief)

| Field | Typical FN choice | Notes |
|---|---|---|
| `route` | `new_generation` | Pilot is new-generation only |
| `historical.strictness` | `fantasy_hybrid` | Fiction locks; not reconstruction |
| `historical.packs` | `[]` | Do not invent packs |
| `art.method` | `null` | Set only for requested artifact medium |
| `artifact_form` / `artifact_state` | `null` | Pair with method when used |
| `identity.mode` | `identity_unlocked` | Unless user locks identity |
| `body_transformation.mode` | `presentation_only` when figures apply | Or describe absence of body for env/still |
| `output.aspect_ratio` | From composition | e.g. 16:9 env, 4:5 figure, 1:1 still |
| `output.generation_requested` | `false` unless user asks generation | Pilot offline default false |
| `visual_patterns.enable_validated` | `false` | Opt-in only with cause |
| Director + request + locks | Skill-authored | Principal mechanism + hard avoids; preserve mandatory lighting cardinality in `request` / motivated-light director text without inventing new schema fields |

## Mapping examples

| Intention | Primary | Secondary | Capabilities | Authored emphasis |
|---|---|---|---|---|
| Moonlit garden threshold | FN-01 | FN-03 staging | empty + fantasy_hybrid | dual-temp light; threshold focus |
| Dark couture + mirror | FN-05 | optional FN-07 | empty | garment hierarchy; subordinate mirror |
| Moth at veil | FN-04 | — | empty | non-human principal; glow control |
| Forest ritual / well | FN-02 | optional FN-07 | empty | rustic myth; limited practicals |
| Impossible reflection | FN-06 | FN-07 | empty | dream logic without losing selectivity |
| Storybook night forest | FN-02 | FN-08 | empty; no forced woodblock | graphic light; print-aware |

## Unsupported (say so)

- Native StylePack emission
- Local mask/ROI edit
- Automatic ChatGPT Images skill install
- Historical reconstruction without EraPacks (do not fake packs)

## Path A procedure

1. Write PromptRecipe `recipe_schema_version: "1.1"`.
2. `aipf recipe validate <recipe.json>`
3. `aipf recipe compile <recipe.json> --json`
4. Expect `compiler_version` **3.2.0** for this pilot’s creative path.
5. Return prompt + `prompt_sha256` only from the receipt.
