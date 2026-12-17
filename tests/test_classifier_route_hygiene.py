"""CVD-ENG-01 / ENG-02 / CRH-HQ: classifier matching, precedence, route-loads."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(ROOT / "src"))

from aipf.classifier import classify  # noqa: E402


def _loads_map():
    return json.loads((ROOT / "references/routes/loads_map.json").read_text(encoding="utf-8"))


# --- Incidental substring traps ---
@pytest.mark.parametrize(
    "text,has_ref,expected",
    [
        ("Studio product photo of a glass carafe with a curved handle on white stone.", False, "new_generation"),
        ("Flat-lay of a rectangular matte black leather wallet on pale linen.", False, "design_layout"),
        ("Clean framing of a steaming espresso cup beside a brushed steel spoon.", False, "new_generation"),
        ("Minimalist bedroom lamp product shot in soft morning light.", False, "new_generation"),
        ("Romantic soft-lit perfume bottle on pale silk cloth.", False, "new_generation"),
        ("Fresh tangerine slices next to an amber skincare dropper bottle.", False, "new_generation"),
        ("Product shot of an ethanol-free calming toner bottle with hand-labeled paper.", False, "new_generation"),
        ("Birdsong-inspired linen throw blanket folded neatly on a pale bench.", False, "new_generation"),
        ("Gleaming titanium thermos bottle standing upright on granite.", False, "new_generation"),
        ("Tailored black tuxedo jacket on a wooden hanger.", False, "new_generation"),
        ("Redone storefront signage in matte brass.", False, "new_generation"),
        ("Merchant canvas apron hung on a peg.", False, "new_generation"),
        ("Versatile woven wool coat reference on a neutral backdrop.", True, "reference_transform"),
        ("Minimalist ceramic template.", True, "reference_transform"),
    ],
)
def test_incidental_substring_traps(text, has_ref, expected):
    assert classify(text, has_ref) == expected


def test_syn04_bedroom_does_not_contain_edo():
    text = "Minimalist bedroom lamp product shot in soft morning light."
    assert "edo" not in text.casefold()
    assert classify(text, False) == "new_generation"


# --- CRH-HQ-02 historical contextual ambiguity ---
@pytest.mark.parametrize(
    "text,expected",
    [
        ("A woman singing a song in a modern recording studio.", "new_generation"),
        ("A modern model beside a Roman-inspired ceramic vase.", "new_generation"),
        ("A contemporary perfume ad with Roman serif lettering and a model.", "new_generation"),
    ],
)
def test_hq02_historical_false_positives(text, expected):
    assert classify(text, False) == expected


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Make me a Tang court woman holding a silk fan.", "historical_portrait"),
        ("Ming dynasty scholar seated by a pine window.", "historical_portrait"),
        ("A Hanfu-inspired modern editorial portrait in a courtyard.", "historical_portrait"),
        ("Song dynasty court musician with a zither.", "historical_portrait"),
    ],
)
def test_hq02_genuine_historical_controls(text, expected):
    assert classify(text, False) == expected


# --- CRH-HQ-03 artifact final-representation ---
def test_hq03_make_me_object_is_new_generation():
    assert classify("Make me a porcelain vase on a plinth.", False) == "new_generation"


def test_hq03_referenced_person_beside_prop_is_reference_transform():
    assert (
        classify("Place a referenced woman beside a ceramic bowl, preserving her face.", True)
        == "reference_transform"
    )


def test_hq03_into_artifact_controls():
    assert classify("Turn my portrait into a Roman bronze bust", True) == "artifact_transform"
    assert classify("Turn this reference into a celadon-glazed stoneware bowl.", True) == "artifact_transform"


def test_hq03_product_jar_reference_is_reference_transform():
    assert (
        classify("Place the referenced glass cosmetic jar on wet slate with no background clutter.", True)
        == "reference_transform"
    )


# --- CRH-HQ-04 layout vs scene grid ---
@pytest.mark.parametrize(
    "text,expected",
    [
        ("A portrait of a modern woman beside a tiled wall with a window grid.", "new_generation"),
        ("A woman in a room with an electric grid diagram on the wall.", "new_generation"),
    ],
)
def test_hq04_scene_grid_not_storyboard(text, expected):
    assert classify(text, False) == expected


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Create a 16-panel storyboard", "storyboard_or_grid"),
        ("Create a 4-panel product detail grid showing stitching angles.", "storyboard_or_grid"),
        ("Design a 2:3 exhibition poster with bold serif headline.", "design_layout"),
        ("Create a Tang dynasty museum poster layout featuring a jade pendant.", "design_layout"),
        (
            "Single 3:4 internal concept-exploration contact board arranged as a clean 3x3 grid of nine equal cells.",
            "storyboard_or_grid",
        ),
    ],
)
def test_hq04_output_layout_controls(text, expected):
    assert classify(text, False) == expected


# --- CRH-HQ-05 evaluation intent ---
def test_hq05_teaching_evaluate_revise_is_not_evaluation_revision():
    assert (
        classify("Create an infographic teaching how to evaluate and revise an image.", False)
        == "design_layout"
    )


@pytest.mark.parametrize(
    "text,has_ref,expected",
    [
        ("Evaluate this image.", False, "evaluation_revision"),
        ("Evaluate and revise this generated portrait: fix the bronze patina only.", True, "evaluation_revision"),
        ("Please revise the existing output and keep successful dimensions.", False, "evaluation_revision"),
        ("Create a new product hero image for an upcoming design review meeting.", False, "new_generation"),
    ],
)
def test_hq05_evaluation_controls(text, has_ref, expected):
    assert classify(text, has_ref) == expected


# --- Overlap diagnostics (document advisory choice) ---
def test_overlap_tang_gongbi_prefers_historical_living_subject():
    assert (
        classify("Create an illustration of a Tang court lady in gongbi ink painting.", False)
        == "historical_portrait"
    )


def test_overlap_watercolor_on_ceramic_plate_into_artifact():
    # Into + physical plate → artifact_transform (advisory; style+support ambiguity remains).
    assert (
        classify("Turn this portrait into a watercolor painting on a ceramic plate.", True)
        == "artifact_transform"
    )


# --- Style / commercial / smoke ---
def test_style_and_reference_transforms():
    assert classify("A quiet autumn lake painted in soft watercolor.", False) == "art_style_transform"
    assert classify("Turn this reference photo into watercolor.", True) == "reference_transform"
    assert classify("Edo ukiyo-e woodblock print of Mount Fuji.", False) == "art_style_transform"


def test_historical_artifact_still_life_not_portrait():
    assert classify("Ming dynasty blue-and-white porcelain vase on a wooden stand.", False) == "new_generation"
    assert classify("Classical Greek marble bust in a quiet museum alcove.", False) == "new_generation"


def test_smoke_classifier_routes_preserved():
    assert classify("Turn my portrait into a Roman bronze bust", True) == "artifact_transform"
    assert classify("Make me a Tang court woman at a lantern festival", False) == "historical_portrait"
    assert classify("Turn this reference into watercolor", True) == "reference_transform"
    assert classify("Create a 16-panel storyboard", False) == "storyboard_or_grid"


def test_non_english_falls_through():
    assert classify("唐代仕女在灯笼节庭院中", False) == "new_generation"
    assert classify("Une affiche publicitaire minimaliste pour un flacon en verre.", False) == "new_generation"


# --- Route loads map (repository validation metadata) ---
def test_route_loads_map_resolves_all_declared_tokens():
    loads_map = _loads_map()
    tokens = loads_map["tokens"]
    reg = json.loads((ROOT / "references/routes/registry.json").read_text(encoding="utf-8"))
    for row in reg["routes"]:
        route = json.loads((ROOT / row["path"]).read_text(encoding="utf-8"))
        for tok in route.get("loads", []):
            assert tok in tokens
            assert (ROOT / tokens[tok]["path"]).exists()


def test_loads_map_is_repository_validation_metadata():
    meta = _loads_map()
    assert meta.get("distribution") == "repository_only"
    assert meta["tokens"]["layout"]["status"] == "resolved_advisory"
