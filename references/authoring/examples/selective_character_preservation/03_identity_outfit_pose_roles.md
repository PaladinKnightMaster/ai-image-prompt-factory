# Example C — Separate identity, outfit, and pose roles

| Field | Value |
|---|---|
| Route classification | `MANUAL_AUTHORING` |
| Typical use | Conflicting or multi-role references that need isolation restated |
| Aspect ratio (example) | 4:5 |

## When to use

Brief attaches distinct references for face, garments, and body orientation—or text must simulate that separation.

## Template

```text
Classification: MANUAL_AUTHORING (optional multi-role isolation).

Ref-A supplies identity only. Outfit-Ref supplies outfit only. Pose-Ref supplies pose only.

Conflict priority: identity wins for face/age; outfit wins for garments/layering/materials; pose wins for body orientation and gesture. Do not import unassigned properties across references.

Required invariants: recognizable facial identity from Ref-A; adult age presentation if stated.

Authorized changes: garments follow Outfit-Ref within [PERIOD] bounds if also historically constrained; pose follows Pose-Ref.

Create a single adult living portrait in [SETTING] with wardrobe and pose as assigned. Camera: vertical 4:5. Light: [MOTIVATED LIGHT].
```
