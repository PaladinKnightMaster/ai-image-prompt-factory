"""Ming Inspirations public-release checks."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "website" / "generate_gallery.py"
CANDIDATE = ROOT / "website" / "data" / "ming_inspirations.candidate.json"
AUTHORIZATION = ROOT / "website" / "data" / "ming_inspirations.authorization.json"
PUBLIC_CARDS = ROOT / "website" / "data" / "creative_cards.public.json"
SALON_CANDIDATE = ROOT / "website" / "data" / "hairstyle_salon.candidate.json"

WORK_IDS = [
    "quiet-splendor",
    "ink-between-seasons",
    "architecture-of-gold",
]
LEAKS = (
    "PENDING_OWNER_PUBLICATION_AUTHORIZATION",
    "AIPF-SYN-F01",
    "GENERATED_IMAGE_EFFECTIVENESS_NOT_ESTABLISHED",
    "HOST_DISCOVERY_NOT_VERIFIED",
    "NETWORK_RESOURCE_PROVENANCE_NOT_FULLY_OBSERVED",
    "AIPF_Creative_Private",
    "D:\\",
    "IDEA_POOL",
    "OWN_Wuxia",
    "OWN_Transform",
)
OWNED = (
    "ming-inspirations.html",
    "ming-inspirations-data.js",
    "ming-inspirations.css",
    "ming-inspirations.js",
)


def _run(args: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), *args], cwd=ROOT, capture_output=True, text=True, check=check)


def _blob(out: Path) -> str:
    parts = []
    for path in out.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".html", ".json", ".js", ".css", ".txt"}:
            parts.append(path.read_text(encoding="utf-8"))
    return "\n".join(parts)


def _assert_no_collection(out: Path) -> None:
    for name in OWNED:
        assert not (out / name).exists()
    assert not (out / "assets" / "ming-inspirations").exists()
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "ming-inspirations-discovery" not in html
    assert "Open Ming Inspirations" not in html


def test_authorized_public_build_includes_collection_without_private_banners(tmp_path: Path):
    out = tmp_path / "public"
    _run(["--out", str(out)])
    cards = json.loads((out / "creative_cards.json").read_text(encoding="utf-8"))
    assert len(cards) == 9
    html = (out / "index.html").read_text(encoding="utf-8")
    assert "ming-inspirations-discovery" in html
    assert "Open Ming Inspirations" in html
    assert "hairstyle-salon-discovery" in html
    page = (out / "ming-inspirations.html").read_text(encoding="utf-8")
    assert "Copy Exact Tested Prompt" in page
    assert "does not upload photos or generate images" in page
    assert "Historical Inspiration" in page
    assert "Cinematic Interpretation" in page
    assert "Original Creative Fusion" in page
    assert "exact tested prompt" in page
    assert "PUBLIC_CREATIVE_ASSET_LICENSING" in page
    assert "not a blanket license to redistribute gallery artwork" in page
    assert "Exact tested prompt for the selected work" in page
    assert "Open the exact tested prompt file" in page
    assert "Release-candidate preview" not in page
    assert "Simulation is not publication approval" not in page
    assert "Private owner preview" not in html
    candidate = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    authorization = json.loads(AUTHORIZATION.read_text(encoding="utf-8"))
    assert candidate["publication_authorization_status"] == "OWNER_PUBLIC_AUTHORIZED"
    assert authorization["publication_authorization_status"] == "OWNER_PUBLIC_AUTHORIZED"
    data = (out / "ming-inspirations-data.js").read_text(encoding="utf-8")
    assert "omits an explicit Ming period anchor" in data
    assert "not a verified historical painter hairstyle" in data
    assert "fictional contemporary" in data
    prompts_json = data.split("window.AIPF_MING_EXACT_TESTED_PROMPTS = ", 1)[1].split(
        ";\nwindow.AIPF_MING_EXACT_TESTED_PROMPT_SHA256", 1
    )[0]
    embedded = json.loads(prompts_json)
    quiet_prompt = (ROOT / candidate["works"][0]["prompt_file"]).read_bytes()
    assert b"Ming" not in quiet_prompt
    for work, bound in zip(candidate["works"], authorization["works"]):
        assert work["id"] in WORK_IDS
        assert work["id"] == bound["id"]
        prompt = (ROOT / work["prompt_file"]).read_bytes()
        preview = (ROOT / work["preview"]).read_bytes()
        assert hashlib.sha256(prompt).hexdigest() == work["prompt_sha256"] == bound["prompt_sha256"]
        assert hashlib.sha256(preview).hexdigest() == work["preview_sha256"] == bound["preview_sha256"]
        assert work["image_sha256"] == bound["original_source_sha256"]
        copied_preview = out / "assets" / "ming-inspirations" / "previews" / Path(work["preview"]).name
        copied_prompt = out / "assets" / "ming-inspirations" / "prompts" / Path(work["prompt_file"]).name
        assert copied_preview.read_bytes() == preview
        assert copied_prompt.read_bytes() == prompt
        assert embedded[work["id"]] == prompt.decode("utf-8")
        pairing = {
            "quiet-splendor": "The Quiet Splendor",
            "ink-between-seasons": "The Ink Between Seasons",
            "architecture-of-gold": "The Architecture of Gold",
        }
        assert pairing[work["id"]] in data
        assert work["category"] in data
    blob = _blob(out)
    for leak in LEAKS:
        assert leak not in blob
    assert "ogc-h2" not in blob
    assert "ogc-h3" not in blob
    assert not list((ROOT / "website" / "assets" / "ming-inspirations").rglob("*.png"))
    public = json.loads(PUBLIC_CARDS.read_text(encoding="utf-8"))
    assert len(public["cards"]) == 9
    salon = json.loads(SALON_CANDIDATE.read_text(encoding="utf-8"))
    assert len(salon["looks"]) == 6
    assert (out / "salon.html").exists()


def test_unauthorized_build_clears_stale_collection_outputs(tmp_path: Path):
    pending = json.loads(CANDIDATE.read_text(encoding="utf-8"))
    pending["publication_authorization_status"] = "PENDING_OWNER_PUBLICATION_AUTHORIZATION"
    for work in pending["works"]:
        work["publication_authorization_status"] = "PENDING_OWNER_PUBLICATION_AUTHORIZATION"
    pending_path = tmp_path / "pending_ming.json"
    pending_path.write_text(json.dumps(pending), encoding="utf-8")

    fresh = tmp_path / "fresh"
    _run(["--out", str(fresh), "--ming-candidate", str(pending_path)])
    _assert_no_collection(fresh)
    assert (fresh / "salon.html").exists()

    reused = tmp_path / "reused"
    _run(["--out", str(reused)])
    assert (reused / "ming-inspirations.html").exists()
    marker = reused / "assets" / "creative" / "ogc-h1-unpinned-hour.png"
    salon_marker = reused / "salon.html"
    assert marker.exists()
    assert salon_marker.exists()
    _run(["--out", str(reused), "--ming-candidate", str(pending_path)])
    _assert_no_collection(reused)
    assert marker.exists()
    assert salon_marker.exists()
    cards = json.loads((reused / "creative_cards.json").read_text(encoding="utf-8"))
    assert len(cards) == 9


def test_js_keeps_manual_prompt_available_without_clipboard():
    js = (ROOT / "website" / "ming_inspirations" / "ming-inspirations.js").read_text(encoding="utf-8")
    html = (ROOT / "website" / "ming_inspirations_release.py").read_text(encoding="utf-8")
    assert "prompt-viewer" in html
    assert "Clipboard request did not resolve" in js
    assert "manual copy" in js
