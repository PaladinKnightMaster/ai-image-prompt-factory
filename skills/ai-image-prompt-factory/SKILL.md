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

Turn ordinary creative image requests into appropriately constrained, provider-ready prompts using AIPF discovery, recipes, and compilation when the engine is available.

This skill is the **host-installable entry point**. The repository-root `SKILL.md` remains the full in-checkout runtime contract. Do not invent absolute paths; locate the engine through supported interfaces.

## When to use / when not to

**Use** for image-prompt authoring, creative visual briefs, historical costume/artifact scenes, StylePack aesthetics, manuscript/medium objecthood, or recipe compile/validate.

**Do not activate** for unrelated software engineering, infrastructure, spreadsheet work, or non-visual tasks. Say AIPF is not needed.

## Engine discovery (no absolute paths)

Follow [references/engine-discovery.md](references/engine-discovery.md):

1. Prefer `aipf` on PATH.
2. Else `python -m aipf.cli` with the active environment.
3. Else, if the open workspace is an AIPF checkout, use `PYTHONPATH=src` + `python -m aipf.cli` from that workspace root (detect via `pyproject.toml` / `src/aipf`).
4. If unavailable, state the limitation. For Fairytale Noir without an engine, use the portable `aipf-fairytale-noir` skill Path B (`SKILL_AUTHORED_PROMPT`).

Never require the user to paste a machine-specific absolute repository path.

## Workflow

See [references/authoring-workflow.md](references/authoring-workflow.md).

1. Capture the user brief and explicit constraints.
2. Discover capabilities: `aipf capabilities --summary` / `--find …` / `--heian-garment` when relevant.
3. Select only needed packs; omit the rest.
4. Author a PromptRecipe when Path A applies; `aipf recipe validate` then `aipf recipe compile`.
5. Classify honestly: `AIPF_COMPILED_PROMPT` only after successful compile; otherwise do not claim native validation.
6. Do not generate images unless the user explicitly requests generation **and** the environment allows it.

## Fairytale Noir

- Engine present + StylePack desired → optional `fairytale_noir_foundation@1.0.0` on `new_generation` only (not with TransformationPack).
- Portable FN → install/use `aipf-fairytale-noir` and Path B labeling.

## Installation note

Canonical source: repository `skills/ai-image-prompt-factory/`. Install into Agent Skills host paths with:

```bash
aipf skills install --project
```

See repository `docs/AGENT_SKILL_INSTALLATION.md`.
