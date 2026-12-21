# Creative Capability Discovery

Unified entry point for discovering, selecting, and using AIPF creative
resources without inventing identifiers or activating every pack.

This document is authoring guidance. Discovery metadata must not be copied into
provider-facing prompts unless it is intentional creative content.

## Progressive disclosure

Discovery is **optional and targeted**. It is not mandatory merely because the engine is installed. If the brief is already clear and no pack, recipe, or specialist guide would add meaningful value, author directly.

When discovery is useful:

1. Read this page (or run `aipf capabilities --summary`, or a targeted `--find`).
2. Identify relevant **families** only: EraPack, StylePack, ArtMethod,
   TransformationPack, portable skill, manual authoring reference, shared CCI/CQA.
3. Select a small set of resources that actually match the brief.
4. Load specialist guidance only when needed (for example Heian garment layering). Consult examples only when they help the task.
5. Author directly, or author a recipe when structured compilation is materially useful.
6. Validate / compile only on the structured path.
7. Classify the output honestly (`AIPF_COMPILED_PROMPT`, `SKILL_AUTHORED_PROMPT`, etc.).

Do **not** load all inventoried knowledge resources for every request. Do **not** dump discovery catalogs into provider-facing prompts.

## Entry points

| Consumer | How discovery starts | How intention is submitted | How capabilities are listed | How a final prompt is obtained |
|---|---|---|---|---|
| Human author | README / this doc / wardrobe indexes | Write recipe JSON or plain brief | `aipf capabilities`, registries, docs | `aipf recipe compile` / `aipf compile` |
| Repository-aware coding agent | `AGENTS.md` + root `SKILL.md` | User brief in chat | `aipf.discovery` / this doc / registries | Same CLI/API compile path |
| Cursor / Agent Skills host | Standard Skills CLI nested-path install, or `aipf skills install`, → `.agents/skills/` entry points | `/ai-image-prompt-factory` or natural brief | Host skill list + `aipf capabilities` when the engine is available | Skill-authored prompt; CLI compile path only when engine available |
| CLI user | `aipf --help` | Spec/recipe file paths | `aipf capabilities`, `aipf stylepacks` | `aipf recipe compile`, `aipf compile` |
| Public Python API | import `aipf.discovery` / `aipf.styles` | In-memory semantic_spec / recipe | `list_creative_capabilities()`, `list_style_packs()` | `compile_result` / recipe helpers |
| Installed wheel user | packaged docs + CLI | Same as CLI/API | Same discovery helpers; knowledge via inventory | Same compile path |
| Portable FN skill consumer | `skills/aipf-fairytale-noir/` (install via `aipf skills install`) | Natural-language FN brief | Skill progressive disclosure + optional Path A | Path A compile or Path B `SKILL_AUTHORED_PROMPT` |
| MCP consumer | **No AIPF MCP server ships in this repository** | N/A | N/A | N/A |

Documentation or packaging presence does **not** prove an agent auto-discovers a
resource. Install host skills per [`AGENT_SKILL_INSTALLATION.md`](AGENT_SKILL_INSTALLATION.md),
then verify named `/` invocation and (separately) contextual automatic invocation.

## Resource classes

| Classification | Meaning | Selection |
|---|---|---|
| `NATIVE_RUNTIME_CAPABILITY` | EraPack / StylePack / ArtMethod / TransformationPack loaded by the compiler when selected | Spec fields (`historical.packs`, `style.packs`, `art.method`, `transformation`) |
| `PORTABLE_CREATIVE_SKILL` | Distributable skill package (Fairytale Noir `0.1.3`) | Client skill install / Path A or B workflow |
| `MANUAL_AUTHORING_REFERENCE` | Authoring JSON/MD that is **not** auto-loaded | Open file; translate into request/director |
| `SHARED_AUTHORING_GUIDANCE` | CCI / CQA conventions | Load when mandatories/prohibitions require it |
| `ILLUSTRATIVE_EXAMPLE` | Examples/recipes for learning | Do not copy private gallery assets |
| `RESEARCH_ONLY` | Deferred or experimental directions | Not production capability activation |

Native inventory on the production baseline used for this milestone:

- EraPacks: 14
- StylePacks: 1
- ArtMethods: 12
- TransformationPacks: 4

## Commands and APIs

```bash
aipf capabilities --summary
aipf capabilities
aipf capabilities --family EraPack
aipf capabilities --find heian
aipf capabilities --heian-garment
aipf stylepacks
```

```python
from aipf.discovery import (
    discovery_summary,
    list_creative_capabilities,
    find_capabilities,
    heian_garment_authoring_path,
)
```

Native StylePack listing remains available via `aipf stylepacks` /
`aipf.styles.list_style_packs()`; the unified catalog includes those rows.

## Capability selection rules

Selection is contextual, not keyword-driven pack activation.

- Historical period/culture → consider EraPack(s). Genre overlays (`wuxia`,
  `xianxia`) are not dynasties. Dunhuang is a site/tradition.
- Aesthetic atmosphere without history → consider StylePack or portable skill;
  do **not** invent EraPacks.
- Medium/artifact centrality → ArtMethod (+ form/state). Do not assume a medium
  merely because something looks “illustrated.”
- Material/garment relationships → may need a **manual authoring reference** in
  addition to an EraPack (Heian garment layering is the concrete example).
- Image transformation → TransformationPack with required art/artifact fields.
- Explicit preservation / negatives → keep as locks, request text, CCI classes;
  do not dilute with decoration.
- Multiple candidates → choose the smallest set that preserves mandatory
  requirements; omit superficially related packs.

### Inappropriate activation examples

- Fairytale Noir / FN StylePack for a modern scene that never asks for that aesthetic.
- Forcing an ArtMethod onto a historical garment research brief that needs EraPack +
  wardrobe reference only.
- Assuming a physical medium for a traditional illustrated look without medium intent.
- Combining native StylePack with TransformationPack / APCC / `state_aware_v1` /
  non-`new_generation` routes.

## Compatibility contracts (actual)

### StylePack

- Cardinality: zero or one.
- Field: `style.packs` (`id` or `id@version`).
- Requires semantic-spec version `3.6` when selected.
- Compiler provenance: `3.7.0` when selected; default path remains `3.2.0` when absent.
- Supported route: `new_generation` only.
- Unsupported (fail closed, not silent drop): TransformationPack, APCC
  `attribute_contract`, `art_method_emission_contract=state_aware_v1`,
  non-`new_generation` routes.
- EraPack + ArtMethod may still be used with StylePack when those StylePack rules allow.

When an unsupported combination is requested: explain the limitation, preserve the
creative objective, and offer a supported workflow (for example portable
authored prompt without claiming native StylePack execution).

### EraPack versions

- Pack documents carry version metadata.
- Registry resolves **bare id only**.
- `id@version` EraPack selection is **not** implemented.
- Compilation receipts do not emit EraPack versions.
- Multi-version retention remains architectural backlog.

## Heian garment discovery path

Representative manual-reference gap (not a new runtime family):

1. Native period: `historical.packs: ["heian"]` → `references/eras/heian.json`
   (`heian@1.0.0` document version; select by bare id).
2. Manual garment intelligence:
   `references/wardrobe/heian_court_garment_layering.json` (`1.1.0`,
   `MANUAL_AUTHORING_REFERENCE — NO_RUNTIME_LOADER`).
3. Index: `references/wardrobe/README.md` and
   `references/discovery/manual_authoring_index.json`.
4. CLI shortcut: `aipf capabilities --heian-garment`.

Humans and agents should not need prior memorization of the filename once they
use the discovery entry points above. Installed-wheel users receive the Heian
wardrobe JSON through the resource inventory; the discovery helpers resolve the
same packaged path.

## Maintenance

- Native IDs must continue to match authoritative registries.
- Manual index entries must keep classifications honest (`runtime_loader: false`
  for authoring references).
- Do not duplicate full pack knowledge into the catalog.
- Prefer deriving native summaries from registries; update the manual index only
  for non-registry resources.
- Packaging: if a discoverable packaged resource is added under allowlisted trees,
  update `aipf_packaging/resource_inventory.json` with canonical LF SHA-256.
  Discovery entries must not advertise paths missing from the corresponding
  installed inventory.   Shared authoring Markdown for lighting, Selective
  Visual Hierarchy, multistage artifact-transform guidance, selective
  character-preservation guidance, photographic direction, commercial visual
  direction, and pose and gesture guidance (plus nephrite notes, historical
  creative-mode notes, and related examples) is inventoried for wheel resolution.

Focused tests: `tests/test_creative_capability_discovery.py`.
