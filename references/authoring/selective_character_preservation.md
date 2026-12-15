# Selective character preservation

Authoring-layer guidance for AIPF Creative Constraint Intelligence (CCI). Complements `references/authoring/positive_constraints_and_lighting.md`, `references/authoring/selective_visual_hierarchy.md`, and `references/authoring/multistage_artifact_transform.md`.

**Not** a StylePack, EraPack, ArtMethod, TransformationPack, compiler change, or identity-locking runtime. **Not** a biometric verification system. **Not** a promise of exact likeness, provider-invariant adherence, or causal visual improvement from longer prompts.

Use when the brief designates **which character properties** must stay stable versus which may change under historical, artistic, or narrative intent. Do **not** automatically prepend property-scope overlays to every portrait. Simple native historical portraits may already be adequately specified by request text, reference-role discipline, and EraPack anchors.

Reusable optional examples (`MANUAL_AUTHORING` templates, not native PromptRecipes): `references/authoring/examples/selective_character_preservation/`. Historical creative-mode labels (reconstruction vs cinematic vs editorial vs fine art): `references/authoring/historical_creative_modes.md`.

For photographic camera geometry, FOV, focus, and comparative authoring, see also `references/authoring/photographic_direction.md`.

## Core principle

An attached identity reference does **not** automatically control every visible property. Treat the reference as a **permission boundary** for the roles assigned to it (`identity`, `outfit`, `pose`, `hairstyle`, etc.). Classify properties from the **actual brief**, not from a universal lock list.

Distinguish:

| Concept | Meaning |
|---|---|
| **Intended likeness** | Authoring asks for recognizable continuity with a designated identity reference |
| **Observed resemblance** | What a generated image appears to achieve after human review |

Compilation success, role emission, and intended-likeness language are **not** observed-resemblance proof.

## Property classes (follow the brief)

| Class | Meaning | Typical uses |
|---|---|---|
| **Required invariant** | Must remain stable | Designated facial structure/proportions; adult age presentation when locked; living photographic medium when the brief is a living studio portrait |
| **Authorized change** | Expected or required to change | Period wardrobe; identity-safe period hairstyle arrangement; ArtMethod medium conversion when that is the brief |
| **Adaptable preference** | May change under director control | Pose (unless pose-role locked); expression; lighting; camera; many accessories |
| **Unspecified creative decision** | Author/provider may resolve without inventing a false lock | Hair color if unset; grooming density; micro-prop choice |

There is **no** universal hairstyle, skin-tone, body, age, or wardrobe lock. If the brief authorizes a change to a normally preserved attribute, say so explicitly. If the brief is silent, do not invent a mandatory lock.

### Common defaults for identity-locked living portraits (override when brief differs)

- **Often invariant:** designated facial identity (who), adult age presentation when stated, subject count.
- **Often authorized change:** wardrobe to period/story dress; hairstyle *arrangement/ornament* when period styling is requested.
- **Hairline and hair length:** preserve **only** when the brief or an assigned reference role designates them as locked. Do **not** treat hairline or length as universally invariant.
- **Often adaptable:** pose, gesture, expression, camera, lighting, shared environment.
- **Medium:** keep living photographic presentation unless an ArtMethod or material transform is the brief (see multistage guidance for living vs object medium scopes).

## Conditional enrichment (controlling policy)

Native compiled historical portraits already emit meaningful identity and reference-role discipline. Exploratory matched-pair evaluation showed baseline and overlay arms can both be visually viable; **incremental overlay benefit was not demonstrated**. Comparable performance is **not** proven equivalence and **not** proof that overlays are generally ineffective.

**Do not** automatically prepend the evaluated long overlays to every portrait prompt.

Recommend concise additional property-scope instructions **only when** the brief contains one or more of:

1. Explicitly authorized changes to normally preserved attributes (for example change hairstyle while locking face).
2. Conflicting or multi-role reference attachments that need precedence restated.
3. Multiple subjects with different responsibilities.
4. Subject-specific wardrobe or pose requirements.
5. Mixed photographic and artistic representations in one composition.
6. Strict preservation requirements that would otherwise remain ambiguous.

Prefer the **shortest** relevant instructions. Do not mandate longer prompts, extra reference attachments, or staged workflows when a single clear request already suffices.

## Subject-specific versus shared attributes

| Scope | Examples |
|---|---|
| **Independent subject attributes** | Face identity per person; subject-specific wardrobe; subject-specific pose/gesture; subject-specific handheld prop |
| **Shared scene attributes** | Environment, overall lighting grammar, aspect ratio, shared aesthetic direction, relative arrangement when stated once for the frame |

For dual (or multi) subjects, name which reference governs which person. Forbid facial blending, identity exchange, wardrobe exchange, and subject duplication when those failures would break the brief.

Native compilation today can emit multiple reference-role clauses. It does **not** provide subject-indexed wardrobe/pose contracts. Relative arrangement is typically carried in director/request text. Classify dual-subject scope language as **manual authoring** unless a future native capability is separately authorized.

## Independent reference roles

Reuse canonical roles from `references/core/reference_roles.json`:

| Role | Controls (typical) | Must not import (unless also assigned) |
|---|---|---|
| `identity` | Face identity / distinctive stable features; age presentation when explicit | Outfit, pose, environment, unassigned hairstyle |
| `outfit` | Garment silhouette, construction, layering, materials | Face identity, anatomy, pose |
| `pose` | Body orientation, limb arrangement, gesture | Face identity, outfit |
| `hairstyle` | Arrangement, parting, length logic, ornament placement | Face geometry, outfit |
| `environment` / `style` / `artifact` / … | As assigned | Unrelated people or unassigned character properties |

### Explicit conflict priority (when multiple refs are attached)

State priority in provider-facing text when conflicts are possible:

1. **Role assignment wins** for each reference’s assigned imports.
2. **Required invariants** outrank decorative style language.
3. **Authorized changes** outrank accidental preservation of modern reference clothing/hair when the brief requires period adaptation.
4. **Subject-specific bindings** outrank generic singular “the person” wording when multiple adults are present.
5. Shared environment/aesthetic language must not rewrite subject-specific identity or wardrobe.

For mixed living people + crafted objects, also follow multistage conflict priority (`artifact` wins for object material/content; living `identity` wins for living faces).

## Hairstyle and wardrobe independence

- Identity refs should not silently force modern clothing into a period brief.
- Hairstyle may be: locked, identity-safe period-adapted, or intentionally replaced via a `hairstyle` role / explicit authorized change.
- Wardrobe may be: taken from an `outfit` role, authored as period text, or left adaptable—never assume the identity photo’s clothing is required.

## Adult age presentation

When the brief locks adult presentation, forbid silent youthwashing, aging, or “different person” beautification. If age is unspecified, do not invent a strict numeric age lock.

## Preservation across artistic-medium changes

- Living photoreal studio: keep people photographic unless the brief converts the whole frame.
- Full-frame ArtMethod / style transform: medium change is authorized globally; likeness intent may continue as painted/sculpted resemblance.
- Mixed scenes (photographic people + crafted artifact): do **not** assume a single global ArtMethod scopes correctly per object. Prefer explicit object-boundary language (see multistage guidance). Object-scoped native ArtMethods remain future research—not implemented here.

## Ambiguous vs improved authoring (examples)

**Ambiguous:** “Keep the reference exactly; make it Victorian.”  
**Improved:** “Identity reference supplies face and adult age only. Authorize mid–late Victorian-inspired wardrobe and period hair arrangement; do not import modern clothing from the identity reference. Creative mode: historical-inspired cinematic photography—not museum reconstruction.”

**Ambiguous:** “Couple historical portrait, same refs.”  
**Improved:** “Left adult: identity from Ref A only; female period wardrobe W1. Right adult: identity from Ref B only; male period wardrobe W2. Shared: formal interior and lantern lighting. No facial blending, identity swap, or wardrobe exchange.”

**Ambiguous:** “Same person, new hair, Greek dress.”  
**Improved:** “Preserve facial identity from the identity reference. Authorized change: Classical Greek-inspired draped wardrobe and braided low-knot hairstyle. Do not preserve modern reference hair arrangement or modern clothing.”

**Ordinary portrait (no enrichment needed):** “Adult woman, soft studio key, contemporary wardrobe, calm three-quarter portrait, 4:5.” — do **not** add selective-preservation overlays unless the user adds locks/conflicts.

## Mandatory constraints and preferences

Respect the same instruction classes as other CCI guidance: mandatory requirements, explicit prohibitions, preferences, flexible artistic decisions, and inferred defaults. Never let atmospheric style language override a mandatory identity, cardinality, medium, or aspect-ratio lock.

## Creative preferences (non-mandatory)

Authors may vary period density, cinematic vs documentary lighting, ornament level, and how much secondary story detail appears—**after** invariants and authorized changes are clear.

## Visual-effectiveness caveat

Clearer property-scope language improves **prompt intent**. Exploratory one-output matched pairs cannot establish causal improvement, statistical significance, or general superiority of enhanced overlays. Provider submission and adherence remain independently unverified unless separately recorded.
