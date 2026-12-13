# Current Project State

- Last updated: 2026-12-13 (Selective Visual Hierarchy shared-authoring integration on current source; published product remains `3.4.0`)
- Canonical branch: `main`
- Verified published product release commit: `c786152d9b001af2842edc3cf1cca6da60ef8101` (tag `v3.4.0`)
- Package / `__version__`: `3.4.0`
- Current stable **tagged product** release: `v3.4.0` (GitHub Releases; PyPI/marketplace unauthorized)
- Prior scientific release tag: V3.3 Empirical Lab — `v3.3.0` (scientific closure identity retained)
- Master strategy: [AIPF_MASTER_STRATEGY.md](AIPF_MASTER_STRATEGY.md) · roadmap: [AIPF_DEVELOPMENT_ROADMAP.md](AIPF_DEVELOPMENT_ROADMAP.md) · architecture: [AIPF_PRODUCT_ARCHITECTURE.md](AIPF_PRODUCT_ARCHITECTURE.md)
- PR4 implementation merge (PromptRecipe v1.1 via PR #33): `b7b6f801abeeb4b7340a863b4d24566c238c1fc7`
- Architecture freeze base HEAD: `a86b66cee21c37e9a055ee0b3809082b7413d370` on `main`
- Historical V3.4 transformation implementation merge commit: `aa6ae9bb57166d70840fb6ec6ca2a2f4a59b8a52` (PR #6)

## Current status

**Product `3.4.0` / tag `v3.4.0`: PUBLISHED** as the consolidated software release (capability discovery, native StylePack foundation, Agent Skills installation including wheel-packaged sources, PromptRecipe workflows). Default creative compiler remains `3.2.0`; StylePack route uses `3.7.0`. Skill installation verified; host discovery not verified. See [RELEASE_NOTES_V3.4.md](RELEASE_NOTES_V3.4.md). Current source additionally integrates Selective Visual Hierarchy as shared authoring guidance and Fairytale Noir skill `0.1.3`; those increments are **not** in the frozen published `v3.4.0` wheel assets.

**Release automation (historical + repair):** tag-triggered `release.yml` run [48783487601](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/actions/runs/48783487601) failed on `test_sdist_excludes_uninventoried_canary` in a non-Git `git archive` extract (`git ls-files` fatal). Product `3.4.0` publication and published-artifact identities remain valid historical facts. Repair `AIPF-RELEASE-AUTOMATION-ARCHIVE-COMPATIBILITY-REPAIR-01` makes packaging canary export listing work in non-Git archives without weakening exclusion contracts. **Live tag-triggered release workflow remains unverified** until the next authorized release execution (`NON_PUBLISHING_RELEASE_BUILD_VALIDATED` ≠ `LIVE_TAG_TRIGGERED_RELEASE_WORKFLOW_VERIFIED`).
**V3.3 Empirical Lab: CLOSED scientific release** (`v3.3.0`). Product `3.4.0` does not rewrite V3.3 scientific evidence. See the [V3.3 release notes](RELEASE_NOTES_V3.3.md).

**Historical V3.4 Transformation Intelligence: architecture frozen; implementation merged; empirical/scientific validation still pending.** Product publication does **not** establish scientific completion. The canonical [architecture freeze](V3.4_ARCHITECTURE_FREEZE.md) remains authoritative. PR #6 merged the four-family MVP, documented in the [implementation evidence](V3.4_IMPLEMENTATION_EVIDENCE.md). EXP-019 v1.0.0 was preregistered but never executed. The active v1.1.1 [preregistration](../experiments/preregistrations/EXP-019.PREREGISTRATION.md) preserves the frozen [textual fixture](../experiments/fixtures/EXP-019/EXP-019-BOKASHI-01.fixture.json), prompts, and scientific rules while allowing unavailable host timestamps to be recorded honestly. The definition remains `planned`; the private v1.1.1 run has two finalized host-native outputs, no reviewer scoring, and no result or analysis. Execution is paused before import of the third raster because its host sidecar failed validation. No general image-generation benefit from domain-grounded lexical realization has been established.
EXP-019 execution infrastructure was merged before the v1.1.0 host-native amendment. Its offline synthetic rehearsal is not empirical evidence. The first v1.1.0 real run has a root provenance checkpoint and one staged, unimported HADCEH raster; it stopped before the first accepted attempt because exact host request time was unavailable. Its image and run are excluded from any v1.1.1 execution. PR #11 merged the v1.1.1 text-only metadata-query and sidecar contract. PR #12 merged the [post-start metadata recovery addendum](../experiments/amendments/EXP-019.v1.1.1.METADATA-RECOVERY-01.md), which permits one bounded exact-query replay in the original conversation. Permanent conversation loss prevents that path for the next unimported raster; a separate degraded-host addendum is prepared for publication review. Both preserve the frozen scientific definition.

**Prompt-authoring packaging and PromptRecipe (engineering on `main`, not a product release).** Merged through GitHub PRs #30–#33:
- PR1 (#30): GPT Image 2 request-contract / CI guardrails hardening.
- PR2 (#31): installed-wheel knowledge packaging and portability.
- PR3 (#32): PromptRecipe v1.0 static foundation (`aipf.recipes`, recipe CLI, deterministic receipts).
- PR4 (#33): PromptRecipe **v1.1** constrained enum variables (`director.camera`, `director.light_source`, `output.aspect_ratio`); v1.0 recipes remain supported unchanged.

Post-merge CI on the PR4 merge commit `b7b6f80` succeeded (Ubuntu/Windows Python 3.12, Python 3.10 portability, GitHub Pages). PromptRecipe remains **engineering infrastructure** supporting product `3.4.0`; it is not a Transformation Intelligence scientific result and not a PyPI publication. See [PROMPT_RECIPE.md](PROMPT_RECIPE.md) and [PACKAGING_PORTABILITY.md](PACKAGING_PORTABILITY.md).
## Strongest established findings

- Explicit identity/outfit/pose reference-role assignment has credible positive evidence for cross-reference leakage control in the tested context. EXP-017 is the strongest clean local result.
- EXP-016 had a strong score signal but incomplete generation binding; EXP-018 was inconclusive on an independent fixture realization. Cross-fixture generalization remains unresolved.
- V3.3 supports no universal superiority or statistical-significance claim and no automatic compiler, pattern-confidence, or golden-case promotion from this evidence.

The detailed, corrected source of these conclusions is the [V3.3 evidence synthesis](V3.3_EVIDENCE_SYNTHESIS.md).

## Current architecture

A prompt-first compiler uses structured request/case data, explicit locks and reference roles, routed era/art/material knowledge, evidence-aware compatibility checks, and readable production prompts. The merged V3.4 path adds generic representation transformations and deterministic lexical realization of resolved concepts. Optional generation, empirical experiments, independent evaluation, regression cases, and public/internal galleries build on shared data. The [runtime contract](../SKILL.md) and [architecture ADRs](DECISIONS.md) hold the details.

## Next scope

Authoritative priorities: [Master Development Roadmap](AIPF_DEVELOPMENT_ROADMAP.md). Immediate post-`3.4.0` sequence after release-automation repair: **`AIPF-OPERATIONAL-RECONCILIATION-AND-CONTROLLED-WORKSPACE-CLEANUP-01`** → provenance reconciliation → Creative Knowledge Harvest → public gallery pilot → creative-research resumption — each under separate authorization. Live tag-triggered release verification remains a requirement of the next authorized product release.
EXP-019 remains independently governed. PR #12 merged the unchanged EXP-019-MR-20260928-01 addendum. Permanent original-conversation loss prevents its replay path for the blocked next slot. The separate [EXP-019-DHP-20260928-01](../experiments/amendments/EXP-019.v1.1.1.DEGRADED-HOST-PROVENANCE-01.md) publication candidate preserves raw rejected evidence and permits only the exact empty observed host-path defect, with qualified provenance and unchanged scientific rules. Do not treat synthetic checks as an empirical result or as scientific closure of historical V3.4 Transformation Intelligence. Subordinate engineering labels remain in the [capability roadmap](ROADMAP.md).
## Open questions

- Does the reference-role effect persist across multiple independently frozen fixture triplets under one protocol?
- How should composable transformation routes preserve identity, historical evidence, material behavior, and artifact state without duplicate prompt libraries?
- Which first-party cases can safely become stronger gallery and regression evidence?

## Canonical references

[Master strategy](AIPF_MASTER_STRATEGY.md) · [Product architecture](AIPF_PRODUCT_ARCHITECTURE.md) · [Development roadmap](AIPF_DEVELOPMENT_ROADMAP.md) · [V3.4 product release notes](RELEASE_NOTES_V3.4.md) · [V3.4 architecture freeze](V3.4_ARCHITECTURE_FREEZE.md) · [V3.4 implementation evidence](V3.4_IMPLEMENTATION_EVIDENCE.md) · [V3.3 evidence synthesis](V3.3_EVIDENCE_SYNTHESIS.md) · [V3.3 release notes](RELEASE_NOTES_V3.3.md) · [PromptRecipe](PROMPT_RECIPE.md) · [packaging portability](PACKAGING_PORTABILITY.md) · [capability roadmap index](ROADMAP.md) · [decision index](DECISIONS.md) · [research queue](RESEARCH_QUEUE.md) · [session handoff](SESSION_HANDOFF.md)
