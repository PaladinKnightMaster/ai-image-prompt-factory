"""Offline probes for Heian historical garment and layering enhancement."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from aipf.compiler import COMPILER_VERSION, STYLEPACK_COMPILER_VERSION, compile_result
from aipf.gates import temporal_cultural_gate
from aipf.io import load_json
from aipf.linting import lint_spec

PACK_ID = "heian"
PACK_VERSION = "1.1.0"
LEGACY_CR023_PROMPT_SHA256 = "c6c2e1fa03ee966cfa71ccf93a6a42aab8445536f855c2cd168ff506b585dcb2"
AUTHORING_REF = Path("references/wardrobe/heian_court_garment_layering.json")


def _base_spec(**overrides):
    spec = {
        "version": "3.2",
        "id": "heian-garment-probe",
        "request": "Create an original historically informed Heian court scene.",
        "route": "new_generation",
        "locks": {},
        "references": [],
        "identity": {"mode": "identity_unlocked", "locked_features": []},
        "body_transformation": {
            "mode": "presentation_only",
            "anatomy_change": "none",
            "pose_change": "none",
            "camera_presentation": "clear readable framing",
            "garment_shaping": "period-appropriate nested silk when garments appear",
            "artistic_stylization": "historically informed Heian",
        },
        "historical": {
            "strictness": "historically_informed",
            "packs": [PACK_ID],
            "subperiod": "mid–late Heian aristocratic guidance",
            "region": "Japan; Heian-kyō court context",
            "role": None,
            "occasion": None,
            "intentional_hybrids": [
                "invented historically informed Heian scene, not a named surviving garment set"
            ],
        },
        "art": {
            "method": None,
            "artifact_form": None,
            "artifact_state": None,
            "variant": None,
        },
        "requested_elements": [],
        "director": {
            "moment": "quiet period scene",
            "action": "stable primary subject",
            "gaze": "calm readable focus",
            "camera": "clear three-quarter or frontal view",
            "light_source": "soft daylight or lamp by context",
            "micro_story": "historical garment intelligence without fantasy costume",
        },
        "output": {
            "profile": "standard",
            "aspect_ratio": "3:2",
            "text_in_image": [],
            "generation_requested": False,
        },
    }
    for key, value in overrides.items():
        if key in {
            "historical",
            "art",
            "director",
            "output",
            "identity",
            "body_transformation",
            "locks",
            "style",
        } and isinstance(value, dict):
            spec[key] = {**spec.get(key, {}), **value}
        else:
            spec[key] = value
    return spec


def test_pack_loads_with_versioned_identity_and_emission_anchors():
    registry = load_json("references/eras/registry.json")
    row = next(r for r in registry["packs"] if r["id"] == PACK_ID)
    doc = load_json(row["path"])
    assert doc["id"] == PACK_ID
    assert doc["version"] == PACK_VERSION
    assert doc["pack_type"] == "historical_era"
    assert "794" in doc["period"]
    # Emission-critical first anchors preserved for legacy recipes.
    assert doc["wardrobe"][0]["text"].startswith("multilayered court clothing")
    assert doc["textiles_materials"][0]["text"] == "silk textiles"
    assert "long flowing hair" in doc["hairstyle_headwear"][0]["text"]
    assert "oil lamps" in doc["lighting_technology"][0]["text"]
    assert doc["architecture"] == []
    assert len(doc["wardrobe"]) >= 4
    assert any("itsutsuginu" in w["text"] for w in doc["wardrobe"])
    assert any("sokutai" in w["text"] for w in doc["wardrobe"])
    assert any("sudare" in x["text"] or "misu" in x["text"] for x in doc["interior_furniture"])


def test_authoring_reference_states_layer_relationships():
    doc = json.loads(AUTHORING_REF.read_text(encoding="utf-8"))
    assert doc["runtime_pack"] is False
    assert PACK_ID in doc["era_pack_affinity"]
    rel = doc["layering_relationships"]
    assert "order_inner_to_outer_formal_women" in rel
    assert "collar stack" in rel["visible_edges"]
    assert "stripes" in rel["layering_versus_decoration"].casefold()
    assert "non_default_configuration" in doc["concise_examples"]
    assert "layered_not_striped" in doc["concise_examples"]


def test_legacy_cr023_prompt_identity_preserved():
    recipe = load_json("recipes/cr-023-layered-dawn-behind-the-blind/1.0.2.json")
    result = compile_result(recipe["semantic_spec"])
    digest = hashlib.sha256(result["prompt"].encode("utf-8")).hexdigest()
    assert digest == LEGACY_CR023_PROMPT_SHA256
    assert result["compiler_version"] == COMPILER_VERSION
    era = result["prompt_sections"]["era_heian"]
    assert "multilayered court clothing" in era
    assert "silk textiles" in era
    assert "long flowing hair" in era
    assert "oil lamps" in era


def test_probe_formal_court_attire():
    request = (
        "Create an original historically informed fine-art photograph of a mid–late Heian "
        "aristocratic woman in formal itsutsuginu–karaginu–mo silk. Require at least three "
        "distinguishable chromatic garment-edge bands at collar and sleeves from true nested "
        "overlapping robes, not painted stripes. Long flowing hair. Quiet court interior optional. "
        "No modern kimono silhouette, no geisha styling, no anime costume."
    )
    result = compile_result(
        _base_spec(
            request=request,
            historical={
                "packs": [PACK_ID],
                "strictness": "historically_informed",
                "role": "court woman",
                "occasion": "formal ceremonial court presence",
                "intentional_hybrids": [
                    "invented formal court dress interpretation; not an authenticated kasane chart"
                ],
            },
            locks={
                "minimum_three_nested_edge_bands": True,
                "no_painted_stripes_as_layering": True,
                "no_modern_kimono_silhouette": True,
            },
            body_transformation={
                "garment_shaping": "itsutsuginu–karaginu–mo nested silk with readable edge lips"
            },
        )
    )
    joined = result["prompt"].casefold()
    assert "itsutsuginu" in joined or "karaginu" in joined or "nested" in joined
    assert "painted stripes" in joined
    assert "no modern kimono" in joined
    assert result["compiler_version"] == COMPILER_VERSION


def test_probe_less_ceremonial_non_default_two_layer_mandate():
    request = (
        "Create an original historically informed Heian aristocratic woman writing poetry in a "
        "quiet residential interior. Require exactly two nested silk robes only and forbid "
        "ceremonial karaginu and mo. Do not upgrade to a full twelve-layer jūnihitoe set. "
        "No bamboo blind is required."
    )
    result = compile_result(
        _base_spec(
            request=request,
            historical={
                "packs": [PACK_ID],
                "strictness": "historically_informed",
                "role": "court woman / poet",
                "occasion": "poetry or letter-writing",
                "intentional_hybrids": [
                    "less ceremonial nested robes without formal outer set"
                ],
            },
            locks={
                "exactly_two_nested_robes": True,
                "forbid_karaginu_and_mo": True,
                "no_compulsory_blind": True,
                "no_literal_twelve_layer_mandate": True,
            },
        )
    )
    prompt = result["prompt"]
    assert "exactly two nested silk robes" in prompt
    assert "forbid ceremonial karaginu and mo" in prompt
    assert "No bamboo blind is required" in prompt
    assert "twelve-layer" in prompt.casefold() or "jūnihitoe" in prompt.casefold() or "junihitoe" in prompt.casefold()


def test_probe_textile_detail_layered_not_striped():
    request = (
        "Create a close textile study of nested Heian sleeve openings showing three distinct "
        "silk edge lips with soft sheen and cloth thickness. Bands must come from overlapping "
        "robe geometry, not striped fabric or decorative borders. No face. No modern kimono collar."
    )
    result = compile_result(
        _base_spec(
            request=request,
            output={"aspect_ratio": "1:1"},
            locks={
                "three_edge_lips_from_geometry": True,
                "forbid_striped_fabric_substitute": True,
                "no_face": True,
            },
            director={
                "moment": "still textile detail",
                "fabric_response": "soft silk edge lips with credible thickness",
                "camera": "tight sleeve-opening crop",
                "light_source": "soft side daylight",
                "micro_story": "layering readable as construction, not decoration",
            },
        )
    )
    joined = result["prompt"].casefold()
    assert "overlapping robe geometry" in joined or "not striped fabric" in joined
    assert "no face" in joined
    assert "silk" in joined


def test_probe_spatial_blind_composition():
    request = (
        "Create an original historically informed Heian court interior where one adult court "
        "woman is partly screened by a partially raised bamboo blind (sudare/misu-class). "
        "Nested garment edges remain readable in the reveal gap; face stays secondary. "
        "Do not convert the blind into a generic sheer veil."
    )
    result = compile_result(
        _base_spec(
            request=request,
            output={"aspect_ratio": "16:9"},
            historical={
                "packs": [PACK_ID],
                "strictness": "historically_informed",
                "role": "court woman",
                "occasion": "court interior / literary scene",
                "intentional_hybrids": [
                    "bamboo-blind revelation as historically supported spatial grammar, not a mandatory Heian default for unrelated briefs"
                ],
            },
            locks={
                "bamboo_blind_active_boundary": True,
                "face_secondary": True,
                "garment_edges_readable_in_gap": True,
            },
        )
    )
    joined = result["prompt"].casefold()
    assert "bamboo blind" in joined or "sudare" in joined or "misu" in joined
    assert "face" in joined
    assert "not a mandatory heian default" in joined or "intentional adaptation" in joined


def test_era_plus_artmethod_keeps_history_and_craft_distinct():
    result = compile_result(
        _base_spec(
            request=(
                "Create an original historically informed Heian-period yamato-e inspired "
                "narrative scene as a Japanese woodblock print sheet."
            ),
            route="art_style_transform",
            art={
                "method": "japanese_woodblock_print",
                "artifact_form": "print_sheet",
                "artifact_state": "newly_created",
            },
            output={"aspect_ratio": "3:2"},
        )
    )
    sections = result["prompt_sections"]
    assert "art_method" in sections
    assert f"era_{PACK_ID}" in sections
    assert "material_behavior" in sections
    assert sections[f"era_{PACK_ID}"] != sections["art_method"]


def test_era_plus_stylepack_uses_stylepack_compiler_route():
    result = compile_result(
        _base_spec(
            version="3.6",
            request=(
                "Create an original quiet Heian court doorway scene with Fairytale Noir atmosphere "
                "and historically informed nested silk cues. No geisha styling, no modern kimono, "
                "no horror spectacle."
            ),
            locks={
                "no_geisha_styling": True,
                "no_modern_kimono": True,
                "no_horror_spectacle": True,
            },
            style={"packs": ["fairytale_noir_foundation@1.0.0"]},
        )
    )
    assert result["compiler_version"] == STYLEPACK_COMPILER_VERSION
    assert result["selected_style_pack_count"] == 1
    sections = result["prompt_sections"]
    assert "style_fairytale_noir_foundation" in sections
    assert f"era_{PACK_ID}" in sections
    joined = result["prompt"].casefold()
    assert "fairytale noir" in joined
    assert "heian" in joined
    assert "no geisha styling" in joined


def test_era_stylepack_and_artmethod_compose():
    result = compile_result(
        _base_spec(
            version="3.6",
            request=(
                "Create an original Heian-informed Japanese woodblock print with restrained "
                "Fairytale Noir mood. Preserve nested silk edge logic when garments appear. "
                "No horror spectacle."
            ),
            art={
                "method": "japanese_woodblock_print",
                "artifact_form": "print_sheet",
                "artifact_state": "newly_created",
            },
            style={"packs": ["fairytale_noir_foundation"]},
            locks={"no_horror_spectacle": True},
        )
    )
    assert result["compiler_version"] == STYLEPACK_COMPILER_VERSION
    sections = result["prompt_sections"]
    assert "art_method" in sections
    assert f"era_{PACK_ID}" in sections
    assert "style_fairytale_noir_foundation" in sections
    assert "no horror spectacle" in result["prompt"].casefold()


def test_unknown_era_pack_still_rejected():
    spec = _base_spec(
        historical={
            "packs": ["not_a_real_heian_pack"],
            "strictness": "historically_informed",
            "subperiod": None,
            "region": None,
            "role": None,
            "occasion": None,
            "intentional_hybrids": [],
        }
    )
    findings = temporal_cultural_gate(spec)
    assert any(f.get("code") == "unknown_era_pack" for f in findings)
    lint = lint_spec(spec)
    assert any(f.get("level") == "error" for f in lint)
