# Discovery indexes

Small entry point for creative capability discovery.

| Resource | Role |
|---|---|
| `manual_authoring_index.json` | Machine-readable index of portable skills and manual/shared authoring resources that are **not** native runtime packs |
| [docs/CREATIVE_CAPABILITY_DISCOVERY.md](../../docs/CREATIVE_CAPABILITY_DISCOVERY.md) | Human/agent routing guidance, selection rules, compatibility contracts |
| `aipf capabilities` / `aipf.discovery` | Unified listing that **derives** native packs from registries and merges this manual index |

Native EraPacks, StylePacks, ArtMethods, and TransformationPacks remain authoritative
in their own registries. Do not treat this folder as a second source of truth for
runtime pack definitions.
