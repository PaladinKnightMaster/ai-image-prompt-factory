# Authoring workflow (entry-point summary)

## Minimal Path — direct authoring

Use existing direct authoring with the smallest sufficient preparation. This is **not** a new route, schema, runtime, skill, compiler version, or required classification step.

When the brief is sufficiently clear:

1. Understand and preserve the user's requirements.
2. Identify relevant creative opportunities.
3. Retrieve only knowledge that adds meaningful value.
4. Author a coherent provider-ready prompt directly.
5. Check for contradictions, irrelevant content, and unnecessary verbosity.

If no specialist resource is needed, do not require resource retrieval. If structured recipes, native pack composition, validated transformation, or reproducibility are materially useful, use Path A. Do not force compilation merely because the engine is available.

Minimal Path is not shallow creative thinking. Match creative reasoning to the task: specialist vocabulary, composition, lighting, materials, and original synthesis when they help.

## Discovery (optional)

Discovery is not mandatory merely because the engine is installed.

```bash
aipf capabilities --summary
aipf capabilities --find <token>
aipf capabilities --family EraPack
aipf capabilities --heian-garment
aipf stylepacks
```

Matching is casefold token/substring ranking, not semantic search. Prefer targeted `--find` over loading the full inventory. Skip discovery when the brief needs no pack or specialist guide.

## Guide selection (load only the relevant file)

Do not load every guide or example by default. Consult examples only when they help the task.

| Brief need | Open |
|---|---|
| Mandatory lighting, cardinality, inactive fixtures, required dark/uncertain regions | `references/authoring/positive_constraints_and_lighting.md` |
| Layered visual priority / selective focus | `references/authoring/selective_visual_hierarchy.md` |
| Staged living → object → presentation continuity | `references/authoring/multistage_artifact_transform.md` |
| Which character properties stay stable vs may change | `references/authoring/selective_character_preservation.md` |
| Reconstruction vs cinematic vs editorial vs fine-art labeling | `references/authoring/historical_creative_modes.md` |
| Deliberate camera geometry, FOV, framing, focus/motion, photographic character | `references/authoring/photographic_direction.md` |
| Deliberate commercial visual direction, product authority, material storytelling, typography/layout, campaign coordination | `references/authoring/commercial_visual_direction.md` |
| Heian garment layering / textile relationships | `references/wardrobe/heian_court_garment_layering.json` |

## Selection discipline

- EraPack: bare ids in `historical.packs` (e.g. `heian`, `gothic_northern_france`).
- StylePack: zero or one; `new_generation` only; incompatible with TransformationPack / APCC / `state_aware_v1`.
- ArtMethod: when medium/objecthood is requested.
- TransformationPack: when representation change is requested.
- Manual authoring references (e.g. Heian garment layering) are not auto-loaded by the compiler—open and apply them in request/director language when relevant.
- Shared CCI guidance: load `references/authoring/positive_constraints_and_lighting.md` when mandatory lighting/cardinality applies; load `references/authoring/selective_visual_hierarchy.md` when the brief needs layered visual priority; load `references/authoring/multistage_artifact_transform.md` when staged living→object→presentation continuity applies (optional stages; examples under `references/authoring/examples/multistage/`); load `references/authoring/selective_character_preservation.md` when property-scoped character preservation or multi-subject/reference conflicts apply (optional examples under `references/authoring/examples/selective_character_preservation/`; do not auto-enrich ordinary portraits); open `references/authoring/historical_creative_modes.md` when reconstruction vs cinematic vs editorial vs fine-art labeling is required. Load `references/authoring/photographic_direction.md` when deliberate camera geometry, FOV, shot framing, focus/motion appearance, photographic character, orientation recomposition, or comparative photography is required (optional examples under `references/authoring/examples/photographic_direction/`; do not auto-inject camera equipment into ordinary portraits or non-photographic artwork). Load `references/authoring/commercial_visual_direction.md` when deliberate commercial visual direction, product-reference authority, construction/material storytelling, commercial typography/layout, or multi-asset campaign coordination is required (includes embedded `CVD-A`–`CVD-F` manual examples; do not assume every product photograph is an advertisement or auto-introduce brand names, headlines, CTAs, claims, grids, or typography). Resolve via checkout or installed `aipf` knowledge (`aipf.resources`), not a hidden extra repository. Do not force blur, monochrome, a particular emitter count, mandatory three-stage workflows, or mandatory identity overlays.
- Omit packs the brief does not need.

## Property scope

When identity, object, or reference roles matter, distinguish required invariants, authorized changes, and flexible pose, expression, lighting, camera, and presentation. Do not write “wardrobe-only” if presentation adaptation is also authorized. A text-only character description does not establish actual reference-image identity continuity.

## Path A — native structured authoring

Use when recipes, pack composition, validated transformation, or reproducibility are materially useful.

1. Author PromptRecipe JSON (`recipe_schema_version` 1.1).
2. `aipf recipe validate <recipe.json>`
3. `aipf recipe compile <recipe.json> [--json]`
4. Label `OUTPUT_KIND: AIPF_COMPILED_PROMPT` only with a real receipt (`compiler_version`, `prompt_sha256`).

Default compiler without StylePack: `3.2.0`. With StylePack: `3.7.0`.

Compiler emission may be longer than a directly authored prompt. That length is not itself proof of greater creative quality. Do not copy internal workflow labels into the provider prompt unless they serve generation. Historical and material honesty still apply.

## Honesty

- Compilation success ≠ artistic quality ≠ provider image adherence.
- Portable skill prose ≠ native StylePack receipt.
- Preserve explicit user constraints (cardinality, exclusions, materials, medium).
- Directly authored prompts are `SKILL_AUTHORED_PROMPT`, not compiled receipts.
