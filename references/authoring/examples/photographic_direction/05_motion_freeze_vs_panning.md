# PHOTO-E — Frozen movement versus panning

| Field | Value |
|---|---|
| Route classification | `MANUAL_AUTHORING` |
| Typical use | Sportswear / action appearance choice |
| Framing / aspect | Brief-driven |

## When to use

The brief needs a deliberate motion appearance. **Select exactly one** treatment before writing the final provider-facing prompt.

## When not to use

Do not leave freeze / panning / localized blur as unresolved alternatives in the submitted prompt.

## Template (after choosing one treatment)

```text
Create an adult sportswear action still. Shot size: full-length or three-quarter body as briefed.
Selected motion treatment: [FREEZE | PANNING | LOCALIZED_BLUR].

If FREEZE: mid-stride with sharp limb edges and crisp fabric folds; no motion trails; no background panning streaks.
If PANNING: subject relatively sharp while the background shows directional horizontal streaks.
If LOCALIZED_BLUR: body mostly sharp with intentional blur only on [named moving element].

Camera height: [eye-level | slightly low]. Focus: designated subject plane sharp under the chosen treatment. Light: [MOTIVATED]. Aspect: [ASPECT RATIO AS BRIEFED].

Do not assert real shutter speeds as capture facts; describe observable motion appearance.
Do not submit mutually exclusive motion treatments in one prompt.
```
