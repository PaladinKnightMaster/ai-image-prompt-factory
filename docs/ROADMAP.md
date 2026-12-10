# Capability Roadmap

These are planning targets, not promises or evidence that a feature exists. The [current state](PROJECT_STATE.md) identifies what has actually shipped. For durable mission, three-track priorities, and authorization posture, see the [Master Development Roadmap](AIPF_DEVELOPMENT_ROADMAP.md) and [Master Product Strategy](AIPF_MASTER_STRATEGY.md). Older [V3.1](V3.1_ROADMAP.md), [V3.2](V3.2_ROADMAP.md), and [V3.3](V3_3_ROADMAP.md) roadmaps remain historical planning records, not the master forward-looking product index.

## Completed

### V3.3 - Empirical Lab

**Closed.** Added preregistered experiments, frozen fixtures, controlled review, execution provenance, result classification, replication, transfer testing, and cross-experiment synthesis. Findings and limits are in the [V3.3 evidence synthesis](V3.3_EVIDENCE_SYNTHESIS.md).

### Prompt-authoring packaging and PromptRecipe (engineering infrastructure)

**Engineering implementation merged (PRs #30–#33); not a product release; not empirical validation.**
- PR1 (#30): GPT Image 2 request-contract / CI guardrails hardening.
- PR2 (#31): installed-wheel knowledge packaging and portability.
- PR3 (#32): PromptRecipe v1.0 static foundation.
- PR4 (#33): PromptRecipe v1.1 constrained enum variables; v1.0 recipes remain supported.

This track delivers installable authoring resources and versioned recipes on `main`. It does **not** complete V3.4 empirical validation, does **not** change EXP-019 scientific status, and does **not** authorize a tagged product release or PyPI publication. Details: [PROMPT_RECIPE.md](PROMPT_RECIPE.md), [PACKAGING_PORTABILITY.md](PACKAGING_PORTABILITY.md).

Worktree creative recipe instances (PR-CR-001 onward) live under `recipes/` and are documented in [CREATIVE_RECIPE_LIBRARY.md](CREATIVE_RECIPE_LIBRARY.md). That library is separate from wheel packaging and does not imply gallery publication. Recipe→generation provenance tooling (PR-CR-002) and ChatGPT Web manual import (PR-CR-002A) are documented in [CREATIVE_RECIPE_PROVENANCE.md](CREATIVE_RECIPE_PROVENANCE.md). Private creative gallery candidates (PR-CR-003A) are documented in [PRIVATE_CREATIVE_GALLERY_CANDIDATE.md](PRIVATE_CREATIVE_GALLERY_CANDIDATE.md) and remain outside Pages until a separately authorized PR-CR-003B public promotion.

## Implemented; empirical validation pending

### V3.4 - Transformation Intelligence

**Implementation merged — empirical validation next.** The canonical [V3.4 architecture](V3.4_ARCHITECTURE_FREEZE.md) is complete and frozen; the four-family implementation is merged into `main` through PR #6. EXP-019 remains planned and unexecuted, so empirical validation and V3.4 release are pending. V3.3 remains the stable released baseline.

## Active strategic program (owner-approved direction)

### AIPF-CCSE — Creative Capability & Skill Evolution

**Status:** Strategy adopted under `AIPF-CREATIVE-CAPABILITY-AND-SKILL-STRATEGY-01`. Controlling document: [AIPF Creative Capability & Skill Strategy](AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md).

Owner-approved objective: evolve AIPF beyond validating existing capabilities and producing individually successful creative recipes toward a research-driven, reusable, accessible creative image intelligence system. Ordinary sequential CR gallery production is **temporarily suspended**. CR-026 remains deferred and not initiated. **No capability implementation is authorized by strategy adoption alone.**

Subsequent pack, engine, skill, gallery, and evaluation work requires separate owner authorization informed by the private strategic assessment evidence.

## Planned

### V3.5 - Visual Knowledge Expansion

Candidate focus: deeper ArtMethodPack and EraPack libraries, ArtifactPack expansion, evidence-backed compatibility knowledge, and stronger coverage of sculpture, ceramics, painting, print, paper, textile, and architectural/cave/tomb art. Priorities should now be evidence-driven from creative research consolidation (see CCSE strategy), not pack-count expansion alone.

### V3.6 - Gallery & Discovery Experience

Candidate focus: richer public gallery, filtering and discovery, golden cases, case audits, transformation comparisons, reusable sample input/output pairs, and capability-oriented discovery (by medium, era, mechanism, and eventually skill). Gallery count alone is not a primary product metric.

### V3.7 - Accessible Creative Skills (pilot in progress)

First hybrid pilot source package: [`skills/aipf-fairytale-noir/`](../skills/aipf-fairytale-noir/) (Fairytale Noir `0.1.2`). Supports Path A (local `aipf` compile), optional native StylePack `fairytale_noir_foundation@1.0.0`, and Path B (portable skill-authored prompts). Includes authoring-layer **positive-constraint / lighting-topology** guidance shared with [`references/authoring/positive_constraints_and_lighting.md`](../references/authoring/positive_constraints_and_lighting.md). StylePack contract: [`STYLEPACKS.md`](STYLEPACKS.md). Skill folder is not wheel-packaged in this pilot; Agent Skills discovery depends on client install/symlink. Prompt-level clarity is not proven provider visual adherence—targeted visual validation remains separately authorized.

**CCSE enhancement backlog (not all blocked on lighting):** Gothic historical knowledge; Heian historical/garment knowledge; state-aware material behavior; additional StylePacks beyond the foundation; relational visual semantics (e.g. selective reflection divergence); context-sensitive compiler emission; skill discovery/distribution.

### V4.0 - Mature Agentic Visual Director

High-level target: a coherent, evidence-aware visual director that composes transformation, historical/art knowledge, empirical evaluation, reusable case discovery, and accessible skills. Scope and release criteria require later decisions.
