"""Offline tests for photographic-direction shared authoring guidance."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references" / "authoring" / "photographic_direction.md"
EXAMPLES = ROOT / "references" / "authoring" / "examples" / "photographic_direction"
INDEX = ROOT / "references" / "discovery" / "manual_authoring_index.json"
ROOT_SKILL = ROOT / "SKILL.md"
GENERAL_WORKFLOW = ROOT / "skills" / "ai-image-prompt-factory" / "references" / "authoring-workflow.md"
SVH = ROOT / "references" / "authoring" / "selective_visual_hierarchy.md"
SCP = ROOT / "references" / "authoring" / "selective_character_preservation.md"
LIGHTING = ROOT / "references" / "authoring" / "positive_constraints_and_lighting.md"
MULTISTAGE = ROOT / "references" / "authoring" / "multistage_artifact_transform.md"


def test_photographic_direction_guidance_present():
    text = GUIDE.read_text(encoding="utf-8")
    lower = text.lower()
    for needle in [
        "conditional enrichment",
        "intent-first",
        "viewpoint",
        "field of view",
        "matched-framing",
        "fixed-viewpoint",
        "shot size",
        "three-quarter",
        "depth of field",
        "bokeh",
        "nearer-eye",
        "both subjects",
        "macro reproduction ratio",
        "camera height",
        "camera tilt",
        "freeze",
        "panning",
        "ccd",
        "do **not** automatically",
        "positive_constraints_and_lighting.md",
        "selective_visual_hierarchy.md",
        "selective_character_preservation.md",
        "historical_creative_modes.md",
        "manual_authoring",
        "visual-effectiveness caveat",
        "full-frame",
    ]:
        assert needle in lower, needle
    assert "CameraPack" in text or "camerapack" in lower
    assert LIGHTING.is_file() and SVH.is_file() and SCP.is_file() and MULTISTAGE.is_file()


def test_photographic_examples_present():
    assert (EXAMPLES / "README.md").is_file()
    for name in [
        "01_portrait_viewpoint_framing_focus.md",
        "02_environmental_full_length_fashion.md",
        "03_dual_subject_both_sharp.md",
        "04_product_material_detail.md",
        "05_motion_freeze_vs_panning.md",
        "06_fixed_viewpoint_vs_matched_framing.md",
        "07_orientation_recomposition.md",
    ]:
        body = (EXAMPLES / name).read_text(encoding="utf-8")
        assert "MANUAL_AUTHORING" in body
        if "```text" in body:
            fence = body.split("```text", 1)[-1].split("```", 1)[0]
            assert "Classification: MANUAL_AUTHORING" not in fence


def test_discovery_index_lists_photographic_direction():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {r["id"] for r in index["resources"]}
    assert "photographic-direction" in ids
    shared = next(r for r in index["resources"] if r["id"] == "photographic-direction")
    assert shared["classification"] == "SHARED_AUTHORING_GUIDANCE"
    assert shared["runtime_loader"] is False
    assert shared["path"] == "references/authoring/photographic_direction.md"
    assert "packaged_in_resource_inventory" in shared["distribution"]
    assert "do not automatically" in shared["selection"].lower()


def test_photographic_resources_resolve_from_knowledge_loader():
    from aipf.resources import read_text

    text = read_text("references/authoring/photographic_direction.md")
    assert "conditional enrichment" in text.lower()
    example = read_text(
        "references/authoring/examples/photographic_direction/03_dual_subject_both_sharp.md"
    )
    assert "both" in example.lower()


def test_root_and_general_skill_disclose_photographic_direction():
    root = ROOT_SKILL.read_text(encoding="utf-8")
    workflow = GENERAL_WORKFLOW.read_text(encoding="utf-8")
    assert "photographic_direction.md" in root
    assert "photographic_direction.md" in workflow


def test_capabilities_summary_counts_include_photographic_direction():
    from aipf.discovery import discovery_summary

    summary = discovery_summary()
    counts = summary["counts"]
    assert counts["SHARED_AUTHORING_GUIDANCE"] == 6
    assert counts["MANUAL_AUTHORING_REFERENCE"] == 4
    assert summary["total"] == 42
    assert counts["EraPack"] == 14
    assert counts["ArtMethod"] == 12
    assert counts["TransformationPack"] == 4
    assert counts["StylePack"] == 1
    native = (
        counts["EraPack"]
        + counts["StylePack"]
        + counts["ArtMethod"]
        + counts["TransformationPack"]
    )
    assert native == 31
