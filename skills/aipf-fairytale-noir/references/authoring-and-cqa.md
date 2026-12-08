# Authoring and CQA (provider-facing)

## Rules

1. State the **principal artistic mechanism** once, clearly (usually in `request` or opening prompt sentence).
2. Put staging, light, and micro-story in director fields (Path A) or a tight second paragraph (Path B)—avoid duplicating the same sentence in both.
3. Use **genuine adaptations** in `intentional_hybrids` (fiction boundaries). Never put ops/precedence/Alt/AC/portfolio language in hybrids.
4. Prefer specific locks and negatives over generic “masterpiece / best quality” stacks.
5. Keep evaluation criteria, provenance notes, and acceptance checklists **out** of the provider-facing prompt.
6. No arbitrary prompt-length target.
7. On Path A: **do not strip** compiler-generated sections after compile.
8. If emission cannot express a needed semantic, document the limitation; do not silently invent packs.

## Path B prompt shape (suggested)

1. Subject + principal mechanism
2. Spatial hierarchy (foreground / mid / back) and focal region
3. Light system and material responses
4. Emotional duality / narrative uncertainty
5. Hard boundaries (no gore default, no competing spectacles, no logos/text unless requested)

## Labels

- Path B → `OUTPUT_KIND: SKILL_AUTHORED_PROMPT` (+ not compiled / not validated note)
- Path A success → `OUTPUT_KIND: AIPF_COMPILED_PROMPT` + actual `compiler_version` + `prompt_sha256`
- Path A failure → explain error; optional Path B fallback with honest label
