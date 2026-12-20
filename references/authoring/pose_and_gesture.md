# Pose and gesture

Authoring-layer guidance for human pose, gesture, movement, and interpersonal staging. Classification: `SHARED_AUTHORING_GUIDANCE` (no runtime loader; not automatically emitted into provider prompts). Complements `references/authoring/photographic_direction.md`, `references/authoring/selective_character_preservation.md`, `references/authoring/selective_visual_hierarchy.md`, `references/authoring/historical_creative_modes.md`, `references/authoring/positive_constraints_and_lighting.md`, wardrobe references, and Director Gate questions.

**Not** a PosePack, skeleton schema, gesture engine, classifier, compiler change, or relational runtime. **Not** a biomechanics textbook. **Not** a claim that named gestures universally encode emotion, or that this guidance improves generated anatomy, hands, or pose fidelity.

Evidence status: **`GENERATED_IMAGE_EFFECTIVENESS_NOT_ESTABLISHED`**. The examples below are authoring illustrations only. No images were generated for this resource.

Use when pose, movement, gesture, garment interaction, an unusual viewpoint, or meaningful interpersonal staging needs specialist help. Do **not** load this guide merely because an image includes a person. Minimal Path remains available when ordinary direct authoring is already sufficient.

Reusable `references/poses/core_poses.json` remains a small optional mechanics catalog. It does not replace this guidance and does not prescribe one mandatory body sequence.

## Selective activation

Retrieve this guidance when one or more are true:

1. The user asked for a pose, gesture, action, movement, or body language.
2. Hands, props, sitting, walking, leaning, reaching, or turning are load-bearing for the image.
3. Garment silhouette, drape, or fabric motion depends on the pose.
4. A look-back, over-shoulder glance, or transitional movement is requested.
5. Interpersonal staging is intended: conversation, offering, teaching, shared object attention, or coordinated action.
6. A `pose` reference is attached, or pose is locked or authorized to change.
7. Historical, fashion, or fine-art presentation needs culturally or medium-appropriate stance.
8. The current prompt would otherwise stack contradictory limb instructions.
9. Viewpoint or crop will change how the pose reads, and Photographic Direction alone does not settle the body relationship.

## Skip conditions

Skip this enrichment when:

- The image includes a person, but pose is unspecified and ordinary presentation is enough.
- The brief is already an ordinary clear portrait.
- The brief already supplies fully specified locked poses, and the remaining task is identity, garment, lighting, or camera.
- A pose reference already supplies the required pose and no extra direction is needed.
- The image has no human figure, is non-figurative, or is product-only.
- Adding pose language would override identity, outfit, hairstyle, or other locks.
- Pose detail would interfere with the actual image priority, such as likeness, product readability, landscape, or light.

Do not create a mandatory classifier, discovery call, or compiler call in order to decide this.

## Pose authority

| Class | Meaning | Duty |
|---|---|---|
| Required pose constraint | User or brief requires a specific action or stance | Preserve it |
| Reference-derived pose authority | A `pose` role supplies orientation, weight, and gesture | Follow the role; do not import identity or outfit from that reference |
| Authorized pose change | Brief allows a new pose | Change pose only; keep other locks |
| Flexible presentation | Pose unspecified | Choose a coherent presentation only if the image actually needs one |

Selective Character Preservation owns identity and property locks. Do not override locked identity, outfit, or hairstyle in order to stage a more interesting pose. Do not prescribe one body type, mobility pattern, or aesthetic.

## Compact decision order

1. What is the image actually about?
2. What must the figure be doing?
3. What supports the figure, and is the action stationary, transitional, or airborne?
4. Where is attention going?
5. What are the visible hands doing?
6. How does clothing respond?
7. Does viewpoint change the pose reading?
8. If more than one person appears: is interaction intended, or is the staging independent?

Stop when the pose is unambiguous. Author one coordinated figure, not a limb inventory.

## Physical relationships

**Support and movement.** Describe the weight-bearing contact when it matters. Seated figures meet the seat. Leaning figures meet a real surface. Standing figures need a readable support, unless the brief is airborne, falling, jumping, or otherwise transitional.

Distinguish:

- **Stationary support** — standing, sitting, kneeling, leaning; the contact that carries weight is visible or clearly implied.
- **Transitional movement** — walking, turning, reaching, rising; name the mid-action rather than stacking sit, walk, and reach in one frozen instant.
- **Airborne or unsupported movement** — jump, fall, dance lift, thrown motion; do not invent a standing weight story that the action does not have.

Describe balance as a visible relationship: which foot, seat, hand, or surface carries the figure, and whether a raised arm or step is offset by the rest of the body. Do not turn the prompt into a joint-by-joint mechanics lecture.

**Whole-figure coordination.** Describe the main action and directional path before small limb details. Keep head, torso, pelvis, and legs compatible with that action. Modest asymmetry is useful when it serves support or purpose; random crookedness is not.

**Look-back and turning.** Match the turn to the requested action. A glance may be a modest head turn. A stronger return of attention may include torso rotation, or a coordinated whole-body turn while walking or standing. Do not prescribe one mandatory sequence for every look-back. Avoid implausible neck twisting: if the head returns toward the camera, the shoulders and torso should be able to support that turn.

**Attention and gaze.** Align or deliberately separate head, gaze, and body according to the brief. A returning glance is an attention event. Do not treat it as proof of flirtation, personality, or a specific emotion.

**Hands and object contact.** Place visible hands where the action needs them: holding, pointing, resting, offering, or bracing. Contact should be physically possible. Unoccupied hands may rest on a lap, thigh, rail, or side rather than hang as identical empty shapes. In the provider prompt, describe the actual contact. Keep explanatory reminders in this agent-facing guide.

**Garment response.** Let pose and garment answer each other. If the garment matters, keep silhouette, sleeve space, hem, or drape readable. Do not crush cloth the brief wants to show. Garment references own clothing construction; this guide owns how the pose reveals or conceals that construction.

**Environmental contact.** Feet, hips, hands, and props should meet the ground, seat, rail, table, or object the brief places in the scene. Do not float a sit or lean when a support is available.

## Multi-subject staging

Two or more figures in one image do **not** require shared gaze or exchange.

- **When interaction is intended**, coordinate attention, gesture, contact, and relative placement. Give each figure a readable support or movement, and make the shared action visible: looking at the same letter, offering and receiving, teaching, or speaking.
- **When independent figures share a scene**, preserve that independent staging. Do not invent conversation, matching poses, or a required glance merely because both people are present.

Keep relational posing distinct from dual-subject photographic focus. Photographic Direction owns whether both faces stay sharp, which subject is nearer, and how the camera frames the group. Selective Visual Hierarchy owns attention priority when one figure or object should dominate. This guide owns the bodies and the intended relationship, or the lack of one. There is no relational runtime.

## Medium, viewpoint, and historical labeling

**Viewpoint.** If camera distance, height, or crop will foreshorten limbs or hide the support, coordinate with Photographic Direction. Keep camera language in that guide. In the provider prompt, describe the visible figure and framing rather than instructing the camera to prove a mechanical claim.

**Medium.** Photographic work usually benefits from ordinary physical language. Illustration, sculpture, dance, and stylized fine art may use a stronger line of action or a medium-conventional gesture. Do not force photographic snapshot rules onto a stylized medium, and do not force fashion posing onto an ordinary portrait.

**Historical and cultural authority.** Historical Creative Modes own reconstruction versus cinematic, editorial, and fine-art labeling. Era, occasion, and garment authority stay with existing AIPF historical and wardrobe references. Do not create a new historical pack here.

- Do not claim reconstruction accuracy unless the brief specifies a researched period, region, role, and appropriate garments.
- If the scene is historically nonspecific, label it as historically inspired or cinematic according to Historical Creative Modes.
- Keep useful relationships such as manuscript attention, hand-to-page contact, composed posture, and sleeve space, without treating them as verified period reconstruction.
- Do not generalize East Asian or other cultural pose traditions into universal behavior rules.
- Do not write gesture-to-emotion facts such as “crossed arms mean defensiveness.” Describe the visible action. If the brief requires a mood, state the mood separately as a creative intention. Scholarly emotion-perception work used in research concerns primarily facial expression, not a validated universal body-gesture system.

## Agent guidance versus provider prompt

This resource explains mechanisms to the authoring agent. The provider-facing prompt should describe the actual figure, action, object contact, and composition.

Prefer observable language:

- “standing with weight on one leg”
- “seated, one hand resting on the open book”
- “walking forward, then glancing back over the turned shoulder”
- “both looking at the letter between them”

Keep specialist reminders in the agent-facing resource. Avoid unnecessary provider phrases such as “each hand has a job,” “the pose supports the narrative,” “this is not a fashion pose,” or “the camera should prove the support relationship.”

Use professional terms in the prompt only when they add visible meaning. Keep pose language proportional to the requested image. Preserve a negative constraint only when it prevents a likely failure, such as an impossible neck turn, a floating sit, or an invented interaction.

## Distilled vocabulary

Use these terms in agent reasoning when they sharpen the decision. In the provider prompt, prefer the observable relationship.

| Term | Use when it helps choose | Provider-facing preference |
|---|---|---|
| Support / weight-bearing contact | Standing, sitting, leaning, carrying | Name the foot, seat, hand, or surface that carries the figure |
| Transitional movement | Walk, turn, reach, rise | Name the mid-action and any continuing cloth or hair motion |
| Look-back / returning gaze | Attention returns after the body has moved | Describe how far the head, torso, or whole body turns |
| Purposeful or resting hands | Hands are visible | Name the object, cloth, or rest surface |
| Garment response | Clothing matters | Name silhouette, hem, sleeve, or drape as the pose reveals it |
| Shared attention | Interaction is intended | Name the shared object, partner, or exchange |
| Independent staging | Figures share a scene without interacting | Keep each figure’s own action and attention |
| Restraint | Quiet portrait or composed historical gesture | Describe small coordinated cues, not a blank or sad default |

Usually skip decorative jargon in provider prompts unless the user asked for the term: contrapposto, line of action, model pose, elegant hands, confident stance.

## Compact examples

These examples show authoring applicability only. They do not prove image-generation effectiveness.

### Example A — Garment-led fashion movement

Agent note: retrieve this guide because the coat’s line and movement are load-bearing. Photographic Direction still owns full-length framing.

```text
Create a full-length fashion portrait of one adult wearing a long charcoal wool coat over a dark knit and straight trousers. The figure is caught mid-step, weight transferring onto the forward leg, coat hem swinging with the stride. One hand is in a coat pocket; the other holds the lapel lightly so the shoulder line and opening remain readable. Hair and hem still carry the previous motion. Frame the full figure with foot clearance.
```

### Example B — Flexible look-back

Agent note: the glance can ride on a modest head turn or a larger coordinated turn, depending on how far the body has already rotated. Do not lock every look-back to one sequence.

```text
Create an evening photograph of one adult walking through a covered city arcade. The body continues forward and turns enough for a glance back over the near shoulder; the head follows the turned shoulders rather than twisting past them. One hand holds a lidded drink at waist height; the other swings with the step. A light overshirt shifts with the turn. The glance is brief.
```

### Example C — Historically inspired seated scholar

Agent note: this scene is historically nonspecific. Label it historically inspired. Do not call it a reconstruction. Historical Creative Modes and wardrobe references still own period, occasion, and garment authority if the user later specifies them.

```text
Create a historically inspired interior portrait of one adult scholar seated at a wooden desk, wearing wide-sleeved robes of unspecified period. The figure sits upright, pelvis supported by the chair, torso quiet, head slightly lowered toward an open manuscript. Wide sleeves fall from relaxed arms; one hand steadies the page, the other rests near the book without covering the text. Gaze stays on the manuscript. Keep sleeve space, desk contact, and composed attention readable.
```

### Example D — Intended interaction versus independent staging

Interaction intended:

```text
Create a waist-up photograph of two adults seated at a kitchen table. Both faces remain readable. They lean slightly toward an open letter lying between them. The person on the left holds the page edge; the person on the right points to a line without covering the writing. Both look at the letter.
```

Independent figures sharing a scene:

```text
Create a street photograph of two adults walking on the same pavement, each occupied with a separate errand. The nearer person reads a phone; the farther person carries a tote and looks ahead. They share the sidewalk without exchanging a glance or gesture.
```

## Cross-references (do not duplicate)

| Resource | Pose and gesture interface |
|---|---|
| `photographic_direction.md` | Viewpoint, framing, focus, dual-subject sharpness, motion appearance |
| `selective_character_preservation.md` | Identity and property locks; `pose` role isolation |
| `historical_creative_modes.md` | Reconstruction vs cinematic vs editorial vs fine-art labeling |
| Wardrobe references | Clothing construction, layering, and textile relationships |
| `selective_visual_hierarchy.md` | Attention priority when one subject or object should dominate |
| Director Gate (`references/core/director_gate.json`) | Existing questions for moment, action, gaze, body weight, hands, and prop interaction |

## Limitations

- Gestures do not universally encode specific emotions.
- Generated images may ignore or distort pose instructions.
- Cultural, historical, and individual variation remain.
- This resource does not establish generated-image effectiveness, improved anatomy, better hands, higher pose fidelity, token savings, or fewer generation attempts.
- Existing Director Gate questions, reference roles, and `core_poses.json` remain in force; this guide does not replace them.
