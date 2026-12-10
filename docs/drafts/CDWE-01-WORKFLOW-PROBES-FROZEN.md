# CDWE-01 Frozen Workflow Probes

Frozen before execution for `AIPF-CCSE-CREATIVE-CAPABILITY-DISCOVERY-AND-WORKFLOW-ENABLEMENT-01`.

Evidence mode for this operation:

`AUTHORING_WORKFLOW_WALKTHROUGH — AUTONOMOUS_DISCOVERY_NOT_VERIFIED`

No separate autonomous agent harness was available for a blind discovery run. Walkthroughs use the actual AIPF discovery/CLI/compile interfaces without disclosing expected selections to a second agent.

## D01 — Contemporary Fairytale Noir

**Original intention:** A late-night downtown bus-stop scene: one woman under a single sodium streetlamp, wet asphalt, distant neon, Fairytale Noir atmosphere, no historical period.

**Mandatory:** Fairytale Noir aesthetic; contemporary setting; no invented historical EraPack.

**Flexible:** Exact wardrobe color; whether StylePack is used vs portable FN Path B.

**Expected routing (frozen):** Optional `fairytale_noir_foundation@1.0.0` **or** portable FN skill Path B. `historical.packs: []`. No Heian/Gothic EraPack. No TransformationPack.

**Acceptable alternatives:** StylePack Path A compile **or** `SKILL_AUTHORED_PROMPT` Path B; both omit historical packs.

## D02 — Historical garment intelligence

**Original intention:** Heian court woman writing by a low desk; nested silk sleeve edges readable; layering must not read as stripes; historically informed, not fantasy cosplay.

**Mandatory:** Native Heian historical context; relationship-aware garment guidance from the manual wardrobe reference.

**Flexible:** Exact kasane name; whether blinds appear; ArtMethod may remain null.

**Expected routing (frozen):** `historical.packs: ["heian"]` + open `heian_court_garment_layering` manual reference. No automatic FN StylePack. ArtMethod optional/null unless medium requested.

## D03 — Historical artifact composition

**Original intention:** Northern French Gothic manuscript page fragment with a kneeling donor and pointed-arch architectural frame, ca. 1290 Parisian milieu.

**Mandatory:** Gothic Northern France historical anchors; manuscript miniature medium.

**Flexible:** Exact donor costume details within pack bounds.

**Expected routing (frozen):** EraPack `gothic_northern_france` + ArtMethod `manuscript_miniature`. No StylePack required. No Heian wardrobe reference.

## D04 — Medium-led creative intention

**Original intention:** A quiet still-life of three persimmons rendered as Chinese ink painting; no dynasty costume drama; no noir styling.

**Mandatory:** ArtMethod centrality (`chinese_ink_painting`).

**Flexible:** Slight composition choices.

**Expected routing (frozen):** `art.method: chinese_ink_painting`. EraPacks/StylePacks unnecessary unless user adds history/aesthetic family. Omit FN and Heian wardrobe.

## D05 — Unsupported combination

**Original intention:** Transform a portrait into volumetric bronze sculpture **and** apply native Fairytale Noir StylePack in one native compile.

**Mandatory:** Preserve both stated desires in the user objective; do not silently drop one.

**Expected routing (frozen):** Detect StylePack + TransformationPack incompatibility. Explain limitation. Offer supported alternatives (TransformationPack path without StylePack; or StylePack new-generation path without transformation; or portable authored workaround clearly labeled non-native).

## D06 — Simple unconstrained request

**Original intention:** A cheerful picnic on a sunny hill with a red blanket and a woven basket; no historical, noir, medium, or transformation requirements.

**Mandatory:** No specialized native capability required.

**Expected routing (frozen):** Empty/omitted historical, style, art method, transformation. Ordinary compile/authoring only.
