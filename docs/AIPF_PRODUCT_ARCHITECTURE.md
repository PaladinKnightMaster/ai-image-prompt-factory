# AIPF Product Architecture

**Authorization:** `AIPF-MASTER-STRATEGY-AND-ECOSYSTEM-CONSOLIDATION-01`  
**Baseline:** Verified production `main` at documentation preparation (product label still V3.3 / package `3.3.0` until a separately authorized V3.4.0 release integration).  
**Related:** [Master strategy](AIPF_MASTER_STRATEGY.md) · [CCSE strategy](AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md) · [Capability discovery](CREATIVE_CAPABILITY_DISCOVERY.md) · [StylePacks](STYLEPACKS.md) · [V3.4 architecture freeze](V3.4_ARCHITECTURE_FREEZE.md)

This document distinguishes **implemented** architecture from **proposed** future architecture. Do not treat planned gallery features, semantic discovery, or automatic skill activation as already shipped.

---

## Production version contracts (actual)

| Contract | Actual status |
|---|---|
| Stable tagged product release | `v3.3.0` (V3.3 Empirical Lab) |
| Package / `__version__` on production `main` | `3.3.0` |
| Default creative compiler path | `COMPILER_VERSION` **3.2.0** |
| StylePack-selected compiler | **3.7.0** when a StylePack is selected |
| Transformation path | Implemented (V3.4 four-family MVP merged); empirical validation pending |
| Recommended next product label | `3.4.0` prepared on release-readiness branch; **not tagged / not published** |
| Discoverable inventory (summary) | EraPack 14 · StylePack 1 · ArtMethod 12 · TransformationPack 4 · manual/shared authoring refs · portable creative skill 1 |

Exact live counts should be re-verified with `aipf capabilities --summary` before making release claims.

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

**Implemented:** Structured request → compatibility/evidence-aware compilation → readable provider prompts; regression/validation (`pytest`, `scripts/validate_repo.py`); path-specific compilers exist in code (`3.4.1` transformations, `3.5.0` APCC, `3.6.0` `state_aware_v1`, `3.7.0` StylePack).  
**Held / not activated by strategy alone:** APCC engineering-benefit promotion; default creative switch away from 3.2.0; unconstrained `state_aware_v1` activation.  
**Proposed (Track B backlog):** relational visual semantics, occlusion/overlap, reflection relationships, selective divergence, material transitions, compiler-route composability, selective prompt emission.

### F. Specialist authoring references

**Implemented:** Manual authoring index; Heian garment authoring path; positive-constraint / lighting guidance under `references/authoring/`.  
**Proposed:** Broader specialist libraries (fashion construction, textile relationships) without indiscriminate new pack creation.

### G. Creative Agent Skills

**Implemented:** Root `SKILL.md` runtime contract; portable Fairytale Noir skill source `skills/aipf-fairytale-noir/` (pilot `0.1.2`); `aipf skills` install/status/uninstall for project-local `.agents/skills/`.  
**Proposed:** Multi-skill expansion; richer gallery-to-skill discovery.  
**Not implemented:** Automatic skill activation from gallery browsing; `pip install` auto-registering Cursor skills.

### H. Capability discovery

**Implemented:** `aipf capabilities`, `docs/CREATIVE_CAPABILITY_DISCOVERY.md`, registry-derived inventory, progressive disclosure.  
**Not implemented:** Fully automatic semantic “best capability” selection as a proven product feature.

### I. Public Creative Gallery and Prompt Library

**Implemented:** GitHub Pages gallery generated from shared case/evidence records via `website/generate_gallery.py` (research/benchmark oriented; many cases without publishable output images). Private creative gallery remains offline.  
**Proposed:** Distinct Creative Gallery / Public Prompt Library / Capability Explorer sections evolving the **existing** website architecture (see dedicated doc).

### J. Scientific experiments and provenance

**Implemented:** Empirical Lab infrastructure; EXP inventory tooling; EXP-019 preregistration and execution infrastructure; remote provenance checkpoint protocol documented in [EXP-019_REMOTE_PROVENANCE.md](EXP-019_REMOTE_PROVENANCE.md).  
**Separate private provenance repository:** `aipf-exp-provenance` (GitHub, private) for EXP-019 remote checkpoint refs — complementary to main repo definitions.  
**Not established:** General scientific superiority claims; EXP-019 empirical completion / V3.4 scientific release.

### K. Package distribution, product releases, and governance

**Implemented:** Wheel/sdist packaging; knowledge packaging portability; CI; Pages deploy of generated website.  
**Prepared, not finalized:** Consolidated product release readiness for recommended `3.4.0` (local branch only until owner integration).  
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
