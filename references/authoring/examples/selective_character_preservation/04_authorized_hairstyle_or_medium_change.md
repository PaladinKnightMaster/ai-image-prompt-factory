# Example D — Authorized hairstyle or artistic-medium adaptation

| Field | Value |
|---|---|
| Route classification | `MANUAL_AUTHORING` |
| Typical use | Face locked while hair or whole-frame medium changes |
| Aspect ratio (example) | 4:5 |

## When to use

Brief explicitly changes a normally preserved attribute (hairstyle) or converts the frame through an ArtMethod / style medium while keeping likeness intent.

## Variants

### D1 — Hairstyle change (living photoreal)

```text
Classification: MANUAL_AUTHORING (optional authorized-change enrichment).

Ref-A supplies identity only. [Optional Hair-Ref supplies hairstyle only.]

Required invariants: facial identity from Ref-A; adult age presentation; living photographic medium.

Authorized change: hairstyle becomes [TARGET ARRANGEMENT]; do not preserve modern reference hair arrangement. Wardrobe may adapt to [PERIOD] as stated.

Adaptable: pose, expression, camera, lighting.
```

### D2 — Full-frame medium change

```text
Classification: MANUAL_AUTHORING (optional medium-adaptation enrichment).

Ref-A supplies identity only for likeness continuity into the new medium.

Authorized change: render the entire image as [ART METHOD / MEDIUM]. Likeness intent continues as medium-appropriate resemblance—not photographic skin.

Do not treat this template as object-scoped medium control for mixed photographic+artifact scenes; see multistage_artifact_transform.md for mixed living+object cases.
```
