"""Unified creative capability discovery helpers.

Derives native capability summaries from authoritative registries and merges
manual/portable authoring resources from
``references/discovery/manual_authoring_index.json``.

Discovery metadata is for humans and authoring agents. It must not be dumped
into provider-facing prompts unless the content is intentionally creative.
"""
from __future__ import annotations

from .io import load_json
from .styles import list_style_packs

MANUAL_INDEX_PATH = "references/discovery/manual_authoring_index.json"
ERA_REGISTRY_PATH = "references/eras/registry.json"
ART_REGISTRY_PATH = "references/art-methods/registry.json"
TRANSFORM_REGISTRY_PATH = "references/transformations/registry.json"

CLASS_NATIVE = "NATIVE_RUNTIME_CAPABILITY"
CLASS_PORTABLE = "PORTABLE_CREATIVE_SKILL"
CLASS_MANUAL = "MANUAL_AUTHORING_REFERENCE"
CLASS_SHARED = "SHARED_AUTHORING_GUIDANCE"
CLASS_EXAMPLE = "ILLUSTRATIVE_EXAMPLE"
CLASS_RESEARCH = "RESEARCH_ONLY"

STYLEPACK_COMPATIBILITY = {
    "cardinality": "zero_or_one",
    "selection_field": "style.packs",
    "version_selection": "id_or_id@version supported against registered document version",
    "required_semantic_spec_version_when_selected": "3.6",
    "compiler_version_when_selected": "3.7.0",
    "compiler_version_when_absent": "3.2.0",
    "supported_route": "new_generation",
    "unsupported_with": [
        "TransformationPack",
        "attribute_contract (APCC)",
        "art_method_emission_contract=state_aware_v1",
        "non-new_generation routes",
    ],
    "combinable_with": [
        "EraPack via historical.packs (bare ids)",
        "ArtMethod via art.method when requested",
    ],
}

ERAPACK_VERSION_CONTRACT = {
    "document_version_metadata": True,
    "selection_interface": "bare_id_only",
    "id_at_version_supported": False,
    "receipt_emits_erapack_version": False,
    "multi_version_retention": "architectural_backlog_not_implemented",
}


def manual_authoring_index() -> dict:
    return load_json(MANUAL_INDEX_PATH)


def _era_rows() -> list[dict]:
    registry = load_json(ERA_REGISTRY_PATH)
    rows: list[dict] = []
    for entry in registry.get("packs", []):
        pid = entry["id"]
        doc = load_json(entry["path"])
        rows.append(
            {
                "id": pid,
                "classification": CLASS_NATIVE,
                "family": "EraPack",
                "title": doc.get("name") or pid,
                "path": entry["path"],
                "version": doc.get("version"),
                "runtime_loader": True,
                "selection": 'historical.packs: ["' + pid + '"] (bare id only)',
                "purpose": (doc.get("summary") or doc.get("scope_note") or "")[:280],
                "applicable_intentions": [
                    f"historical/cultural context for {doc.get('name') or pid}",
                    f"period/region anchors ({doc.get('period') or 'see pack'}; {doc.get('region') or 'see pack'})",
                    *(
                        [
                            "period wardrobe, garment, and dress anchors when historically required"
                        ]
                        if doc.get("wardrobe")
                        else []
                    ),
                ],
                "exclusions": [
                    "Do not treat genre overlays as dynasties",
                    "Do not invent EraPack ids",
                    "Do not advertise id@version EraPack selection (unsupported)",
                ],
                "compatibility_notes": [
                    ERAPACK_VERSION_CONTRACT["selection_interface"],
                    "May combine with StylePack on new_generation when StylePack rules allow",
                ],
                "pack_type": doc.get("pack_type"),
                "period": doc.get("period"),
                "region": doc.get("region"),
                "documentation": [
                    "references/eras/registry.json",
                    "docs/CREATIVE_CAPABILITY_DISCOVERY.md",
                ],
                "evidence_maturity": "native_runtime_pack",
                "distribution": "packaged_in_resource_inventory",
            }
        )
    return rows


def _art_method_rows() -> list[dict]:
    registry = load_json(ART_REGISTRY_PATH)
    rows: list[dict] = []
    for entry in registry.get("methods", []):
        mid = entry["id"]
        doc = load_json(entry["path"])
        rows.append(
            {
                "id": mid,
                "classification": CLASS_NATIVE,
                "family": "ArtMethod",
                "title": doc.get("name") or mid,
                "path": entry["path"],
                "version": doc.get("version"),
                "runtime_loader": True,
                "selection": f'art.method: "{mid}" with artifact_form/state when applicable',
                "purpose": (doc.get("scope_note") or doc.get("material") or "")[:280],
                "applicable_intentions": [
                    f"medium/artifact realization via {doc.get('name') or mid}",
                ],
                "exclusions": [
                    "Do not select an ArtMethod merely because a brief sounds historical",
                    "Illustrated appearance alone does not require a physical medium method",
                ],
                "compatibility_notes": [
                    "Independent from EraPack and StylePack families",
                    "state_aware_v1 is incompatible with TransformationPack and with StylePack selection",
                ],
                "documentation": [
                    "references/art-methods/registry.json",
                    "docs/CREATIVE_CAPABILITY_DISCOVERY.md",
                ],
                "evidence_maturity": "native_runtime_pack",
                "distribution": "packaged_in_resource_inventory",
            }
        )
    return rows


def _transformation_rows() -> list[dict]:
    registry = load_json(TRANSFORM_REGISTRY_PATH)
    rows: list[dict] = []
    for entry in registry.get("packs", []):
        tid = entry["id"]
        doc = load_json(entry["path"])
        rows.append(
            {
                "id": tid,
                "classification": CLASS_NATIVE,
                "family": "TransformationPack",
                "title": doc.get("name") or tid,
                "path": entry["path"],
                "version": doc.get("version") or registry.get("version"),
                "runtime_loader": True,
                "selection": f'transformation.pack_id: "{tid}" with art method/artifact requirements',
                "purpose": (
                    doc.get("summary")
                    or doc.get("description")
                    or (
                        f"{doc.get('source_representation')} → {doc.get('target_representation')}"
                        if doc.get("source_representation") and doc.get("target_representation")
                        else ""
                    )
                )[:280],
                "applicable_intentions": [
                    "representation transformation from portrait/source to declared target form",
                ],
                "exclusions": [
                    "Unsupported with native StylePack selection in the first StylePack land",
                ],
                "compatibility_notes": [
                    "Requires explicit art method and artifact form",
                    "Incompatible with StylePack selection and with state_aware_v1",
                ],
                "documentation": [
                    "references/transformations/registry.json",
                    "docs/CREATIVE_CAPABILITY_DISCOVERY.md",
                ],
                "evidence_maturity": "native_runtime_pack",
                "distribution": "packaged_in_resource_inventory",
            }
        )
    return rows


def _style_rows() -> list[dict]:
    rows: list[dict] = []
    for entry in list_style_packs():
        rows.append(
            {
                "id": entry["id"],
                "classification": CLASS_NATIVE,
                "family": "StylePack",
                "title": entry["name"],
                "path": entry["path"],
                "version": entry["version"],
                "runtime_loader": True,
                "selection": (
                    f'style.packs: ["{entry["id"]}@{entry["version"]}"] '
                    "with semantic_spec.version 3.6; cardinality zero or one"
                ),
                "purpose": "Native aesthetic StylePack; see pack document and docs/STYLEPACKS.md",
                "applicable_intentions": [
                    "aesthetic direction without inventing historical EraPacks",
                ],
                "exclusions": STYLEPACK_COMPATIBILITY["unsupported_with"],
                "compatibility_notes": [
                    f"supported_route={STYLEPACK_COMPATIBILITY['supported_route']}",
                    f"compiler_when_selected={STYLEPACK_COMPATIBILITY['compiler_version_when_selected']}",
                    "Do not force StylePack selection onto briefs that only need history or medium",
                ],
                "status": entry["status"],
                "documentation": [
                    "docs/STYLEPACKS.md",
                    "references/styles/registry.json",
                ],
                "evidence_maturity": "native_runtime_pack",
                "distribution": "packaged_in_resource_inventory",
            }
        )
    return rows


def _manual_rows() -> list[dict]:
    index = manual_authoring_index()
    rows: list[dict] = []
    for entry in index.get("resources", []):
        row = dict(entry)
        row.setdefault("family", entry.get("classification"))
        rows.append(row)
    return rows


def list_creative_capabilities(
    *,
    family: str | None = None,
    classification: str | None = None,
) -> list[dict]:
    """Return a progressive-disclosure catalog of creative resources.

    Native rows are derived from registries. Manual/portable rows come from the
    discovery index. Filters are optional exact matches on ``family`` or
    ``classification``.
    """
    rows = _era_rows() + _style_rows() + _art_method_rows() + _transformation_rows() + _manual_rows()
    if family:
        rows = [r for r in rows if r.get("family") == family]
    if classification:
        rows = [r for r in rows if r.get("classification") == classification]
    return rows


def find_capabilities(*, text: str | None = None, resource_id: str | None = None) -> list[dict]:
    """Locate catalog rows by exact id or simple casefold substring match on id/title/path/purpose."""
    rows = list_creative_capabilities()
    if resource_id:
        return [r for r in rows if r.get("id") == resource_id]
    if not text:
        return rows
    tokens = [t for t in text.casefold().replace("-", " ").replace("_", " ").split() if t]
    scored: list[tuple[int, dict]] = []
    for row in rows:
        parts = [
            str(row.get(k) or "")
            for k in ("id", "title", "path", "purpose", "selection")
        ]
        parts.extend(str(x) for x in (row.get("applicable_intentions") or []))
        hay = " ".join(parts).casefold().replace("-", " ").replace("_", " ")
        if not tokens:
            scored.append((0, row))
            continue
        hits = sum(1 for token in tokens if token in hay)
        # Prefer exact multi-token hits; still surface partial family matches so
        # queries like "gothic manuscript" can locate EraPack + ArtMethod together.
        if hits == len(tokens) or hits > 0:
            scored.append((hits, row))
    scored.sort(key=lambda item: (-item[0], str(item[1].get("id") or "")))
    return [row for _, row in scored]


def discovery_summary() -> dict:
    """Compact entry-point summary for CLI/API consumers."""
    rows = list_creative_capabilities()
    counts: dict[str, int] = {}
    for row in rows:
        key = row.get("family") or row.get("classification") or "unknown"
        counts[key] = counts.get(key, 0) + 1
    return {
        "entry_points": {
            "documentation": "docs/CREATIVE_CAPABILITY_DISCOVERY.md",
            "manual_index": MANUAL_INDEX_PATH,
            "cli": "aipf capabilities",
            "api": "aipf.discovery.list_creative_capabilities",
            "root_skill": "SKILL.md",
            "stylepacks_cli": "aipf stylepacks",
        },
        "counts": counts,
        "total": len(rows),
        "stylepack_compatibility": STYLEPACK_COMPATIBILITY,
        "erapack_version_contract": ERAPACK_VERSION_CONTRACT,
        "progressive_disclosure": [
            "Start with docs/CREATIVE_CAPABILITY_DISCOVERY.md or aipf capabilities --summary",
            "Identify relevant families only",
            "Load specialist guidance only when the brief requires it",
            "Do not bulk-load all inventoried knowledge resources",
            "Keep discovery metadata out of provider prompts",
        ],
    }


def heian_garment_authoring_path() -> dict:
    """Concrete discovery path for the Heian manual garment reference."""
    matches = find_capabilities(resource_id="heian-court-garment-layering-v1")
    era = find_capabilities(resource_id="heian")
    return {
        "native_era_pack": era[0] if era else None,
        "manual_authoring_reference": matches[0] if matches else None,
        "recommended_steps": [
            "Select historical.packs: [\"heian\"] when period anchors are required",
            "Open references/wardrobe/heian_court_garment_layering.json for relationship-aware garment authoring",
            "Translate actionable visual language into request/director; do not expect automatic runtime emission",
            "Validate/compile via aipf recipe or aipf compile as applicable",
        ],
    }
