"""Offline tests for pose-and-gesture shared authoring guidance."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references" / "authoring" / "pose_and_gesture.md"
INDEX = ROOT / "references" / "discovery" / "manual_authoring_index.json"
ROOT_SKILL = ROOT / "SKILL.md"
GENERAL_WORKFLOW = (
    ROOT / "skills" / "ai-image-prompt-factory" / "references" / "authoring-workflow.md"
)
PHOTO = ROOT / "references" / "authoring" / "photographic_direction.md"
SVH = ROOT / "references" / "authoring" / "selective_visual_hierarchy.md"
SCP = ROOT / "references" / "authoring" / "selective_character_preservation.md"
HIST = ROOT / "references" / "authoring" / "historical_creative_modes.md"
LIGHTING = ROOT / "references" / "authoring" / "positive_constraints_and_lighting.md"
FN_SKILL = ROOT / "skills" / "aipf-fairytale-noir" / "SKILL.md"


def test_pose_and_gesture_guidance_present():
    text = GUIDE.read_text(encoding="utf-8")
    lower = text.lower()
    for needle in [
        "shared_authoring_guidance",
        "generated_image_effectiveness_not_established",
        "posepack",
        "do **not** load this guide merely because an image includes a person",
        "ordinary clear portrait",
        "fully specified locked poses",
        "non-figurative",
        "product-only",
        "minimal path",
        "do not prescribe one mandatory sequence for every look-back",
        "implausible neck twisting",
        "stationary support",
        "airborne",
        "two or more figures in one image do **not** require shared gaze",
        "independent staging",
        "dual-subject photographic focus",
        "historically inspired",
        "do not claim reconstruction accuracy",
        "do not generalize east asian",
        "photographic_direction.md",
        "selective_character_preservation.md",
        "selective_visual_hierarchy.md",
        "historical_creative_modes.md",
        "director_gate.json",
    ]:
        assert needle in lower, needle

    assert not re.search(r"[\ue000-\uf8ff]", text)
    for forbidden in ["LCC_", "FSC_", "APC_", "GAC_", "LAC_", "OWN_"]:
        assert forbidden not in text, forbidden
    assert not re.search(r"(?<![A-Za-z0-9_])[A-Za-z]:[\\/](?!/)", text)
    assert PHOTO.is_file() and SVH.is_file() and SCP.is_file() and HIST.is_file()


def test_provider_examples_use_observable_language():
    text = GUIDE.read_text(encoding="utf-8")
    fences = re.findall(r"```text\r?\n(.*?)```", text, flags=re.S)
    assert len(fences) == 5
    banned = [
        "each hand has a job",
        "the pose supports the narrative",
        "this is not a fashion pose",
        "the camera should prove the support relationship",
        "historically informed reconstruction",
        "MANUAL_AUTHORING",
        "PosePack",
    ]
    for idx, fence in enumerate(fences, 1):
        lower = fence.lower()
        for phrase in banned:
            assert phrase.lower() not in lower, f"fence {idx} leaked {phrase}"
    scholar = fences[2].lower()
    assert "historically inspired" in scholar
    assert "unspecified period" in scholar
    assert "pelvis supported" not in scholar
    assert "keep sleeve space" not in scholar
    assert "wide sleeves hang naturally" in scholar


def test_discovery_index_lists_pose_and_gesture():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {r["id"] for r in index["resources"]}
    assert "pose-and-gesture" in ids
    shared = next(r for r in index["resources"] if r["id"] == "pose-and-gesture")
    assert shared["classification"] == "SHARED_AUTHORING_GUIDANCE"
    assert shared["runtime_loader"] is False
    assert shared["path"] == "references/authoring/pose_and_gesture.md"
    assert "packaged_in_resource_inventory" in shared["distribution"]
    assert "do not load merely because an image includes a person" in shared["selection"].lower()


def test_pose_resource_resolves_from_knowledge_loader():
    from aipf.resources import read_text

    text = read_text("references/authoring/pose_and_gesture.md")
    assert "selective activation" in text.lower()
    assert "GENERATED_IMAGE_EFFECTIVENESS_NOT_ESTABLISHED" in text


def test_general_skill_navigates_without_mandatory_root_overlay():
    root = ROOT_SKILL.read_text(encoding="utf-8")
    workflow = GENERAL_WORKFLOW.read_text(encoding="utf-8")
    assert "pose_and_gesture.md" in workflow
    assert "pose_and_gesture.md" not in root
    assert "pose_and_gesture.md" not in LIGHTING.read_text(encoding="utf-8")
    assert "pose_and_gesture.md" not in SVH.read_text(encoding="utf-8")
    assert "pose_and_gesture.md" not in FN_SKILL.read_text(encoding="utf-8")


def test_capabilities_summary_and_find_include_pose_and_gesture():
    from aipf.discovery import discovery_summary, find_capabilities

    summary = discovery_summary()
    counts = summary["counts"]
    assert counts["SHARED_AUTHORING_GUIDANCE"] == 7
    assert counts["MANUAL_AUTHORING_REFERENCE"] == 4
    assert summary["total"] == 43
    assert counts["EraPack"] == 14
    assert counts["ArtMethod"] == 12
    assert counts["TransformationPack"] == 4
    assert counts["StylePack"] == 1

    for token in ["pose", "gesture", "look-back"]:
        matches = {row["id"] for row in find_capabilities(text=token)}
        assert "pose-and-gesture" in matches, token
