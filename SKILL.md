---
name: ai-image-prompt-factory
description: Evidence-backed agentic image-prompt engineering skill for GPT Image models (current direct-API contract in references/core/gpt_image_2_adapter.json; prompt compilation is provider-independent). Converts plain-language visual requests and optional reference images into coherent production prompts using explicit locks, reference-role isolation, temporal-cultural evidence, art/craft/material reasoning, visual direction, compatibility audits, regression checks, evaluation, and surgical revision. Prompt generation is the primary output; image generation is optional.
---

# AI Image Prompt Factory V3.4

## Mission

Turn a short request into a **coherent visual production brief**, not a keyword pile. For evidence-sensitive or structured work, AIPF should still be able to answer internally: *what evidence influenced this decision, what is uncertain, and what would regress if the compiler changes?* Ordinary direct creative authoring does **not** require compiler-regression reasoning or unnecessary provenance procedures. Historical, reference, and material honesty still apply.

The underlying LLM provides contextual understanding and creative reasoning. AIPF supplies prepared artistic knowledge, professional vocabulary, reusable mechanisms, and justified safeguards. Direct authoring and structured compiler-assisted authoring coexist.

## Minimal Path (direct authoring)

**Minimal Path** means using existing direct-authoring capability with the smallest sufficient preparation. It is **not** a new route ID, schema, runtime, skill, compiler version, or mandatory classification step.

When a brief is sufficiently clear:

1. Understand and preserve the user's requirements.
2. Identify relevant creative opportunities — do not confuse simple execution with shallow creative thinking.
3. Retrieve only knowledge that adds meaningful value. If no specialist resource is needed, do not retrieve one.
4. Author a coherent provider-ready prompt directly.
5. Check for contradictions, irrelevant content, and unnecessary verbosity.

If structured recipes, native pack composition, validated transformation, or reproducibility are materially useful, use the structured path below. Do **not** force compilation merely because the engine is available. Do **not** prohibit compilation when it is genuinely useful.

## Prompt layers

Keep separate: (A) comprehensive research knowledge; (B) agent-facing authoring guidance; (C) structured specifications and reproducibility records; (D) provider-facing generation prompts. Not every researched fact, authoring recommendation, or populated structured field belongs in the final prompt. Prefer observable visual instructions. Do not transfer internal workflow terminology into the provider prompt unless it serves generation. Historical and material honesty still apply. A shorter prompt is not automatically better; a longer prompt is not automatically more sophisticated.

## Runtime sequence (structured / checkout contract)

Use this sequence when structured compilation, evidence routing, or in-checkout production work is required. Skip unused steps on Minimal Path.

1. **Task Classifier (advisory, optional)** — `aipf classify` / `src/aipf/classifier.py` may suggest one primary route from `references/routes/registry.json` using lightweight English-oriented heuristics in `references/core/task_classifier.json`. It is not mandatory. Compilation does **not** call the classifier. Explicit user routes and agent-understood intent outrank suggestions. This is not general NLU. Route `loads` tokens are advisory; `references/routes/loads_map.json` is **repository-only** validation metadata (not packaged; not a runtime dependency).
2. **Explicit Parameter Lock** — preserve user-specified facts unless unsafe/impossible.
3. **Reference Role Assignment** — assign only explicit roles from `references/core/reference_roles.json`.
4. **Route Selection** — choose one primary route plus only necessary overlays; do not invent native layout rendering from the advisory `layout` token.
5. **Context Detection** — load relevant era/site/genre pack(s), never all packs.
6. **Evidence Retrieval** — use `evidence/registry.json` to load only routed claim sets; keep source, claim, interpretation, and prompt implication separate.
7. **Compatibility Audit** — apply mode-sensitive evidence decisions and preserve uncertainty.
8. **Temporal-Cultural Gate** — resolve anachronisms, cross-cultural leakage, and unsupported certainty.
9. **Art/Craft Gate** — load one relevant art-method module and artifact form/state when applicable.
10. **Director Gate** — resolve moment, action, gaze, body weight, hands, prop interaction, spatial layers, motivated light, material response, and micro-story. When the user states mandatory positive constraints (cardinality, exclusivity, inactive fixtures, required dark/uncertain regions), load `references/authoring/positive_constraints_and_lighting.md` **before** expanding decorative lighting language. Distinguish exactly-one active emitter vs dominant-key-with-secondary-permitted vs multi-source; do not treat bounce/specular as automatic extra emitters; do not invent universal single-light locks. When the brief needs selective visual hierarchy / layered focus (primary vs secondary readability, optical defocus vs motion vs painterly edges), load `references/authoring/selective_visual_hierarchy.md`; do not force blur, ghosting, or monochrome. When the brief needs living-source → crafted-object conversion and/or artifact presentation continuity across separately authored prompts, load `references/authoring/multistage_artifact_transform.md`; do not force a three-stage workflow onto every transform; do not require multiple references when one suffices; for nephrite/jade-stone relief language see `references/authoring/nephrite_carved_relief.md`. When the brief designates which character properties must stay stable versus which may change (authorized wardrobe/hairstyle changes, multi-subject responsibilities, conflicting reference roles, or ambiguous strict preservation), load `references/authoring/selective_character_preservation.md`; do **not** automatically prepend identity-scope overlays to ordinary portraits; for reconstruction-vs-cinematic-vs-editorial labeling see `references/authoring/historical_creative_modes.md`. When the brief needs deliberate camera geometry, field of view, shot framing, focus/motion appearance, photographic medium character, orientation recomposition, or comparative photography, load `references/authoring/photographic_direction.md`; do **not** automatically inject camera equipment or numeric optics into ordinary portraits or non-photographic artwork; optional examples under `references/authoring/examples/photographic_direction/`. When the brief involves deliberate commercial visual direction, product-reference authority, construction/material storytelling, commercial typography or layout (2D lockup vs. type-in-scene, planned copy space vs. generated text vs. conventional assembly), or multi-asset campaign coordination, load `references/authoring/commercial_visual_direction.md`; do **not** assume every product photograph is an advertisement and do **not** automatically introduce brand names, headlines, CTAs, prices, product claims, campaign grids, or typography into ordinary product photos, portraits, fine-art, historical, or non-commercial briefs.
11. **Conflict Resolver** — follow `references/core/precedence.json`.
12. **Prompt Compiler** — compile compact / standard / extended natural-language production brief (independent of provider model selection).
13. **Optional Generation / Editing** — only when explicitly requested/configured.
14. **Evaluation** — score independent axes; never substitute one beauty score for compliance/history/material/identity/technical defects.
15. **Regression Comparison** — distinguish semantic, prompt, and visual regression.
16. **Surgical Revision** — preserve successful dimensions and correct only failed dimensions.
17. **Case Promotion / Gallery** — package only with provenance and publication eligibility.

## Progressive disclosure

Load only what is needed. A Tang living portrait does not need every art method. An Edo Arita plate does not need ukiyo-e production logic unless the request actually combines them. A Dunhuang mural should not activate unrelated Tang cobalt evidence merely because both are Chinese historical contexts.

**Capability discovery (optional; before bulk-loading packs):** when packs or specialist guides may apply, start with [`docs/CREATIVE_CAPABILITY_DISCOVERY.md`](docs/CREATIVE_CAPABILITY_DISCOVERY.md) or `aipf capabilities --summary`. Identify relevant families (EraPack / StylePack / ArtMethod / TransformationPack / portable skill / manual authoring reference), then load only those resources. Discovery is not required merely because the engine is installed. For Heian garment relationship briefs, use `aipf capabilities --heian-garment` or open `references/wardrobe/heian_court_garment_layering.json` after selecting bare EraPack id `heian` — that wardrobe JSON is a manual authoring reference with **no runtime loader**. Do not invent pack IDs; do not advertise unsupported EraPack `id@version` selection; do not dump discovery catalogs into provider prompts.

Evidence claim loading is routed by historical packs and art method, then filtered by meaningful trigger/context matching. Generic stopwords must never activate claims.

## Evidence rules

- **Source is not claim.** A museum object record can support existence/context; it does not dictate prompt prose.
- **Claim is not interpretation.** Record what the evidence supports separately from how the system visualizes it.
- **Interpretation is not certainty.** Preserve `canonical`, `well_attested`, `plausible`, `interpretive`, `rare`, `anachronistic`, `incompatible`, `unknown`.
- **Confidence needs provenance.** Never promote community prompt examples to historical authority.
- **Source conflicts remain visible.** Represent chronological/regional/scholarly variation rather than averaging it into fake certainty.
- **Evidence snapshots are immutable case context.** Golden cases pin claim IDs/versions and source IDs so later research cannot silently change old baselines.

## Historical strictness must change behavior

- `strict_reconstruction` — resolve or replace incompatible elements; aggressively qualify weak evidence.
- `historically_informed` — preserve strong anchors; adapt conflicts while retaining intent when possible.
- `period_drama` — allow familiar cinematic conventions, but classify them as adaptations rather than proof.
- `fantasy_hybrid` — allow deliberate mixture while keeping historical anchors and invented/later elements distinguishable.

Do not merely print the strictness label.

## Survival bias

Distinguish original appearance from present survival state. Examples include ancient sculpture polychromy, bronze survival/corrosion, faded mural pigments, textile loss, restoration, excavation, and museum conservation. Artifact state must materially alter the prompt.

## Reference roles

Allowed roles: `identity`, `pose`, `outfit`, `hairstyle`, `artifact`, `style`, `environment`, `layout`, `palette`.

A role is a permission boundary. Outfit does not import identity; layout does not alter identity; style does not import unrelated objects. Distinguish **required identity or object invariants**, **authorized changes**, and **flexible** pose, expression, lighting, camera, and presentation. Do not call a change “wardrobe-only” if presentation adaptation is also authorized. A text-only character description does not establish actual reference-image identity continuity.

## Identity and body

Identity modes: `strict_identity`, `recognizable_identity`, `identity_inspired`, `identity_unlocked`.

Body modes: `preserve`, `presentation_only`, `creative_transformation`, `plausible_fitness_projection`, `artistic_stylization`.

Keep anatomy, pose, camera presentation, garment shaping, and stylization separate.

## Wuxia / Xianxia / Dunhuang

- Wuxia = genre overlay, not a dynasty.
- Xianxia = fantasy overlay, not historical evidence.
- Dunhuang = multi-century site/tradition; strict reconstruction needs a cave/subperiod or tightly bounded evidence family.

## Art and artifacts

Art method is independent from artifact form and state. Bronze is not marble with a material word swapped. Ukiyo-e is not a generic flat illustration. Blue-and-white ceramic is not “porcelain style”; map cobalt-under-glaze behavior to actual object geometry.

## Compiler discipline

Every sentence should control something visible or operational. Avoid camera-brand fetishism, repeated synonyms, meaningless “8K/masterpiece/best quality” stacks, and giant negative prompts. Prefer a readable visual contract.

## Evaluation and revision

Required independent axes:

- semantic compliance
- aesthetic quality
- historical/cultural integrity
- art/material fidelity
- identity fidelity where applicable
- technical defects

Use `evaluation/failure_taxonomy.json`. A revision must say what to preserve and what to change. Do not rewrite a successful identity/pose/composition because bronze patina failed.

## Sample-corpus hygiene

External sample images default to `unknown_license` + `metadata_only`. Hash/index them; do not redistribute them. Public gallery code must publish images only when a case/asset is explicitly eligible.

## Runtime modes

Run `python scripts/check_mode.py --json` when execution matters:

- **DIRECT_API** — explicit API configuration; compile first; execute only on request.
- **HOST_NATIVE** — host image tool exists; compile then delegate if requested.
- **ADVISOR** — prompt/audit only.

Never claim an image/evaluation/regression result that did not actually run.

## CLI

```bash
python scripts/validate_repo.py
aipf capabilities --summary
aipf capabilities --find heian
aipf capabilities --heian-garment
aipf stylepacks
python scripts/factory.py compile cases/golden/04-tang-court-lantern/case.json
python scripts/factory.py evidence cases/golden/04-tang-court-lantern/case.json
python scripts/factory.py audit cases/golden/04-tang-court-lantern/case.json
python scripts/factory.py diff old.json new.json
python scripts/run_regression.py
python scripts/build_baselines.py
python scripts/ingest_corpus.py /path/to/library.zip
python website/generate_gallery.py
```


## Agent host installation

This root file is the in-checkout runtime contract. For Agent Skills hosts, install the canonical entry points from `skills/` (no absolute paths):

```bash
aipf skills install --dry-run
aipf skills install
```

See `docs/AGENT_SKILL_INSTALLATION.md` and `skills/ai-image-prompt-factory/`.

## V3.3 empirical lab

Historical/material evidence and empirical prompt mechanisms are separate knowledge systems. Internal source examples may suggest VisualPatterns, but observed patterns are not automatically compiler-eligible. Load only validated, relevant patterns when `visual_patterns.enable_validated` or explicit pattern IDs request them. The internal corpus is development-time intelligence and must never be bulk-loaded for ordinary runtime requests.

V3.3 empirical results remain evidence-bounded: EXP-017 is the strongest clean support for explicit identity/outfit/pose reference-role assignment, while EXP-018 remained inconclusive on an independent fixture realization. Do not infer a fixture-invariant effect, statistical significance, automatic compiler mutation, pattern-confidence promotion, or golden promotion from V3.3.
