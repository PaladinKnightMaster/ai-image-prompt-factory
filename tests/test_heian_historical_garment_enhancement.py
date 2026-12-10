"""Offline probes for Heian garment authoring with preserved heian@1.0.0."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from aipf.compiler import COMPILER_VERSION, STYLEPACK_COMPILER_VERSION, compile_result
from aipf.gates import temporal_cultural_gate
from aipf.io import load_json
from aipf.linting import lint_spec
from aipf_packaging.stage_knowledge import canonical_resource_bytes

PACK_ID = "heian"
PACK_VERSION = "1.0.0"
LEGACY_CR023_PROMPT_SHA256 = "c6c2e1fa03ee966cfa71ccf93a6a42aab8445536f855c2cd168ff506b585dcb2"
AUTHORING_REF = Path("references/wardrobe/heian_court_garment_layering.json")
WARDROBE_INDEX = Path("references/wardrobe/README.md")
# Frozen canonical LF inventory identity (distinct from raw working-tree bytes under autocrlf).
PRODUCTION_HEIAN_SHA256 = "18a07244843c3f36f2089893b681ac0d8e74e4907587a68c7de3e8542c702ab4"
PRODUCTION_HEIAN_CANONICAL_BYTES = 3748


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


def _authoring():
    return json.loads(AUTHORING_REF.read_text(encoding="utf-8"))


def test_native_heian_pack_is_production_1_0_0_canonical_identity():
    """Working-tree checkouts may be CRLF; identity is the inventory LF canonical form.

    Committed Git-blob equality with production is a separate guarantee verified in
    packaging/CI evidence; this assertion freezes the canonical content fingerprint.
    """
    registry = load_json("references/eras/registry.json")
    row = next(r for r in registry["packs"] if r["id"] == PACK_ID)
    raw = Path(row["path"]).read_bytes()
    canonical = canonical_resource_bytes(raw)
    assert hashlib.sha256(canonical).hexdigest() == PRODUCTION_HEIAN_SHA256
    assert len(canonical) == PRODUCTION_HEIAN_CANONICAL_BYTES
    doc = json.loads(canonical.decode("utf-8"))
    assert doc["id"] == PACK_ID
    assert doc["version"] == PACK_VERSION
    assert len(doc["wardrobe"]) == 1
    assert doc["architecture"] == []


def test_heian_canonical_identity_lf_and_crlf_equivalent():
    registry = load_json("references/eras/registry.json")
    row = next(r for r in registry["packs"] if r["id"] == PACK_ID)
    lf = canonical_resource_bytes(Path(row["path"]).read_bytes())
    crlf = lf.replace(b"\n", b"\r\n")
    assert b"\r\n" in crlf
    assert hashlib.sha256(lf).hexdigest() == PRODUCTION_HEIAN_SHA256
    assert hashlib.sha256(canonical_resource_bytes(crlf)).hexdigest() == PRODUCTION_HEIAN_SHA256
    assert hashlib.sha256(crlf).hexdigest() != PRODUCTION_HEIAN_SHA256


def test_heian_canonical_identity_rejects_non_eol_mutation():
    registry = load_json("references/eras/registry.json")
    row = next(r for r in registry["packs"] if r["id"] == PACK_ID)
    lf = canonical_resource_bytes(Path(row["path"]).read_bytes())
    mutated = lf.replace(b'"version": "1.0.0"', b'"version": "9.9.9"', 1)
    assert mutated != lf
    assert hashlib.sha256(canonical_resource_bytes(mutated)).hexdigest() != PRODUCTION_HEIAN_SHA256
    # Whitespace / content changes beyond CRLF→LF are not accepted as identity.
    spaced = lf.replace(b": ", b":  ", 1)
    assert hashlib.sha256(canonical_resource_bytes(spaced)).hexdigest() != PRODUCTION_HEIAN_SHA256


def test_erapack_versioned_refs_are_not_supported_interfaces():
    """EraPacks resolve by bare id only; id@version is not a supported selector."""
    from aipf.compiler import _load_era_docs

    assert _load_era_docs({"packs": ["heian"]})[0]["version"] == PACK_VERSION
    assert _load_era_docs({"packs": ["heian@1.0.0"]}) == []
    assert _load_era_docs({"packs": ["heian@1.1.0"]}) == []


def test_authoring_reference_retains_research_and_is_discoverable():
    doc = _authoring()
    assert doc["runtime_pack"] is False
    assert doc["version"] == "1.1.0"
    assert PACK_ID in doc["era_pack_affinity"]
    assert doc["discovery"]["automatic_runtime_emission"] is False
    assert doc["discovery"]["manual_use"] is True
    assert WARDROBE_INDEX.is_file()
    assert "heian_court_garment_layering.json" in WARDROBE_INDEX.read_text(encoding="utf-8")
    rel = doc["layering_relationships"]
    assert "order_inner_to_outer_formal_women" in rel
    assert "stripes" in rel["layering_versus_decoration"].casefold()
    assert "social_and_occasion_distinctions" in doc
    assert "interior_and_partition_relationships" in doc
    assert any("kasane" in s["supports"].casefold() for s in doc["sources"])
    assert "itsutsuginu" in {c["id"] for c in doc["garment_components"]}
    assert "non_default_configuration" in doc["concise_examples"]
    assert "layered_not_striped" in doc["concise_examples"]


def test_authoring_reference_is_packaged_in_inventory():
    from aipf_packaging.stage_knowledge import load_inventory

    inv = load_inventory()
    paths = {row["path"] for row in inv["files"]}
    assert "references/wardrobe/heian_court_garment_layering.json" in paths
    assert "references/eras/heian.json" in paths


def test_legacy_cr023_prompt_identity_preserved():
    recipe = load_json("recipes/cr-023-layered-dawn-behind-the-blind/1.0.2.json")
    result = compile_result(recipe["semantic_spec"])
    digest = hashlib.sha256(result["prompt"].encode("utf-8")).hexdigest()
    assert digest == LEGACY_CR023_PROMPT_SHA256
    assert result["compiler_version"] == COMPILER_VERSION
    era = result["prompt_sections"]["era_heian"]
    assert "multilayered court clothing" in era
    assert "silk textiles" in era


def test_probe_formal_court_attire_uses_authoring_guidance():
    guide = _authoring()["concise_examples"]["formal_court"]
    helper = _authoring()["provider_facing_phrasing_helpers"]["nested_edge_mechanism"]
    request = (
        f"Create an original historically informed fine-art photograph. {guide} "
        f"Authoring guidance: {helper} "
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
        )
    )
    joined = result["prompt"].casefold()
    assert "itsutsuginu" in joined
    assert "overlapping" in joined or "nested" in joined
    assert "no modern kimono" in joined
    assert result["compiler_version"] == COMPILER_VERSION


def test_probe_less_ceremonial_non_default_two_layer_mandate():
    guide = _authoring()["concise_examples"]["non_default_configuration"]
    request = (
        "Create an original historically informed Heian aristocratic woman writing poetry in a "
        "quiet residential interior. "
        f"{guide} "
        "Require exactly two nested silk robes only and forbid ceremonial karaginu and mo. "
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
            },
        )
    )
    prompt = result["prompt"]
    assert "exactly two nested silk robes" in prompt
    assert "forbid ceremonial karaginu and mo" in prompt
    assert "No bamboo blind is required" in prompt
    assert "do not upgrade to a full jūnihitoe set" in prompt.casefold() or "junihitoe" in prompt.casefold() or "jūnihitoe" in prompt


def test_probe_textile_detail_layered_not_striped():
    guide = _authoring()["concise_examples"]["layered_not_striped"]
    detail = _authoring()["concise_examples"]["textile_detail"]
    request = (
        f"Create a close textile study. {detail} {guide} "
        "Bands must come from overlapping robe geometry, not striped fabric or decorative borders."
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
    assert "striped" in joined or "stripes" in joined
    assert "no face" in joined or "no face" in request.casefold()
    assert "silk" in joined


def test_probe_spatial_blind_composition():
    guide = _authoring()["concise_examples"]["spatial_blind"]
    boundary = _authoring()["interior_and_partition_relationships"]["do_not_force"]
    request = (
        f"Create an original historically informed Heian court interior. {guide} "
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
                "intentional_hybrids": [boundary],
            },
            locks={
                "bamboo_blind_active_boundary": True,
                "face_secondary": True,
                "garment_edges_readable_in_gap": True,
            },
        )
    )
    joined = result["prompt"].casefold()
    assert "bamboo blind" in joined
    assert "face" in joined
    assert "must not require every heian image" in joined or "intentional adaptation" in joined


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
        )
    )
    sections = result["prompt_sections"]
    assert "art_method" in sections
    assert f"era_{PACK_ID}" in sections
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
    sections = result["prompt_sections"]
    assert "style_fairytale_noir_foundation" in sections
    assert f"era_{PACK_ID}" in sections
    assert "no geisha styling" in result["prompt"].casefold()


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
