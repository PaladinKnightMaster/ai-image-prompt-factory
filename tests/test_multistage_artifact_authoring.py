"""Offline tests for multistage artifact-transform authoring guidance."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references" / "authoring" / "multistage_artifact_transform.md"
NEPHRITE = ROOT / "references" / "authoring" / "nephrite_carved_relief.md"
EXAMPLES = ROOT / "references" / "authoring" / "examples" / "multistage"
INDEX = ROOT / "references" / "discovery" / "manual_authoring_index.json"
ROOT_SKILL = ROOT / "SKILL.md"
GENERAL_WORKFLOW = ROOT / "skills" / "ai-image-prompt-factory" / "references" / "authoring-workflow.md"
SVH = ROOT / "references" / "authoring" / "selective_visual_hierarchy.md"


def test_multistage_guidance_present():
    text = GUIDE.read_text(encoding="utf-8")
    for needle in [
        "Represented identity",
        "Physical material identity",
        "Explicit conflict priority",
        "Object-boundary preservation",
            "template identity",
            "finalized submission-prompt identity",
            "input-binding",
            "Recognizable artifact continuity",
            "Do **not** force every transformation into a three-stage workflow",
            "Do **not** require multiple references when a single sufficient reference",
            "Visual-effectiveness caveat",
            "MANUAL_AUTHORING",
        ]:
            assert needle in text
    assert "selective_visual_hierarchy.md" in text
    assert "nephrite_carved_relief.md" in text
    assert "SHA-256 digests to appear inside the creative prompt" in text


def test_nephrite_notes_and_examples_present():
    neph = NEPHRITE.read_text(encoding="utf-8")
    assert "Nephrite vs jadeite" in neph
    assert "Jade stone vs celadon glaze" in neph
    assert "https://www.npm.edu.tw/exh99/chinese_jades/en6.html" in neph
    assert "https://www.gia.edu/jade-description" in neph
    assert "optional artistic rendering target" in neph.lower()
    assert "Only the medium changes" not in (EXAMPLES / "02_material_transform_to_object.md").read_text(encoding="utf-8")
    assert (EXAMPLES / "README.md").is_file()
    for name in [
        "01_living_source_composition.md",
        "02_material_transform_to_object.md",
        "03_artifact_led_presentation.md",
        "04_dual_representation_presentation.md",
    ]:
        body = (EXAMPLES / name).read_text(encoding="utf-8")
        assert "MANUAL_AUTHORING" in body
        assert "AIPF_COMPILED_PROMPT" not in body or "unless" in body.lower() or "Not" in body


def test_discovery_index_lists_multistage_and_nephrite():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {r["id"] for r in index["resources"]}
    assert "multistage-artifact-transform" in ids
    assert "nephrite-carved-relief" in ids
    shared = next(r for r in index["resources"] if r["id"] == "multistage-artifact-transform")
    assert shared["classification"] == "SHARED_AUTHORING_GUIDANCE"
    assert shared["runtime_loader"] is False
    assert shared["path"] == "references/authoring/multistage_artifact_transform.md"
    assert "packaged_in_resource_inventory" in shared["distribution"]
    neph = next(r for r in index["resources"] if r["id"] == "nephrite-carved-relief")
    assert neph["classification"] == "MANUAL_AUTHORING_REFERENCE"


def test_multistage_resources_resolve_from_knowledge_loader():
    from aipf.resources import read_text

    text = read_text("references/authoring/multistage_artifact_transform.md")
    assert "conflict priority" in text.lower()
    neph = read_text("references/authoring/nephrite_carved_relief.md")
    assert "celadon" in neph.lower()
    example = read_text(
        "references/authoring/examples/multistage/04_dual_representation_presentation.md"
    )
    assert "exclusively governs the physical object" in example.lower()


def test_root_and_general_skill_disclose_multistage():
    root = ROOT_SKILL.read_text(encoding="utf-8")
    workflow = GENERAL_WORKFLOW.read_text(encoding="utf-8")
    assert "multistage_artifact_transform.md" in root
    assert "multistage_artifact_transform.md" in workflow
    # SVH remains intact
    assert SVH.is_file()
    assert "selective_visual_hierarchy.md" in root


def test_capabilities_summary_counts_include_new_guidance():
    from aipf.discovery import discovery_summary

    summary = discovery_summary()
    counts = summary["counts"]
    assert counts["SHARED_AUTHORING_GUIDANCE"] == 4
    assert counts["MANUAL_AUTHORING_REFERENCE"] == 4
    assert summary["total"] == 40
    assert counts["EraPack"] == 14
    assert counts["ArtMethod"] == 12
    assert counts["TransformationPack"] == 4
