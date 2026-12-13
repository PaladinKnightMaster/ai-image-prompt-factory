"""Offline tests for skills/aipf-fairytale-noir pilot 0.1.3."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "aipf-fairytale-noir"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "fairytale_noir"

HISTORICAL = {
    "recipes/cr-019-threshold-lantern/1.0.0.json": {
        "prompt_sha256": "c56310747ed4dce700684f04ce6d3690944a6b71918a1380970249ee9c73e26b",
    },
    # CR-020 / CR-022: compare live compile identity only unless public frozen hash is asserted elsewhere.
}


def _frontmatter_name_and_description(text: str) -> tuple[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, flags=re.DOTALL)
    assert match, "SKILL.md missing YAML frontmatter"
    block = match.group(1)
    name_m = re.search(r"^name:\s*([a-z0-9-]+)\s*$", block, flags=re.MULTILINE)
    assert name_m, "frontmatter name missing"
    # description may be folded with > 
    desc_m = re.search(r"^description:\s*>?\s*\n((?:[ \t]+.*\n)+)", block, flags=re.MULTILINE)
    if desc_m:
        desc = " ".join(line.strip() for line in desc_m.group(1).splitlines() if line.strip())
    else:
        desc_m = re.search(r"^description:\s*(.+)$", block, flags=re.MULTILINE)
        assert desc_m, "frontmatter description missing"
        desc = desc_m.group(1).strip()
    return name_m.group(1), desc


def test_skill_package_structure_and_metadata():
    assert SKILL_DIR.is_dir()
    skill_md = SKILL_DIR / "SKILL.md"
    assert skill_md.is_file()
    name, desc = _frontmatter_name_and_description(skill_md.read_text(encoding="utf-8"))
    assert name == "aipf-fairytale-noir"
    assert name == SKILL_DIR.name
    assert desc and len(desc) <= 1024
    refs = [
        "foundation.md",
        "modes.md",
        "domains.md",
        "intent-to-capability.md",
        "authoring-and-cqa.md",
        "examples-index.md",
        "positive-constraints-and-lighting.md",
        "selective_visual_hierarchy.md",
    ]
    for name in refs:
        assert (SKILL_DIR / "references" / name).is_file(), name
    readme = (SKILL_DIR / "README.md").read_text(encoding="utf-8")
    skill_text = skill_md.read_text(encoding="utf-8")
    assert "Path A" in readme and "Path B" in readme
    assert "SKILL_AUTHORED_PROMPT" in skill_text
    assert "AIPF_COMPILED_PROMPT" in skill_text
    assert 'pilot_version: "0.1.3"' in skill_text
    assert "positive-constraints-and-lighting.md" in skill_text
    assert "selective_visual_hierarchy.md" in skill_text
    assert "fairytale_noir_foundation" in skill_text


def test_skill_has_no_private_path_dependency():
    banned = [
        r"AIPF_Creative_Private",
        r"D:\\1_PROJECT",
        r"D:/1_PROJECT",
        r"CR-GATE-017",
    ]
    texts = []
    for path in [SKILL_DIR / "SKILL.md", *(SKILL_DIR / "references").glob("*.md"), SKILL_DIR / "README.md"]:
        text = path.read_text(encoding="utf-8")
        texts.append(text)
        for pat in banned:
            assert re.search(pat, text) is None, f"{path.name} matched {pat}"
    joined = "\n".join(texts).lower()
    assert "stylepack" in joined
    assert "exploratory" in joined
    assert "not" in joined  # honesty language retained (not historical movement / not Path B receipt)


def test_modes_document_eight_directions_and_unequal_evidence():
    text = (SKILL_DIR / "references" / "modes.md").read_text(encoding="utf-8")
    for mode in [f"FN-0{i}" for i in range(1, 9)]:
        assert mode in text
    assert "Research-only" in text or "research-only" in text.lower()
    assert "CR-019" in text and "CR-020" in text and "CR-022" in text


def test_playbook_defaults_empty_packs_fantasy_hybrid():
    text = (SKILL_DIR / "references" / "intent-to-capability.md").read_text(encoding="utf-8")
    assert "fantasy_hybrid" in text
    assert "`[]`" in text or "packs` | `[]`" in text or "packs` | []" in text or "packs=[]" in text.replace(" ", "")
    assert "fairytale_noir_foundation@1.0.0" in text
    assert "StylePack" in text


def _aipf_cmd(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "aipf.cli", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def _recipe_compile(path: Path) -> dict:
    proc = _aipf_cmd("recipe", "compile", str(path), "--json")
    assert proc.returncode == 0, proc.stderr or proc.stdout
    return json.loads(proc.stdout)


def _recipe_validate(path: Path) -> None:
    proc = _aipf_cmd("recipe", "validate", str(path))
    assert proc.returncode == 0, proc.stderr or proc.stdout


@pytest.mark.parametrize(
    "rel",
    [
        "recipes/cr-019-threshold-lantern/1.0.0.json",
        "recipes/cr-020-the-unspoken-reflection/1.0.0.json",
        "recipes/cr-022-the-moth-at-the-veil/1.0.0.json",
    ],
)
def test_historical_fn_recipe_regression(rel: str):
    path = ROOT / rel
    assert path.is_file()
    _recipe_validate(path)
    result = _recipe_compile(path)
    assert result.get("compiler_version") == "3.2.0"
    assert result.get("prompt_sha256")
    recipe = json.loads(path.read_text(encoding="utf-8"))
    hist = recipe["semantic_spec"]["historical"]
    art = recipe["semantic_spec"]["art"]
    assert recipe["semantic_spec"]["route"] == "new_generation"
    assert hist["strictness"] == "fantasy_hybrid"
    assert hist["packs"] == []
    assert art.get("method") is None
    expected = HISTORICAL.get(rel)
    if expected:
        assert result["prompt_sha256"] == expected["prompt_sha256"]


@pytest.mark.parametrize(
    "name",
    [
        "fix-fn-d01-coastal-signal-fire.path-a.json",
        "fix-fn-d02-obsidian-embroidery-dome.path-a.json",
        "fix-fn-d03-folkloric-well.path-a.json",
    ],
)
def test_development_path_a_fixtures_validate_and_compile(name: str):
    path = FIXTURES / name
    recipe = json.loads(path.read_text(encoding="utf-8"))
    ss = recipe["semantic_spec"]
    assert ss["route"] == "new_generation"
    assert ss["historical"]["strictness"] == "fantasy_hybrid"
    assert ss["historical"]["packs"] == []
    assert ss["art"]["method"] is None
    assert "stylepack" not in json.dumps(recipe).lower() or "no_stylepack" in json.dumps(recipe).lower()
    _recipe_validate(path)
    result = _recipe_compile(path)
    assert result["compiler_version"] == "3.2.0"
    prompt = result["compilation"]["prompt"]
    assert isinstance(prompt, str) and len(prompt) > 200
    # Anti-motif / capability honesty checks for D01 (negations may mention forbidden motifs)
    if "d01" in name:
        low = prompt.lower()
        assert "sea-gate" in low or "signal fire" in low or "basalt" in low
        assert "principal mechanism is selective invitation" in low or "wet basalt" in low


def test_negative_control_fixture_present():
    path = FIXTURES / "negative-control-corporate-dashboard.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["expected_skill_behavior"] == "refuse_forced_fairytale_noir"


def test_skill_md_links_resolve():
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    for rel in re.findall(r"\((references/[^)]+)\)", text):
        assert (SKILL_DIR / rel).is_file(), rel
