"""Offline tests for positive-constraint / lighting-topology authoring guidance."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "references" / "authoring" / "positive_constraints_and_lighting.md"
FN_REF = ROOT / "skills" / "aipf-fairytale-noir" / "references" / "positive-constraints-and-lighting.md"
ROOT_SKILL = ROOT / "SKILL.md"


def test_shared_and_skill_guidance_present_and_aligned():
    assert SHARED.is_file()
    assert FN_REF.is_file()
    shared = SHARED.read_text(encoding="utf-8")
    fn = FN_REF.read_text(encoding="utf-8")
    # Self-contained portable copy must carry the same controlling semantics.
    assert shared == fn
    for needle in [
        "Exactly one active emitter",
        "One dominant / key with secondary permitted",
        "Multiple deliberate actives",
        "Unlit fixture",
        "Reflected / bounce",
        "Environmental illumination",
        "Artificial active emitter",
        "Secondary ambient",
        "Do **not** invent a single-source lock",
        "Visual-effectiveness caveat",
    ]:
        assert needle in shared


def test_root_skill_discloses_guidance():
    text = ROOT_SKILL.read_text(encoding="utf-8")
    assert "positive_constraints_and_lighting.md" in text
    assert "exactly-one active emitter" in text.lower() or "Exactly one active emitter" in text or "exactly-one" in text


def test_guidance_does_not_ban_multi_source_or_use_noun_counting():
    text = SHARED.read_text(encoding="utf-8").lower()
    assert "multiple deliberate" in text
    assert "keyword-count" in text or "keyword count" in text or "do **not**" in SHARED.read_text(encoding="utf-8")
    assert "parser" not in text or "do not implement a new parser" in text or "not a" in text
