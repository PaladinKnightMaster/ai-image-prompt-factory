# Multistage artifact transform authoring

Authoring-layer guidance for AIPF Creative Constraint Intelligence (CCI). Complements `references/authoring/positive_constraints_and_lighting.md` and `references/authoring/selective_visual_hierarchy.md`. Applies when a brief needs **living source composition → artistic object conversion → optional presentation** continuity.

**Not** a StylePack, EraPack, ArtMethod, TransformationPack, or compiler change. **Not** a claim of exact identity locking, biometric match, provider-invariant adherence, verified fabrication feasibility, or exact geometric/dimensional reconstruction. One exploratory Jade pilot supported integration readiness; it does **not** prove causal visual effectiveness.

Use when the brief needs staged material conversion or artifact continuity across separately authored prompts. Do **not** force every transformation into a three-stage workflow. Do **not** require multiple references when a single sufficient reference already carries the needed content. Base, Transform, and Final stages are each **optional**.

Reusable example templates (manual-authoring examples, not native recipe registry entries): `references/authoring/examples/multistage/`. Nephrite-specific craft notes: `references/authoring/nephrite_carved_relief.md`.

## Core distinction

| Concept | Meaning |
|---|---|
| **Represented identity** | Who/what is depicted and how figures relate (count, arrangement, pose logic, recognizable likeness intent) |
| **Physical material identity** | What the image claims the substance/construction is (living skin, nephrite, lacquer, thread, glaze, apartment photography) |

Preserve represented identity across medium change when that is the brief. Do **not** preserve living photographic surface appearance when the intended result is a carved, glazed, embroidered, or otherwise fabricated object.

**Recognizable artifact continuity** means the accepted object remains identifiable (outline, support, principal internal composition, medium family). It is **not** a promise of exact reproduction of local ornamental geometry, physical dimensions, or relief depth.

## Optional staged authoring model

Stages are separately authored and executed. Skip stages the brief does not need.

### Stage A — Living / story source (optional)

- Input: brief + optional living `identity` references.
- Output: living or story-world composition used as later source content.
- Typical roles: `identity` (and pose/outfit/hairstyle only if intentionally assigned).
- Omit identity references when the brief does not require likeness locking.

### Stage B — Material transformation (optional)

- Input: approved Stage A image (or another authorized source) as **source-content**.
- Output: artistic object whose medium differs from living photography.
- Typical roles on the source: `identity` / `pose` / `outfit` / `hairstyle` / `layout` as needed — usually **not** `artifact` yet.
- Must change: physical surface appearance into medium-appropriate construction (including dimensional compression, construction marks, support, and presentation grammar where the medium requires them).
- Must preserve (when the brief designates them): subject count, arrangement, pose logic, silhouette/narrative relations readable in the new medium.

### Stage C — Presentation (optional)

Two common patterns:

1. **Artifact-led:** a single artifact reference controls object identity/geometry/material/decoration; living people may be absent or not identity-locked.
2. **Dual-representation:** living photographic people + crafted object coexist. Living `identity` refs govern living faces only; the `artifact` ref governs the object and all content depicted on/in it.

## Reference responsibilities

| Reference class | Controls | Must not control |
|---|---|---|
| Source-content (often Stage A image) | Represented identity/pose/outfit/layout for medium translation | Final living wardrobe in a later current-era scene unless assigned |
| Living identity (`identity`) | Living facial likeness / age presentation | Artifact geometry, carved/stitched content, object material |
| Artifact (`artifact`) | Object form, material, construction, decorative/carved/stitched mapping | Living skin, living clothing, living pose (unless person is only depicted inside the artwork) |

## Explicit conflict priority (when multiple refs are used)

State priority in the prompt when more than one reference is attached:

1. **Artifact reference wins** for object outline, material, relief/stitch content, border/support, and depicted figures **inside** the artwork.
2. **Living identity references win** only for living people **outside** the artwork (faces/age presentation as assigned).
3. **Source-content** applies to transformation stages; do not let it silently redesign an already accepted artifact in a later presentation stage.
4. If a single reference already contains everything required, do not attach extras.

Ambiguous multi-reference prompts without priority language are a **potential** failure mechanism (for example living skin on the object, redesigned carving, or character duplication). Treat that as a risk to author against—not as an established frequency claim.

## Property classes

Assign property classes **according to the particular brief**, not as universal invariants.

| Class | Examples (illustrative) | Guidance |
|---|---|---|
| Designated preserve | Subject count; recognizable identity intent; critical narrative relation; object outline/support when artifact continuity is required | Keep when the brief designates them |
| Adaptable | Photographic pose depth; camera; lighting; environment; current-era wardrobe; medium-driven dimensional compression | Adapt for medium or new scene as authorized |
| Must-change (when converting living → crafted object) | Living skin texture; photo cloth physics; atmospheric photography as the object surface | Convert into medium grammar |

## Object-boundary preservation

When living people and a crafted object share one frame:

- Keep photographic people and crafted object as distinct representation regimes.
- Preserve object outline, support/stand, and internal decoration readability at the level of **recognizable continuity**, not exact metrology.
- Avoid cropping away the object’s identifying structure.
- Prefer positive instructions (“keep the complete panel readable”) over only negatives.

Use Selective Visual Hierarchy when the object and people compete for attention: name the visual anchor and mechanism; do not default to illegible blur on a required secondary role.

## Medium-appropriate conversion

Name the intended medium and its construction marks. Prefer specialist notes when available (e.g. nephrite carved relief). Avoid substituting adjacent materials (jade≠celadon glaze; lacquer≠painted wood; embroidery≠print).

Representation-specific artistic instructions belong in the prompt’s material/director language. Prefer **object-specific** craft language for mixed photographic/artifact scenes. That does **not** claim native object-scoped ArtMethod schema or compiler support exists today—a global ArtMethod selected for one object may incorrectly color an entire mixed scene, so omit a scene-global method when only the object should carry craft grammar.

## Sequential acceptance and evidence

1. Freeze template identity before binding inputs.
2. After each accepted stage, record output path + SHA-256 in the **associated input-binding / evidence record**, and bind that accepted reference into the next stage’s input set. Do **not** require SHA-256 digests to appear inside the creative prompt text.
3. Distinguish **template identity** from **finalized submission-prompt identity**.
4. If a stage fails a mandatory requirement, record the failure and stop; do not silently overwrite prior evidence.
5. Revisions/rerolls require documented reason and separate owner decision.
6. One sequential trajectory is not three independent experimental replicates.

## Route honesty

| Label | When allowed |
|---|---|
| `MANUAL_AUTHORING` | Owner/prose prompt without native compile receipt |
| `AIPF_COMPILED_PROMPT` | Actual `aipf recipe compile` / `aipf compile` receipt with compiler version |
| `SKILL_AUTHORED_PROMPT` | Portable skill prose path |

Do not register illustrative templates as production PromptRecipes unless separately authorized and schema-validated.

## Failure modes to author against

- Living skin or photo fabric surviving inside a crafted object
- Material substitution (wrong medium family)
- Artifact redesign after acceptance
- Character duplication / identity swap
- Missing conflict priority with multiple references
- Claiming native jade/lacquer/celadon packs that do not exist
- Treating compilation success as visual proof
- Claiming exact geometry/dimension locking from recognizable continuity language

## Visual-effectiveness caveat

Improved staged authoring improves instruction clarity and evaluation hygiene. It does not guarantee provider obedience, exact reconstruction, or scientific identity locking.
