"""Native StylePack foundation — load, gate, compile, composition, determinism.

Offline only. No image generation.
"""
from __future__ import annotations

import json
from copy import deepcopy
from hashlib import sha256
from pathlib import Path

import pytest

from aipf.compiler import STYLEPACK_COMPILER_VERSION, compile_result
from aipf.gates import style_pack_gate
from aipf.linting import lint_spec
from aipf.styles import list_style_packs, load_style_pack_document, parse_style_ref


ROOT = Path(__file__).resolve().parents[1]


def _base_spec(**overrides) -> dict:
    spec = {
        "version": "3.6",
        "id": "stylepack-case",
        "request": (
            "Create an original contemporary architectural interior photograph of a "
            "quiet concrete lounge with one long ribbon window. Preserve subject "
            "fidelity to the described space; do not invent gardens, roses, lanterns, "
            "castles, or gothic costume."
        ),
        "route": "new_generation",
        "locks": {
            "adult_subject": False,
            "no_forced_fairytale_motifs": True,
        },
        "references": [],
        "identity": {"mode": "identity_unlocked", "locked_features": []},
        "body_transformation": {
            "mode": "presentation_only",
            "anatomy_change": "no human body present",
            "pose_change": "none",
            "camera_presentation": "eye-level interior wide",
            "garment_shaping": "none",
            "artistic_stylization": "none",
        },
        "historical": {
            "strictness": "fantasy_hybrid",
            "packs": [],
            "subperiod": None,
            "region": None,
            "role": None,
            "occasion": None,
            "intentional_hybrids": [],
        },
        "art": {
            "method": None,
            "artifact_form": None,
            "artifact_state": None,
            "variant": None,
        },
        "requested_elements": [],
        "director": {
            "moment": "still afternoon quiet",
            "action": "empty lounge stillness",
            "gaze": "none",
            "camera": "eye-level wide interior",
            "light_source": "soft daylight from the ribbon window only",
            "micro_story": "restraint over spectacle",
        },
        "output": {
            "profile": "standard",
            "aspect_ratio": "16:9",
            "text_in_image": [],
            "generation_requested": False,
        },
        "style": {"packs": ["fairytale_noir_foundation@1.0.0"]},
    }
    spec.update(overrides)
    return spec


def _error_codes(spec: dict) -> set[str]:
    return {f["code"] for f in lint_spec(spec) if f["level"] == "error"}


def test_list_and_parse_foundation_pack():
    rows = list_style_packs()
    assert len(rows) == 1
    assert rows[0]["id"] == "fairytale_noir_foundation"
    assert rows[0]["version"] == "1.0.0"
    assert parse_style_ref("fairytale_noir_foundation") == ("fairytale_noir_foundation", None)
    assert parse_style_ref("fairytale_noir_foundation@1.0.0") == (
        "fairytale_noir_foundation",
        "1.0.0",
    )
    doc = load_style_pack_document("references/styles/fairytale_noir_foundation.json")
    assert doc["not_a_historical_movement"] is True
    assert "foundation" in doc["prompt_fragments"]


def test_legacy_no_style_preserves_compiler_32():
    spec = _base_spec()
    del spec["style"]
    spec["version"] = "3.2"
    result = compile_result(spec)
    assert result["compiler_version"] == "3.2.0"
    assert "style_packs" not in result
    assert not any(k.startswith("style_") for k in result["prompt_sections"])


def test_valid_foundation_selection_emits_and_provenances():
    result = compile_result(_base_spec())
    assert result["compiler_version"] == STYLEPACK_COMPILER_VERSION == "3.7.0"
    assert result["selected_style_pack_count"] == 1
    assert result["style_packs"] == [
        {
            "id": "fairytale_noir_foundation",
            "version": "1.0.0",
            "name": "Fairytale Noir Foundation",
        }
    ]
    foundation = result["prompt_sections"]["style_fairytale_noir_foundation"]
    assert "Fairytale Noir" in foundation
    assert "not a historical art movement" in foundation.lower()
    assert "enchantment" in foundation.lower()
    prompt = result["prompt"]
    assert "Fairytale Noir" in prompt
    assert "roses" not in foundation.lower()  # no compulsory motif injection in foundation


def test_unknown_style_pack_id_rejected():
    spec = _base_spec(style={"packs": ["not_a_real_stylepack@1.0.0"]})
    assert "unknown_style_pack" in _error_codes(spec)
    with pytest.raises(ValueError, match="Unknown StylePack"):
        compile_result(spec)


def test_unknown_style_pack_version_rejected():
    spec = _base_spec(style={"packs": ["fairytale_noir_foundation@9.9.9"]})
    assert "unknown_style_pack_version" in _error_codes(spec)
    with pytest.raises(ValueError, match="Unknown StylePack version"):
        compile_result(spec)


def test_malformed_pack_definition_rejected(tmp_path, monkeypatch):
    bad = tmp_path / "bad_style.json"
    bad.write_text(json.dumps({"id": "bad"}), encoding="utf-8")
    monkeypatch.setattr(
        "aipf.styles.style_registry",
        lambda: {"packs": [{"id": "bad", "path": str(bad)}]},
    )
    # Direct document load fails closed.
    with pytest.raises(ValueError, match="Invalid StylePack"):
        load_style_pack_document(str(bad))


def test_duplicate_registered_identity_rejected(monkeypatch):
    monkeypatch.setattr(
        "aipf.styles.style_registry",
        lambda: {
            "packs": [
                {
                    "id": "fairytale_noir_foundation",
                    "path": "references/styles/fairytale_noir_foundation.json",
                },
                {
                    "id": "fairytale_noir_foundation",
                    "path": "references/styles/fairytale_noir_foundation.json",
                },
            ]
        },
    )
    with pytest.raises(ValueError, match="Duplicate StylePack"):
        list_style_packs()


def test_unsupported_multiple_selection_rejected():
    # Gate enforces cardinality even if schema maxItems were relaxed.
    findings = style_pack_gate(
        {
            "version": "3.6",
            "route": "new_generation",
            "style": {
                "packs": [
                    "fairytale_noir_foundation@1.0.0",
                    "fairytale_noir_foundation@1.0.0",
                ]
            },
        }
    )
    assert any(f["code"] == "style_pack_cardinality" for f in findings)
    # Schema also rejects maxItems>1 on lint_spec.
    spec = _base_spec(
        style={
            "packs": [
                "fairytale_noir_foundation@1.0.0",
                "fairytale_noir_foundation",
            ]
        }
    )
    assert _error_codes(spec)


def test_unsupported_compiler_routes_rejected():
    transform = _base_spec()
    transform["transformation"] = {
        "pack": "portrait_to_volumetric_sculpture",
        "selected_concepts": ["carved_depth"],
    }
    assert any(
        f["code"] == "style_pack_unsupported_route" for f in style_pack_gate(transform)
    )

    apcc = _base_spec()
    apcc["attribute_contract"] = {
        "attributes": [
            {
                "attribute": "identity.face",
                "intent": "preserve",
                "source_reference_id": "portrait_A",
            }
        ]
    }
    assert any(f["code"] == "style_pack_unsupported_route" for f in style_pack_gate(apcc))

    state = _base_spec()
    state["art"] = {
        "method": "watercolor",
        "artifact_form": "album_leaf",
        "artifact_state": "newly_created",
        "variant": None,
        "art_method_emission_contract": "state_aware_v1",
    }
    assert any(f["code"] == "style_pack_unsupported_route" for f in style_pack_gate(state))

    ref_route = _base_spec(route="reference_transform")
    assert "style_pack_unsupported_route" in _error_codes(ref_route)


def test_style_plus_era_and_artmethod_composition():
    spec = _base_spec(
        historical={
            "strictness": "historically_informed",
            "packs": ["tang"],
            "subperiod": None,
            "region": None,
            "role": None,
            "occasion": None,
            "intentional_hybrids": [],
        },
        art={
            "method": "watercolor",
            "artifact_form": "album_leaf",
            "artifact_state": "newly_created",
            "variant": None,
        },
        request=(
            "Create a Tang-informed watercolor study of a quiet study interior with "
            "one soft window light. No roses, lanterns, castles, or gothic costume."
        ),
    )
    result = compile_result(spec)
    assert result["compiler_version"] == "3.7.0"
    assert "style_fairytale_noir_foundation" in result["prompt_sections"]
    assert "art_method" in result["prompt_sections"]
    assert "historical" in result["prompt_sections"] or any(
        k.startswith("era") for k in result["prompt_sections"]
    )
    # Roles remain distinct in emitted text.
    low = result["prompt"].lower()
    assert "fairytale noir" in low
    assert "watercolor" in low or "watercolour" in low or "wash" in low


def test_identical_inputs_deterministic():
    spec = _base_spec()
    a = compile_result(spec)
    b = compile_result(deepcopy(spec))
    assert a["prompt"] == b["prompt"]
    assert a["compiler_version"] == b["compiler_version"]
    assert a["style_packs"] == b["style_packs"]
    assert sha256(a["prompt"].encode("utf-8")).hexdigest() == sha256(
        b["prompt"].encode("utf-8")
    ).hexdigest()


def test_no_pack_vs_pack_prompt_differs_and_legacy_identity_stable():
    legacy = _base_spec()
    del legacy["style"]
    legacy["version"] = "3.2"
    legacy_result = compile_result(legacy)
    packed = compile_result(_base_spec())
    assert legacy_result["prompt"] != packed["prompt"]
    assert "style_fairytale_noir_foundation" not in legacy_result["prompt_sections"]
    assert "style_fairytale_noir_foundation" in packed["prompt_sections"]


def test_cci_singular_emitter_text_preserved():
    spec = _base_spec(
        request=(
            "Create a folkloric night path illustration. Exactly one active light "
            "emitter: a single lantern held by a traveler. All roadside fixtures "
            "are visible but unlit. Do not invent additional competing lights. "
            "Forbidden motifs: roses, castles, gothic costume."
        ),
        director={
            "moment": "paused on the path",
            "action": "traveler holds the sole lantern",
            "gaze": "down the uncertain path",
            "camera": "eye-level medium-wide",
            "light_source": "exactly one active lantern practical; roadside fixtures unlit",
            "micro_story": "singular emitter preserved under Fairytale Noir foundation",
        },
    )
    result = compile_result(spec)
    prompt = result["prompt"]
    assert "Exactly one active light emitter" in prompt or "exactly one active lantern" in prompt.lower()
    foundation = result["prompt_sections"]["style_fairytale_noir_foundation"].lower()
    assert "exactly one" not in foundation
    assert "multiple emitters" not in foundation
    assert "lantern" not in foundation  # foundation must not hard-code lanterns


def test_cli_stylepacks_lists_foundation():
    import os
    import subprocess
    import sys

    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    proc = subprocess.run(
        [sys.executable, "-m", "aipf.cli", "stylepacks"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )
    assert proc.returncode == 0, proc.stderr
    data = json.loads(proc.stdout)
    assert data["style_packs"][0]["id"] == "fairytale_noir_foundation"


def test_cr019_legacy_fingerprint_unchanged():
    from aipf.recipes import compile_recipe, load_recipe

    recipe = load_recipe(ROOT / "recipes/cr-019-threshold-lantern/1.0.0.json")
    envelope = compile_recipe(recipe)
    assert envelope["compiler_version"] == "3.2.0"
    assert (
        envelope["prompt_sha256"]
        == "c56310747ed4dce700684f04ce6d3690944a6b71918a1380970249ee9c73e26b"
    )
