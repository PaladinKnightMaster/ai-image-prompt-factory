"""Offline composition and identity checks for gothic_northern_france@1.0.0."""
from __future__ import annotations

from aipf.compiler import COMPILER_VERSION, STYLEPACK_COMPILER_VERSION, compile_result
from aipf.gates import temporal_cultural_gate
from aipf.io import load_json
from aipf.linting import lint_spec


PACK_ID = "gothic_northern_france"
PACK_VERSION = "1.0.0"


def _base_spec(**overrides):
    spec = {
        "version": "3.2",
        "id": "gothic-erapack-probe",
        "request": "Create an original historically informed Northern French Gothic scene.",
        "route": "new_generation",
        "locks": {},
        "references": [],
        "identity": {"mode": "identity_unlocked", "locked_features": []},
        "body_transformation": {
            "mode": "presentation_only",
            "anatomy_change": "none",
            "pose_change": "none",
            "camera_presentation": "clear readable framing",
            "garment_shaping": "period-appropriate when garments appear",
            "artistic_stylization": "historically informed Northern French Gothic",
        },
        "historical": {
            "strictness": "historically_informed",
            "packs": [PACK_ID],
            "subperiod": "ca. 1270–1320",
            "region": "Paris / Île-de-France",
            "role": None,
            "occasion": None,
            "intentional_hybrids": [
                "invented scene using Northern French Gothic visual culture, not a named surviving artwork"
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
            "micro_story": "historical context without fantasy-goth spectacle",
        },
        "output": {
            "profile": "standard",
            "aspect_ratio": "3:2",
            "text_in_image": [],
            "generation_requested": False,
        },
    }
    for key, value in overrides.items():
        if key in {"historical", "art", "director", "output", "identity", "body_transformation", "locks", "style"} and isinstance(
            value, dict
        ):
            spec[key] = {**spec.get(key, {}), **value}
        else:
            spec[key] = value
    return spec


def test_pack_loads_with_versioned_identity():
    registry = load_json("references/eras/registry.json")
    row = next(r for r in registry["packs"] if r["id"] == PACK_ID)
    doc = load_json(row["path"])
    assert doc["id"] == PACK_ID
    assert doc["version"] == PACK_VERSION
    assert doc["pack_type"] == "historical_era"
    assert "1270" in doc["period"]
    assert "Northern France" in doc["region"]


def test_era_alone_emits_historical_anchors_and_avoids():
    result = compile_result(_base_spec())
    assert result["compiler_version"] == COMPILER_VERSION
    sections = result["prompt_sections"]
    assert "historical" in sections
    assert "Northern French Gothic" in sections["historical"]
    assert f"era_{PACK_ID}" in sections
    joined = result["prompt"].casefold()
    assert "cote" in joined or "surcote" in joined or "surcoat" in joined
    assert "avoid" in sections
    avoid = sections["avoid"].casefold()
    assert "gothic revival" in avoid or "fantasy-goth" in avoid or "halloween" in avoid


def test_era_plus_manuscript_artmethod_keeps_history_and_craft_distinct():
    result = compile_result(
        _base_spec(
            request=(
                "Create an original historically informed Northern French / Parisian Gothic "
                "illuminated parchment folio with one contemplative miniature."
            ),
            art={
                "method": "manuscript_miniature",
                "artifact_form": "book_page",
                "artifact_state": "newly_created",
            },
            output={"aspect_ratio": "2:3"},
        )
    )
    assert result["compiler_version"] == COMPILER_VERSION
    sections = result["prompt_sections"]
    assert "art_method" in sections
    assert "manuscript miniature" in sections["art_method"].casefold()
    assert f"era_{PACK_ID}" in sections
    assert "material_behavior" in sections
    assert "historical" in sections
    # Distinct carriers: era anchors vs craft core.
    assert sections[f"era_{PACK_ID}"] != sections["art_method"]


def test_era_plus_stylepack_uses_stylepack_compiler_route():
    result = compile_result(
        _base_spec(
            version="3.6",
            request=(
                "Create an original quiet urban doorway scene with Fairytale Noir atmosphere "
                "and Northern French Gothic historical anchors. No roses, lanterns, castles, "
                "or gothic costume dumps."
            ),
            locks={
                "no_roses_lanterns_castles_or_gothic_costume_dumps": True,
                "preserve_explicit_motif_exclusions": True,
            },
            style={"packs": ["fairytale_noir_foundation@1.0.0"]},
        )
    )
    assert result["compiler_version"] == STYLEPACK_COMPILER_VERSION
    assert result["selected_style_pack_count"] == 1
    assert result["style_packs"][0]["id"] == "fairytale_noir_foundation"
    assert result["style_packs"][0]["version"] == "1.0.0"
    sections = result["prompt_sections"]
    assert "style_fairytale_noir_foundation" in sections
    assert f"era_{PACK_ID}" in sections
    joined = result["prompt"].casefold()
    assert "fairytale noir" in joined
    assert "northern french gothic" in joined
    assert "no roses, lanterns, castles" in joined


def test_era_stylepack_and_artmethod_compose():
    result = compile_result(
        _base_spec(
            version="3.6",
            request=(
                "Create an original Northern French Gothic illuminated folio with restrained "
                "Fairytale Noir mood. No horror spectacle."
            ),
            art={
                "method": "manuscript_miniature",
                "artifact_form": "book_page",
                "artifact_state": "newly_created",
            },
            style={"packs": ["fairytale_noir_foundation"]},
            output={"aspect_ratio": "2:3"},
            locks={"no_horror_spectacle": True},
        )
    )
    assert result["compiler_version"] == STYLEPACK_COMPILER_VERSION
    sections = result["prompt_sections"]
    assert "art_method" in sections
    assert f"era_{PACK_ID}" in sections
    assert "style_fairytale_noir_foundation" in sections
    assert "no horror spectacle" in result["prompt"].casefold()


def test_explicit_user_constraints_against_stereotypes_remain_in_request():
    request = (
        "Create a secular Northern French Gothic domestic interior with wooden furniture. "
        "Prohibit gold-leaf manuscript tropes, cathedral spectacle, castles, fantasy armor, "
        "and generic medieval mashups."
    )
    result = compile_result(
        _base_spec(
            request=request,
            locks={
                "no_gold_leaf_manuscript_tropes": True,
                "no_cathedral_spectacle": True,
                "no_castles": True,
                "no_fantasy_armor": True,
                "no_generic_medieval_mashups": True,
            },
            historical={
                "packs": [PACK_ID],
                "strictness": "historically_informed",
                "occasion": "domestic household interior",
                "intentional_hybrids": [
                    "invented secular domestic scene within Northern French Gothic material culture"
                ],
            },
        )
    )
    assert "Prohibit gold-leaf manuscript tropes" in result["prompt"]
    assert "domestic" in result["prompt"].casefold()
    assert result["compiler_version"] == COMPILER_VERSION


def test_unknown_era_pack_rejected_by_gate():
    spec = _base_spec(
        historical={
            "packs": ["not_a_real_gothic_pack"],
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


def test_no_pack_control_omits_gothic_era_section():
    result = compile_result(
        _base_spec(
            historical={
                "packs": [],
                "strictness": "historically_informed",
                "subperiod": None,
                "region": None,
                "role": None,
                "occasion": None,
                "intentional_hybrids": [],
            }
        )
    )
    sections = result["prompt_sections"]
    assert "historical" not in sections
    assert f"era_{PACK_ID}" not in sections
