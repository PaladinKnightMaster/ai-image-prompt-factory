# aipf-fairytale-noir (pilot 0.1.0)

Reusable Fairytale Noir creative skill for AI Image Prompt Factory (AIPF-CCSE).

## What it does

Turns short natural-language creative intentions into coherent Fairytale Noir image prompts, with mode selection (FN-01..08 research labels), optional AIPF recipe compile (**Path A**), and portable skill-authored prompts (**Path B**).

It is **not** an installed StylePack and **not** a historical art-movement claim.

## Scope (pilot)

- Original `new_generation` creative applications
- Path A: validate + compile via local `aipf` (compiler 3.2.0)
- Path B: paste-ready prompts with honest `SKILL_AUTHORED_PROMPT` labeling

**Out of scope:** image editing, reference transforms, new packs/engine changes, automatic ChatGPT Images skill discovery.

## Install / discover

| Surface | How |
|---|---|
| This repository | Source of truth at `skills/aipf-fairytale-noir/` |
| Cursor / Claude Code / Codex Agent Skills | Copy or symlink this folder into the client’s skills directory so `SKILL.md` is discoverable |
| ChatGPT Images | No automatic load—generate a Path B prompt here, then paste |
| `pip` wheel | Pilot **not** wheel-packaged; Path A uses checkout or separately installed `aipf` |

Repository presence alone does not prove every agent auto-discovers the skill.

## Invoke (examples)

```text
Fairytale Noir: a signal fire at a wet basalt sea-gate, no garden motifs.
```

```text
FN-05: black couture coat beside a dim mirror; restrained noir.
```

```text
Use Fairytale Noir FN-02 for a mossed well at night; give me an AIPF recipe and compile.
```

## Relationship to root AIPF skill

Root `SKILL.md` (`ai-image-prompt-factory`) remains the general compiler contract. This skill adds Fairytale Noir creative intelligence and should cooperate with—not replace—the root skill.

## Paths

- **Path A** — `OUTPUT_KIND: AIPF_COMPILED_PROMPT` only after successful `aipf recipe compile`
- **Path B** — `OUTPUT_KIND: SKILL_AUTHORED_PROMPT` (not compiled / not deterministically validated)

## Version

`0.1.0` pilot under AIPF-CCSE. See `docs/AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md`.
