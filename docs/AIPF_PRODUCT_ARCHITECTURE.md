# AIPF Product Architecture

**Authorization:** `AIPF-MASTER-STRATEGY-AND-ECOSYSTEM-CONSOLIDATION-01` (integrated under `AIPF-MASTER-STRATEGY-DOCUMENTATION-INTEGRATION-01`)  
**Baseline:** Verified published product `3.4.0` (`v3.4.0` on approved release commit).  
**Related:** [Master strategy](AIPF_MASTER_STRATEGY.md) · [CCSE strategy](AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md) · [Capability discovery](CREATIVE_CAPABILITY_DISCOVERY.md) · [StylePacks](STYLEPACKS.md) · [V3.4 architecture freeze](V3.4_ARCHITECTURE_FREEZE.md) · [Release notes](RELEASE_NOTES_V3.4.md)

This document distinguishes **implemented** architecture from **proposed** future architecture. Do not treat planned gallery features, semantic discovery, or automatic skill activation as already shipped.

### Agentic workflow responsibilities (actual)

AIPF remains a hybrid architecture. These responsibilities describe **how existing components are used**, not a new architectural layer.

| Responsibility | Actual component | Default use |
|---|---|---|
| Primary agentic skill entry | General skill `skills/ai-image-prompt-factory/`; root `SKILL.md` in-checkout | Explicit skill entry; host auto-discovery **not verified** |
| Conditional creative knowledge retrieval | Knowledge library, Era/Art/wardrobe/authoring references | Load only when the brief needs the knowledge |
| Optional capability discovery | `aipf capabilities`, discovery docs | Use when packs, guides, or recipes may apply; **not mandatory merely because the engine is installed** |
| Optional structured compiler-assisted authoring | SemanticSpec, PromptRecipe, compiler, validation | Use when recipes, native pack composition, validated transformation, or reproducibility are materially useful |
| Advisory classifier | `aipf classify` | Lightweight suggestion only. Compilation does **not** invoke it. Must not override agent-understood intent or explicit user instructions |
| Repository-only route validation metadata | `references/routes/loads_map.json` | Consumed by `scripts/validate_repo.py`; not packaged; not a runtime dependency |
| Optional provider execution | Adapter / executor | Only when generation is explicitly requested; live execution remains unverified |
| Research, provenance, public distribution | EXP/Lab, private custody, Pages gallery | Separate from ordinary authoring |

Direct authoring and structured authoring coexist. Prefer the smallest sufficient workflow. Native capabilities, structured recipes, and portable skills are preserved.

### Product release vs scientific / engineering milestones

| Identity | Meaning | Status |
|---|---|---|
| **Product `3.4.0` / tag `v3.4.0`** | Published consolidated software release (discovery, StylePack, skills, packaging) | Published on GitHub Releases; PyPI/marketplace still unauthorized |
| **Historical V3.4 Transformation Intelligence** | Engineering + research milestone (four-family MVP architecture) | Implementation merged earlier; **empirical / scientific closure not established** by product publication |
| **EXP-019** | Independently governed scientific validation | Incomplete; product publication does **not** establish scientific completion |

Incomplete scientific validation does **not** invalidate the independently verified product release. Product publication does **not** rewrite sealed scientific evidence.

---

## Production version contracts (actual)

| Contract | Actual status |
|---|---|
| Stable tagged product release | `v3.4.0` (product `3.4.0`) |
| Package / `__version__` | `3.4.0` |
| Default creative compiler path | `COMPILER_VERSION` **3.2.0** |
| StylePack-selected compiler | **3.7.0** when a StylePack is selected |
| Fairytale Noir skill | Pilot **0.1.3** (current source). Published `v3.4.0` assets shipped **0.1.2**. |
| Native Heian EraPack document | **1.0.0** |
| Transformation path | Implemented (historical V3.4 four-family MVP); empirical validation still pending |
| Discoverable inventory (summary) | Native packs 31 (EraPack 14 · StylePack 1 · ArtMethod 12 · TransformationPack 4); discovery entries 43 (manual refs + shared guidance including photographic direction, commercial visual direction, and pose and gesture + portable skill); inventoried knowledge resources 137; installable skill packages 2 |

Do not conflate native capability families, discovery entries, knowledge-resource inventory counts, and distributable skills. Re-verify with `aipf capabilities --summary` and `aipf_packaging/resource_inventory.json` before release claims.
---

## Ecosystem layers

### A. Creative Research (CR)

**Implemented:** CR-001–CR-025 recipe program; private offline gallery admission under sibling private custody; sealed evaluation packages.  
**Proposed:** Capability-oriented CR classes; resumption of ordinary CR after owner next-stage authorization.  
**Not implemented as automatic:** Public publication of private gallery cards.

### B. Creative Knowledge Library

**Implemented:** Progressive-disclosure knowledge under `src/aipf/_knowledge/` — eras, art-methods, artifacts, transformations, evidence claims/sources, compatibility, visual patterns, lexicon.  
**Proposed:** Deeper fine-art / oil / garment / textile intelligence as evidence justifies.

### C. Prompt and Recipe Library

**Implemented:** PromptRecipe v1.0 / v1.1; `recipes/` creative recipe library (CR-001–CR-025 excluding CR-008 recipe absence by design); deterministic receipts; recipe CLI.  
**Proposed:** Broader public Prompt Library UX on the website (see [Public Gallery and Prompt Library](PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md)).

### D. Native capability families

**Implemented:**

- **EraPack** — bare-id selection; document version metadata present; multi-version retention **not** implemented.
- **StylePack** — zero-or-one; `fairytale_noir_foundation@1.0.0` experimental; `new_generation` only; incompatible with TransformationPack / APCC / `state_aware_v1`.
- **ArtMethod** — including state-aware bronze pilot engineering on production lineage; default creative recipes retain legacy emission unless separately authorized.
- **TransformationPack** — four-family MVP.

**Proposed:** Additional StylePacks, EraPack multi-version retention, further ArtMethod modernization — only with separate authorization.

### E. Engine, validation, and compiler

**Implemented:** Structured request → compatibility/evidence-aware compilation → readable provider prompts; regression/validation (`pytest`, `scripts/validate_repo.py`); path-specific compilers exist in code (`3.4.1` transformations, `3.5.0` APCC, `3.6.0` `state_aware_v1`, `3.7.0` StylePack). Compilation does not call the advisory classifier.  
**Held / not activated by strategy alone:** APCC engineering-benefit promotion; default creative switch away from 3.2.0; unconstrained `state_aware_v1` activation.  
**Proposed (Track B backlog):** relational visual semantics, occlusion/overlap, reflection relationships, selective divergence, material transitions, compiler-route composability, selective prompt emission.

### F. Specialist authoring references

**Implemented:** Manual authoring index (discovery); Heian garment authoring reference (native Heian `1.0.0`); positive-constraint / lighting guidance and Selective Visual Hierarchy under `references/authoring/` (wheel-inventoried).  
**Proposed:** Broader specialist libraries (fashion construction, textile relationships) without indiscriminate new pack creation.
### G. Creative Agent Skills

**Implemented:** Root `SKILL.md` / general installable skill `skills/ai-image-prompt-factory/`; portable Fairytale Noir skill `skills/aipf-fairytale-noir/` (pilot `0.1.3`); `aipf skills` list/status/install/uninstall for project-local `.agents/skills/`; wheel-packaged skill sources under `aipf/_skills` for installer use; independent explicit-entry agent workflow evidence (installation verified).  
**Proposed:** Multi-skill expansion; richer gallery-to-skill discovery.  
**Not implemented / not verified:** Automatic host skill discovery; universal artistic effectiveness; `pip install` auto-registering Cursor skills.
### H. Capability discovery

**Implemented:** `aipf capabilities`, `docs/CREATIVE_CAPABILITY_DISCOVERY.md`, registry-derived inventory, progressive disclosure.  
**Use:** Optional and targeted. Discovery is not required for every ordinary brief.  
**Not implemented:** Fully automatic semantic “best capability” selection as a proven product feature.

### I. Public Creative Gallery and Prompt Library

**Implemented:** GitHub Pages gallery generated from shared case/evidence records via `website/generate_gallery.py` (research/benchmark oriented; many cases without publishable output images). Private creative gallery remains offline.  
**Proposed:** Distinct Creative Gallery / Public Prompt Library / Capability Explorer sections evolving the **existing** website architecture (see dedicated doc).

### J. Scientific experiments and provenance

**Implemented:** Empirical Lab infrastructure; EXP inventory tooling; EXP-019 preregistration and execution infrastructure; remote provenance checkpoint protocol documented in [EXP-019_REMOTE_PROVENANCE.md](EXP-019_REMOTE_PROVENANCE.md).  
**Separate private provenance repository:** `aipf-exp-provenance` (GitHub, private) for EXP-019 remote checkpoint refs — complementary to main repo definitions.  
**Not established:** General scientific superiority claims; EXP-019 empirical completion; scientific closure of historical V3.4 Transformation Intelligence. Product `3.4.0` publication does not close those scientific gates.

### K. Package distribution, product releases, and governance

**Implemented:** Wheel/sdist packaging; knowledge packaging portability; CI; Pages deploy of generated website; GitHub Release `v3.4.0` with manually verified published wheel/sdist identities.  
**Historical limitation:** Automated `release.yml` archive validation failed on the product `3.4.0` tag-triggered run. Published artifact integrity was verified independently of that workflow failure. Archive-compatibility **implementation** was later completed in PR #88 with non-publishing release-build validation. Live tag-triggered publication remains unverified until the next authorized release.  
**Not authorized by product release alone:** PyPI or marketplace publication.  
**Governance:** See [Repository and Asset Governance](REPOSITORY_AND_ASSET_GOVERNANCE.md).
---

## Research-to-capability routing

Use the **smallest justified layer**. Assess existing capabilities before adding architecture.

| Finding type | Typical destination |
|---|---|
| Historical context / social practices | EraPack or historical reference |
| Transferable aesthetic mechanisms | StylePack or creative authoring guidance |
| Painting / printing / sculpture / craft process | ArtMethod |
| Material or object transformation | TransformationPack or existing transformation semantics |
| Garment construction / textile relationships | Specialist references first; pack only if justified |
| Contextual artistic reasoning | Creative skill |
| One useful composition | Prompt / Recipe Library |
| Missing relational / technical representation | Possible engine enhancement |

Do **not** create a StylePack for every attractive visual concept. Example: heroic oil portraiture may separate aesthetic direction, historical context, medium, composition, and lighting as distinct dimensions.

---

## CR vs EXP

| | Creative Research (CR) | Scientific Experiments (EXP) |
|---|---|---|
| Purpose | Artistic exploration, prompt/capability discovery, gallery candidates | Hypotheses, controlled comparisons, mechanism, reproducibility |
| Success meaning | Strong artwork / reusable creative knowledge | Evidence confidence about a claim |
| Bureaucracy | Proportionate; avoid unnecessary experimental process | Formal controls when making comparative or causal claims |

A successful artwork does not automatically demonstrate scientific generalization.  
An engineering regression does not prove artistic effectiveness.  
A scientific mechanism result does not automatically authorize production integration.
