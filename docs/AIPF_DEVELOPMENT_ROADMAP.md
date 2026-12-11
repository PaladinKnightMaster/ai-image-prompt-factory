# AIPF Development Roadmap

**Authorization:** `AIPF-MASTER-STRATEGY-AND-ECOSYSTEM-CONSOLIDATION-01` (integrated under `AIPF-MASTER-STRATEGY-DOCUMENTATION-INTEGRATION-01`)  
**Related:** [Master strategy](AIPF_MASTER_STRATEGY.md) · [Product architecture](AIPF_PRODUCT_ARCHITECTURE.md) · [Capability roadmap (subordinate engineering index)](ROADMAP.md) · [CCSE strategy](AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md)

This document is the **authoritative** strategic priority list for future work. It does **not** automatically authorize implementation. Live production identities must be re-verified before release claims.

[ROADMAP.md](ROADMAP.md) is a **subordinate** engineering / historical planning index. Where they conflict on authorization or product direction, this document and sealed owner evidence win.

---

## Three connected tracks

### Track A — Creative Intelligence Development

Art-style research · historical/cultural research · artistic methods · garment and textile intelligence · specialist references · creative prompts/recipes · packs and skills.

### Track B — Engine and Compiler Intelligence

Relational visual semantics · occlusion/overlap · reflection relationships · selective divergence · material transitions · historical version retention · compiler-route composability · state-aware material intelligence · selective prompt emission · validation and provenance improvements.

### Track C — Public Creative Product

Public Creative Gallery · Public Prompt Library · Capability Explorer · practical examples · skills · documentation · user experience · product releases.

Tracks remain connected: creative needs justify engine work; engine work enables creative expression; public product makes intelligence accessible.

---

## Completed and verified (high level)

Re-verify before treating as current release claims:

- Product **`3.4.0`** published as GitHub Release tag **`v3.4.0`** (consolidated software: discovery, StylePack foundation, skills, packaging). PyPI/marketplace remain unauthorized.
- Historical **V3.4 Transformation Intelligence** implementation merged earlier; **empirical/scientific closure still pending** and is independent of product publication.
- V3.3 Empirical Lab remains a closed scientific release (`v3.3.0`) with its own evidence boundary.
- PromptRecipe v1.0/v1.1 and packaging portability on `main`.
- Creative recipe library CR-001–CR-025 (CR-008 research-only / not recipe-admitted by design).
- Native StylePack architecture; Fairytale Noir foundation `fairytale_noir_foundation@1.0.0`; FN skill pilot `0.1.2`.
- Gothic EraPack and Heian garment authoring reference (Heian `1.0.0`) integrated.
- Unified capability discovery; general AIPF skill; portable FN skill; skill installation tooling; wheel-packaged skills; independent explicit-entry agent workflow evidence.
- Private creative gallery: 23 accepted cards / 22 rollback epochs (offline; re-verify before cleanup claims).

**Not completed by product 3.4.0:** EXP-019 empirical completion; scientific closure of historical V3.4 Transformation Intelligence; public creative-card publication; CR-026; automatic host skill discovery proof; PyPI publication.

---

## Immediate roadmap (post–product 3.4.0)

1. **Master strategy documentation integration** (this authorization family) — establish durable ecosystem direction against the verified product baseline.
2. **Release automation archive-compatibility repair** — `AIPF-RELEASE-AUTOMATION-ARCHIVE-COMPATIBILITY-REPAIR-01` (**immediate engineering priority after strategy integration; before controlled workspace cleanup**; required before the next product release).
3. **Operational-state reconciliation and controlled workspace cleanup** — `AIPF-OPERATIONAL-RECONCILIATION-AND-CONTROLLED-WORKSPACE-CLEANUP-01` (authorized separately; follows release-automation repair priority).
4. **Provenance repository reconciliation** — `AIPF-PROVENANCE-REPOSITORY-RECONCILIATION-01` (authorized separately; no scientific gate advancement by default).
5. **Creative Knowledge Harvest and private library reconciliation** — `AIPF-CREATIVE-KNOWLEDGE-HARVEST-AND-LIBRARY-RECONCILIATION-01` (strategic inventory/analysis; does not authorize private asset import).
6. **Public Creative Gallery and Prompt Library pilot** — eligibility + architecture plan, then separately authorized publication.
7. **Resume creative research and justified capability development** — after owner next-stage authorization; CR-026 remains deferred unless separately authorized.
8. **Evidence-driven engine and compiler enhancements** — Track B items justified by creative need.
9. **Subsequent product releases** — only after release automation compatibility is repaired and owner authorizes.

Read-only and compatible independent activities may proceed in parallel. Do **not** make every backlog item a prerequisite for creative research. Release-automation repair is intentionally sequenced **ahead of** workspace cleanup so the next product-release path is unblocked before discretionary cleanup work.

### Bounded engineering priority — release automation

| Future operation | Priority |
|---|---|
| `AIPF-RELEASE-AUTOMATION-ARCHIVE-COMPATIBILITY-REPAIR-01` | **Immediate** after master strategy integration; **before** controlled workspace cleanup; required before the next product release |

**Observed (read-only):** tag-triggered GitHub Actions run [48783487601](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/actions/runs/48783487601) failed on `test_sdist_excludes_uninventoried_canary` while `scripts/build_release.py` → `validate_packaged_copy` ran full pytest against a **non-Git** `git archive` extract (`git -C <extract> ls-files` → exit 128 / `fatal: not a git repository`). Diagnostic details for the repair operation are retained in private evidence for `AIPF-MASTER-STRATEGY-DOCUMENTATION-INTEGRATION-01`.

**Distinguish:** successful product integration; successful manually verified GitHub publication; successful published-artifact integrity verification; successful installed-wheel smoke tests; **failed automated release workflow** (draft GitHub Release step did not run). Do not treat the automation failure as an expected harmless side effect without supporting evidence. Do not weaken packaging canary contracts to force a green release workflow. Repair is **not** authorized by this roadmap document alone.
---

## Subsequent priorities

- Fine art and oil painting research
- New aesthetic directions (evidence-driven; not pack spam)
- Historical capability development
- Relational Visual Intelligence (Track B)
- EraPack multi-version retention
- Compiler-route composability
- State-aware material intelligence (separate from held APCC decisions)
- Specialist garment and textile intelligence
- Gallery-to-capability discovery
- Future product releases (after automation repair)

---

## Explicit holds / deferred items

| Item | Status |
|---|---|
| CR-026 | Deferred unless separately authorized |
| Ordinary sequential CR expansion | Suspended pending owner next-stage authorization (CCSE) |
| APCC engineering-benefit promotion | Held per sealed VF-03 closeout |
| PFR | Not authorized by this roadmap |
| EXP-019 gate advancement | Not authorized here |
| Additional StylePacks beyond foundation | Require separate authorization |
| Default creative compiler switch away from 3.2.0 | Require separate authorization |
| PyPI / marketplace publication | Not authorized by product `3.4.0` GitHub publication alone |

---

## Mapping to older ROADMAP.md sections

[ROADMAP.md](ROADMAP.md) remains the engineering capability index (V3.3–V4.0 planning labels). This document is the **master development roadmap** aligning Tracks A/B/C with owner strategy. Where they conflict on authorization, **owner-approved strategy and sealed evidence win** over stale planning prose.
