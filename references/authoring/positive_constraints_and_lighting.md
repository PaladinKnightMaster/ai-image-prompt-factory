# Positive constraint preservation and lighting topology

Authoring-layer guidance for AIPF Creative Constraint Intelligence (CCI). Applies to general AIPF authoring and creative skills. Not a StylePack, not a compiler change, not a claim of physical light-transport accuracy.

For selective subject priority, optical vs painterly recession, and layered-focus hierarchy (without forcing blur or monochrome), see also `references/authoring/selective_visual_hierarchy.md`.

Use when the user states **mandatory visual requirements**—especially singular emitters, exclusivity, or required dark/uncertain regions. Do **not** force cardinality analysis onto flexible aesthetic briefs.

For camera geometry, FOV, shot framing, focus/motion appearance, and comparative photography, see also `references/authoring/photographic_direction.md`.

## Positive constraints vs other instruction classes

Distinguish, silently if possible:

| Class | Meaning | Authoring duty |
|---|---|---|
| **Mandatory requirement** | Must appear / must hold | Preserve literally; do not dilute with decoration |
| **Explicit prohibition** | Must not appear | Keep; do not reintroduce via “atmosphere” |
| **Preference** | Soft desire | Honor if cheap; may yield to mandatories |
| **Flexible artistic decision** | Author may choose | Fill only where user left gaps |
| **Inferred default** | System habit | Never override a mandatory |

Before expanding mood, style, or “richer” lighting language, restate the **essential visual mechanism** once.

For applicable briefs, identify internally (do not dump tables into provider prompts unless asked):

1. Principal subject / environment  
2. Essential visual mechanism  
3. Required entities  
4. Explicit cardinality or exclusivity  
5. Required spatial / relational arrangement  
6. Prohibited additions  
7. Flexible aesthetic choices  

## Lighting topology

### Source cardinality (respect actual intention)

| Intent class | Meaning | Typical phrasing |
|---|---|---|
| **Exactly one active emitter** | One fixture/source emits; others present may be unlit | “exactly one active light”; name inactive fixtures |
| **One dominant / key with secondary permitted** | Key draws attention; fill/bounce/secondary allowed | “dominant key”; “secondary fill allowed” |
| **Multiple deliberate actives** | Several emitters intended | Do **not** force singularity |
| **Unspecified** | No special cardinality | Do **not** invent a single-source lock |

Do **not** reinterpret every “key light” or “one soft light” as forbidding all other illumination modes without reading the brief. If the brief says *one soft light source draws you…* and leaves fixtures unspecified, treat **active emission cardinality** as mandatory unless the user clearly allows secondary lights.

### Source role (do not equate terms)

- **Artificial active emitter** — a powered or burning practical that is on (lantern, lamp, fire, lit sconce)  
- **Environmental illumination** — daylight, moonlight, sky glow, or weather light; **not automatically** a second artificial emitter  
- **Unlit fixture** — visible hardware that must **not** emit  
- **Reflected / bounce / ambient fill** — light from surfaces; **not automatically** a second independent emitter  
- **Transmitted glow** — through glass/shade of the **same** active source  
- **Specular highlight** — material response; **not** a separate source  
- **Non-emissive illuminated surface** — a wall, face, or object that is lit; **not** an emitter  
- **Apparently luminous surface** — if it behaves as an independent powered emitter, count it  

A visible luminous moon is **environmental illumination**, not by itself a violation of a single-artificial-practical arrangement. When that topology is intended, prefer an explicit requirement such as *one active artificial lantern; moonlight permitted as environmental illumination*. Do **not** treat that arrangement as a universal rule for Selective Visual Hierarchy or for every lighting brief.

“Secondary ambient” is **ambiguous**. Prefer: *soft fill from walls/ceiling bounce of the single active source* when singularity is mandatory. Avoid wording that sounds like a second powered fixture unless the user allowed it.

### Spatial placement

State where the active source sits relative to corridor axis, subject, walls, and the focal destination (e.g. mid-hall draw; far end unresolved).

### Fixture state

When singularity matters, say which visible fixtures stay **off**. Keep believable architecture; do not strip sconces just because they must not glow.

### Shadow and narrative hierarchy

Preserve required dark/uncertain regions. Lighting should invite attention without revealing what must stay withheld.

## Clarification vs silent reinterpretation

Ask a short clarifying question only when mutually exclusive readings change the image (e.g. “exactly one powered fixture” vs “one key plus allowed fill lights”). Do not silently convert a singular-emitter brief into multi-source spectacle.

## CQA reminders

- No ops/evaluation language in provider-facing text  
- No keyword-count “lint” as proof of compliance  
- Prefer semantic precision over prompt inflation  
- Path A: do not strip compiler sections; if emission weakens a mandatory, record the limitation  
- Path B: honest `SKILL_AUTHORED_PROMPT` labeling  

## Visual-effectiveness caveat

Improved authoring improves **instruction clarity**. It does **not** by itself prove provider adherence. Visual repair requires separately authorized generation.
