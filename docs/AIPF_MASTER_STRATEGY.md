# AIPF Master Product Strategy

**Authorization:** `AIPF-MASTER-STRATEGY-AND-ECOSYSTEM-CONSOLIDATION-01`  
**Status:** Owner-approved durable product direction.  
**Audience:** Agents, maintainers, and future product planning.  
**Related:** [Creative Capability & Skill Strategy (CCSE)](AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md) · [Product architecture](AIPF_PRODUCT_ARCHITECTURE.md) · [Development roadmap](AIPF_DEVELOPMENT_ROADMAP.md) · [Creative research workflow](CREATIVE_RESEARCH_WORKFLOW.md) · [Repository governance](REPOSITORY_AND_ASSET_GOVERNANCE.md)

This document is the durable mission and differentiation record for AI Image Prompt Factory (AIPF). Operational state belongs in [SESSION_HANDOFF.md](SESSION_HANDOFF.md). Sealed evidence packages remain historical facts and must not be rewritten to match later strategy.

---

## Mission

AIPF is a **research-driven creative image intelligence system** that transforms ordinary creative intentions into sophisticated, historically informed, artistically coherent, and provider-ready visual instructions through reusable capabilities, structured engine and compiler functionality, intelligent creative workflows, and accessible agent skills.

## Product direction

AIPF must evolve as an **integrated ecosystem**, not a single artifact type:

| Ecosystem surface | Role |
|---|---|
| Creative Research (CR) | Artistic exploration, capability discovery, gallery candidates |
| Creative Knowledge Library | Era, art-method, material, and cultural knowledge |
| Reusable Prompt / Recipe Library | Versioned, compilable creative recipes |
| Native capability packs | EraPack, StylePack, ArtMethod, TransformationPack families |
| Engine and Compiler | Structured specs → validated provider prompts |
| Specialist authoring intelligence | Manual references and shared authoring guidance |
| Creative Agent Skills | Accessible skill packages for agents and users |
| Public Creative Gallery | Discoverable showcases of resulting intelligence |
| Scientific Research and Provenance | Controlled experiments, evidence confidence |
| Product distribution and governance | Releases, packaging, private/public boundaries |

AIPF must **not** drift into being merely:

- a prompt collection,
- a historical reference library,
- a benchmark repository,
- a compiler-only project, or
- a private image gallery.

## Core differentiation

AIPF is **not** merely a database of collected prompts. It researches, organizes, validates, composes, and distributes reusable creative intelligence.

Do **not** claim that AIPF guarantees superior artistic outputs. Claim quality of process, structure, provenance, and composability — and treat artistic effectiveness as evidence-dependent.

## Primary users

- Creative image-generation users
- Artists and designers
- Prompt authors
- Creative agents
- Developers integrating AIPF tooling
- Artistic and technical researchers

## Development principle

1. **Creative research informs** reusable knowledge and engineering.
2. **Engine development serves** demonstrated creative requirements.
3. **Public creative showcases** make resulting intelligence accessible.

Three complementary tracks must stay connected (see [roadmap](AIPF_DEVELOPMENT_ROADMAP.md)):

- **Track A** — Creative Intelligence Development  
- **Track B** — Engine and Compiler Intelligence  
- **Track C** — Public Creative Product  

Do not allow engine work to proceed indefinitely without creative justification.  
Do not allow creative exploration to become an unstructured accumulation of prompts and images.  
Do not defer all public-facing development until every technical backlog item is resolved.

## Relationship to CCSE

[AIPF-CCSE](AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md) remains the owner-approved strategic program for converting creative research into reusable capabilities, knowledge, and accessible skills. This master strategy **encompasses** CCSE and situates it inside the full ecosystem (gallery, provenance, distribution, governance).

CCSE does not by itself authorize new packs, engine changes, gallery publication, or scientific-protocol changes. Separate owner authorization remains required for implementation gates.

## Document authority (single source per responsibility)

| Responsibility | Authoritative document |
|---|---|
| Durable mission and principles | This file (`AIPF_MASTER_STRATEGY.md`) |
| System responsibilities and maturity (implemented vs proposed) | [Product architecture](AIPF_PRODUCT_ARCHITECTURE.md) |
| Authoritative future priorities | [Development roadmap](AIPF_DEVELOPMENT_ROADMAP.md) |
| Subordinate engineering / historical planning index | [ROADMAP.md](ROADMAP.md) (must not compete with the master roadmap) |
| Verified current project state | [PROJECT_STATE.md](PROJECT_STATE.md) |
| Operational continuity | [SESSION_HANDOFF.md](SESSION_HANDOFF.md) |
| Architectural decisions | [DECISIONS.md](DECISIONS.md) |
| Historical facts / operation identities | Sealed private evidence packages |

Avoid unnecessary duplication of changing versions, counts, and operation identities across durable strategy documents. Stale roadmap entries do not override current owner authorization. Session handoff is never the sole source of long-term strategy.

## Remote-action authorization ladder

Local commit does **not** imply remote push.  
Push does **not** imply PR creation.  
PR does **not** imply merge.  
Merge does **not** independently imply tagging, artifact publication, or unrelated deployment.

Inspect automatic CI/CD side effects before remote actions. Do not interpret authorization for one operation as blanket permission for subsequent operations. See [Repository and Asset Governance](REPOSITORY_AND_ASSET_GOVERNANCE.md).

## Non-goals for this document

This strategy does **not** authorize destructive cleanup, private asset publication, PyPI/marketplace publication, EXP-019 advancement, APCC/PFR execution, CR-026 execution, release-automation repair, or new native capability implementation. Product `3.4.0` publication (when separately authorized and completed) does not by itself authorize those gates.