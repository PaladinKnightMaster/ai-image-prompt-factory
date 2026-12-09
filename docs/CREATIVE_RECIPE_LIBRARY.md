# Creative Recipe Library (PR-CR-001)

Engineering documentation for the worktree PromptRecipe collection under
`recipes/`. This track delivers original, versioned creative recipes on top of
existing V3.4 PromptRecipe v1.0/v1.1 infrastructure. It is **not** a product
release, empirical result, gallery publication, or PyPI change.

## Locate and validate CR-001

| Field | Value |
| --- | --- |
| Path | `recipes/cr-001-material-driven-fashion-editorial/1.0.0.json` |
| `recipe_id` | `cr-001-material-driven-fashion-editorial` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |

```bash
aipf recipe validate recipes/cr-001-material-driven-fashion-editorial/1.0.0.json
aipf recipe compile recipes/cr-001-material-driven-fashion-editorial/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

## Versioning

- Folder name equals `recipe_id`.
- File stem equals `recipe_version` (`MAJOR.MINOR.PATCH`).
- Published revisions are intended to be **immutable**. Do not edit a released
  file in place; add a new version file instead.
- Compile receipts expose `recipe_sha256`, `semantic_spec_sha256`, and
  `prompt_sha256` for change detection (see [PROMPT_RECIPE.md](PROMPT_RECIPE.md)).
- Tests reject duplicate `(recipe_id, recipe_version)` pairs in `recipes/`.

## What is static in CR-001

These elements are authored into the baseline `semantic_spec` and are **not**
v1.1 variables:

- Living editorial request and locks
- Route `new_generation`
- Identity `identity_unlocked`; body mode `presentation_only`
- Empty historical packs; `art.method` / form / state all `null`
- Garment construction, silhouette, fabric drape, and material response
- Hair (sleek low chignon) and makeup (editorial polished with skin texture)
- Pose / weight / hand logic
- Foreground / midground / background atmosphere
- Micro-story

## Supported variations (v1.1 allowlist only)

Optional enum variables (at most three; baselines included in choices):

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline three-quarter full-length; low full-length; medium-long bodice focus |
| `light` | `director.light_source` | baseline soft key+fill+rim; narrower key; broader near-frontal soft key |
| `aspect` | `output.aspect_ratio` | `4:5` (baseline), `1:1` |

There is **no** garment, hairstyle, makeup, or material interpolation engine.
Changing those requires a new `recipe_version`.

## Why V2 creative references stay authoring-only

`references/wardrobe/`, `hair/`, `makeup/`, `poses/`, and `environments/` are
curated taxonomies without PromptRecipe/compiler loaders. PR-CR-001 does not add
runtime loaders or pack families. Authors may read them for vocabulary; the
compiler resolves only the embedded `semantic_spec`.

Heian nested-garment authoring: see
[`references/wardrobe/heian_court_garment_layering.json`](../references/wardrobe/heian_court_garment_layering.json)
and the wardrobe index [`references/wardrobe/README.md`](../references/wardrobe/README.md).
These complement native EraPack `heian@1.0.0`; they are not automatic runtime emission.

## Why PromptPack / StylePack / templates are absent

PromptRecipe deliberately excludes PromptCollection / PromptPack / marketplace
and free-form templating ([PROMPT_RECIPE.md](PROMPT_RECIPE.md) boundaries).
StylePack and ArtifactPack are not defined for this PR. Creative reuse is the
versioned recipe file plus the closed v1.1 override allowlist.

## Why no gallery image is attached

PR-CR-001 is recipe-library only. Authentic gallery publication, raster policy
reconciliation, and recipe-to-generation provenance binding are reserved for
later authorized PRs (PR-CR-002 / PR-CR-003). Status enums alone do not prove
publication rights or generation authenticity.

## Locate and validate CR-002

| Field | Value |
| --- | --- |
| Path | `recipes/cr-002-song-corridor-editorial/1.0.0.json` |
| `recipe_id` | `cr-002-song-corridor-editorial` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |

Research brief, sources, and EraPack limitations:
[CR_002_SONG_CORRIDOR_EDITORIAL.md](CR_002_SONG_CORRIDOR_EDITORIAL.md).

```bash
aipf recipe validate recipes/cr-002-song-corridor-editorial/1.0.0.json
aipf recipe compile recipes/cr-002-song-corridor-editorial/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-002

- Living photographic editorial request and locks (adult subject; no fantasy
  xianxia; no Tang/Qing default styling; historically informed, not reconstruction)
- Route `new_generation`
- Identity `identity_unlocked`; body mode `presentation_only`
- EraPack `song` only; `art.method` / form / state all `null`
- Beizi + ruqun layering, restrained hair, timber corridor staging, daylight
- Pose / weight / hand logic, spatial depth, micro-story

### Supported variations (CR-002)

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline corridor-axis full-length; low full-length; medium-long beizi focus |
| `light` | `director.light_source` | baseline soft courtyard daylight; narrower side shaft; broader overcast |
| `aspect` | `output.aspect_ratio` | `4:5` (baseline), `1:1` |

## Locate and validate CR-003

| Field | Value |
| --- | --- |
| Path | `recipes/cr-003-refraction-ledger/1.0.0.json` |
| `recipe_id` | `cr-003-refraction-ledger` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |

Research brief, photographic principles, and acceptance criteria:
[CR_003_REFRACTION_LEDGER.md](CR_003_REFRACTION_LEDGER.md).

```bash
aipf recipe validate recipes/cr-003-refraction-ledger/1.0.0.json
aipf recipe compile recipes/cr-003-refraction-ledger/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-003

- Luxury commercial product still-life request and locks (product only; no humans;
  no logos/lettering; photographic material fidelity)
- Route `new_generation`
- Identity `identity_unlocked`; body mode `presentation_only`
- Empty historical packs; `art.method` / form / state all `null`
- Faceted transparent glass flacon, brushed-metal cap, honed limestone plinth
- Studio depth, material response, micro-story

### Supported variations (CR-003)

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline eye-level three-quarter hero; elevated plinth-top; tighter glass/cap crop |
| `light` | `director.light_source` | bright-field flags; dark-field luxury; dual strip + negative fill |
| `aspect` | `output.aspect_ratio` | `4:5` (baseline), `1:1` |

## Locate and validate CR-004

| Field | Value |
| --- | --- |
| Path | `recipes/cr-004-marble-afterimage/1.0.0.json` |
| `recipe_id` | `cr-004-marble-afterimage` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `artifact_transform` |

Research brief, source SHA, and attachment limits:
[CR_004_MARBLE_AFTERIMAGE.md](CR_004_MARBLE_AFTERIMAGE.md).

```bash
aipf recipe validate recipes/cr-004-marble-afterimage/1.0.0.json
aipf recipe compile recipes/cr-004-marble-afterimage/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-004

- Source-backed marble sculpture transformation request and locks
- Route `artifact_transform` with `portrait_to_volumetric_sculpture`
- ArtMethod `marble_sculpture`; form `free_standing_statue`; state `newly_created`
- Empty EraPack list (no Classical Greek reconstruction claim)
- Symbolic reference `cr001-c0-l0-4x5-source` (identity/pose/outfit/hairstyle)
- Identity `recognizable_identity`; body `artistic_stylization`
- Aspect fixed at `4:5`

### Supported variations (CR-004)

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline full-statue gallery hero; elevated plinth-top; medium-long drapery emphasis |

## Locate and validate CR-005

| Field | Value |
| --- | --- |
| Path | `recipes/cr-005-silk-on-plaster/1.0.0.json` |
| `recipe_id` | `cr-005-silk-on-plaster` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `artifact_transform` |

Research brief, source SHA, mural constraints, and attachment limits:
[CR_005_SILK_ON_PLASTER.md](CR_005_SILK_ON_PLASTER.md).

```bash
aipf recipe validate recipes/cr-005-silk-on-plaster/1.0.0.json
aipf recipe compile recipes/cr-005-silk-on-plaster/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-005

- Source-backed mineral-pigment architectural mural transformation request and locks
- Route `artifact_transform` with `portrait_to_architectural_mural`
- ArtMethod `mineral_pigment_mural`; form `wall_surface`; state `newly_created`
- Empty EraPack list (no excavated Song / Dunhuang reconstruction claim)
- Symbolic reference `cr002-c0-l0-4x5-source` (identity/pose/outfit/hairstyle)
- Identity `recognizable_identity`; body `artistic_stylization`
- Aspect fixed at `4:5`

### Supported variations (CR-005)

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline three-quarter mural+floor; oblique corner/ceiling continuity; medium-long pigment-drapery emphasis |

## Locate and validate CR-006

| Field | Value |
| --- | --- |
| Path | `recipes/cr-006-held-light/1.0.0.json` |
| `recipe_id` | `cr-006-held-light` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |

Research brief, dual source SHAs, role architecture, and two-image attachment limits:
[CR_006_HELD_LIGHT.md](CR_006_HELD_LIGHT.md).

```bash
aipf recipe validate recipes/cr-006-held-light/1.0.0.json
aipf recipe compile recipes/cr-006-held-light/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-006

- Two-reference luxury fragrance campaign request and locks
- Route `new_generation` (new photographic campaign scene; not medium transform)
- Empty EraPack list; `art.method` / form / state all `null`
- Symbolic reference A `cr001-c0-l0-4x5-source` (`identity`, `outfit`, `hairstyle`)
- Symbolic reference B `cr003-c0-l0-4x5-source` (`artifact` only; no environment/plinth)
- Identity `recognizable_identity`; body `presentation_only` with pose adaptation for grip
- Aspect fixed at `4:5`

### Supported variations (CR-006)

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline three-quarter campaign; closer mid-length face+flacon; slightly low vertical gown with mid-torso flacon |

## Locate and validate CR-007

| Field | Value |
| --- | --- |
| Path | `recipes/cr-007-porcelain-echo/1.0.0.json` |
| `recipe_id` | `cr-007-porcelain-echo` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `artifact_transform` |

Research brief, source SHA, ceramic constraints, and attachment limits:
[CR_007_PORCELAIN_ECHO.md](CR_007_PORCELAIN_ECHO.md).

```bash
aipf recipe validate recipes/cr-007-porcelain-echo/1.0.0.json
aipf recipe compile recipes/cr-007-porcelain-echo/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-007

- Source-backed porcelain decorated-artifact transformation request and locks
- Route `artifact_transform` with `portrait_to_decorated_artifact`
- ArtMethod `blue_white_ceramic`; form `vase`; state `newly_created`
- Selected concept `ceramic.porcelain_body`; empty EraPack list (no Song authenticity / Ming court copy claim)
- Symbolic reference `cr002-c0-l0-4x5-source` (identity/pose/outfit/hairstyle)
- Identity `recognizable_identity`; body `artistic_stylization`
- Aspect fixed at `4:5`

### Supported variations (CR-007)

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline eye-level three-quarter vessel hero; slightly elevated shoulder-to-belly curvature wrap |

## CR-008 status (blocked)

| Field | Value |
| --- | --- |
| Proposed `recipe_id` | `cr-008-golden-fault` |
| Proposed version | `1.0.0` |
| Working title | Golden Fault — Localized Porcelain Repair |
| Feasibility | **BLOCKED — LOCAL EDIT CAPABILITY GAP** |
| Recipe path | *not implemented* |

CR-008 requires source-conditioned **localized** editing of the verified CR-007
vase (one gold-lacquer repair on the upper-right shoulder) with a credible
outside-region preservation contract. The installed stack supports whole-image
reference transforms and whole-image API `edit` without mask/ROI transport; it
does not support enforceable local edit semantics. No substitute
`artifact_transform` / `new_generation` recipe was authored.

Research brief, capability matrix, material citations, deferred edit
specification, and comparison plan:
[CR_008_GOLDEN_FAULT.md](CR_008_GOLDEN_FAULT.md).

CR-008 remains research-only and **implementation blocked**. It is not a
completed generated recipe and does not add a gallery card.

## Locate and validate CR-009

| Field | Value |
| --- | --- |
| Path | `recipes/cr-009-golden-seam/1.0.0.json` |
| `recipe_id` | `cr-009-golden-seam` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `reference_transform` |

Whole-image revision (not localized edit) of verified CR-007 porcelain:
[CR_009_GOLDEN_SEAM.md](CR_009_GOLDEN_SEAM.md). Does **not** resolve CR-008.

```bash
aipf recipe validate recipes/cr-009-golden-seam/1.0.0.json
aipf recipe compile recipes/cr-009-golden-seam/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-009

- Source-conditioned whole-image revision request and locks
- Route `reference_transform` (no TransformationPack; not `artifact_transform`)
- `art.method` / form / state all `null` (photographic revision, not medium remake)
- Symbolic reference `cr007-c0-4x5-source` (identity/artifact/environment/layout/palette)
- Identity `recognizable_identity`; body `preserve`
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline camera)
- Explicit non-claims: no mask/ROI, no pixel-exact outside-region preservation

### Supported variations (CR-009)

None in `1.0.0` — single baseline framing only.

## Locate and validate CR-010

| Field | Value |
| --- | --- |
| Path | `recipes/cr-010-the-second-angle/1.0.0.json` |
| `recipe_id` | `cr-010-the-second-angle` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `reference_transform` |

Source-conditioned product viewpoint transfer of verified CR-003 perfume:
[CR_010_THE_SECOND_ANGLE.md](CR_010_THE_SECOND_ANGLE.md). Descriptive camera
only; no numeric yaw field; no 3D-reconstruction claim; does **not** reopen
CR-008.

```bash
aipf recipe validate recipes/cr-010-the-second-angle/1.0.0.json
aipf recipe compile recipes/cr-010-the-second-angle/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-010

- Source-conditioned product viewpoint-transfer request and locks
- Route `reference_transform` (no TransformationPack; not `new_generation`)
- `art.method` / form / state all `null`
- Symbolic reference `cr003-c0-l0-4x5-source` (`artifact` / `environment` / `palette`; no `layout` / `pose` / `identity`)
- Identity `identity_unlocked`; body `presentation_only` with required camera-presentation change
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline camera)
- Explicit non-claims: no numeric camera yaw, no exact 3D reconstruction

### Supported variations (CR-010)

None in `1.0.0` — single baseline three-quarter viewpoint instruction only.

## Locate and validate CR-011

| Field | Value |
| --- | --- |
| Path | `recipes/cr-011-era-reframing/1.0.0.json` |
| `recipe_id` | `cr-011-era-reframing` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `reference_transform` |
| Status | Implemented recipe; generated; owner-accepted; privately gallery-promoted as the tenth card in the accepted ten-card private gallery (`CR-GATE-017`) |

Source-conditioned Tang era reframing of verified CR-001 fashion subject:
[CR_011_ERA_REFRAMING.md](CR_011_ERA_REFRAMING.md). Historically informed (not
reconstruction); no TransformationPack; does **not** reopen CR-008.

```bash
aipf recipe validate recipes/cr-011-era-reframing/1.0.0.json
aipf recipe compile recipes/cr-011-era-reframing/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-011

- Source-conditioned photographic era-reframing request and locks
- Route `reference_transform` (no TransformationPack; not `new_generation`)
- EraPack `tang`; strictness `historically_informed`
- `art.method` / form / state all `null`
- Symbolic reference `cr001-c0-l0-4x5-source` (`identity` / `pose` / `layout`; no `outfit` / `hairstyle` / `environment` / `palette`)
- Identity `recognizable_identity`; body `preserve` with required garment change
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no pixel-exact identity, no masked local edit, no dated reconstruction

### Supported variations (CR-011)

None in `1.0.0` — single baseline Tang court-leisure reframing only.

## Locate and validate CR-012

| Field | Value |
| --- | --- |
| Path | `recipes/cr-012-keyblock-echo/1.0.0.json` |
| `recipe_id` | `cr-012-keyblock-echo` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `artifact_transform` |
| Status | Implemented recipe; generated; owner-accepted; privately gallery-promoted as the eleventh card in the accepted eleven-card private gallery (`CR-GATE-017`) |

Source-backed V3.4 relief-print transformation of verified CR-001 fashion
subject into a Japanese woodblock-inspired print sheet:
[CR_012_KEYBLOCK_ECHO.md](CR_012_KEYBLOCK_ECHO.md). Uses installed
`portrait_to_relief_print` + `japanese_woodblock_print` + `print_sheet`; no
EraPack; does **not** reopen CR-008.

```bash
aipf recipe validate recipes/cr-012-keyblock-echo/1.0.0.json
aipf recipe compile recipes/cr-012-keyblock-echo/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-012

- Source-backed relief-print request and locks
- Route `artifact_transform` with TransformationPack `portrait_to_relief_print`
- ArtMethod `japanese_woodblock_print`; form `print_sheet`; state `newly_created`
- Empty EraPack list; no Edo authenticity claim
- Symbolic reference `cr001-c0-l0-4x5-source` (`identity` / `pose` / `outfit` / `hairstyle`)
- Identity `recognizable_identity`; body `artistic_stylization` for medium translation
- Aspect fixed at `4:5`; camera-only v1.1 variables
- Explicit non-claims: no authenticated Edo production, no anime/ink-wash substitution

### Supported variations (CR-012)

| Variable key | Target | Choices |
| --- | --- | --- |
| `camera` | `director.camera` | baseline full-figure sheet; elevated sheet-table; medium-long contour/color emphasis |

## Locate and validate CR-013

| Field | Value |
| --- | --- |
| Path | `recipes/cr-013-silkline-portrait/1.0.0.json` |
| `recipe_id` | `cr-013-silkline-portrait` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `art_style_transform` |
| Status | Implemented recipe; generated; owner-accepted; privately gallery-promoted as the twelfth card in the accepted twelve-card private gallery (`CR-GATE-017`) |

Source-conditioned gongbi-inspired meticulous figure painting of verified CR-001
fashion subject on an album-leaf support:
[CR_013_SILKLINE_PORTRAIT.md](CR_013_SILKLINE_PORTRAIT.md). Uses installed
`art_style_transform` + `gongbi_painting` + `album_leaf`; no TransformationPack;
no EraPack; does **not** reopen CR-008 or CR-012.

```bash
aipf recipe validate recipes/cr-013-silkline-portrait/1.0.0.json
aipf recipe compile recipes/cr-013-silkline-portrait/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-013

- Source-conditioned gongbi painting request and locks
- Route `art_style_transform` (no TransformationPack; not `artifact_transform`)
- ArtMethod `gongbi_painting`; form `album_leaf`; state `newly_created`
- Empty EraPack list; no dynasty or named-artist authenticity claim
- Symbolic reference `cr001-c0-l0-4x5-source` (`identity` / `pose` / `outfit` / `hairstyle`)
- Identity `recognizable_identity`; body `artistic_stylization` for medium translation
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no woodblock/relief-print process, no ink-wash/anime substitution, no historical costume replacement, no generation in this PR

### Supported variations (CR-013)

None in `1.0.0` — single baseline full-figure album-leaf gongbi framing only.

## Locate and validate CR-014

| Field | Value |
| --- | --- |
| Path | `recipes/cr-014-inkflow-figure/1.0.0.json` |
| `recipe_id` | `cr-014-inkflow-figure` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `art_style_transform` |
| Status | Implemented recipe; generated; owner-accepted; privately gallery-promoted as the thirteenth card in CR-GATE-017 |

Source-conditioned expressive Chinese ink figure painting of verified CR-001
fashion subject on an absorbent album-leaf support:
[CR_014_INKFLOW_FIGURE.md](CR_014_INKFLOW_FIGURE.md). Uses installed
`art_style_transform` + `chinese_ink_painting` + `album_leaf`; no TransformationPack;
no EraPack; does **not** reopen CR-008, CR-012, or CR-013.

```bash
aipf recipe validate recipes/cr-014-inkflow-figure/1.0.0.json
aipf recipe compile recipes/cr-014-inkflow-figure/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-014

- Source-conditioned expressive ink painting request and locks
- Route `art_style_transform` (no TransformationPack; not `artifact_transform`)
- ArtMethod `chinese_ink_painting`; form `album_leaf`; state `newly_created`
- Empty EraPack list; no dynasty or named-artist authenticity claim
- Symbolic reference `cr001-c0-l0-4x5-source` (`identity` / `pose` / `outfit` / `hairstyle`)
- Identity `recognizable_identity`; body `artistic_stylization` for medium translation
- Hierarchical preservation: major gown architecture locked; minor folds/seams omittable
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no gongbi fine-line substitution, no woodblock/relief-print process, no fake calligraphy/seals, no historical costume replacement, no generation in this PR

### Supported variations (CR-014)

None in `1.0.0` — single baseline full-figure album-leaf expressive-ink framing only.

## Locate and validate CR-015

| Field | Value |
| --- | --- |
| Path | `recipes/cr-015-cut-space-portrait/1.0.0.json` |
| `recipe_id` | `cr-015-cut-space-portrait` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `art_style_transform` |
| Status | `CR-015 CLOSED — OWNER ACCEPTED — PRIVATE GALLERY VERIFIED`; generated; owner-accepted; privately gallery-promoted as the fourteenth card in the accepted fourteen-card private gallery (`CR-GATE-017`); final owner browser verification passed |

Source-conditioned layered-paper pop-up diorama of verified CR-001 fashion
subject:
[CR_015_CUT_SPACE_PORTRAIT.md](CR_015_CUT_SPACE_PORTRAIT.md). Uses installed
`art_style_transform` + `paper_cut_layered` + `popup_diorama`; no TransformationPack;
no EraPack; does **not** reopen CR-008, CR-012, CR-013, or CR-014. Private image
assets and gallery bytes remain outside Git.

```bash
aipf recipe validate recipes/cr-015-cut-space-portrait/1.0.0.json
aipf recipe compile recipes/cr-015-cut-space-portrait/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-015

- Source-conditioned layered-paper construction request and locks
- Route `art_style_transform` (no TransformationPack; not `artifact_transform`)
- ArtMethod `paper_cut_layered`; form `popup_diorama`; state `newly_created`
- Empty EraPack list; no handmade/museum/dynasty authenticity claim
- Symbolic reference `cr001-c0-l0-4x5-source` (`identity` / `pose` / `outfit` / `hairstyle`)
- Identity `recognizable_identity`; body `artistic_stylization` for medium translation
- Hierarchical preservation: major face/pose/gown/hairstyle architecture locked; minor folds/seams/hair strands omittable into supported paper shapes
- Paper topology: bridges/tabs/folds/glued joins, F/M/B layer spacing, construction-caused shadows, structural negative space
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no photo-texture overlay, no CGI plastic, no sculpture/woodblock/gongbi/ink-wash primary substitution, no historical costume replacement; provider telemetry not independently verified; digital simulation with qualified support connectivity (no physical-buildability certification)

### Supported variations (CR-015)

None in `1.0.0` — single baseline full-figure layered-paper pop-up framing only.

## Locate and validate CR-016

| Field | Value |
| --- | --- |
| Path | `recipes/cr-016-ferry-unpainted-water/1.0.0.json` |
| `recipe_id` | `cr-016-ferry-unpainted-water` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Implemented recipe draft; generation / prompt-freeze pending owner review; not gallery-accepted |

Original Southern Song–informed hanging-scroll Chinese ink landscape on silk:
[CR_016_FERRY_UNPAINTED_WATER.md](CR_016_FERRY_UNPAINTED_WATER.md). Uses installed
`new_generation` + EraPack `song` + `chinese_ink_painting` + `scroll`; no
TransformationPack; no reference images; does **not** reopen CR-008 and is not a
CR-001 / CR-014 fashion afterimage.

```bash
aipf recipe validate recipes/cr-016-ferry-unpainted-water/1.0.0.json
aipf recipe compile recipes/cr-016-ferry-unpainted-water/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-016

- Original landscape request and locks (painting as principal image)
- Route `new_generation` (no TransformationPack; no references)
- ArtMethod `chinese_ink_painting`; form `scroll`; state `newly_created`
- EraPack `song` with Southern Song–informed subperiod; `historically_informed`
- Identity `identity_unlocked`; body `artistic_stylization` for ink landscape grammar
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no handscroll panoramic ratio, no mounted-scroll product shot,
  no fake calligraphy/seals/aging, no fashion-portrait focal subject, no generation
  in this delivery

### Supported variations (CR-016)

None in `1.0.0` — single baseline vertical hanging-scroll landscape framing only.

## Locate and validate CR-017

| Field | Value |
| --- | --- |
| Path | `recipes/cr-017-pigment-beneath-plaster/1.0.0.json` |
| `recipe_id` | `cr-017-pigment-beneath-plaster` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Implemented recipe draft; generation / prompt-freeze pending owner review; not gallery-accepted |

Original Tang-informed secular mineral-pigment mural study on prepared plaster:
[CR_017_PIGMENT_BENEATH_THE_PLASTER.md](CR_017_PIGMENT_BENEATH_THE_PLASTER.md). Uses
installed `new_generation` + EraPack `tang` + `mineral_pigment_mural` +
`wall_surface` + `newly_created`; no TransformationPack; no reference images; no
Dunhuang site pack; does **not** reopen CR-008 and is not a CR-005 / CR-011 /
CR-016 afterimage. Engineering recipe description metadata was corrected
pre-merge (authoring-status wording removed); creative `semantic_spec` and
compiled-prompt digests remain those of the authorized private draft.

```bash
aipf recipe validate recipes/cr-017-pigment-beneath-plaster/1.0.0.json
aipf recipe compile recipes/cr-017-pigment-beneath-plaster/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-017

- Original mural request and locks (mural as principal image)
- Route `new_generation` (no TransformationPack; no references)
- ArtMethod `mineral_pigment_mural`; form `wall_surface`; state `newly_created`
- EraPack `tang` with Tang-informed secular attendant scope; `historically_informed`
- Identity `identity_unlocked`; body `artistic_stylization` for wall-painting grammar
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Option C unfinished workshop margin for ground/plaster visibility without fake aging
- Explicit non-claims: no sacred cave program, no false calligraphy/seals, no
  excavated aging theater, no fashion-portrait focal subject, no generation in
  this delivery
- Documented residual limitation: `UNRESOLVED_PACK_LEAKAGE — REQUEST-LEVEL MITIGATION PRESENT`

### Supported variations (CR-017)

None in `1.0.0` — single baseline mural-as-principal-image framing only.

## Locate and validate CR-018

| Field | Value |
| --- | --- |
| Path | `recipes/cr-018-needlelight-vigil/1.0.0.json` |
| `recipe_id` | `cr-018-needlelight-vigil` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered; owner visual acceptance complete; not gallery-admitted |

Original Ming-informed silk embroidery hanging panel on deep indigo woven silk:
[CR_018_NEEDLELIGHT_VIGIL.md](CR_018_NEEDLELIGHT_VIGIL.md). Uses installed
`new_generation` + EraPack `ming` + `embroidery_textile` + `scroll` +
`newly_created`; no TransformationPack; no reference images; legacy emission;
does **not** reopen CR-017 and is not a living-fashion or CR-012/013/014 afterimage.
Filesystem SHA-256 `99139968451374b10bf077c060f360f648d0c1f434d49ca6755e98b0bfc4be19`;
canonical SHA-256 `3a61ad00d31534ea7faa66197024baa228026d3780acf702beb45b94f9f52348`.
Frozen historical generation prompt SHA-256
`29e21eb648e47893ebb70c35b922587cc1a52ecba88cadaf7bddfb3e11774fc6` (7615 UTF-8 bytes;
compiler `3.2.0`). Authoritative accepted image remains in private custody and is
not part of this Git tree. Private gallery promotion remains separately authorized.

```bash
aipf recipe validate recipes/cr-018-needlelight-vigil/1.0.0.json
aipf recipe compile recipes/cr-018-needlelight-vigil/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-018

- Original embroidery-panel request and locks (textile as principal image)
- Route `new_generation` (no TransformationPack; no references)
- ArtMethod `embroidery_textile`; form `scroll`; state `newly_created`
- EraPack `ming` with Ming-informed attendant scope; `historically_informed`
- Identity `identity_unlocked`; body `artistic_stylization` for stitch grammar
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no authenticated Ming museum textile, no photographic living
  model, no glitter metallic substitution, no gallery admission via this registration

### Supported variations (CR-018)

None in `1.0.0` — single baseline embroidery hanging-panel framing only.

## Locate and validate CR-019

| Field | Value |
| --- | --- |
| Path | `recipes/cr-019-threshold-lantern/1.0.0.json` |
| `recipe_id` | `cr-019-threshold-lantern` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered; owner visual acceptance complete; not gallery-admitted; landscape presentation remediation pending |

Original fictional cinematic environmental still (Threshold Lantern / Illuminated
Threshold): [CR_019_THRESHOLD_LANTERN.md](CR_019_THRESHOLD_LANTERN.md). Uses
`new_generation` + `fantasy_hybrid` + empty EraPacks + null ArtMethod/form/state;
no TransformationPack; no reference images; no StylePack; director-led 16:9
landscape environment. Fairytale Noir is author-supplied exploratory aesthetic
direction only — not an installed production StylePack. Filesystem SHA-256
`37f76a69b1517a066a52e40e0566ff517d876ce5fc3d6d54a1322c47f4d21e28`;
canonical SHA-256 `7b5a33e00a04bc3290f2b1dcc549308c08ef81e1b55c419e65592bdd3b019657`.
Frozen historical generation prompt SHA-256
`c56310747ed4dce700684f04ce6d3690944a6b71918a1380970249ee9c73e26b` (4329 UTF-8 bytes;
compiler `3.2.0`). Authoritative accepted image remains in private custody and is
not part of this Git tree. Private gallery promotion and landscape thumbnail
remediation remain separately authorized.

```bash
aipf recipe validate recipes/cr-019-threshold-lantern/1.0.0.json
aipf recipe compile recipes/cr-019-threshold-lantern/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-019

- Original environmental request and locks (environment as principal subject; no human protagonist)
- Route `new_generation` (no TransformationPack; no references; no StylePack)
- Historical strictness `fantasy_hybrid` with empty EraPacks
- ArtMethod / form / state all `null`
- Identity `identity_unlocked`; body `presentation_only` (no figure anatomy)
- Aspect fixed at `16:9`; empty `variables` (single embedded baseline)
- Explicit non-claims: no Fairytale Noir StylePack, no gallery admission via this
  registration, no complete provider execution attestation

### Supported variations (CR-019)

None in `1.0.0` — single baseline landscape environmental framing only.

## Locate and validate CR-020

| Field | Value |
| --- | --- |
| Path | `recipes/cr-020-the-unspoken-reflection/1.0.0.json` |
| `recipe_id` | `cr-020-the-unspoken-reflection` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered; owner visual acceptance complete; not gallery-admitted |

Original contemporary luxury couture fashion editorial (The Unspoken Reflection /
Mirror Reflection): [CR_020_THE_UNSPOKEN_REFLECTION.md](CR_020_THE_UNSPOKEN_REFLECTION.md).
Uses `new_generation` + `fantasy_hybrid` + empty EraPacks + null ArtMethod/form/state;
no TransformationPack; no reference images; no StylePack; director-led 4:5 figurative
portrait with subordinate mirror. Couture Fairytale Noir (FN-05) is author-supplied
exploratory application direction only — not an installed production StylePack.
Filesystem SHA-256
`1d784a1dcd188827415169a7b82c6e501772fbff07dab640f7b907b004f7bae9`;
canonical SHA-256 `a05fdefbc66ffc366e73ee855bc3b5f48d46e32d50f42bdc15e0c573e090b4cc`.
Frozen historical generation prompt SHA-256
`e7dcdafc92bb45a663cbcbe25336eb804b938e06f06f20771e14a5e1eed82047` (6036 UTF-8 bytes;
compiler `3.2.0`). Authoritative accepted image remains in private custody and is
not part of this Git tree. Private gallery promotion remains separately authorized.

```bash
aipf recipe validate recipes/cr-020-the-unspoken-reflection/1.0.0.json
aipf recipe compile recipes/cr-020-the-unspoken-reflection/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-020

- Original figurative couture request and locks (one physical person; subordinate optical mirror reflection)
- Route `new_generation` (no TransformationPack; no references; no StylePack)
- Historical strictness `fantasy_hybrid` with empty EraPacks
- ArtMethod / form / state all `null`
- Identity `identity_unlocked`; body `presentation_only` with couture garment shaping
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no Fairytale Noir StylePack, no gallery admission via this
  registration, no complete provider execution attestation

### Supported variations (CR-020)

None in `1.0.0` — single baseline 4:5 figurative editorial framing only.

## Locate and validate CR-021

| Field | Value |
| --- | --- |
| Path | `recipes/cr-021-stele-of-quiet-offering/1.0.0.json` |
| `recipe_id` | `cr-021-stele-of-quiet-offering` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered; owner visual acceptance complete; not gallery-admitted |

Original historically informed Classical Attic votive relief (Stele of Quiet Offering /
The Solitary Offering): [CR_021_STELE_OF_QUIET_OFFERING.md](CR_021_STELE_OF_QUIET_OFFERING.md).
Uses `new_generation` + EraPack `classical_greek` v1.1.0 + ArtMethod `carved_stone_relief`
v1.0.0 + form `relief` + state `museum_conserved` under `historically_informed` with
legacy ArtMethod emission; no TransformationPack; no reference images; no StylePack;
object-led 4:5 upright relief panel. This is a successful candidate-specific creative
application of existing packs — not archaeological authentication, not a controlled
experiment, and not proof of universal ArtMethod/EraPack reliability. Filesystem
SHA-256 `ebe9e39161c74e06191dec0a1871a7f4f9dfac10bef817537e3386bcf0717a7b`;
canonical SHA-256 `1e412d3e5a0edb0f3035703fe9fb56e18d3f8fa98b339661e2a17c8cce8e01c6`.
Frozen historical generation prompt SHA-256
`5a81af791786ae9e6dacb778d2192ad5978276cefe741932345ce38ce0c3e13a` (8566 UTF-8 bytes;
compiler `3.2.0`). Authoritative accepted image remains in private custody and is
not part of this Git tree. Private gallery promotion remains separately authorized.

```bash
aipf recipe validate recipes/cr-021-stele-of-quiet-offering/1.0.0.json
aipf recipe compile recipes/cr-021-stele-of-quiet-offering/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-021

- Original votive-relief request and locks (relief slab as principal image; continuous backing plane; votive not funerary)
- Route `new_generation` (no TransformationPack; no references; no StylePack)
- EraPack `classical_greek`; ArtMethod `carved_stone_relief`; form `relief`; state `museum_conserved`
- Historical strictness `historically_informed`; legacy ArtMethod emission (not state-aware)
- Identity `identity_unlocked`; body `artistic_stylization` for carved relief grammar
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no archaeological authentication, no gallery admission via this
  registration, no universal pack-effectiveness claim from one candidate

### Supported variations (CR-021)

None in `1.0.0` — single baseline 4:5 upright votive-relief framing only.

## Locate and validate CR-022

| Field | Value |
| --- | --- |
| Path | `recipes/cr-022-the-moth-at-the-veil/1.0.0.json` |
| `recipe_id` | `cr-022-the-moth-at-the-veil` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered; owner visual acceptance complete; not gallery-admitted |

Original intimate fine-art moth-and-veil still (The Moth at the Veil):
[CR_022_THE_MOTH_AT_THE_VEIL.md](CR_022_THE_MOTH_AT_THE_VEIL.md).
Uses `new_generation` + `fantasy_hybrid` + empty EraPacks + null ArtMethod/form/state;
body `presentation_only`; no TransformationPack; no reference images; no StylePack;
exact square `1:1` composition with one solitary clearwing-inspired fictional moth and
a distinct translucent veil. Ethereal Fairytale Noir (FN-04) is author-supplied
exploratory aesthetic emphasis only — not an installed production StylePack and not a
scientifically validated aesthetic family. Filesystem SHA-256
`1c0eeaf0d7c7a6dadeef530d1e97bf2694c9c1e0656316bae5bd890196a551ba`;
canonical SHA-256 `2737361abe135b010a711835f93924653ea9cd297bb71cc87e01a9f2135b6e25`.
Frozen historical generation prompt SHA-256
`b2014038d3d4ca6c2194df1313aa7829724b1b5caeb50677da18d03188155eb3` (5743 UTF-8 bytes;
compiler `3.2.0`). Authoritative accepted image remains in private custody and is
not part of this Git tree. Private gallery promotion remains separately authorized.

```bash
aipf recipe validate recipes/cr-022-the-moth-at-the-veil/1.0.0.json
aipf recipe compile recipes/cr-022-the-moth-at-the-veil/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-022

- Original moth-and-veil request and locks (one solitary fictional moth; distinct veil threshold; no human protagonist)
- Route `new_generation` (no TransformationPack; no references; no StylePack)
- Historical strictness `fantasy_hybrid` with empty EraPacks
- ArtMethod / form / state all `null`
- Identity `identity_unlocked`; body `presentation_only` (moth anatomy only; no human wardrobe)
- Aspect fixed at `1:1`; empty `variables` (single embedded baseline)
- Explicit non-claims: no Fairytale Noir StylePack, no gallery admission via this
  registration, no species reconstruction, no scientific FN-04 validation

### Supported variations (CR-022)

None in `1.0.0` — single baseline exact-square moth-and-veil framing only.


## Locate and validate CR-023

| Field | Value |
| --- | --- |
| Path | `recipes/cr-023-layered-dawn-behind-the-blind/1.0.2.json` |
| `recipe_id` | `cr-023-layered-dawn-behind-the-blind` |
| `recipe_version` | `1.0.2` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered (local commit); owner visual acceptance complete; not gallery-admitted |

Original historically informed Heian court-interior still (Layered Dawn Behind the Blind):
[CR_023_LAYERED_DAWN_BEHIND_THE_BLIND.md](CR_023_LAYERED_DAWN_BEHIND_THE_BLIND.md).
Uses `new_generation` + `historically_informed` + EraPack `heian` + null ArtMethod/form/state;
body `presentation_only`; no TransformationPack; no reference images; no StylePack;
landscape `16:9` composition with nested garment-edge layering revealed through a bamboo
blind. Philosophy: presence revealed through restraint. Aesthetic: chromatic harmony
through layered concealment. Filesystem SHA-256
`59b17411920ae59dafddb20d17f5b9bdeb0d066938ec4976e974297993c1422c`;
canonical SHA-256 `9ed54584cad38568b03f41d7b900bc5c3b14a190cb743f0ba72045304bc79b42`.
Frozen historical generation prompt SHA-256
`c6c2e1fa03ee966cfa71ccf93a6a42aab8445536f855c2cd168ff506b585dcb2` (4960 UTF-8 bytes;
compiler `3.2.0`). Authoritative accepted image remains in private custody and is
not part of this Git tree. Private gallery promotion remains separately authorized.

```bash
aipf recipe validate recipes/cr-023-layered-dawn-behind-the-blind/1.0.2.json
aipf recipe compile recipes/cr-023-layered-dawn-behind-the-blind/1.0.2.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-023

- Original nested garment-edge + bamboo-blind request and locks (textile-led hierarchy; face secondary)
- Route `new_generation` (no TransformationPack; no references; no StylePack)
- EraPack `heian`; ArtMethod / form / state all `null`
- Historical strictness `historically_informed`
- Identity `identity_unlocked`; body `presentation_only`
- Aspect fixed at `16:9`; empty `variables` (single embedded baseline)
- Recovery version `@1.0.2` is the owner-accepted production recipe; `@1.0.0`/`@1.0.1` are not registered as successful production applications
- Explicit non-claims: no documentary historical authentication, no gallery admission via this
  registration, no PFR implementation claim

### Supported variations (CR-023)

None in `1.0.2` — single baseline 16:9 landscape nested-garment / bamboo-blind framing only.


## Locate and validate CR-024

| Field | Value |
| --- | --- |
| Path | `recipes/cr-024-cast-quietude/1.0.0.json` |
| `recipe_id` | `cr-024-cast-quietude` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered (local commit); owner visual acceptance complete; not gallery-admitted |

Original contemporary cast bronze portrait bust (Cast Quietude):
[CR_024_CAST_QUIETUDE.md](CR_024_CAST_QUIETUDE.md).
Uses `new_generation` + ArtMethod `bronze_sculpture` v1.2.0 + form `bust` + state
`newly_created` under legacy ArtMethod emission (compiler `3.2.0`); empty EraPacks;
body `artistic_stylization`; identity `identity_unlocked`; no TransformationPack; no
reference images; no StylePack; no APCC; object-led 4:5 bust framing. Philosophy:
stillness made permanent. Aesthetic: human presence preserved through cast-metal
objecthood. This is a successful candidate-specific creative application of an
existing ArtMethod — not alloy/casting authentication, not a CR-001 transformation,
and not proof of universal ArtMethod reliability. Filesystem SHA-256
`0787d98eeb294dc69f029ce44aa89e1877ab210bf359b98287377cca82683273`;
canonical SHA-256 `349e31918e9ee13189c4a1e00afee55d8d4f5999b89080d6de1af62163dab407`.
Frozen historical generation prompt SHA-256
`329678d07a94f685933b2e37940205a09895efcea5aaef085c450f0af7dd87f9` (5488 UTF-8 bytes;
compiler `3.2.0`). Authoritative accepted image remains in private custody and is
not part of this Git tree. Private gallery promotion remains separately authorized.

```bash
aipf recipe validate recipes/cr-024-cast-quietude/1.0.0.json
aipf recipe compile recipes/cr-024-cast-quietude/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-024

- Original bronze portrait-bust request and locks (sculptural objecthood; continuous metal; intentional finished surface; bust termination/mount)
- Route `new_generation` (no TransformationPack; no references; no StylePack; no APCC)
- ArtMethod `bronze_sculpture`; form `bust`; state `newly_created`; legacy emission
- Historical strictness `historically_informed` with empty EraPacks
- Identity `identity_unlocked`; body `artistic_stylization`
- Aspect fixed at `4:5`; empty `variables` (single embedded baseline)
- Explicit non-claims: no metallurgical authentication, no CR-001 reuse, no gallery admission via this registration, no resolution of legacy aged-patina emission wording, no universal pack-effectiveness claim from one candidate

### Supported variations (CR-024)

None in `1.0.0` — single baseline 4:5 object-led bronze bust framing only.

## Locate and validate CR-025

| Field | Value |
| --- | --- |
| Path | `recipes/cr-025-the-illuminated-silence/1.0.0.json` |
| `recipe_id` | `cr-025-the-illuminated-silence` |
| `recipe_version` | `1.0.0` |
| `recipe_schema_version` | `1.1` |
| Route | `new_generation` |
| Status | Production recipe registered (local commit); owner visual acceptance complete; not gallery-admitted |

Original historically informed Northern French / Parisian Gothic illuminated
parchment folio (The Illuminated Silence):
[CR_025_THE_ILLUMINATED_SILENCE.md](CR_025_THE_ILLUMINATED_SILENCE.md).
Uses `new_generation` + ArtMethod `manuscript_miniature` v1.0.0 + form
`book_page` + state `newly_created` under legacy ArtMethod emission (compiler
`3.2.0`); empty EraPacks with Gothic guidance in request / director / variant;
body `artistic_stylization`; identity `identity_unlocked`; no TransformationPack;
no reference images; no StylePack; no APCC; vertical 2:3 folio framing.
Philosophy: eternity held within the page. Aesthetic: narrative presence through
pigment, gold and sacred miniature space. This is a successful candidate-specific
creative application of an existing ArtMethod — not manuscript/pigment
authentication, not a CR-001 transformation, and not proof of universal ArtMethod
reliability. Execution provenance for registration is owner-attested with
verified frozen-prompt content correspondence; exact historical provider
submission is not independently verified. Filesystem SHA-256
`90b19691b1b48c015fae3b13b0395d2431a49a48475eb75e256fb0f0e84d628f`;
canonical SHA-256 `eccab9ad8f67bded78e3bc14f6ddd0c883f8ac4a289783c34abe0f0bc3c5827b`.
Frozen historical generation prompt SHA-256
`94a69f2fe0322ce79352706ab58e1d7514a848c093118429de09705138754787` (6306 UTF-8
bytes; compiler `3.2.0`). Authoritative accepted image remains in private custody
and is not part of this Git tree. Private gallery promotion remains separately
authorized. Prospective presentation: `frame--contain` (exact 2:3; avoid 4:5 cover
crop).

```bash
aipf recipe validate recipes/cr-025-the-illuminated-silence/1.0.0.json
aipf recipe compile recipes/cr-025-the-illuminated-silence/1.0.0.json --json
python -m pytest -q tests/test_creative_recipe_library.py
```

### What is static in CR-025

- Original illuminated-folio request and locks (manuscript page objecthood; pigment/gold hierarchy; contemplative miniature; no readable text / no simulated writing)
- Route `new_generation` (no TransformationPack; no references; no StylePack; no APCC)
- ArtMethod `manuscript_miniature`; form `book_page`; state `newly_created`; legacy emission
- Historical strictness `historically_informed` with empty EraPacks
- Identity `identity_unlocked`; body `artistic_stylization`
- Aspect fixed at `2:3`; empty `variables` (single embedded baseline)
- Explicit non-claims: no manuscript authentication, no CR-001 reuse, no gallery admission via this registration, no resolution of empty-EraPack / text-hierarchy residuals, no independently instrumented historical submission proof, no universal pack-effectiveness claim from one candidate

### Supported variations (CR-025)

None in `1.0.0` — single baseline 2:3 vertical illuminated folio framing only.


## Packaging note

`recipes/` is a **worktree** library. It is not added to
`aipf_packaging/resource_inventory.json` in this PR.

## Provenance (generation binding track)

Recipe→generation binding, private staging, and evidence limits are documented
in [CREATIVE_RECIPE_PROVENANCE.md](CREATIVE_RECIPE_PROVENANCE.md). Use
`scripts/creative_recipe_generation.py prepare|verify` for offline bundles.
Live image generation and gallery publication remain separately authorized.
