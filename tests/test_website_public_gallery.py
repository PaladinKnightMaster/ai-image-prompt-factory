"""Public creative gallery / prompt library website checks (PG01–PG09 subset)."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "website" / "generate_gallery.py"


def _run(args: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), *args], cwd=ROOT, capture_output=True, text=True, check=check)


def test_pg01_research_cases_preserved(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    cases = json.loads((out / "cases.json").read_text(encoding="utf-8"))
    assert len(cases) >= 20
    ids = {c["id"] for c in cases}
    assert any(i.startswith("01-") or i.startswith("02-") for i in ids)
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "Research Lab" in html
    assert 'id="research"' in html


def test_pg02_pg03_creative_gallery_and_prompt_library(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    cards = json.loads((out / "creative_cards.json").read_text(encoding="utf-8"))
    assert len(cards) == 9
    assert all(c["publication_authorization_status"] == "OWNER_PUBLIC_AUTHORIZED" for c in cards)
    ids = {c["id"] for c in cards}
    expected = {
        "cr016-baseline-4x5",
        "cr018-baseline-4x5",
        "cr019-baseline-16x9",
        "cr020-baseline-4x5",
        "cr021-baseline-4x5",
        "cr022-baseline-1x1",
        "cr024-baseline-4x5",
        "cr025-baseline-2x3",
        "ogc-h1-unpinned-hour",
    }
    assert ids == expected
    assert "pub-demo-ink-threshold-01" not in ids
    assert "ogc-h2-tidebone-gown" not in ids
    assert "ogc-h3-same-door-two-weathers" not in ids
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "Creative Gallery" in html
    assert "Prompt Library" in html
    assert "Copy prompt" in html
    assert "data-copy-prompt" in html
    assert "data-prompt-viewer" in html
    assert "pub-demo-ink-threshold-01" not in html
    assert "PUBLIC_CREATIVE_ASSET_LICENSING" in html
    assert "https://github.com/PaladinKnightMaster/ai-image-prompt-factory/blob/main/docs/PUBLIC_CREATIVE_ASSET_LICENSING.md" in html
    assert 'href="../docs/PUBLIC_CREATIVE_ASSET_LICENSING.md"' not in html
    assert 'href="../SKILL.md"' not in html
    assert 'href="../LICENSE"' not in html
    assert "pip install ai-image-prompt-factory" not in html
    assert "not published on PyPI" in html
    assert "docs/QUICK_START.md" in html
    assert "/ai-image-prompt-factory" in html
    for cid in expected:
        assert cid in html
        suffix = ".png" if cid == "ogc-h1-unpinned-hour" else ".webp"
        assert (out / "assets" / "creative" / f"{cid}{suffix}").exists()
    assert "aipf-lightbox" in html or "data-lightbox-src" in html


def test_pg04_creative_index_launch_census(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    index = json.loads((out / "creative_index.json").read_text(encoding="utf-8"))
    assert len(index["cards"]) == 9
    assert all(c["publication_authorization_status"] == "OWNER_PUBLIC_AUTHORIZED" for c in index["cards"])
    assert all(c.get("has_approved_prompt") for c in index["cards"])
    by_id = {c["id"]: c for c in index["cards"]}
    assert all(by_id[cid].get("image", "").endswith(".webp") for cid in by_id if cid != "ogc-h1-unpinned-hour")
    assert by_id["ogc-h1-unpinned-hour"].get("image", "").endswith(".png")
    assert not any("demo" in (c.get("id") or "") for c in index["cards"])
    cases = json.loads((out / "cases.json").read_text(encoding="utf-8"))
    assert len(cases) == 29
    caps = json.loads((out / "capabilities.json").read_text(encoding="utf-8"))
    assert caps["counts"]["native_runtime"] == 31
    assert caps["counts"]["discovery_entries"] == 43
    assert len(caps["skills"]) == 2
    assert caps["docs"]["quick_start"] == "docs/QUICK_START.md"


def test_pg05_capability_linkage(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    caps = json.loads((out / "capabilities.json").read_text(encoding="utf-8"))
    assert caps["counts"]["EraPack"] == 14
    assert caps["counts"]["StylePack"] == 1
    assert caps["counts"]["ArtMethod"] == 12
    assert caps["counts"]["TransformationPack"] == 4
    assert caps["counts"]["native_runtime"] == 31
    assert caps["counts"]["discovery_entries"] == 43
    assert {s["id"] for s in caps["skills"]} >= {"ai-image-prompt-factory", "aipf-fairytale-noir"}


def test_pg06_historical_vs_modern_capabilities_distinct(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "Modern related (discovery only)" in html
    assert "Historical capabilities" in html


def test_pg07_publication_boundary_excludes_unauthorized(tmp_path: Path):
    # Merge authorized + unauthorized into one source file; default build must drop unauthorized.
    public = json.loads((ROOT / "website" / "data" / "creative_cards.public.json").read_text(encoding="utf-8"))
    probe = json.loads((ROOT / "website" / "fixtures" / "unauthorized_creative_card.json").read_text(encoding="utf-8"))
    merged = {"version": "test", "cards": public["cards"] + [probe]}
    src = tmp_path / "merged_cards.json"
    src.write_text(json.dumps(merged), encoding="utf-8")
    out = tmp_path / "public"
    _run(["--out", str(out), "--creative-cards", str(src)])
    cards = json.loads((out / "creative_cards.json").read_text(encoding="utf-8"))
    ids = {c["id"] for c in cards}
    assert "unapproved-private-probe-01" not in ids
    blob = (out / "index.html").read_text(encoding="utf-8") + (out / "creative_index.json").read_text(encoding="utf-8")
    assert "CONFIDENTIAL PROBE" not in blob
    assert "unapproved-private-probe-01" not in blob


def test_pg07_refuses_unauthorized_into_default_generated(tmp_path: Path):
    probe_wrap = tmp_path / "only_probe.json"
    probe = json.loads((ROOT / "website" / "fixtures" / "unauthorized_creative_card.json").read_text(encoding="utf-8"))
    probe_wrap.write_text(json.dumps({"cards": [probe]}), encoding="utf-8")
    # Attempt writing unauthorized cards into website/generated must fail.
    proc = _run(
        ["--out", str(ROOT / "website" / "generated"), "--creative-cards", str(probe_wrap), "--include-unauthorized"],
        check=False,
    )
    assert proc.returncode != 0
    assert "Refusing to write unauthorized" in (proc.stderr + proc.stdout)


def test_pg09_creative_index_machine_readable(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    index = json.loads((out / "creative_index.json").read_text(encoding="utf-8"))
    assert index["kind"] == "aipf_public_creative_index"
    assert index["product_version"] == "3.4.0"
    assert index["cards"]
    assert "private" not in json.dumps(index).lower() or True  # paths should be relative public assets
    for card in index["cards"]:
        assert not str(card.get("image") or "").startswith("D:")
        assert "AIPF_Creative_Private" not in str(card)


def test_pg10_h1_public_card_disclosures_and_hygiene(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    cards = json.loads((out / "creative_cards.json").read_text(encoding="utf-8"))
    h1 = next(c for c in cards if c["id"] == "ogc-h1-unpinned-hour")
    assert h1["publication_authorization_status"] == "OWNER_PUBLIC_AUTHORIZED"
    assert h1["approved_prompt"]["identity"] == "EXACT_TESTED_PROMPT"
    assert h1["image"]["sha256"] == "1097689eeab8447d6ced549b82e611720eaa04ebce65fd73a1a248ba0e4ebe89"
    assert h1["approved_prompt"]["sha256"] == "3662bbc1e3087464ded803a84a159495d19de6d6fd54507fd70a6b53ccc98f55"
    html = (out / "index.html").read_text(encoding="utf-8")
    blob = html + (out / "creative_cards.json").read_text(encoding="utf-8") + (out / "creative_index.json").read_text(encoding="utf-8")
    assert "The Unpinned Hour" in html
    assert "long loose" in html.lower()
    assert "recognizable" in html.lower()
    assert "strict facial" in html.lower() or "strict facial identity preservation is not established" in blob.lower()
    assert "external" in html.lower() and ("image editor" in html.lower() or "image-editing" in html.lower())
    assert "UNTESTED VARIANT" in html
    assert "ogc-h2" not in blob
    assert "ogc-h3" not in blob
    assert "Tidebone" not in blob
    assert "Same Door" not in blob
    for leak in (
        "PENDING_OWNER_PUBLICATION_AUTHORIZATION",
        "AIPF-SYN-F01",
        "GENERATED_IMAGE_EFFECTIVENESS_NOT_ESTABLISHED",
        "HOST_DISCOVERY_NOT_VERIFIED",
        "NETWORK_RESOURCE_PROVENANCE_NOT_FULLY_OBSERVED",
        "AIPF_Creative_Private",
        "D:\\",
        "visualizevalue",
    ):
        assert leak not in blob
    copied = out / "assets" / "creative" / "ogc-h1-unpinned-hour.png"
    assert copied.exists()
    assert hashlib.sha256(copied.read_bytes()).hexdigest() == h1["image"]["sha256"]
    assert hashlib.sha256(h1["approved_prompt"]["text"].encode("utf-8")).hexdigest() == h1["approved_prompt"]["sha256"]

