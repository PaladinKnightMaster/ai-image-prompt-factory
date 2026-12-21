# AI Image Prompt Factory V3.4
[![CI](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/actions/workflows/ci.yml/badge.svg)](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/actions/workflows/ci.yml)
[![GitHub Pages](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/actions/workflows/pages.yml/badge.svg)](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/actions/workflows/pages.yml)
[![Latest Release](https://img.shields.io/github/v/release/PaladinKnightMaster/ai-image-prompt-factory)](https://github.com/PaladinKnightMaster/ai-image-prompt-factory/releases/latest)
[![License](https://img.shields.io/github/license/PaladinKnightMaster/ai-image-prompt-factory)](LICENSE)
[![XERJ Corpus Hub contributor](https://hub.xerj.org/contributors/PaladinKnightMaster/badge.svg)](https://hub.xerj.org/contributors/PaladinKnightMaster)

**[Public gallery and Quick Start →](https://paladinknightmaster.github.io/ai-image-prompt-factory/)**

AIPF is an **agentic creative intelligence factory and reusable image-authoring skill**. It helps develop sophisticated, coherent, research-informed image-generation prompts through artistic knowledge, concept development, style and method intelligence, historical and material understanding, photography and composition, pose and garment expression, and reusable creative mechanisms. Start with [docs/QUICK_START.md](docs/QUICK_START.md). You do not need the compiler or capability taxonomies to begin.

The underlying language model contributes contextual understanding and creative reasoning. AIPF contributes reusable specialist intelligence and appropriate creative workflows. AIPF produces a provider-ready prompt; image generation happens in a separately available tool. Host automatic skill discovery is not verified. Generated-image effectiveness is not established. AIPF is not published on PyPI.

**V3.4** consolidates post-V3.3 creative intelligence on a stable product label: capability discovery, native StylePack foundation, PromptRecipe workflows, and Agent Skills installation (including wheel-packaged skill sources). See [QUICK_START.md](docs/QUICK_START.md) and [RELEASE_NOTES_V3.4.md](docs/RELEASE_NOTES_V3.4.md). Default creative compiler remains `3.2.0`.

**Empirical Lab** remains available as an installable, agentic prompt compiler and controlled visual-research environment combining evidence-backed historical/material reasoning, preregistered prompt experiments, frozen fixtures, reviewer/blind evaluation, execution provenance, replication, transfer testing, and first-party benchmarks.

**Product direction:** AIPF is a research-driven creative image intelligence ecosystem (capabilities, compiler, skills, gallery, and scientific provenance) — see [Master Product Strategy](docs/AIPF_MASTER_STRATEGY.md), [Product Architecture](docs/AIPF_PRODUCT_ARCHITECTURE.md), and [Development Roadmap](docs/AIPF_DEVELOPMENT_ROADMAP.md).

V3.4 (like V3.3) does **not** ship the private 606-image research corpus or private frozen reference images in the public release. It ships public metadata, eligible fixture specifications, result records, provenance-aware tooling, and reconnects to private development assets through configured paths.

## V3.3 in one sentence

> V3.2 built the visual-learning laboratory; V3.3 executes it with preregistration, frozen fixtures, provenance-aware generation, controlled review, replication, external-validity testing, and cross-experiment evidence synthesis.

## Runtime

```text
User Request
→ Task Classifier
→ Explicit Parameter Lock
→ Reference-Image Role Assignment
→ Route Selection
→ Historical/Cultural Context Detection
→ Evidence Retrieval
→ Compatibility Audit
→ Temporal-Cultural Gate
→ Art/Craft/Material Gate
→ Validated VisualPattern Retrieval (opt-in / confidence-gated)
→ Director Gate
→ Conflict Resolver
→ GPT Image 2 Compiler
→ Optional Generation / Editing
→ Visual Evaluation
→ Regression / Experiment Comparison
→ Surgical Revision
→ Optional First-Party Benchmark Promotion
```

## What V3.3 adds
- Empirical research framework with preregistered single-factor experiments and explicit evidence classifications.
- Frozen first-party reference fixtures, transfer archetypes, and immutable reference ordering for controlled tests.
- Reviewer/blind evaluation workflows with precise blindness claims.
- Task commitments, execution receipts, and SHA-256 prompt/reference/output provenance bindings.
- Ceiling/floor safeguards and explicit treatment of saturated benchmarks.
- Replication workflow separating score strength from provenance quality.
- External-validity testing across independently constructed fixture realizations.
- Cross-experiment synthesis in `docs/V3.3_EVIDENCE_SYNTHESIS.md`.
- Credible positive evidence for explicit identity/outfit/pose reference-role assignment, strongest in EXP-017.
- No fixture-invariant claim: EXP-018 remained inconclusive.
- No statistical-significance claim, automatic compiler mutation, pattern-confidence promotion, or golden promotion from V3.3.
- V3.2 corpus intelligence, VisualPattern discipline, evidence-aware compilation, benchmarks, and public/private boundaries remain intact.
## Quick start

First-use path for creative users: [`docs/QUICK_START.md`](docs/QUICK_START.md).

Keep four steps distinct: install the creative skill into the Agent Skills project you will chat in, keep that install project-scoped, optionally install the AIPF engine/CLI, then select or invoke the skill in a supported host.

Skill-only access does not require Python or the compiler. Requires Node.js 22.20.0 or later, subject to the installer version in use. From the project you will chat in:

```bash
npx skills add PaladinKnightMaster/ai-image-prompt-factory/skills/ai-image-prompt-factory -a cursor --copy
```

This installs the public general creative skill only. It does not install the AIPF Python engine, compiler, or specialist skills. Use the nested path above; do not install from the repository-root shorthand. For a commit-pinned install, see [`docs/QUICK_START.md`](docs/QUICK_START.md). Manual fallback: copy `skills/ai-image-prompt-factory/` into that project's `.agents/skills/ai-image-prompt-factory/`, keeping the skill's relative `references/` files.

AIPF is not published on PyPI. Optional engine install from a current source checkout:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# POSIX: source .venv/bin/activate
pip install .
```

If the engine is already installed, `aipf skills install` can also copy packaged skill sources into the current project's `.agents/skills/`. If the intended project is elsewhere, use `--project-root`.

Then open a fresh agent chat in that project and invoke `/ai-image-prompt-factory` if the host supports named skill invocation. Automatic host discovery is not verified. Other hosts are not claimed as verified.

Skill install details: [`docs/AGENT_SKILL_INSTALLATION.md`](docs/AGENT_SKILL_INSTALLATION.md).  
V3.4 release notes: [`docs/RELEASE_NOTES_V3.4.md`](docs/RELEASE_NOTES_V3.4.md).

### Developer and research commands

```bash
pip install -e .[dev]
python scripts/validate_repo.py
aipf capabilities --summary
aipf stylepacks
aipf regress
aipf patterns
aipf experiment-inventory
aipf experiment-plan EXP-001
aipf benchmark-report
aipf prompt-audit path/to/prompt.txt
```

Creative capability discovery and authoring routing:
[`docs/CREATIVE_CAPABILITY_DISCOVERY.md`](docs/CREATIVE_CAPABILITY_DISCOVERY.md).

Compile a case:

```bash
python scripts/factory.py compile cases/golden/04-tang-court-lantern/case.json
```

## Internal corpus workflow

The source images live outside the distributable repository. Point V3.3 at the extracted private corpus or use the ingestion tools:

```bash
export AIPF_CORPUS_PATH=/path/to/internal/image-library
python scripts/ingest_corpus.py /path/to/Image\ Library.zip --output-dir corpus/indexes
python scripts/analyze_corpus.py
python internal-gallery/generate_gallery.py \
  --corpus-root /path/to/extracted/corpus-parent \
  --output /tmp/aipf-internal-gallery \
  --thumbnails
```

Current audited corpus state: 606 images, 587 unique SHA-256 hashes, 19 duplicate extra files, 191 source prompts, 463 exact section-level image/prompt associations, and 143 deliberately unknown associations. Unknown is preferable to a fabricated pairing.

## VisualPattern discipline

A collected source example is an observation, not proof that every phrase in its prompt caused the output. V3.3 retains the sequence:

```text
source example
→ functional decomposition
→ mechanism hypothesis
→ VisualPattern
→ controlled experiment
→ confidence update
→ compiler eligibility
```

Only confidence-gated patterns can be injected by the Director Gate. Most corpus-derived patterns intentionally remain observational or hypothetical until controlled GPT Image 2 tests are run.

## Experiment lab

V3.3 executes the empirical-lab workflow rather than treating experiment plans as evidence. The release includes preregistered experiments, frozen fixtures, review packages, provenance-aware execution, published result metadata, replication, and transfer testing.

The final reference-role evidence arc is deliberately bounded: EXP-014 was inconclusive under ceiling saturation; EXP-016 showed a strong score signal but remained provenance-limited; EXP-017 reproduced the positive effect with locally validated execution binding and is the strongest clean supporting result; EXP-018 tested an independent fixture realization and remained inconclusive. See `docs/V3.3_EVIDENCE_SYNTHESIS.md`.
## Benchmarks

`benchmarks/` separates candidate specifications from future generated/golden outputs. A benchmark becomes golden only after generation metadata, evaluation and human approval exist. The initial 20 candidates cover reference-role isolation, Tang/Dunhuang/Ming+Wuxia/Edo/Greek/Roman cases, several art methods, and Director mechanics.

## Public versus internal galleries

- `internal-gallery/` generates the private research browser for the collected source corpus.
- `website/` generates the public case/benchmark gallery from project-owned case records only.

Repository validation fails if collected raster assets are found in the distributable tree.

## GPT Image execution

Prompt compilation remains independent of provider selection and is the primary operation. Direct API execution (`scripts/generate_api.py`, single-output raster helper) is a credential-free dry run by default:

```bash
python scripts/generate_api.py --prompt-file path/to/prompt.md
```

To execute explicitly against the OpenAI Images API (requires `--execute`, the optional `openai` SDK, and `OPENAI_API_KEY`):

```bash
pip install -e .[api]
export OPENAI_API_KEY=...
python scripts/generate_api.py --prompt-file path/to/prompt.md --execute --metadata-output generation.json
```

The single canonical adapter record is `references/core/gpt_image_2_adapter.json` (also packaged inside installed wheels and loaded via `aipf.resources.load_resource_json` when no explicit `--root` or source checkout is present; filename retained for compatibility):

- **Active models:** `gpt-image-2.6-sunburst` (default for new direct-API requests) and `gpt-image-2.6-flare` (explicitly selectable). No published dated snapshots exist for `gpt-image-2.6-*` as of `2026-12-16`.
- **Deprecated legacy transition models** (announced API shutdown `2027-02-10`): `gpt-image-2` and `gpt-image-2-2026-04-21`. Explicitly requested legacy IDs are preserved without silent substitution (a deprecation warning is emitted to `stderr` and metadata).
- **Rejected / not admitted:** `gpt-image-2.5` aliases and snapshots, retired GPT-Image-1.x IDs, and unknown future IDs fail closed before any network call.
- **Supported raster features:** `generate` (no `--image`) and `edit` (`1..16` readable `--image` files); presets (`auto`, `1024x1024`, `1536x1024`, `1024x1536`) or symmetric custom `WIDTHxHEIGHT` (multiples of `16`, neither edge `> 3840`, aspect ratio `1:3`–`3:1`, `655,360`–`8,294,400` total pixels, never rounded); `quality` (`low`/`medium`/`high`/`auto`, plus `xhigh`/`max` on `2.6` only); optional `complexity` (`low`/`medium`/`high` on `2.6` only); raster `output_format` (`png`/`webp`/`jpeg`); `background` (`transparent`/`opaque`/`auto`; `transparent` rejected with `jpeg`); `output_compression` (`0..100`, only when `output_format` is `jpeg` or `webp`).
- **Unsupported / deferred features:** `svg` and `gif` outputs, markup-guided editing, masks, streaming/partial images, `input_fidelity`, `seed`, automatic model selection/fallback, and multi-output CLI persistence (the CLI persists `data[0]` only; `n` `1..10` is validated in `aipf.model_adapter.normalize_request`).
- **Executor hardening (`2.0.1`):** long-option abbreviation disabled; when `--output` is omitted the CLI selects `aipf-output.png|.jpg|.webp` from the effective format (png default); incompatible explicit extensions fail closed before credentials/network; live OpenAI Python SDK clients use `max_retries=0`; returned bytes are signature-checked (`PNG`/`JPEG`/`WebP` magic only) before `generation_completed=true`; `omitted_parameters` / `explicit_null_parameters` are normalization-presence provenance in generation metadata (not provider-verified identities).

## Knowledge layout

- `references/` — era/site/genre/art and director knowledge.
- `evidence/` — versioned historical/material source claims.
- `compatibility/` — mode-sensitive temporal/cultural decisions.
- `visual-patterns/` — empirical visual-generation mechanism hypotheses and supported patterns.
- `experiments/` — controlled/ablation test definitions and future results.
- `corpus/indexes/` — derived internal-corpus metadata only; no raw source images.
- `benchmarks/` — first-party benchmark candidates/specs/compiled prompts.
- `cases/` + `regression/` — historical golden fixtures and executable regression baselines.
- `internal-gallery/` — private research gallery generator.
- `website/` — public case gallery.

## Project state / development

For the current release boundary and next planned scope, start with [project state](docs/PROJECT_STATE.md), the [Master Development Roadmap](docs/AIPF_DEVELOPMENT_ROADMAP.md), and the subordinate [capability roadmap index](docs/ROADMAP.md). Durable mission: [Master Product Strategy](docs/AIPF_MASTER_STRATEGY.md). Nested creative-capability direction: [Creative Capability & Skill Strategy](docs/AIPF_CREATIVE_CAPABILITY_AND_SKILL_STRATEGY.md) (AIPF-CCSE). The first creative-skill pilot lives at [skills/aipf-fairytale-noir](skills/aipf-fairytale-noir/README.md) (Fairytale Noir `0.1.3`; optional native StylePack `fairytale_noir_foundation@1.0.0`). Contributors and agents should follow the [repository operating contract](AGENTS.md).

## Scope boundary

V3.3 closes with credible positive evidence that explicit identity/outfit/pose role assignment can improve cross-reference leakage control, strongest in the provenance-complete EXP-017 replication. It does **not** establish a fixture-invariant effect: EXP-018 did not reproduce the strong A02 separation and remained inconclusive. V3.3 makes no statistical-significance claim and does not automatically change compiler behavior, pattern confidence, or golden benchmarks.

The authoritative detailed synthesis is `docs/V3.3_EVIDENCE_SYNTHESIS.md`. Historical V3.2 architecture remains documented in `docs/ADR-0003-v3.2-visual-intelligence-lab.md`, `docs/PROMPT_MECHANISM_MODEL.md`, `docs/VISUAL_PATTERN_REGISTRY.md`, `docs/EXPERIMENT_LAB.md`, and `docs/VALIDATION_REPORT_V3_2.md`.
