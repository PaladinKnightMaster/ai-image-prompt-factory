"""Offline tests for selective visual hierarchy / layered-focus authoring guidance."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references" / "authoring" / "selective_visual_hierarchy.md"
LIGHTING = ROOT / "references" / "authoring" / "positive_constraints_and_lighting.md"
FN_LIGHTING = ROOT / "skills" / "aipf-fairytale-noir" / "references" / "positive-constraints-and-lighting.md"
FN_GUIDE = ROOT / "skills" / "aipf-fairytale-noir" / "references" / "selective_visual_hierarchy.md"
INDEX = ROOT / "references" / "discovery" / "manual_authoring_index.json"
ROOT_SKILL = ROOT / "SKILL.md"
GENERAL_WORKFLOW = ROOT / "skills" / "ai-image-prompt-factory" / "references" / "authoring-workflow.md"


def test_selective_hierarchy_guidance_present():
    text = GUIDE.read_text(encoding="utf-8")
    for needle in [
        "Selective visual hierarchy",
        "Optical depth of field",
        "Motion blur",
        "Painterly hard / soft / lost edges",
        "Do **not**",
        "Mandatory black-and-white",
        "Visual-effectiveness caveat",
        "Ambiguous vs improved",
        "Subordination versus readability",
            "environmental illumination",
            "does not mandate",
    ]:
        assert needle in text
    assert "one active artificial lantern" in text.lower() or "one active artificial lantern" in text


def test_lighting_mirrors_remain_aligned_and_point_to_hierarchy():
    shared = LIGHTING.read_text(encoding="utf-8")
    fn = FN_LIGHTING.read_text(encoding="utf-8")
    assert shared == fn
    assert "selective_visual_hierarchy.md" in shared
    assert "Environmental illumination" in shared
    assert FN_GUIDE.read_text(encoding="utf-8") == GUIDE.read_text(encoding="utf-8")


def test_discovery_index_lists_selective_hierarchy():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {r["id"] for r in index["resources"]}
    assert "selective-visual-hierarchy" in ids
    row = next(r for r in index["resources"] if r["id"] == "selective-visual-hierarchy")
    assert row["path"] == "references/authoring/selective_visual_hierarchy.md"
    assert row["runtime_loader"] is False
    assert row["version"] == "1.0.0"
    assert "packaged_in_resource_inventory" in row["distribution"]


def test_svh_resource_resolves_from_knowledge_loader():
    from aipf.resources import read_text

    text = read_text("references/authoring/selective_visual_hierarchy.md")
    assert "layered focus" in text.lower()
    lighting = read_text("references/authoring/positive_constraints_and_lighting.md")
    assert "Environmental illumination" in lighting


def test_root_skill_discloses_selective_hierarchy():
    text = ROOT_SKILL.read_text(encoding="utf-8")
    assert "selective_visual_hierarchy.md" in text
    assert "selective_visual_hierarchy.md" in GENERAL_WORKFLOW.read_text(encoding="utf-8")
    fn_skill = (ROOT / "skills" / "aipf-fairytale-noir" / "SKILL.md").read_text(encoding="utf-8")
    assert "selective_visual_hierarchy.md" in fn_skill
    assert 'pilot_version: "0.1.3"' in fn_skill
