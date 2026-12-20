# Packaging Portability

PR2–PR4 make the V3.4 prompt-authoring core installable as a self-contained
Python wheel, including PromptRecipe v1.0/v1.1 schemas and the `aipf recipe`
CLI. Canonical knowledge remains the repository trees. Installed wheels receive
a derived, read-only copy of an allowlisted public subset (count in
`aipf_packaging/resource_inventory.json`; currently **137** resources including
shared authoring Markdown, Selective Visual Hierarchy, multistage artifact-transform
guidance, pose and gesture guidance, nephrite notes, and multistage example templates). Published `v3.4.0`
wheels used **110** JSON resources and did not include Selective Visual Hierarchy
or later authoring Markdown. `MANIFEST.in` lists `references/authoring/*.md` as
sdist candidates; the inventory still filters what ships. Versioned recipe and bindings contracts are documented in
[PROMPT_RECIPE.md](PROMPT_RECIPE.md). See also
[CREATIVE_CAPABILITY_DISCOVERY.md](CREATIVE_CAPABILITY_DISCOVERY.md).

## Authority model

```text
Canonical repository knowledge
         |
         v
Build-time staging (aipf_packaging/stage_knowledge.py)
         |
         v
Installed aipf/_knowledge (read-only)
```

The allowlist and content hashes live in
[`aipf_packaging/resource_inventory.json`](../aipf_packaging/resource_inventory.json).
Hashes are SHA-256 digests of the **committed Git blob bytes** (LF newlines). A wheel
or sdist build fails if an inventory file is missing or its canonical content differs.
Working trees may present the same JSON with CRLF; build-time staging and sdist release
trees apply only a CRLF→LF conversion before hashing and packaging. Bare CR and any
other byte changes are rejected. Wheel staging writes only inventory paths into
`aipf/_knowledge`. The sdist command filters the setuptools file list through the same
inventory so uninventoried JSON under knowledge trees cannot enter the source
distribution.

Release automation (`scripts/build_release.py`) validates a clean `git archive`
extract that intentionally has **no** `.git` metadata. Packaging canary fixtures
must therefore enumerate exportable files without requiring Git, while still
asserting that an uninventoried canary is excluded from sdist and wheel-from-sdist.
`release.yml` creates a **draft** GitHub Release only on tag pushes and refuses to
overwrite an existing release for the same tag; it does not publish to PyPI.

## Supported installed commands

- `aipf classify`
- `aipf compile`
- `aipf lint`
- `aipf audit`
- `aipf evidence`
- `aipf recipe validate`
- `aipf recipe compile`

Internal APIs for TransformationPack / ArtMethodPack / EraPack resolution,
artifact form/state lookup, evidence selection, compatibility auditing, lexicon
access, lexical realization, and compile traces use the same resource layer.

## Agent Skills packaging

Canonical Agent Skills remain under repository `skills/`. Builds stage a derived
copy into `aipf/_skills` so `aipf skills install` works from an installed wheel
without a checkout. Cursor/Agent Skills are still **not** auto-registered by
`pip install`; project-local installation into `.agents/skills/` is required.

## Not guaranteed from an installed wheel

These remain worktree or explicitly configured-data workflows:

- scientific experiment execution
- private fixture import
- research corpus ingestion
- internal gallery generation
- full repository validation
- default golden baseline creation
- `aipf regress` / `aipf baseline` without an explicit case directory
- automatic host skill discovery / slash-command registration

`aipf regress` fails closed when the case root is missing or contains zero cases.

## Path resolution

| Path kind | Source checkout | Installed wheel |
| --- | --- | --- |
| Relative knowledge resource | Repository root | `aipf/_knowledge` via `importlib.resources` |
| Absolute input path | Read as given | Read as given |
| Relative output path | Repository root | Current working directory |
| Packaged knowledge writes | N/A | Rejected |

Installed mode does not search the current working directory for knowledge
resources and does not fall back to a developer checkout. Missing packaged
resources raise actionable errors.

## Configuration

Source checkouts still load `.env` from the repository root. Installed wheels do
not treat a virtualenv parent directory as a project repository for `.env`
discovery. Scientific environment-variable names are unchanged; callers must set
them explicitly when needed.

## Build and verify

```bash
python aipf_packaging/stage_knowledge.py verify
python -m build
python -m pytest -q tests/test_package_portability.py
```

A wheel built from the repository and a wheel built from the source distribution
must both contain the inventory resources with matching SHA-256 digests.
