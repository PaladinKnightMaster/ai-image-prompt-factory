# Authoring and CQA (provider-facing)

Also apply [positive-constraints-and-lighting.md](positive-constraints-and-lighting.md) when mandatories, exclusivity, or lighting cardinality apply. Apply [selective_visual_hierarchy.md](selective_visual_hierarchy.md) when the brief needs a primary/secondary visual hierarchy; do not force blur, ghosting, or a universal light-count.

## Rules

1. State the **principal artistic mechanism** once, clearly (usually in `request` or opening prompt sentence)—and ensure it does **not** dilute mandatory positive constraints.
2. Put staging, light, and micro-story in director fields (Path A) or a tight second paragraph (Path B)—avoid duplicating the same sentence in both.
3. For singular-emitter briefs: name the active source, its placement, inactive visible fixtures, and distinguish bounce/specular from extra emitters. Prefer “bounce/fill from the same active source” over ambiguous “secondary ambient” when singularity is mandatory.
4. Use **genuine adaptations** in `intentional_hybrids` (fiction boundaries). Never put ops/precedence/Alt/AC/portfolio language in hybrids.
5. Prefer specific locks and negatives over generic “masterpiece / best quality” stacks.
6. Keep evaluation criteria, provenance notes, and acceptance checklists **out** of the provider-facing prompt.
7. No arbitrary prompt-length target; do not inflate with constraint-analysis tables.
8. On Path A: **do not strip** compiler-generated sections after compile. If compiled emission weakens a mandatory (e.g. adds powered secondary fixtures), record the limitation; do not invent packs or rewrite the compiler.
9. If emission cannot express a needed semantic, document the limitation; do not silently invent packs.
10. Do **not** apply universal single-light locks to multi-lantern, editorial multi-source, or flexible-lighting briefs.

## Path B prompt shape (suggested)

1. Subject + principal mechanism (preserving mandatories)
2. Spatial hierarchy (foreground / mid / back) and focal region
3. Light topology: active emitter cardinality/roles, inactive fixtures if needed, material responses
4. Emotional duality / narrative uncertainty
5. Hard boundaries (no gore default, no competing spectacles, no logos/text unless requested)

## Labels

- Path B → `OUTPUT_KIND: SKILL_AUTHORED_PROMPT` (+ not compiled / not validated note)
- Path A success → `OUTPUT_KIND: AIPF_COMPILED_PROMPT` + actual `compiler_version` + `prompt_sha256`
- Path A failure → explain error; optional Path B fallback with honest label
