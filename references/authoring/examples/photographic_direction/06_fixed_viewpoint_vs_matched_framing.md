# PHOTO-F — Fixed-viewpoint versus matched-framing comparison

| Field | Value |
|---|---|
| Route classification | `MANUAL_AUTHORING` |
| Typical use | Educational comparative authoring |
| Presentation | Prefer separately authored images; multi-panel is not a controlled capture guarantee |

Each arm must be **independently sufficient** in a fresh conversation: restate the shared scene, subject, pose, lighting intent, and invariants. Do not rely only on “same as the other arm.” Do not promise cross-generation character or scene continuity.

## Pattern A — Fixed-viewpoint FOV

**Hold:** viewpoint, camera orientation, scene geometry, subject pose, recording-format convention, lighting intent.  
**Change:** intended FOV / framing only.

```text
COMPARISON ARM — FIXED VIEWPOINT / WIDER FOV
Shared scene (restate fully): [SUBJECT], [SETTING], [POSE], [LIGHT]. Recording format / aspect: [ASPECT RATIO AS BRIEFED].
Invariants held: same viewpoint and camera orientation; same scene geometry and pose; same lighting intent.
Change: wider field of view so more environment is included and the subject occupies less of the frame. Perspective geometry unchanged.
Focus: [FOCUS TARGET]. Do not claim optical control beyond requested appearance.
```

```text
COMPARISON ARM — FIXED VIEWPOINT / NARROWER FOV
Shared scene (restate fully): [SUBJECT], [SETTING], [POSE], [LIGHT]. Recording format / aspect: [ASPECT RATIO AS BRIEFED].
Invariants held: same viewpoint and camera orientation; same scene geometry and pose; same lighting intent.
Change: narrower field of view so the subject is larger in frame with less environment. Perspective geometry unchanged.
Focus: [FOCUS TARGET]. Do not claim optical control beyond requested appearance.
```

## Pattern B — Matched-framing distance + FOV (coupled)

**Hold:** approximate subject coverage and relevant shared scene properties.  
**Change:** camera distance and FOV together — not focal-length-only causation.

```text
COMPARISON ARM — MATCHED FRAMING / CLOSER + WIDER
Shared scene (restate fully): [SUBJECT], [SETTING], [POSE], [LIGHT]. Aspect: [ASPECT RATIO AS BRIEFED].
Hold approximate subject coverage: [e.g. head-and-shoulders].
Coupled change: move closer and use a wider field of view to keep that coverage. Expect stronger near/far size exaggeration.
Focus/light as restated above. Not a focal-length-only intervention.
```

```text
COMPARISON ARM — MATCHED FRAMING / FARTHER + NARROWER
Shared scene (restate fully): [SUBJECT], [SETTING], [POSE], [LIGHT]. Aspect: [ASPECT RATIO AS BRIEFED].
Hold approximate subject coverage: [e.g. head-and-shoulders].
Coupled change: step farther and use a narrower field of view to keep that coverage. Expect flatter relative size relationships.
Focus/light as restated above. Not a focal-length-only intervention.
```

## Limits of inference

Do not attribute matched-framing differences to focal length alone. Multi-panel grids do not guarantee independent controlled captures, labels, or subject continuity.
