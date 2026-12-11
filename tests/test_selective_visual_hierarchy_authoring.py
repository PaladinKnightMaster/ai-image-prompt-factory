"""Offline tests for selective visual hierarchy / layered-focus authoring guidance."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references" / "authoring" / "selective_visual_hierarchy.md"
LIGHTING = ROOT / "references" / "authoring" / "positive_constraints_and_lighting.md"
FN_LIGHTING = ROOT / "skills" / "aipf-fairytale-noir" / "references" / "positive-constraints-and-lighting.md"
INDEX = ROOT / "references" / "discovery" / "manual_authoring_index.json"
ROOT_SKILL = ROOT / "SKILL.md"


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
    ]:
        assert needle in text


def test_lighting_mirrors_remain_aligned_and_point_to_hierarchy():
    shared = LIGHTING.read_text(encoding="utf-8")
    fn = FN_LIGHTING.read_text(encoding="utf-8")
    assert shared == fn
    assert "selective_visual_hierarchy.md" in shared


def test_discovery_index_lists_selective_hierarchy():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {r["id"] for r in index["resources"]}
    assert "selective-visual-hierarchy" in ids
    row = next(r for r in index["resources"] if r["id"] == "selective-visual-hierarchy")
    assert row["path"] == "references/authoring/selective_visual_hierarchy.md"
    assert row["runtime_loader"] is False


def test_root_skill_discloses_selective_hierarchy():
    text = ROOT_SKILL.read_text(encoding="utf-8")
    assert "selective_visual_hierarchy.md" in text
