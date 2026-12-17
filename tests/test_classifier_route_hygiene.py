"""CVD-ENG-01 / ENG-02: classifier matching, precedence, and route-loads integrity."""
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


# --- A/O incidental substring traps (historical failures) ---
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
        ("Minimalist ceramic template.", True, "artifact_transform"),  # ceramic is a real artifact word
    ],
)
def test_incidental_substring_traps(text, has_ref, expected):
    assert classify(text, has_ref) == expected


def test_syn04_bedroom_does_not_contain_edo():
    text = "Minimalist bedroom lamp product shot in soft morning light."
    assert "edo" not in text.casefold()
    assert classify(text, False) == "new_generation"


# --- B/C/D historical and artifact ---
def test_genuine_historical_portrait():
    assert classify("Make me a Tang court woman holding a silk fan.", False) == "historical_portrait"
    assert classify("Ming dynasty scholar seated by a pine window.", False) == "historical_portrait"


def test_historical_artifact_still_life_not_portrait():
    assert classify("Ming dynasty blue-and-white porcelain vase on a wooden stand.", False) == "new_generation"
    assert classify("Classical Greek marble bust in a quiet museum alcove.", False) == "new_generation"


def test_historical_artistic_print_prefers_style():
    assert classify("Edo ukiyo-e woodblock print of Mount Fuji.", False) == "art_style_transform"


def test_artifact_transform_with_reference():
    assert classify("Turn my portrait into a Roman bronze bust", True) == "artifact_transform"
    assert classify("Turn this reference into a celadon-glazed stoneware bowl.", True) == "artifact_transform"


# --- E/F/G commercial / layout ---
def test_ordinary_commercial_product():
    assert classify("Matte black aluminum speaker on a warm oak sideboard, clean daylight.", False) == "new_generation"


def test_explicit_commercial_layouts():
    assert classify("Design a 2:3 exhibition poster with bold serif headline.", False) == "design_layout"
    assert classify("Create a Tang dynasty museum poster layout featuring a jade pendant.", False) == "design_layout"
    assert classify(
        "Use this reference of a ceramic mug and leave quiet space for a layout headline.", True
    ) == "design_layout"


def test_storyboard_and_grid():
    assert classify("Create a 16-panel storyboard", False) == "storyboard_or_grid"
    assert classify("Create a 4-panel product detail grid showing stitching angles.", False) == "storyboard_or_grid"


# --- H/I/J transforms and evaluation ---
def test_style_and_reference_transforms():
    assert classify("A quiet autumn lake painted in soft watercolor.", False) == "art_style_transform"
    assert classify("Turn this reference photo into watercolor.", True) == "reference_transform"
    assert classify("Turn this reference into watercolor", True) == "reference_transform"


def test_evaluation_revision_reachable():
    assert (
        classify("Evaluate and revise this generated portrait: fix the bronze patina only.", True)
        == "evaluation_revision"
    )
    assert (
        classify("Please evaluate this existing output and revise failed dimensions only.", False)
        == "evaluation_revision"
    )


def test_evaluation_not_triggered_by_incidental_review_vocabulary():
    # New generation brief that happens to mention review/evaluation casually.
    assert (
        classify("Create a new product hero image for an upcoming design review meeting.", False)
        == "new_generation"
    )


# --- K/L/M reference and precedence ---
def test_reference_absent_ordinary_generation():
    assert classify("A red bicycle leaning on a brick wall at noon.", False) == "new_generation"


def test_reference_present_ambiguous_defaults_to_reference_transform():
    assert classify("Place the referenced running shoe onto wet asphalt after rain.", True) == "reference_transform"


def test_layout_beats_history_and_artifact():
    assert classify("Create a Tang dynasty museum poster layout featuring a jade pendant.", False) == "design_layout"
    assert (
        classify("Use this reference of a ceramic mug and leave quiet space for a layout headline.", True)
        == "design_layout"
    )


# --- N punctuation / case / phrases ---
def test_case_and_hyphen_boundaries():
    assert classify("EDO UKIYO-E woodblock print of waves.", False) == "art_style_transform"
    assert classify("A Hanfu-inspired modern editorial portrait in a courtyard.", False) == "historical_portrait"
    assert classify("Classical Greek-inspired architectural column detail.", False) == "new_generation"


# --- P language limitations ---
def test_non_english_falls_through_without_ascii_keywords():
    assert classify("唐代仕女在灯笼节庭院中", False) == "new_generation"
    assert classify("明代青花瓷瓶特写静物摄影", False) == "new_generation"
    assert classify("Une affiche publicitaire minimaliste pour un flacon en verre.", False) == "new_generation"


# --- Q smoke positives preserved ---
def test_smoke_classifier_routes_preserved():
    assert classify("Turn my portrait into a Roman bronze bust", True) == "artifact_transform"
    assert classify("Make me a Tang court woman at a lantern festival", False) == "historical_portrait"
    assert classify("Turn this reference into watercolor", True) == "reference_transform"
    assert classify("Create a 16-panel storyboard", False) == "storyboard_or_grid"


# --- Real jar + ref remains artifact_transform (legitimate alternative to pure ref transform) ---
def test_real_jar_with_reference_is_artifact_transform():
    assert (
        classify("Place the referenced glass cosmetic jar on wet slate with no background clutter.", True)
        == "artifact_transform"
    )


# --- Route loads map integrity ---
def test_route_loads_map_resolves_all_declared_tokens():
    loads_map = _loads_map()
    tokens = loads_map["tokens"]
    reg = json.loads((ROOT / "references/routes/registry.json").read_text(encoding="utf-8"))
    declared = set()
    for row in reg["routes"]:
        route = json.loads((ROOT / row["path"]).read_text(encoding="utf-8"))
        for tok in route.get("loads", []):
            declared.add(tok)
            assert tok in tokens, f"unmapped token {tok}"
            target = ROOT / tokens[tok]["path"]
            assert target.exists(), f"missing path for {tok}: {tokens[tok]['path']}"
    # layout and evaluation specifically
    assert (ROOT / tokens["layout"]["path"]).exists()
    assert (ROOT / tokens["evaluation"]["path"]).is_dir()
    assert declared <= set(tokens)


def test_layout_token_is_advisory_shared_authoring_not_native_subsystem():
    meta = _loads_map()["tokens"]["layout"]
    assert meta["status"] == "resolved_advisory"
    assert "commercial_visual_direction" in meta["path"]
