# AI Image Prompt Factory V3.4 — Release Notes

**Status:** Published as GitHub Release tag `v3.4.0` on approved release commit `c786152d9b001af2842edc3cf1cca6da60ef8101`. **Not** published to PyPI or marketplaces.

**Product version:** `3.4.0` (minor — additive creative discovery, StylePack surface, Agent Skills installation; no intentional breaking schema/compiler defaults).

**Important distinction:** Product `3.4.0` is the consolidated software release. It does **not** establish scientific completion of historical V3.4 Transformation Intelligence or EXP-019.
## Overview

V3.4 consolidates post-V3.3 engineering into a coherent creative-intelligence product: capability discovery, native StylePack Fairytale Noir foundation, PromptRecipe workflows, and standard Agent Skills entry points with safe project-local installation — including wheel-packaged skill sources for installer use.

## New capabilities / creative intelligence

- Unified creative capability discovery (`aipf capabilities`, manual authoring index, Heian garment path).
- Native StylePack `fairytale_noir_foundation@1.0.0` (compiler 3.7.0 on StylePack route; default remains 3.2.0).
- Portable Fairytale Noir skill pilot **0.1.2** (Path A / Path B).
- Host-installable general skill `ai-image-prompt-factory` with relative engine discovery.

## Discovery and workflow

- Registry-derived native inventory + manual references (not “110 native capabilities”).
- Progressive disclosure; targeted `--find` over full inventory dumps.
- Honest output classification (`AIPF_COMPILED_PROMPT` vs `SKILL_AUTHORED_PROMPT`).

## Agent skills and installation

- `aipf skills list|status|install|uninstall`
- Project-local `.agents/skills/` destination; dry-run; collision refuse; managed uninstall
- Wheel stages derived skill copies under `aipf/_skills` (canonical ownership remains `skills/`)
- `pip install` still does **not** auto-register Cursor skills

## Compatibility and boundaries

- StylePack: zero-or-one; `new_generation` only; incompatible with TransformationPack / APCC / `state_aware_v1`
- EraPack bare IDs; Heian `1.0.0` identity preserved
- No EraPack multi-version retention in this release

## Supported distribution

| Surface | Engine | Skill sources for installer | Host skill registration |
|---|---|---|---|
| Source checkout | yes | `skills/` | after `aipf skills install` |
| Wheel | yes + `_knowledge` | packaged `aipf/_skills` | after `aipf skills install` |
| Standalone FN folder | optional | included references | copy/install into host skills dir |
| Sdist | buildable | includes `skills/` + staged `_skills` | same as source/wheel after install |

## Known limitations

- Automatic Cursor skill discovery / irrelevant-task control: **not verified** (`SKILL_INSTALLATION_VERIFIED — HOST_DISCOVERY_NOT_VERIFIED`)
- E01 demonstrated relative entry + compile, not host `/` slash-command proof
- Provider image adherence not validated by this release
- No claim of universal artistic quality improvement
- Historical tag-triggered `release.yml` run failed archive validation (`test_sdist_excludes_uninventoried_canary` in a non-Git extract). Published wheel/sdist identities were manually verified independently and remain the immutable `v3.4.0` artifacts. Subsequent archive-compatibility repair targets automation only and does not replace published assets.- Backlog retained: EraPack multi-version, MCP/semantic search, CR-026, EXP-019 science, etc.
## Upgrade instructions

```bash
pip install -U ai-image-prompt-factory   # when published
aipf skills install --force
aipf capabilities --summary
```

## Verification summary (preparation)

- Engineering: installer safety, wheel skill packaging, capabilities census, focused skill tests
- Prompt-level: prior ARWV / StylePack / discovery integration evidence
- Independent agents: ARWV with explicit entry point; automatic discovery unverified
- Integrated PRs (non-exhaustive): discovery (#84), agent entrypoint skills (#85), and prior StylePack/PromptRecipe work on `main`

## Related docs

- [QUICK_START.md](QUICK_START.md)
- [AGENT_SKILL_INSTALLATION.md](AGENT_SKILL_INSTALLATION.md)
- [CREATIVE_CAPABILITY_DISCOVERY.md](CREATIVE_CAPABILITY_DISCOVERY.md)
- [PACKAGING_PORTABILITY.md](PACKAGING_PORTABILITY.md)
