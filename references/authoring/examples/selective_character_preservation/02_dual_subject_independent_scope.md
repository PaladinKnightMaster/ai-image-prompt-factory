# Example B — Independent dual-subject historical studio

| Field | Value |
|---|---|
| Route classification | `MANUAL_AUTHORING` |
| Typical use | Two adults; distinct identity and wardrobe responsibilities |
| Aspect ratio (example) | 4:5 |

## When to use

Multiple subjects with different identity anchors and/or subject-specific wardrobe or props.

## Notes

Native compile can list multiple `identity` roles. Subject-indexed wardrobe/pose contracts are **not** native; keep bindings in clear text. This is not a claim of subject-indexed compilation.

## Template

```text
Classification: MANUAL_AUTHORING (optional dual-subject scope enrichment).

Subject Left: identity ONLY from Ref-A; wardrobe W-Left as specified; [optional prop P-Left].
Subject Right: identity ONLY from Ref-B; wardrobe W-Right as specified; [optional prop P-Right].

Shared only: environment, lighting grammar, aspect ratio, and overall studio aesthetic.
Relative arrangement: Left / Right as stated; keep clear spatial separation.

Required invariants: two distinct adult faces; adult age presentation; living photographic subjects; exact subject count two.

Authorized changes: period-informed wardrobe and identity-safe period hair per subject.

Forbidden: facial blending, identity exchange, wardrobe exchange, subject duplication, merging into one person.

Creative mode: [A/B/C/D as defined in historical_creative_modes.md]. Do not invent unverified rank markers.

Create one historical studio scene with two adults: [SETTING]. Camera: vertical 4:5, wide enough for both. Light: [MOTIVATED LIGHT].
```
