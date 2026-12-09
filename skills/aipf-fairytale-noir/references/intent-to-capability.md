# Intent → AIPF capability playbook (Path A)

Use **actual installed identifiers only**. Discover StylePacks with `aipf stylepacks`. Do not invent IDs.

## Default FN skeleton (adjust per brief)

| Field | Typical FN choice | Notes |
|---|---|---|
| `route` | `new_generation` | Pilot is new-generation only |
| `historical.strictness` | `fantasy_hybrid` | Fiction locks; not reconstruction |
| `historical.packs` | `[]` | Do not invent EraPacks for FN |
| `style.packs` | omit / `[]` **or** `["fairytale_noir_foundation@1.0.0"]` | Optional native StylePack; requires `semantic_spec.version` `3.6` |
| `art.method` | `null` | Set only for requested artifact medium |
| `artifact_form` / `artifact_state` | `null` | Pair with method when used |
| `identity.mode` | `identity_unlocked` | Unless user locks identity |
| `body_transformation.mode` | `presentation_only` when figures apply | Or describe absence of body for env/still |
| `output.aspect_ratio` | From composition | e.g. 16:9 env, 4:5 figure, 1:1 still |
| `output.generation_requested` | `false` unless user asks generation | Pilot offline default false |
| `visual_patterns.enable_validated` | `false` | Opt-in only with cause |
| Director + request + locks | Skill-authored | Principal mechanism + hard avoids; preserve mandatory lighting cardinality in `request` / motivated-light director text. **Do not duplicate** foundation prose already emitted by a selected StylePack. |

## Native StylePack (optional Path A)

- ID/version: `fairytale_noir_foundation@1.0.0`
- Field: `style.packs` (max one). Not `historical.packs`.
- Compiler provenance: **3.7.0** when selected; **3.2.0** when absent.
- User mandatories (including CCI singular-emitter rules) outrank style defaults.
- Unsupported with TransformationPack, APCC `attribute_contract`, or `state_aware_v1` in the first land.

## Mapping examples

| Intention | Primary | Secondary | Capabilities | Authored emphasis |
|---|---|---|---|---|
| Moonlit garden threshold | FN-01 | FN-03 staging | empty eras; optional FN foundation StylePack | dual-temp light; threshold focus |
| Dark couture + mirror | FN-05 | optional FN-07 | empty eras; optional foundation | garment hierarchy; subordinate mirror |
| Moth at veil | FN-04 | — | empty eras; optional foundation | non-human principal; glow control |
| Forest ritual / well | FN-02 | optional FN-07 | empty eras; optional foundation | rustic myth; limited practicals |
| Impossible reflection | FN-06 | FN-07 | empty eras; optional foundation | dream logic without losing selectivity |
| Storybook night forest | FN-02 | FN-08 | empty eras; optional foundation; no forced woodblock | graphic light; print-aware |

## Unsupported (say so)

- Inventing StylePack IDs beyond the registered foundation
- Multi-StylePack blending / automatic style selection
- Local mask/ROI edit
- Automatic ChatGPT Images skill install
- Historical reconstruction without EraPacks (do not fake packs)
- Claiming Path B output was StylePack-validated

## Path A procedure

1. Write PromptRecipe `recipe_schema_version: "1.1"`.
2. If selecting the foundation pack: set `semantic_spec.version` to `"3.6"` and `style.packs` to `["fairytale_noir_foundation@1.0.0"]`.
3. `aipf recipe validate <recipe.json>`
4. `aipf recipe compile <recipe.json> --json`
5. Expect `compiler_version` **3.2.0** without StylePack, or **3.7.0** with StylePack.
6. Return prompt + `prompt_sha256` only from the receipt.
