"""Hairstyle Salon public-release checks."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "website" / "generate_gallery.py"
CANDIDATE = ROOT / "website" / "data" / "hairstyle_salon.candidate.json"
AUTHORIZATION = ROOT / "website" / "data" / "hairstyle_salon.authorization.json"
PUBLIC_CARDS = ROOT / "website" / "data" / "creative_cards.public.json"

LOOK_IDS = [
    "cut-line",
    "set-wave",
    "open-face",
    "weathered-halo",
    "built-crown",
    "quiet-knot",
]
LEAKS = (
    "PENDING_OWNER_PUBLICATION_AUTHORIZATION",
    "AIPF-SYN-F01",
    "GENERATED_IMAGE_EFFECTIVENESS_NOT_ESTABLISHED",
    "HOST_DISCOVERY_NOT_VERIFIED",
    "NETWORK_RESOURCE_PROVENANCE_NOT_FULLY_OBSERVED",
    "AIPF_Creative_Private",
    "D:\\",
    "visualizevalue",
    "PARTIAL — LOWER HAIR SHAPE NOT COMPLETELY DEMONSTRATED",
    "IDEA_POOL",
)
SALON_OWNED = ("salon.html", "salon-data.js", "salon.css", "salon.js")


def _run(args: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), *args], cwd=ROOT, capture_output=True, text=True, check=check)


def _blob(out: Path) -> str:
    parts = []
    for path in out.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".html", ".json", ".js", ".css", ".txt"}:
            parts.append(path.read_text(encoding="utf-8"))
    return "\n".join(parts)


def _assert_no_salon(out: Path) -> None:
    for name in SALON_OWNED:
        assert not (out / name).exists()
    assert not (out / "assets" / "salon").exists()
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "hairstyle-salon-discovery" not in html
    assert "Open the Hairstyle Salon" not in html


def test_authorized_public_build_includes_salon_without_private_banners(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    cards = json.loads((out / "creative_cards.json").read_text(encoding="utf-8"))
    assert len(cards) == 9
    assert {c["id"] for c in cards} >= {"ogc-h1-unpinned-hour"}
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "hairstyle-salon-discovery" in html
    assert "Open the Hairstyle Salon" in html
    salon = (out / "salon.html").read_text(encoding="utf-8")
    assert "Copy Exact Tested Prompt" in salon
    assert "does not upload photos or generate images" in salon
    assert "The lower ends of The Weathered Halo extend beyond the example frame" in salon
    assert "PUBLIC_CREATIVE_ASSET_LICENSING" in salon
    assert "not a blanket license to redistribute gallery artwork" in salon
    assert "Release-candidate preview" not in salon
    assert "Simulation is not publication approval" not in salon
    assert "Private owner preview" not in html
    candidate = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    authorization = json.loads(AUTHORIZATION.read_text(encoding="utf-8"))
    assert candidate["publication_authorization_status"] == "OWNER_PUBLIC_AUTHORIZED"
    assert authorization["publication_authorization_status"] == "OWNER_PUBLIC_AUTHORIZED"
    data = (out / "salon-data.js").read_text(encoding="utf-8")
    prompts_json = data.split("window.AIPF_EXACT_TESTED_PROMPTS = ", 1)[1].split(";\nwindow.AIPF_EXACT_TESTED_PROMPT_SHA256", 1)[0]
    embedded = json.loads(prompts_json)
    for look, bound in zip(candidate["looks"], authorization["looks"]):
        assert look["id"] in LOOK_IDS
        assert look["id"] == bound["id"]
        assert look["name"] in data
        prompt = (ROOT / look["prompt_file"]).read_bytes()
        preview = (ROOT / look["preview"]).read_bytes()
        assert hashlib.sha256(prompt).hexdigest() == look["prompt_sha256"] == bound["prompt_sha256"]
        assert hashlib.sha256(preview).hexdigest() == look["preview_sha256"] == bound["preview_sha256"]
        assert look["image_sha256"] == bound["original_source_sha256"]
        copied_preview = out / "assets" / "salon" / "previews" / Path(look["preview"]).name
        copied_prompt = out / "assets" / "salon" / "prompts" / Path(look["prompt_file"]).name
        assert copied_preview.read_bytes() == preview
        assert copied_prompt.read_bytes() == prompt
        assert embedded[look["id"]] == prompt.decode("utf-8")
    blob = _blob(out)
    for leak in LEAKS:
        assert leak not in blob
    assert "ogc-h2" not in blob
    assert "ogc-h3" not in blob
    assert not list((ROOT / "website" / "assets" / "salon").rglob("*.png"))
    public = json.loads(PUBLIC_CARDS.read_text(encoding="utf-8"))
    assert len(public["cards"]) == 9


def test_unauthorized_build_clears_stale_salon_outputs(tmp_path: Path):
    pending = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    pending["publication_authorization_status"] = "PENDING_OWNER_PUBLICATION_AUTHORIZATION"
    for look in pending["looks"]:
        look["publication_authorization_status"] = "PENDING_OWNER_PUBLICATION_AUTHORIZATION"
    pending_path = tmp_path / "pending_salon.json"
    pending_path.write_text(json.dumps(pending), encoding="utf-8")

    fresh = tmp_path / "fresh"
    _run(["--out", str(fresh), "--salon-candidate", str(pending_path)])
    _assert_no_salon(fresh)

    reused = tmp_path / "reused"
    _run(["--out", str(reused)])
    assert (reused / "salon.html").exists()
    marker = reused / "assets" / "creative" / "ogc-h1-unpinned-hour.png"
    assert marker.exists()
    _run(["--out", str(reused), "--salon-candidate", str(pending_path)])
    _assert_no_salon(reused)
    assert marker.exists()
    cards = json.loads((reused / "creative_cards.json").read_text(encoding="utf-8"))
    assert len(cards) == 9


def test_refuses_unauthorized_into_default_generated():
    proc = _run(
        ["--out", str(ROOT / "website" / "generated"), "--include-unauthorized"],
        check=False,
    )
    assert proc.returncode != 0
    assert "Refusing to write unauthorized" in (proc.stderr + proc.stdout)
