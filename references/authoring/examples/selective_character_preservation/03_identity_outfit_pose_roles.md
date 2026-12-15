# Example C — Separate identity, outfit, and pose roles

| Field | Value |
|---|---|
| Route classification | `MANUAL_AUTHORING` |
| Typical use | Conflicting or multi-role references that need isolation restated |
| Framing / aspect | Use the brief’s requested framing and aspect ratio (illustrative placeholder below) |

Route classification and discovery metadata belong in this authoring note—not inside the provider-facing template.

## When to use

Brief attaches distinct references for face, garments, and body orientation—or text must simulate that separation.

## Template

```text
Ref-A supplies identity only. Outfit-Ref supplies outfit only. Pose-Ref supplies pose only.

Conflict priority: identity wins for face/age; outfit wins for garments/layering/materials; pose wins for body orientation and gesture. Do not import unassigned properties across references.

Required invariants: recognizable facial identity from Ref-A; adult age presentation if stated.

Authorized changes: garments follow Outfit-Ref within [PERIOD] bounds if also historically constrained; pose follows Pose-Ref.

Create a single adult living portrait in [SETTING] with wardrobe and pose as assigned. Camera: [FRAMING], [ASPECT RATIO AS BRIEFED]. Light: [MOTIVATED LIGHT].
```
