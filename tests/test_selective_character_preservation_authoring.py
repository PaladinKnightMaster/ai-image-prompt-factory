"""Offline tests for selective character-preservation authoring guidance."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references" / "authoring" / "selective_character_preservation.md"
MODES = ROOT / "references" / "authoring" / "historical_creative_modes.md"
EXAMPLES = ROOT / "references" / "authoring" / "examples" / "selective_character_preservation"
INDEX = ROOT / "references" / "discovery" / "manual_authoring_index.json"
ROOT_SKILL = ROOT / "SKILL.md"
GENERAL_WORKFLOW = ROOT / "skills" / "ai-image-prompt-factory" / "references" / "authoring-workflow.md"
SVH = ROOT / "references" / "authoring" / "selective_visual_hierarchy.md"
MULTISTAGE = ROOT / "references" / "authoring" / "multistage_artifact_transform.md"
LIGHTING = ROOT / "references" / "authoring" / "positive_constraints_and_lighting.md"


def test_selective_character_preservation_guidance_present():
    text = GUIDE.read_text(encoding="utf-8")
    lower = text.lower()
    for needle in [
        "conditional enrichment",
        "do **not** automatically prepend",
        "required invariant",
        "authorized change",
        "adaptable preference",
        "unspecified creative decision",
        "intended likeness",
        "observed resemblance",
        "subject-specific versus shared",
        "explicit conflict priority",
        "universal hairstyle",
        "manual_authoring",
        "visual-effectiveness caveat",
        "positive_constraints_and_lighting.md",
        "selective_visual_hierarchy.md",
        "multistage_artifact_transform.md",
        "historical_creative_modes.md",
    ]:
        assert needle in lower
    assert "biometric" in lower
    assert "automatically prepend" in lower
    assert "hairline and hair length" in lower
    assert "universally invariant" in lower
    assert "AIPF-SYN-" not in GUIDE.read_text(encoding="utf-8")
    modes = MODES.read_text(encoding="utf-8").lower()
    assert "research starting points only" in modes
    assert "does **not** automatically invalidate" in modes or "does not automatically invalidate" in modes
    for name in [
        "01_single_subject_selective_preservation.md",
        "02_dual_subject_independent_scope.md",
        "03_identity_outfit_pose_roles.md",
        "04_authorized_hairstyle_or_medium_change.md",
    ]:
        body = (EXAMPLES / name).read_text(encoding="utf-8")
        # provider-facing fences must not carry route/discovery classification lines
        fence = body.split("```text", 1)[-1].split("```", 1)[0]
        assert "Classification: MANUAL_AUTHORING" not in fence
        assert "[ASPECT RATIO AS BRIEFED]" in fence or "ASPECT RATIO" in fence or "medium change" in body.lower()

    assert LIGHTING.is_file() and SVH.is_file() and MULTISTAGE.is_file()


def test_historical_modes_and_examples_present():
    modes = MODES.read_text(encoding="utf-8")
    assert "Historically informed reconstruction" in modes
    assert "Historical-inspired cinematic photography" in modes
    assert "Contemporary editorial reinterpretation" in modes
    assert "Fine-art representation" in modes
    assert "Victorian EraPack" in modes or "Victorian" in modes
    assert "heian_court_garment_layering" in modes
    assert (EXAMPLES / "README.md").is_file()
    for name in [
        "01_single_subject_selective_preservation.md",
        "02_dual_subject_independent_scope.md",
        "03_identity_outfit_pose_roles.md",
        "04_authorized_hairstyle_or_medium_change.md",
    ]:
        body = (EXAMPLES / name).read_text(encoding="utf-8")
        assert "MANUAL_AUTHORING" in body
        assert "AIPF-SYN-" not in body


def test_discovery_index_lists_scp_and_modes():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {r["id"] for r in index["resources"]}
    assert "selective-character-preservation" in ids
    assert "historical-creative-modes" in ids
    shared = next(r for r in index["resources"] if r["id"] == "selective-character-preservation")
    assert shared["classification"] == "SHARED_AUTHORING_GUIDANCE"
    assert shared["runtime_loader"] is False
    assert shared["path"] == "references/authoring/selective_character_preservation.md"
    assert "packaged_in_resource_inventory" in shared["distribution"]
    assert "automatically prepend" in shared["selection"].lower() or "Do not automatically" in shared["selection"]
    modes = next(r for r in index["resources"] if r["id"] == "historical-creative-modes")
    assert modes["classification"] == "MANUAL_AUTHORING_REFERENCE"


def test_scp_resources_resolve_from_knowledge_loader():
    from aipf.resources import read_text

    text = read_text("references/authoring/selective_character_preservation.md")
    assert "conditional enrichment" in text.lower()
    modes = read_text("references/authoring/historical_creative_modes.md")
    assert "reconstruction" in modes.lower()
    example = read_text(
        "references/authoring/examples/selective_character_preservation/02_dual_subject_independent_scope.md"
    )
    assert "subject left" in example.lower()


def test_root_and_general_skill_disclose_scp():
    root = ROOT_SKILL.read_text(encoding="utf-8")
    workflow = GENERAL_WORKFLOW.read_text(encoding="utf-8")
    assert "selective_character_preservation.md" in root
    assert "selective_character_preservation.md" in workflow
    assert "historical_creative_modes.md" in root
    assert SVH.is_file()


def test_capabilities_summary_counts_include_scp():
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
