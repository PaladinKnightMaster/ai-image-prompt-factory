---
name: ai-image-prompt-factory
description: >
  Evidence-backed image-prompt engineering for GPT Image models via AIPF. Use when
  the user wants a provider-ready creative image prompt, historical/cultural
  visual authoring, EraPack/StylePack/ArtMethod selection, PromptRecipe
  validation/compile, capability discovery, or Fairytale Noir with optional
  native StylePack. Prefer this skill for image-prompt authoring; do not use
  for unrelated coding, devops, or non-visual tasks.
compatibility: >
  Agent Skills clients. Optional local aipf CLI (default compiler 3.2.0;
  StylePack route 3.7.0) for native validate/compile. Without aipf, guide
  honestly or use the portable aipf-fairytale-noir skill when FN applies.
metadata:
  aipf_program: AIPF-CCSE
  skill_role: general-entrypoint
  canonical_source: skills/ai-image-prompt-factory
  engine_runtime_contract: SKILL.md (repository root)
  related_portable_skill: aipf-fairytale-noir
---

# AI Image Prompt Factory — Agent Entry Point

## Mission

Turn ordinary creative image requests into sophisticated, coherent, research-informed, provider-ready prompts. The LLM provides contextual understanding and creative reasoning. AIPF adds prepared artistic intelligence, professional vocabulary, reusable mechanisms, and selective knowledge — not unnecessary procedure.

This skill is the **host-installable entry point**. The repository-root `SKILL.md` remains the full in-checkout runtime contract. Do not invent absolute paths; locate the engine through supported interfaces.

Use the **smallest sufficient workflow**. Minimal Path is existing **direct authoring**, not a new route, schema, runtime, or skill.

## When to use / when not to

**Use** for image-prompt authoring, creative visual briefs, historical costume/artifact scenes, StylePack aesthetics, manuscript/medium objecthood, or recipe compile/validate.

**Do not activate** for unrelated software engineering, infrastructure, spreadsheet work, or non-visual tasks. Say AIPF is not needed.

## Engine discovery (no absolute paths)

Probe the engine only when structured validation/compile or capability listing is actually needed. Ordinary direct authoring does **not** require engine discovery, classification, or compilation.

When an engine is needed, follow [references/engine-discovery.md](references/engine-discovery.md):

1. Prefer `aipf` on PATH.
2. Else `python -m aipf.cli` with the active environment.
3. Else, if the open workspace is an AIPF checkout, use `PYTHONPATH=src` + `python -m aipf.cli` from that workspace root (detect via `pyproject.toml` / `src/aipf`).
4. If unavailable, state the limitation. For Fairytale Noir without an engine, use the portable `aipf-fairytale-noir` skill Path B (`SKILL_AUTHORED_PROMPT`).

Never require the user to paste a machine-specific absolute repository path.

Engine availability does **not** by itself require discovery, classification, or compilation.

## Workflow

See [references/authoring-workflow.md](references/authoring-workflow.md).

**Minimal Path** (when the brief is sufficiently clear):

1. Understand and preserve the user's requirements.
2. Identify relevant creative opportunities; think creatively, not only procedurally.
3. Retrieve only knowledge that adds meaningful value. If none is needed, skip retrieval.
4. Author a coherent provider-ready prompt directly.
5. Check contradictions, irrelevant content, and unnecessary verbosity.

**Structured path** when recipes, native pack composition, validated transformation, or reproducibility are materially useful:

- Optionally discover capabilities (`aipf capabilities --find …` / `--heian-garment` when relevant). Discovery is not mandatory merely because the engine is installed.
- Select only needed packs; omit the rest.
- Author a PromptRecipe; `aipf recipe validate` then `aipf recipe compile`.
- Label `AIPF_COMPILED_PROMPT` only after successful compile; otherwise do not claim native validation.

Do not force compilation because the engine is available. Do not prohibit compilation when it is genuinely useful. `aipf classify` is optional and advisory; it must not override understood intent or explicit user instructions.

Do not generate images unless the user explicitly requests generation **and** the environment allows it.

## Creative enhancement

Minimal Path is not permission for generic, low-effort prompts. Remain capable of sophisticated artistic interpretation, concept expansion, specialist historical and professional vocabulary, coordinated composition/lighting/material direction, original synthesis, and appropriate alternatives when the intention is exploratory. The amount of creative reasoning should match the task; unnecessary procedural overhead should not.

Keep research knowledge, authoring guidance, structured records, and the provider-facing prompt distinct. Emit observable visual instructions. Do not copy internal workflow terminology into the provider prompt unless it serves generation.

When identity or object properties matter, distinguish required invariants, authorized changes, and flexible pose/expression/lighting/camera/presentation. Avoid contradictory “wardrobe-only” language if presentation may also change. A text-only character description does not establish reference-image identity continuity.

## Fairytale Noir

- Engine present + StylePack desired → optional `fairytale_noir_foundation@1.0.0` on `new_generation` only (not with TransformationPack).
- Portable FN → install/use `aipf-fairytale-noir` and Path B labeling.

## Installation note

Canonical source: repository `skills/ai-image-prompt-factory/`. Install into the current Agent Skills project with:

```bash
aipf skills install
```

If the intended project is not the current working directory, use `--project-root`.

See repository `docs/AGENT_SKILL_INSTALLATION.md`.
