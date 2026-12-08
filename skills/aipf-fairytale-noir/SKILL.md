---
name: aipf-fairytale-noir
description: >
  Fairytale Noir creative skill for AIPF (pilot 0.1.1). Turns short natural-language
  intentions into coherent Fairytale Noir image prompts with mode selection
  (FN-01..08 research labels), positive-constraint and lighting-topology authoring,
  capability mapping, optional AIPF recipe compile when the local aipf runtime is
  available, and portable skill-authored prompts when it is not. Use for enchanted-noir
  scenes, couture noir, ethereal stills, folkloric night paths, and related briefs.
  Not a historical art-movement StylePack; not automatic ChatGPT Images install.
compatibility: Agent Skills clients; optional local aipf CLI (compiler 3.2.0) for Path A
metadata:
  aipf_program: AIPF-CCSE
  pilot_version: "0.1.1"
  aipf_root_skill: ai-image-prompt-factory
---

# Fairytale Noir (AIPF pilot 0.1.1)

## Mission

Transform ordinary user intentions into sophisticated, coherent Fairytale Noir image-generation instructions. Prefer reusable artistic reasoning over fixed prompt templates. Success is requirement fidelity and transferability—not prompt length.

Fairytale Noir is an **exploratory creative aesthetic family**, not an authenticated historical art movement and **not** an installed StylePack.

Core principle: *Enchantment invites; noir withholds certainty.*

## When to use / when not to

**Use** when the user wants Fairytale Noir, enchanted noir, dark fairytale atmosphere with selective revelation, or clearly related FN modes.

**Do not force** this aesthetic onto unrelated briefs (e.g. corporate UI, technical diagrams, ordinary product catalog without FN request). Say the brief is outside pilot scope and offer general AIPF root skill / direct prompting instead.

**Out of pilot scope:** image editing, reference-transform / identity-preservation transforms, StylePack installation, new EraPack/ArtMethod creation, engine changes.

## Progressive disclosure

After activation:

1. Always apply [references/foundation.md](references/foundation.md).
2. Load [references/modes.md](references/modes.md) for mode selection/combination.
3. Load [references/positive-constraints-and-lighting.md](references/positive-constraints-and-lighting.md) when the brief states mandatory requirements, exclusivity, singular emitters, fixture on/off state, or required dark/uncertain regions—**before** expanding atmospheric lighting.
4. Load [references/domains.md](references/domains.md) only for relevant subject classes (fashion, botanical, architecture, still-life, illustration).
5. Load [references/intent-to-capability.md](references/intent-to-capability.md) when mapping to AIPF fields or Path A recipes.
6. Load [references/authoring-and-cqa.md](references/authoring-and-cqa.md) when drafting provider-facing text or recipes.
7. Load [references/examples-index.md](references/examples-index.md) only when explaining precedents—never copy private paths or gallery assets.

Do not bulk-load every reference for every request.

## Workflow

1. Capture short intention (required). Optional: mode(s), medium, aspect, “more original,” refine-existing, recipe, rationale.
2. Select primary mode; optional compatible secondary ([modes.md](references/modes.md)).
3. Identify **mandatory positive constraints** (cardinality, exclusivity, inactive fixtures, required uncertainty) before decorative light expansion ([positive-constraints-and-lighting.md](references/positive-constraints-and-lighting.md)).
4. State one **principal artistic mechanism** (one sentence) that preserves those mandatories.
5. Choose Path A if `aipf` is available and user wants compile/recipe; otherwise Path B.
6. Draft output; apply CQA ([authoring-and-cqa.md](references/authoring-and-cqa.md)).
7. Ask clarifying questions **only** when a conflict materially changes the result (e.g. gore vs restrained unease; photoreal vs storybook; two fighting emotional primaries; singular emitter vs multi-source spectacle).

### Default output

Ready-to-use **image prompt** only.

On request: 2–3 short alternatives; AIPF recipe JSON (Path A); brief aesthetic rationale. Do not dump research reports, AC lists, or compiler diagnostics unless asked or a limitation blocks the brief.

## Path B — portable (`SKILL_AUTHORED_PROMPT`)

When AIPF CLI/runtime is unavailable, or user wants paste-ready text only:

1. Author a standalone provider-facing prompt from skill knowledge.
2. Label clearly:

```text
OUTPUT_KIND: SKILL_AUTHORED_PROMPT
NOTE: Not AIPF-compiled. Not deterministically validated. No compiler_version or prompt_sha256.
```

3. User may paste into ChatGPT Images or another provider. ChatGPT Images does **not** auto-discover this repository skill.

## Path A — engine-enabled (`AIPF_COMPILED_PROMPT`)

When local `aipf` works (repo checkout or installed wheel with recipe CLI):

1. Map intention → semantic fields per [intent-to-capability.md](references/intent-to-capability.md).
2. Typical FN skeleton (not universal): `route=new_generation`, `historical.strictness=fantasy_hybrid`, `historical.packs=[]`, `art.method/form/state=null` unless artifact objecthood is requested, identity unlocked, aspect from composition need.
3. Author a PromptRecipe v1.1 JSON (or semantic_spec) with CQA discipline.
4. Run: `aipf recipe validate <file>` then `aipf recipe compile <file> --json`.
5. Retain **compiler 3.2.0** for this pilot. Do not invent StylePack IDs. Do not select packs merely to look more “engine-like.”
6. Label only after successful compile:

```text
OUTPUT_KIND: AIPF_COMPILED_PROMPT
compiler_version: <from receipt>
prompt_sha256: <from receipt>
```

7. On validate/compile failure: report the actual error; offer transparent Path B fallback. **Never** label fallback as compiled.

Cooperate with root skill `ai-image-prompt-factory` for general compiler rules; this skill owns Fairytale Noir creative intelligence.

## Installation / discovery

| Location | Role |
|---|---|
| `skills/aipf-fairytale-noir/` in this repository | Canonical **source** package |
| Agent Skills client skill dir (copy/symlink) | **Runtime discovery** where the client supports Agent Skills |
| Python wheel | **Not** wheel-packaged in pilot 0.1.x (Path A uses installed/checkout `aipf`) |

See [README.md](README.md).

## Version

Pilot `0.1.1` (positive-constraint / lighting-topology authoring guidance). Evidence maturity still differs by mode (see modes.md)—do not claim equal visual validation for FN-01..08. Prompt-level clarity ≠ proven provider visual adherence.
