# Photographic direction

Authoring-layer guidance for AIPF Creative Constraint Intelligence (CCI). Complements `references/authoring/positive_constraints_and_lighting.md`, `references/authoring/selective_visual_hierarchy.md`, `references/authoring/selective_character_preservation.md`, `references/authoring/multistage_artifact_transform.md`, and `references/authoring/historical_creative_modes.md`.

**Not** a CameraPack, LensPack, PosePack, StylePack, compiler change, or runtime optical simulator. **Not** a promise that prompt-specified focal length, aperture, shutter, ISO, sensor, film stock, or camera brand establishes actual capture physics in generative imagery. Compilation success and free-text `director.camera` emission are **not** visual-effectiveness proof.

Use when the brief needs deliberate **camera geometry**, **field of view**, **shot framing**, **focus behavior**, **motion/exposure appearance**, or **photographic medium character**. Do **not** automatically inject camera equipment, numeric optics, or “cinematic lens” overlays into ordinary portraits or non-photographic artwork.

Reusable optional examples (`MANUAL_AUTHORING` templates, not native PromptRecipes): `references/authoring/examples/photographic_direction/`.

## Purpose

Help an author decide **whether** photographic instructions are warranted and **which** instructions resolve the brief—not merely define photography vocabulary.

## Intent-first decision order

1. **Desired visual relationship** — intimacy vs distance, environment story, garment silhouette, product readability, motion story, comparison intent.
2. **Camera geometry** — distance, height, subject orientation, tilt, foreground/background spacing.
3. **Shot size / framing** — how much of the subject and setting is visible.
4. **Field-of-view language** — wide / normal / short-tele / tele *appearance*; optional full-frame-equivalent mm as appearance language only.
5. **Focus intent** — designated sharp target(s), acceptable sharpness region, separation vs dual sharpness.
6. **Motion / exposure appearance** — freeze, blur, pan, tonal priority (when relevant).
7. **Lighting** — defer cardinality and topology to `positive_constraints_and_lighting.md`.
8. **Photographic character** — flare, diffusion, vignette, film/CCD *associations* only when they change the look.

Stop as soon as the brief is unambiguous. Prefer observable visual descriptions over equipment catalogs.

## Conditional enrichment (controlling policy)

Native compilation already emits free-text camera direction via `director.camera` as `Camera/framing:` when the author supplies it. Exploratory research probes confirmed emission of coherent camera language; they did **not** demonstrate physical camera simulation or incremental visual superiority of any overlay.

**Do not** automatically prepend numeric camera parameters or brand/lens recipes.

Recommend photographic-direction instructions **only when** the brief contains one or more of:

1. A particular viewpoint or spatial effect (close-wide exaggeration, distant compression, low/elevated viewpoint, tilt).
2. Strict subject framing or crop-safety / orientation adaptation.
3. Multiple subject distances or explicit focus-plane requirements.
4. Motion treatment (freeze vs blur vs panning).
5. Material or construction detail readability.
6. Deliberate optical or medium character (soft focus, film-inspired tone, etc.).
7. Comparative photography (fixed-viewpoint FOV vs matched-framing distance+FOV).
8. Explicit user-requested camera settings (respect them as appearance language; keep capture-vs-appearance qualifications).

**Skip enrichment** for ordinary portraits already clear without special camera needs, and for graphic, painterly, sculptural, or other non-photographic artwork unless the user asks for photographic treatment.

## Terminology discipline

| Prefer | Avoid confusing as |
|---|---|
| **Subject angle** (frontal / three-quarter face / profile / rear) | Shot size |
| **Shot size** (headshot, waist-up, three-quarter **body**, full-length) | Focal length |
| **Camera height** (eye-level, elevated, low, overhead) | Camera tilt |
| **Camera tilt** (optical axis tipped up/down) | Camera height |
| **Depth of field extent** | Background blur magnitude |
| **Bokeh character** | Depth of field extent |
| **Close detail framing** | Macro reproduction ratio |

When using “three-quarter,” always disambiguate: **three-quarter face/body angle** versus **three-quarter body shot size** (typically mid-thigh up).

---

## A. Camera geometry

### Distance and spatial proportions
- **Geometric perspective** (relative size of near vs far objects) is governed by **viewpoint / camera-to-subject distance**, not by focal length alone.
- Close camera positions exaggerate near features relative to far ones; greater distance tends to flatten relative size differences when framing is similar.
- Relative foreground/background distances also affect how strongly separation and scale relationships read.

### Height, viewpoint, and tilt
- **Camera height** and **camera tilt** are distinct. A low camera with a level optical axis differs from a low camera tipped upward.
- Eye-level, elevated, low, and overhead viewpoints change posture reading, garment silhouette, and power/intimacy cues—but effects are **context-dependent**. Do **not** universalize “low angle always lengthens legs” or “high angle always diminishes the subject.”
- Subject orientation (frontal, three-quarter face, profile, rear) is independent of shot size.

### Authoring cues
State distance and height when they are load-bearing for the story. If the intended relationship is already clear (“intimate head-and-shoulders conversation portrait”), do not invent mm values.

---

## B. Lens direction and field of view

### Focal length and FOV
- At a **fixed viewpoint and recording format**, changing focal length primarily changes **field of view** and image scale (how much of the scene is included).
- Focal-length ranges below are **full-frame (35 mm) equivalent appearance** conventions, not capture facts for generative systems:
  - Wide: roughly under ~35 mm-equiv
  - Normal: roughly ~35–70 mm-equiv
  - Short/medium telephoto: roughly ~70–135 mm-equiv
  - Longer telephoto: beyond ~135 mm-equiv
- Optical distortion (barrel/pincushion) is a lens-design behavior distinct from geometric perspective.

### Fixed-position vs matched-framing
| Pattern | Hold constant | Change | Expect |
|---|---|---|---|
| **Fixed-viewpoint FOV** | Viewpoint, camera orientation, scene geometry, subject pose, recording-format convention, and relevant lighting intent | Intended FOV and framing (subject scale / environment inclusion) | Same perspective geometry; different crop/scale |
| **Matched-framing** | Approximate subject coverage and relevant shared scene properties | Camera distance **and** FOV/focal-length appearance **together** | Coupled treatment: perspective changes with distance while framing is preserved |

Matched-framing is a **coupled** distance+FOV treatment, **not** focal-length-only causation. Do not teach that “switching to 85 mm” alone creates compression if the camera also moves. Do **not** claim independent optical control merely from generated-output appearance.

### Perspective vs FOV (HQ refinements)
- Perspective ≠ FOV.
- Wide appearance often coincides with close working distance in practice; the close distance—not the mm number alone—drives proportion exaggeration.
- Tele appearance often coincides with greater distance and narrower FOV; compression of relative sizes is a distance/FOV coupling story.

---

## C. Shot direction (framing)

Shot size describes **how much of the subject/setting is visible**. It is not a synonym for focal length.

| Shot size | Typical crop | Common uses |
|---|---|---|
| Extreme close-up | Eyes, lips, fabric micro-detail | Intensity, beauty detail, construction close-ups |
| Headshot / bust | Head to upper chest | Expression, identity emphasis |
| Waist-up | Head to waist | Gesture + face |
| Three-quarter **body** | Mid-thigh up (disambiguate from three-quarter **angle**) | Fashion posture with readable face |
| Full-length | Head to toe with clearance | Silhouette, movement, fashion editorial |
| Environmental portrait | Subject + meaningful setting | Lifestyle, travel, place-identity |
| Establishing | Setting dominates; subject smaller | Place/context first |
| Product detail | Object/construction fills frame | Material readability |

Aspect-ratio changes should **recompose** (change framing relationships), not stretch the same crop. Leave headroom/foot clearance when crop safety matters.

---

## D. Focus direction

- Name the **designated focus target** when focus is load-bearing (for example nearer eye; stitch plane; both faces).
- **Nearer-eye focus** is an optional portrait convention, not a universal requirement.
- **Shallow depth of field does not conflict with a sharp designated subject**—the focus plane can be sharp while other depths soften.
- Distinguish:
  - **DOF extent** — the region of acceptable sharpness
  - **Background blur magnitude** — how soft the background appears (affected by **aperture**, magnification, FOV/distance relationships, and format assumptions)
  - **Bokeh character** — the *look* of out-of-focus rendering (smooth, busy, specular orbs)—not identical to DOF extent
- Keep these three distinct. Do **not** imply identical DOF in all matched-framing conditions; aperture, magnification, format assumptions, and acceptable-sharpness criteria matter even as appearance language.
- **Multi-subject focus:** do **not** automatically apply foreground-sharp / background-soft hierarchy. If both subjects must be sharp, say so. If selective hierarchy is intended, load `selective_visual_hierarchy.md` and name the primary.
- Product/material detail: prioritize construction-plane readability; close detail framing does **not** establish a true macro reproduction ratio.

---

## E. Motion and exposure appearance

Describe **observable motion and tone**, not fake EXIF:

| Intent | Appearance language examples |
|---|---|
| Frozen movement | Sharp limb edges; crisp fabric folds mid-action |
| Localized motion blur | Subject mostly sharp; selected moving element streaks |
| Panning | Subject relatively sharp; background directional streaks |
| Directional trails | Intentional light or motion trails with stated direction |
| Highlight/shadow priority | Soft highlight roll-off; protected shadow detail; high-key / low-key |
| Grain/noise | Fine grain in midtones; clean contemporary digital; etc. |

Prompt shutter, aperture, and ISO values do **not** establish real exposure-triangle trade-offs in generative imagery. If the user supplies numeric settings, keep them as requested appearance cues and avoid inventing additional equipment stacks.

---

## F. Photographic character

Separate **physical mechanisms**, **cultural/aesthetic associations**, and **generative appearance instructions**.

| Cue | Treat as |
|---|---|
| Lens flare / veiling | Appearance of bright-source scatter—not proof of a specific lens |
| Soft focus / diffusion | Softened microcontrast or glow—not medical/optical diagnosis |
| Vignetting | Corner darkening as look, if intentional |
| Chromatic effects | Fringing/color separation as look |
| Anamorphic-inspired | Streaked speculars / widescreen associations—not true anamorphic capture |
| Macro/detail appearance | Extreme close readability—not calibrated reproduction ratio |
| CCD-associated look | Soft rendering / tonal associations from corpus mechanisms—**not** “all CCD cameras share one look” |
| Film-inspired tone/color | Emulsion-like contrast/color—not authenticated film stock |
| Instant-camera look | Small-format flash/frame associations |
| Clean contemporary digital | Neutral, sharp, low-nostalgia rendering |

Do **not** authenticate focal length, aperture, ISO, shutter, sensor, film stock, or camera equipment from generated appearance.

---

## Practical systems (interfaces only)

Use photographic direction together with—not instead of—future or adjacent specialist territories:

| Use case | Photographic emphasis | Defer / interface |
|---|---|---|
| Beauty / close-up | Distance moderation; shot size; focus target; soft key | Makeup / beauty research (deferred) |
| Character / emotional | Height + distance for intimacy; subject angle | Pose/gaze (soft-gaze mechanisms exist) |
| Full-length fashion | Height + full-length framing; avoid unintended close-wide limb exaggeration | Garment construction (deferred) |
| Environmental fashion | Distance/FOV coupling; readable environment | Lifestyle/travel (deferred) |
| Historical studio | Camera geometry + Historical Creative Modes labeling | Period dress evidence |
| Sportswear / movement | Freeze vs blur decision | Pose/motion |
| Lifestyle / travel | Environmental balance | Travel composition (deferred) |
| Product hero / macroish detail | Focus plane + texture light | Material construction mechanisms |
| Miniature / scale | Scale plane + forced-perspective cues | Miniature research (deferred) |
| Commercial visual direction | Campaign consistency grids ≠ optical A/B | Commercial Visual Direction (future) |

**Historical creative modes** govern reconstruction vs cinematic vs editorial vs fine-art *staging labels*. Modern photographic technique is **not** automatically anachronistic for historically informed wardrobe imagery; do not forbid contemporary camera grammar solely because wardrobe is period-informed.

---

## Comparative photography

Register comparative camera teaching as **shared-guidance / manual-template** practice (`MECH-PHOTO-FOCAL-COMPARISON-GRID` at guidance level). Do **not** explode every mm value into a mechanism. Do **not** force teaching grids into native single-image recipes.

### Pattern 1 — Fixed-viewpoint field-of-view comparison
- **Intent:** Show how FOV/framing changes while geometric perspective stays the same.
- **Hold:** Viewpoint, camera orientation, scene geometry, subject pose, recording-format convention, and relevant lighting intent.
- **Change:** Intended FOV and framing (environment inclusion / subject scale in frame).
- **Expect:** Same near/far proportion relationships; different inclusion of surroundings.
- **Limits:** Do not claim independent optical control from generated appearance. Multi-panel images do not guarantee controlled captures.

### Pattern 2 — Matched-framing camera-distance + FOV comparison
- **Intent:** Show perspective change while keeping approximate subject coverage.
- **Hold:** Approximate subject coverage and relevant shared scene properties; lighting/pose intent as feasible.
- **Change:** Camera distance **and** FOV/focal-length appearance **together** (intentional coupling).
- **Expect:** Closer+wider tends to exaggerate near/far size; farther+narrower tends to flatten relative sizes.
- **Limits:** Not focal-length-only causation. DOF/blur magnitude/bokeh may also change with aperture, magnification, format, and acceptable-sharpness assumptions; do not claim identical DOF across arms without stating those assumptions.

### Presentation rules
- Prefer **separately authored** images when claiming a controlled comparison.
- Each comparison arm must contain an **independently sufficient** description of the shared scene and invariants. A reference to a paired arm alone is not enough in a fresh conversation.
- Do not promise cross-generation character or scene continuity.
- Multi-panel grids may be educational or commercial, but do **not** establish independent controlled captures, guaranteed labels, or subject continuity.
- State the single intended variable (or the intentional coupling) in authoring notes; keep `MANUAL_AUTHORING` classification out of provider-facing prompt text.

### Critique / refinement
Photographic critique→rewrite loops are valid authoring workflows. Describe them as authoring process, not as proof of visual effectiveness. Do not reproduce third-party chat screenshots or private instructional dumps in distributable examples.

---

## Cross-references (do not duplicate)

| Resource | Photographic interface |
|---|---|
| `positive_constraints_and_lighting.md` | Emitter cardinality, exclusivity, required dark regions |
| `selective_visual_hierarchy.md` | Primary/secondary attention; optical vs painterly recession; layered focus **when hierarchy is intended** |
| `selective_character_preservation.md` | Property-scoped identity locks; conditional enrichment precedent |
| `multistage_artifact_transform.md` | Living vs object medium; presentation continuity |
| `historical_creative_modes.md` | Reconstruction vs cinematic vs editorial vs fine-art labels |

## Visual-effectiveness caveat

Technical knowledge, corpus patterns, and compiler emission behavior justify this shared guidance. They do **not** by themselves prove that any specific camera overlay improves generated images. Optional evaluation designs remain unexecuted until separately authorized.

## Sources and epistemic status

Public-facing technical notes (not a claim of generative optical fidelity):

| Source | Institution | URL | Supported principles (authoring-relevant) | Access |
|---|---|---|---|---|
| Understanding Camera Lenses | Cambridge in Colour | https://www.cambridgeincolour.com/tutorials/camera-lenses.htm | Perspective follows viewpoint; focal length at fixed position changes FOV/scale; 35 mm-equivalent ranges are conventions | Rechecked accessible 2026-12-15 |
| Understanding Depth of Field in Photography | Cambridge in Colour | https://www.cambridgeincolour.com/tutorials/depth-of-field.htm | DOF vs bokeh; aperture and focus distance/magnification; matched-magnification FL caveats | Rechecked accessible 2026-12-15 |
| Depth of Field | Canon Europe Pro Infobank | https://www.canon-europe.com/pro/infobank/depth-of-field/ | Aperture and subject distance; matched-framing couples distance with FOV | HQ-confirmed |
| Shooting a balanced portrait (types of shots and framing) | Canon Asia Support | https://asia.canon/en/support/8200023500 | Shot-size vocabulary distinct from focal length; balanced placement | HQ-confirmed |
| Capturing or Freezing Motion in Photos | Nikon USA | https://www.nikonusa.com/learn-and-explore/c/tips-and-techniques/capturing-or-freezing-motion-in-photos | Freeze vs blur as appearance choices; panning keeps subject relatively sharp | HQ-confirmed |
| Perspective research (PMC9576648) | PubMed Central | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9576648/ | Viewpoint-dependent perspective principles | HQ-confirmed |

Authoring recommendations above are generalized from these education/manufacturer references plus retained research evidence. Do not treat aesthetic blogs as controlled sensor-comparison research. Prefer original explanatory language in provider-facing prompts.
