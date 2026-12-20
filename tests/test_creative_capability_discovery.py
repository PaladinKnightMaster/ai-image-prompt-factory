"""Creative capability discovery surface and maintenance checks."""
from __future__ import annotations

import json
from pathlib import Path

from aipf.discovery import (
    CLASS_MANUAL,
    CLASS_NATIVE,
    CLASS_PORTABLE,
    CLASS_SHARED,
    ERAPACK_VERSION_CONTRACT,
    STYLEPACK_COMPATIBILITY,
    discovery_summary,
    find_capabilities,
    heian_garment_authoring_path,
    list_creative_capabilities,
    manual_authoring_index,
)
from aipf.io import load_json
from aipf.styles import list_style_packs


def test_native_counts_match_authoritative_registries():
    eras = load_json("references/eras/registry.json")["packs"]
    arts = load_json("references/art-methods/registry.json")["methods"]
    transforms = load_json("references/transformations/registry.json")["packs"]
    styles = list_style_packs()
    rows = list_creative_capabilities(classification=CLASS_NATIVE)
    by_family = {}
    for row in rows:
        by_family.setdefault(row["family"], set()).add(row["id"])
    assert by_family["EraPack"] == {r["id"] for r in eras}
    assert by_family["ArtMethod"] == {r["id"] for r in arts}
    assert by_family["TransformationPack"] == {r["id"] for r in transforms}
    assert by_family["StylePack"] == {r["id"] for r in styles}
    assert len(eras) == 14
    assert len(styles) == 1
    assert len(arts) == 12
    assert len(transforms) == 4


def test_no_duplicate_catalog_ids():
    ids = [r["id"] for r in list_creative_capabilities()]
    assert len(ids) == len(set(ids))


def test_manual_index_classifications_and_paths_exist():
    index = manual_authoring_index()
    assert index["kind"] == "manual_authoring_discovery_index"
    for entry in index["resources"]:
        assert entry["classification"] in {
            CLASS_MANUAL,
            CLASS_SHARED,
            CLASS_PORTABLE,
            "ILLUSTRATIVE_EXAMPLE",
            "RESEARCH_ONLY",
        }
        assert Path(entry["path"]).is_file()
        if entry["classification"] == CLASS_MANUAL:
            assert entry["runtime_loader"] is False


def test_heian_garment_reference_is_discoverable_without_filename_memory():
    found = find_capabilities(text="heian garment")
    ids = {r["id"] for r in found}
    assert "heian" in ids
    assert "heian-court-garment-layering-v1" in ids
    # Exact multi-token rows should rank above single-token partials.
    assert found[0]["id"] in {"heian", "heian-court-garment-layering-v1"}


def test_multi_family_find_returns_era_and_art_method():
    found = find_capabilities(text="gothic manuscript")
    ids = {r["id"] for r in found}
    assert "gothic_northern_france" in ids
    assert "manuscript_miniature" in ids
    path = heian_garment_authoring_path()
    assert path["native_era_pack"]["id"] == "heian"
    assert path["native_era_pack"]["selection"].startswith("historical.packs")
    assert "bare id" in path["native_era_pack"]["selection"]
    manual = path["manual_authoring_reference"]
    assert manual["classification"] == CLASS_MANUAL
    assert manual["runtime_loader"] is False
    assert manual["path"] == "references/wardrobe/heian_court_garment_layering.json"
    assert Path(manual["path"]).is_file()


def test_erapack_version_contract_is_honest():
    summary = discovery_summary()
    assert summary["erapack_version_contract"] == ERAPACK_VERSION_CONTRACT
    assert ERAPACK_VERSION_CONTRACT["id_at_version_supported"] is False
    heian = find_capabilities(resource_id="heian")[0]
    assert "bare id only" in heian["selection"]
    assert heian["version"] == "1.0.0"


def test_stylepack_compatibility_surface_matches_docs_contract():
    summary = discovery_summary()
    assert summary["stylepack_compatibility"] == STYLEPACK_COMPATIBILITY
    style = find_capabilities(resource_id="fairytale_noir_foundation")[0]
    assert "TransformationPack" in style["exclusions"]
    assert "new_generation" in style["selection"] or "3.6" in style["selection"]


def test_discovery_summary_entry_points():
    summary = discovery_summary()
    assert summary["total"] >= 31 + 4  # 31 native + manual/portable/shared index rows
    assert summary["entry_points"]["cli"] == "aipf capabilities"
    assert "docs/CREATIVE_CAPABILITY_DISCOVERY.md" in summary["entry_points"]["documentation"]


def test_cli_capabilities_summary(capsys):
    from aipf.cli import main
    import sys

    old = sys.argv
    try:
        sys.argv = ["aipf", "capabilities", "--summary"]
        main()
    finally:
        sys.argv = old
    payload = json.loads(capsys.readouterr().out)
    assert payload["total"] >= 36
    assert "stylepack_compatibility" in payload


def test_cli_capabilities_heian_garment(capsys):
    from aipf.cli import main
    import sys

    old = sys.argv
    try:
        sys.argv = ["aipf", "capabilities", "--heian-garment"]
        main()
    finally:
        sys.argv = old
    payload = json.loads(capsys.readouterr().out)
    assert payload["manual_authoring_reference"]["id"] == "heian-court-garment-layering-v1"


def test_manual_index_packaged_when_allowlisted():
    from aipf_packaging.stage_knowledge import load_inventory

    inv = load_inventory()
    paths = {row["path"] for row in inv["files"]}
    assert "references/discovery/manual_authoring_index.json" in paths
    assert "references/wardrobe/heian_court_garment_layering.json" in paths
    assert "references/authoring/selective_visual_hierarchy.md" in paths
    assert "references/authoring/positive_constraints_and_lighting.md" in paths
    assert "references/authoring/multistage_artifact_transform.md" in paths
    assert "references/authoring/selective_character_preservation.md" in paths
    assert "references/authoring/pose_and_gesture.md" in paths
    assert "references/authoring/historical_creative_modes.md" in paths
    assert "references/authoring/nephrite_carved_relief.md" in paths


def test_packaged_discovery_paths_are_inventoried():
    from aipf_packaging.stage_knowledge import load_inventory
    from aipf.discovery import list_creative_capabilities

    inv_paths = {row["path"] for row in load_inventory()["files"]}
    for row in list_creative_capabilities():
        dist = str(row.get("distribution") or "")
        path = row.get("path")
        if path and "packaged_in_resource_inventory" in dist:
            assert path in inv_paths, path


def test_root_skill_and_discovery_doc_link_each_other():
    skill = Path("SKILL.md").read_text(encoding="utf-8")
    doc = Path("docs/CREATIVE_CAPABILITY_DISCOVERY.md").read_text(encoding="utf-8")
    assert "CREATIVE_CAPABILITY_DISCOVERY.md" in skill
    assert "aipf capabilities" in skill
    assert "heian_court_garment_layering.json" in skill
    assert "Progressive disclosure" in doc
    assert "bare id" in doc
    assert "No AIPF MCP server" in doc
