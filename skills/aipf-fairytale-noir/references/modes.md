# Mode selection (FN-01..08)

Research labels only—not production StylePack IDs. Levels differ; do not treat all eight as one mutually exclusive axis.

## Catalog

| ID | Label | Level | Mechanism | Palette tendency | Evidence maturity |
|---|---|---|---|---|---|
| FN-01 | Romantic | Emotional/narrative | Forbidden invitation / threshold yearning | burgundy / midnight blue / antique gold | Gallery: CR-019 primary |
| FN-02 | Folkloric | Emotional/narrative | Woodland ordeal / rustic myth / ritual path | forest green / umber / parchment | Research-only (unvalidated as primary) |
| FN-03 | Gothic | Emotional/narrative | Confinement / cursed or austere architecture | charcoal / oxblood / tarnished silver | Secondary staging in CR-019 only |
| FN-04 | Ethereal | Emotional/narrative | Liminal apparition; fragile luminosity | pearl / silver / glacier blue | Gallery: CR-022 primary |
| FN-05 | Couture | Application lane | Fashion/wardrobe as principal; glamorous danger | obsidian / champagne gold / wine | Gallery: CR-020 |
| FN-06 | Surreal | Emotional/narrative | Dream logic / impossible space / altered reflection | indigo / violet / pale ivory | Research-only; high control difficulty |
| FN-07 | Monochromatic | Palette treatment | Value structure over hue | black / gray / silver | Research-only treatment |
| FN-08 | Storybook | Medium/presentation | Illustration / page-like narrative beat | sepia / muted teal / old gold | Research-only medium |

## Selection algorithm

1. **Explicit user mode** — honor unless it violates hard constraints (e.g. requested gore spectacle vs pilot default). Confirm conflicts.
2. **Infer primary** when unspecified:
   - garden / threshold / forbidden invitation → FN-01
   - forest / ritual / rustic myth / well / village ordeal → FN-02
   - ruin / castle / stone confinement as *story* → FN-03
   - mist / apparition / insect liminal / fragile glow → FN-04
   - garment / runway / couture / wardrobe principal → FN-05
   - impossible architecture / dream logic / altered physics → FN-06
   - user asks B&W / monochrome / silver-screen → FN-07 as treatment
   - illustration / engraving / storybook page → FN-08 as medium
3. **Secondary** — prefer orthogonal levels (emotional + treatment, emotional + medium, emotional + couture application). Architecture may be **staging** under another primary (FN-01 with restrained FN-03 geometry) without dual primaries.
4. **Ask** only when unresolved conflict changes outcome (Ethereal bloom vs hard Gothic dread both as primary; photoreal vs storybook; horror vs restrained unease).

## Combination rules

**Allowed:** emotional primary + FN-07; emotional primary + FN-08; emotional primary + FN-05 application; primary + restrained architectural staging.

**Discouraged:** two fighting emotional primaries without user confirmation.

**Forbidden as defaults:** horror gore; crushed blacks; signature-motif dumping.

## Honesty

Do not claim equal visual validation for all modes. Prefer language like “exploratory FN-02 direction” when using research-only modes.
