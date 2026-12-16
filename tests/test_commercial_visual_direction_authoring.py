"""Offline tests for commercial-visual-direction shared authoring guidance."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references" / "authoring" / "commercial_visual_direction.md"
INDEX = ROOT / "references" / "discovery" / "manual_authoring_index.json"
ROOT_SKILL = ROOT / "SKILL.md"
GENERAL_WORKFLOW = (
    ROOT / "skills" / "ai-image-prompt-factory" / "references" / "authoring-workflow.md"
)
PHOTO = ROOT / "references" / "authoring" / "photographic_direction.md"
SVH = ROOT / "references" / "authoring" / "selective_visual_hierarchy.md"
SCP = ROOT / "references" / "authoring" / "selective_character_preservation.md"
LIGHTING = ROOT / "references" / "authoring" / "positive_constraints_and_lighting.md"
MULTISTAGE = ROOT / "references" / "authoring" / "multistage_artifact_transform.md"


def test_commercial_visual_direction_guidance_present():
    text = GUIDE.read_text(encoding="utf-8")
    lower = text.lower()
    for needle in [
        "shared_authoring_guidance",
        "generated_image_effectiveness_not_established",
        "productpack",
        "advertisingpack",
        "typographypack",
        "campaignpack",
        "**do not** assume every product photograph is an advertisement",
        "required invariants",
        "authorized changes",
        "adaptable preferences",
        "unspecified properties",
        "property classes do not automatically determine authority tiers",
        "intended fidelity",
        "observable resemblance",
        "construction truth ladder",
        "conceptual visualization",
        "technical illustration",
        "verified engineering documentation",
        "blank callout zones",
        "mech-typography-poster-lockup",
        "mech-commercial-type-in-scene",
        "image-only does not require erasure of existing product labels",
        "no new text",
        "zero text",
        "character by character",
        "wcag 2.2 sc 1.4.3",
        "4.5:1",
        "3:1",
        "w3c internationalization",
        "gs1",
        "iab",
        "oaaa",
        "re-anchor",
        "not legal advice",
        "body/presentation",
        "emotional micro-story",
        "output.text_in_image",
        "references/layout/",
        "cvd-eval-q1",
        "word error rate",
        "word accuracy",
        "ftc-policy-statement-regarding-advertising-substantiation",
        "gpt-image-2.6",
        "photographic_direction.md",
        "positive_constraints_and_lighting.md",
        "selective_visual_hierarchy.md",
        "selective_character_preservation.md",
        "multistage_artifact_transform.md",
    ]:
        assert needle in lower, needle

    # No private-use Unicode (e.g. ChatGPT citation markers U+E200..U+E202)
    assert not re.search(r"[\ue000-\uf8ff]", text)
    # No truncated FTC URL
    assert "regarding-substantiation" not in text
    # No private corpus sample identifiers or local absolute paths
    for forbidden in ["LCC_", "FSC_", "APC_", "GAC_", "LAC_", "OWN_"]:
        assert forbidden not in text, forbidden
    assert not re.search(r"(?<![A-Za-z0-9_])[A-Za-z]:[\\/](?!/)", text)
    assert not re.search(r"(?<![A-Za-z0-9_])/(?:Users|home)/", text)

    assert (
        PHOTO.is_file()
        and LIGHTING.is_file()
        and SVH.is_file()
        and SCP.is_file()
        and MULTISTAGE.is_file()
    )


def test_focused_hq_coherence_refinements_present():
    text = GUIDE.read_text(encoding="utf-8")
    lower = text.lower()
    for needle in [
        # CVD-COR-01: whole-prompt coherence
        "final whole-prompt coherence check",
        "lint success does not establish semantic coherence",
        "runtime semantic validator",
        # CVD-COR-02: campaign asset-specific direction
        "do not reuse stale `director.*` fields",
        "incomplete asset-specific instruction reconciliation",
        "cvd-t05",
        # CVD-COR-03: optical and manufacturing terminology
        "do not treat a pale plinth alone as proof",
        "speculative fictional product-design attributes",
        "verified manufacturing claims",
        # CVD-COR-04: commercial claim authority
        "do not treat user authorization to draft a claim as factual substantiation",
        "actual verification status",
        "do not describe unverified claims as independently confirmed",
        # CVD-COR-05: non-compensatory mandatory output constraints
        "non-compensatory for mandatory constraints",
        "cannot compensate for a failed mandatory requirement",
        "aesthetic quality does not override mandatory constraints",
    ]:
        assert needle in lower, needle
    assert "unless explicitly supplied and authorized" not in lower


def test_embedded_commercial_examples_present_and_clean():
    text = GUIDE.read_text(encoding="utf-8")
    for ex_id in ["CVD-A", "CVD-B", "CVD-C", "CVD-D", "CVD-E1", "CVD-E2", "CVD-F"]:
        assert ex_id in text, ex_id

    fences = re.findall(r"```text\r?\n(.*?)```", text, flags=re.S)
    assert len(fences) == 7  # CVD-A, CVD-B, CVD-C, CVD-D, CVD-E1, CVD-E2, CVD-F
    for idx, fence in enumerate(fences, 1):
        for internal in [
            "MANUAL_AUTHORING",
            "new_generation",
            "reference_transform",
            "design_layout",
            "storyboard_or_grid",
            "MECH-",
        ]:
            assert internal not in fence, f"fence {idx} leaked {internal}"


def test_discovery_index_lists_commercial_visual_direction():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = {r["id"] for r in index["resources"]}
    assert "commercial-visual-direction" in ids
    shared = next(
        r for r in index["resources"] if r["id"] == "commercial-visual-direction"
    )
    assert shared["classification"] == "SHARED_AUTHORING_GUIDANCE"
    assert shared["runtime_loader"] is False
    assert shared["path"] == "references/authoring/commercial_visual_direction.md"
    assert "packaged_in_resource_inventory" in shared["distribution"]
    assert "do not assume every product photograph" in shared["selection"].lower()
    assert "do not automatically" in shared["selection"].lower()


def test_commercial_resource_resolves_from_knowledge_loader():
    from aipf.resources import read_text

    text = read_text("references/authoring/commercial_visual_direction.md")
    assert "conditional enrichment" in text.lower()
    assert "MECH-COMMERCIAL-TYPE-IN-SCENE" in text


def test_root_and_general_skill_disclose_commercial_visual_direction():
    root = ROOT_SKILL.read_text(encoding="utf-8")
    workflow = GENERAL_WORKFLOW.read_text(encoding="utf-8")
    assert "commercial_visual_direction.md" in root
    assert "commercial_visual_direction.md" in workflow
    # Must NOT leak into portable Fairytale Noir mirrors (zero FN change)
    assert "commercial_visual_direction.md" not in LIGHTING.read_text(encoding="utf-8")
    assert "commercial_visual_direction.md" not in SVH.read_text(encoding="utf-8")


def test_capabilities_summary_and_find_include_commercial_visual_direction():
    from aipf.discovery import discovery_summary, find_capabilities

    summary = discovery_summary()
    counts = summary["counts"]
    assert counts["SHARED_AUTHORING_GUIDANCE"] == 6
    assert counts["MANUAL_AUTHORING_REFERENCE"] == 4
    assert summary["total"] == 42
    assert counts["EraPack"] == 14
    assert counts["ArtMethod"] == 12
    assert counts["TransformationPack"] == 4
    assert counts["StylePack"] == 1
    assert (
        counts["EraPack"]
        + counts["StylePack"]
        + counts["ArtMethod"]
        + counts["TransformationPack"]
    ) == 31

    for token in ["commercial", "typography", "campaign", "packaging"]:
        matches = {row["id"] for row in find_capabilities(text=token)}
        assert "commercial-visual-direction" in matches, token
