---
name: aipf-fairytale-noir
description: >
  Fairytale Noir creative skill for AIPF (pilot 0.1.3). Turns short natural-language
  intentions into coherent Fairytale Noir image prompts with mode selection
  (FN-01..08 research labels), positive-constraint and lighting-topology authoring,
  capability mapping, optional AIPF recipe compile when the local aipf runtime is
  available (including optional native StylePack fairytale_noir_foundation@1.0.0),
  and portable skill-authored prompts when it is not. Use for enchanted-noir
  scenes, couture noir, ethereal stills, folkloric night paths, and related briefs.
  Exploratory aesthetic family — not an authenticated historical art movement.
compatibility: Agent Skills clients; optional local aipf CLI (default compiler 3.2.0; StylePack route 3.7.0) for Path A
metadata:
  aipf_program: AIPF-CCSE
  pilot_version: "0.1.3"
  aipf_root_skill: ai-image-prompt-factory
  native_stylepack: fairytale_noir_foundation@1.0.0
---

# Fairytale Noir (AIPF pilot 0.1.3)

## Mission

Transform ordinary user intentions into sophisticated, coherent Fairytale Noir image-generation instructions. Prefer reusable artistic reasoning over fixed prompt templates. Success is requirement fidelity and transferability—not prompt length.

Fairytale Noir is an **exploratory creative aesthetic family**, not an authenticated historical art movement. When the installed engine supports native StylePacks, Path A may explicitly select `fairytale_noir_foundation@1.0.0`. Path B remains portable skill-authored prose and is **not** a native StylePack validation claim.

Core principle: *Enchantment invites; noir withholds certainty.*

## When to use / when not to

**Use** when the user wants Fairytale Noir, enchanted noir, dark fairytale atmosphere with selective revelation, or clearly related FN modes.

**Do not force** this aesthetic onto unrelated briefs (e.g. corporate UI, technical diagrams, ordinary product catalog without FN request). Say the brief is outside pilot scope and offer general AIPF root skill / direct prompting instead.

**Out of pilot scope:** image editing, reference-transform / identity-preservation transforms, creating additional StylePacks, new EraPack/ArtMethod creation, broad engine redesign.

## Progressive disclosure

After activation:

1. Always apply [references/foundation.md](references/foundation.md).
2. Load [references/modes.md](references/modes.md) for mode selection/combination.
3. Load [references/positive-constraints-and-lighting.md](references/positive-constraints-and-lighting.md) when the brief states mandatory requirements, exclusivity, singular emitters, fixture on/off state, or required dark/uncertain regions—**before** expanding atmospheric lighting.
4. Load [references/selective_visual_hierarchy.md](references/selective_visual_hierarchy.md) when the brief needs a controlled primary/secondary visual hierarchy or layered focus; do not force blur, ghosting, or a universal light-count. This file is a portable copy of the canonical shared guidance.
5. Load [references/domains.md](references/domains.md) only for relevant subject classes (fashion, botanical, architecture, still-life, illustration).
6. Load [references/intent-to-capability.md](references/intent-to-capability.md) when mapping to AIPF fields or Path A recipes.
7. Load [references/authoring-and-cqa.md](references/authoring-and-cqa.md) when drafting provider-facing text or recipes.
8. Load [references/examples-index.md](references/examples-index.md) only when explaining precedents—never copy private paths or gallery assets.

Do not bulk-load every reference for every request.

## Workflow

1. Capture short intention (required). Optional: mode(s), medium, aspect, “more original,” refine-existing, recipe, rationale.
2. Select primary mode; optional compatible secondary ([modes.md](references/modes.md)).
3. Identify **mandatory positive constraints** (cardinality, exclusivity, inactive fixtures, required uncertainty) before decorative light expansion ([positive-constraints-and-lighting.md](references/positive-constraints-and-lighting.md)).
4. If the brief needs selective visual hierarchy, apply [selective_visual_hierarchy.md](references/selective_visual_hierarchy.md) without overriding mandatories.
5. State one **principal artistic mechanism** (one sentence) that preserves those mandatories.
6. Choose Path A if `aipf` is available and user wants compile/recipe; otherwise Path B.
7. Draft output; apply CQA ([authoring-and-cqa.md](references/authoring-and-cqa.md)).
8. Ask clarifying questions **only** when a conflict materially changes the result (e.g. gore vs restrained unease; photoreal vs storybook; two fighting emotional primaries; singular emitter vs multi-source spectacle).

### Default output

Ready-to-use **image prompt** only.

On request: 2–3 short alternatives; AIPF recipe JSON (Path A); brief aesthetic rationale. Do not dump research reports, AC lists, or compiler diagnostics unless asked or a limitation blocks the brief.

## Path B — portable (`SKILL_AUTHORED_PROMPT`)

When AIPF CLI/runtime is unavailable, or user wants paste-ready text only:

1. Author a standalone provider-facing prompt from skill knowledge.
2. Label clearly:

```text
OUTPUT_KIND: SKILL_AUTHORED_PROMPT
NOTE: Not AIPF-compiled. Not deterministically validated. No compiler_version or prompt_sha256. Not a native StylePack receipt.
```

3. User may paste into ChatGPT Images or another provider. ChatGPT Images does **not** auto-discover this repository skill.

Path B must remain usable without the StylePack registry, compiler, or private resources.

## Path A — engine-enabled (`AIPF_COMPILED_PROMPT`)

When local `aipf` works (repo checkout or installed wheel with recipe CLI):

1. Map intention → semantic fields per [intent-to-capability.md](references/intent-to-capability.md).
2. Typical FN skeleton (not universal): `route=new_generation`, `historical.strictness=fantasy_hybrid`, `historical.packs=[]`, `art.method/form/state=null` unless artifact objecthood is requested, identity unlocked, aspect from composition need.
3. **Optional native StylePack:** when the installed engine lists `fairytale_noir_foundation` (`aipf stylepacks`), set `semantic_spec.version` to `3.6` and `style.packs: ["fairytale_noir_foundation@1.0.0"]`. Do not invent other StylePack IDs. Do not also paste the same foundation prose into director notes.
4. Without StylePack selection, keep empty/absent `style` and expect compiler **3.2.0**.
5. Author a PromptRecipe v1.1 JSON (or semantic_spec) with CQA discipline; user mandatories outrank style defaults.
6. Run: `aipf recipe validate <file>` then `aipf recipe compile <file> --json`.
7. With StylePack selected, expect compiler provenance **3.7.0** and receipt `style_packs`.
8. Label only after successful compile:

```text
OUTPUT_KIND: AIPF_COMPILED_PROMPT
compiler_version: <from receipt>
prompt_sha256: <from receipt>
```

9. On validate/compile failure: report the actual error; offer transparent Path B fallback. **Never** label fallback as compiled or as StylePack-validated.

Cooperate with root skill `ai-image-prompt-factory` for general compiler rules; this skill owns Fairytale Noir creative intelligence. See also [docs/STYLEPACKS.md](../../docs/STYLEPACKS.md).

## Installation / discovery

| Location | Role |
|---|---|
| `skills/aipf-fairytale-noir/` in this repository | Canonical **source** package |
| Agent Skills client skill dir (copy/symlink) | **Runtime discovery** where the client supports Agent Skills |
| Native StylePack `fairytale_noir_foundation@1.0.0` | Engine registry under `references/styles/` when installed `aipf` includes StylePack support |
| Python wheel | Skill sources may ship under `aipf/_skills` for `aipf skills install`; StylePack JSON and shared authoring markdown ship in packaged knowledge when inventoried |

See [README.md](README.md).

## Version

Pilot `0.1.3` (adds portable Selective Visual Hierarchy guidance alongside lighting topology). Evidence maturity still differs by mode (see modes.md)—do not claim equal visual validation for FN-01..08. Prompt-level clarity ≠ proven provider visual adherence.
