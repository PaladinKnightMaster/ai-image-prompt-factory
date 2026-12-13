# aipf-fairytale-noir (pilot 0.1.3)

Reusable Fairytale Noir creative skill for AI Image Prompt Factory (AIPF-CCSE).

## What it does

Turns short natural-language creative intentions into coherent Fairytale Noir image prompts, with mode selection (FN-01..08 research labels), **positive-constraint / lighting-topology authoring**, **selective visual hierarchy** when the brief needs layered focus, optional AIPF recipe compile (**Path A**), optional native StylePack selection (`fairytale_noir_foundation@1.0.0`), and portable skill-authored prompts (**Path B**).

Fairytale Noir remains an **exploratory aesthetic family**, not an authenticated historical art-movement claim. Path B prompts are **not** native StylePack receipts.

## Scope (pilot)

- Original `new_generation` creative applications
- Path A: validate + compile via local `aipf` (compiler 3.2.0 without StylePack; 3.7.0 with explicit `style.packs`)
- Optional Path A StylePack: `fairytale_noir_foundation@1.0.0` when the installed engine supports StylePacks
- Path B: paste-ready prompts with honest `SKILL_AUTHORED_PROMPT` labeling
- Preserve explicit mandatory visual requirements (e.g. singular active emitters) before atmospheric expansion

**Out of scope:** image editing, reference transforms, additional StylePacks, automatic ChatGPT Images skill discovery, claims of proven provider visual adherence from prompt edits alone.

## Install / discover

| Surface | How |
|---|---|
| This repository | Canonical source at `skills/aipf-fairytale-noir/` |
| Cursor / Agent Skills (preferred) | `aipf skills install aipf-fairytale-noir` → project `.agents/skills/` (see [`docs/AGENT_SKILL_INSTALLATION.md`](../../docs/AGENT_SKILL_INSTALLATION.md)) |
| Manual copy | Copy this folder into the client’s `.agents/skills/` (or `.cursor/skills/`) keeping relative `references/` |
| ChatGPT Images | No automatic load—generate a Path B prompt here, then paste |
| `pip` wheel | Pilot skill folder **not** wheel-packaged; Path A uses checkout or separately installed `aipf` (StylePack knowledge ships when inventoried) |

Repository presence alone does not prove every agent auto-discovers the skill. Prefer named `/aipf-fairytale-noir` invocation after install; treat contextual auto-invocation as verified only when observed.

## Invoke (examples)

```text
Fairytale Noir: a signal fire at a wet basalt sea-gate, no garden motifs.
```

```text
FN-05: black couture coat beside a dim mirror; restrained noir.
```

```text
Use Fairytale Noir FN-02 for a mossed well at night; give me an AIPF recipe and compile with fairytale_noir_foundation@1.0.0.
```

```text
Fairytale Noir hotel corridor: exactly one soft active light mid-hall; wall sconces visible but unlit; far end uncertain.
```

## Relationship to root AIPF skill

Root `SKILL.md` (`ai-image-prompt-factory`) remains the general compiler contract and shares authoring guidance under `references/authoring/positive_constraints_and_lighting.md` and `references/authoring/selective_visual_hierarchy.md`. This skill mirrors those files under `references/` for standalone use. Native StylePack contract: [`docs/STYLEPACKS.md`](../../docs/STYLEPACKS.md). This skill adds Fairytale Noir creative intelligence and should cooperate with—not replace—the root skill.

## Paths

- **Path A** — `OUTPUT_KIND: AIPF_COMPILED_PROMPT` only after successful `aipf recipe compile`
- **Path B** — `OUTPUT_KIND: SKILL_AUTHORED_PROMPT` (not compiled / not deterministically validated / not a StylePack receipt)

## Version

`0.1.3` pilot under AIPF-CCSE. See `docs/AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md`. Published product `3.4.0` wheels do not contain this skill increment.
