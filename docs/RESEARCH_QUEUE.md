# Research Queue

Prioritized discovery questions, not promised implementation. **Status: proposed** means no finding is asserted here. Record sources, uncertainty, and a reusable output before any pack or route is promoted. See the [capability roadmap](ROADMAP.md) and [knowledge model](KNOWLEDGE_MODEL.md).

| Priority / item | Question and rationale | Evidence needed / candidate sources | Expected output | Status |
| --- | --- | --- | --- | --- |
| P0 · Composable TransformationPack schema | Which route fields preserve independent identity, era, method, form, and state axes? Prevent duplicate prompt logic. | Existing request/case schemas, [architecture ADR](ADR-0001-v3-architecture.md), representative first-party cases. | Draft schema and composition rules. | Proposed |
| P0 · Identity → artifact abstraction | What identity traits survive a change into a physical object? Bound identity loss. | Existing identity modes, artifact forms, controlled first-party comparisons. | Trait-preservation and failure matrix. | Proposed |
| P0 · Identity → era workflow | How are identity locks reconciled with role, period, and uncertainty? Avoid invented certainty. | Existing era packs, evidence claims, contributor checklist, bounded historical sources. | Workflow and acceptance criteria. | Proposed |
| P0 · Material representation transformation | What visual constraints distinguish a true medium conversion from a surface filter? Preserve fabrication logic. | Existing art-method packs, object/process records, first-party cases. | Material behavior mapping and evaluation criteria. | Proposed |
| P0 · Artifact state modeling | How do creation, use, excavation, conservation, and reconstruction affect output? Avoid generic aging. | Existing artifact states, conservation records, relevant object documentation. | State transitions and test cases. | Proposed |

## P1 - First transformation and art-method candidates

For each candidate, ask which fabrication, visible marks, material behavior, form, and failure tests distinguish it from existing modules. Candidate sources are museum object/conservation records, scholarly catalogues, and process documentation; verify authority and scope before use. Expected output is a source-backed method or transformation proposal with first-party test cases. All are **proposed**.

| Candidate | Specific discovery question | Evidence to seek |
| --- | --- | --- |
| Classical Greek marble bust | How do carving, form, finish, and original-versus-surviving appearance interact? | Bounded object records and conservation studies. |
| Bronze sculpture | Which casting, join, surface, and aging features matter by artifact state? | Process and object/conservation records. |
| Dunhuang/mineral-pigment mural | How should bounded site/period and pigment/ground evidence constrain a mural route? | Cave/period-specific catalogues and conservation research. |
| Edo woodblock print | Which block/printing constraints distinguish a print from flat illustration? | Print collections and process scholarship. |
| Blue-and-white ceramic | How do vessel geometry, cobalt application, glaze, and firing affect visible output? | Ceramic object and production records. |
| Chinese ink painting | Which support, brush, ink, and composition choices require separate controls? | Collection catalogues and technique scholarship. |
| Watercolor | Which paper, pigment, wash, and edge behaviors need explicit evaluation? | Material/process references and first-party tests. |
| Embroidery/textile | How do stitch, ground, thread, and construction affect form? | Textile object records and conservation studies. |
| Paper-cut/layered paper | What distinguishes cut silhouettes, stacked layers, and their physical shadows? | Process records and documented objects. |
| Manuscript miniature | Which page, pigment, border, and scale constraints matter in a bounded tradition? | Manuscript catalogues and conservation research. |

## P2 - Era knowledge expansion

Each item asks where current pack boundaries are too broad. Candidate sources are bounded collections, primary records where available, and current scholarship; expected output is scoped claims with source IDs, uncertainty, compatibility examples, and regression cases. All are **proposed**.

| Candidate | Research question |
| --- | --- |
| China deep packs | Which period, region, social-role, and artifact distinctions deserve separate packs? |
| Edo/Heian refinement | Where do existing period/genre boundaries need narrower evidence? |
| Mediterranean expansion | Which site, period, and medium distinctions can be supported without a generic classical blend? |
| Later Persia/India/Europe/Africa/Americas | Which bounded traditions have adequate source coverage for an initial pack? |

## Future architecture backlog (not active implementation)

| Candidate | Missing functionality and implications | Status |
| --- | --- | --- |
| AIPF EraPack Multi-Version Retention | EraPack registry maps `id → single path` with no `id@version` resolver (unlike StylePacks). Enhancing an existing pack in place replaces the only loadable document, so prior pack bytes/`@x.y.z` identities are not independently selectable. Implications to assess later: versioned registry entries; exact historical definition resolution; unversioned reference policy; provenance reproducibility; packaging multiple versions; backward-compatible historical capability evolution. Observed in Heian garment enhancement correction: production `heian@1.0.0` must remain the native runtime definition until such retention exists. | Backlog only — not authorized for implementation here |

For an active item, capture: **question; rationale; evidence needed; candidate sources; expected output; status**. Promotion requires review under [contributor guidance](CONTRIBUTING_MODULES.md) and [empirical/knowledge decisions](DECISIONS.md).
