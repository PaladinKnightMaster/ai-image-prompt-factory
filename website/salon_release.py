"""Hairstyle Salon gallery integration. Fail-closed: pending collections stay unpublished."""
from __future__ import annotations

import hashlib
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SALON = ROOT / "website" / "data" / "hairstyle_salon.candidate.json"
DEFAULT_SALON_AUTHORIZATION = ROOT / "website" / "data" / "hairstyle_salon.authorization.json"
AUTHORIZED = "OWNER_PUBLIC_AUTHORIZED"
SALON_SRC = ROOT / "website" / "salon"
SALON_OWNED_FILES = ("salon.html", "salon-data.js", "salon.css", "salon.js")
LICENSING_URL = (
    "https://github.com/PaladinKnightMaster/ai-image-prompt-factory/blob/main/"
    "docs/PUBLIC_CREATIVE_ASSET_LICENSING.md"
)


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _repo_path(rel: str) -> Path:
    path = Path(rel)
    if path.is_absolute() or path.drive or str(rel).startswith(("\\\\", "/")):
        raise ValueError(f"salon asset path must be repository-relative: {rel}")
    return ROOT / rel


def clear_salon_outputs(out: Path) -> None:
    """Remove only generator-owned Salon outputs. Leave unrelated gallery assets intact."""
    for name in SALON_OWNED_FILES:
        path = out / name
        if path.exists():
            path.unlink()
    salon_assets = out / "assets" / "salon"
    if salon_assets.exists():
        shutil.rmtree(salon_assets)


def load_salon_collection(path: Path, *, require_authorized: bool) -> dict | None:
    if not path.exists():
        return None
    raw = _read_json(path)
    status = raw.get("publication_authorization_status")
    looks = raw.get("looks") or []
    if require_authorized:
        if status != AUTHORIZED:
            return None
        if any(look.get("publication_authorization_status") != AUTHORIZED for look in looks):
            return None
    if len(looks) != 6:
        raise ValueError("hairstyle salon collection must contain exactly six looks")
    return raw


def salon_discovery_html(collection: dict) -> str:
    title = html.escape(collection.get("title") or "Hairstyle Salon")
    lede = html.escape(collection.get("lede") or "")
    return (
        "<style>"
        ".salon-discovery{background:#f7faf8;border:1px solid #c5d1cb;padding:12px 14px;margin:0 0 14px}"
        ".salon-discovery h3{margin:0 0 6px;font-family:Palatino,Georgia,serif}"
        ".salon-discovery p{margin:0 0 8px}"
        "</style>"
        '<aside class="salon-discovery" id="hairstyle-salon-discovery">'
        f"<h3>{title}</h3>"
        f"<p>{lede}</p>"
        '<p><a href="salon.html">Open the Hairstyle Salon</a></p>'
        "</aside>"
    )


def _visitor_looks(collection: dict) -> list[dict]:
    looks = []
    for look in collection["looks"]:
        preview = Path(look["preview"]).name
        looks.append(
            {
                "id": look["id"],
                "name": look["name"],
                "publicName": look["public_name"],
                "image": f"assets/salon/previews/{preview}",
                "cameraLabel": look["camera_label"],
                "silhouette": look["silhouette"],
                "length": look["length"],
                "texture": look["texture"],
                "construction": look["construction"],
                "description": look["description"],
                "limitation": look["limitation"],
                "framingQualification": look.get("framing_qualification") or "",
                "alt": look["alt"],
            }
        )
    return looks


def _prompt_payload(collection: dict) -> tuple[dict, dict]:
    prompts = {}
    hashes = {}
    for look in collection["looks"]:
        preview_path = _repo_path(look["preview"])
        prompt_path = _repo_path(look["prompt_file"])
        if not preview_path.exists() or not prompt_path.exists():
            raise ValueError(f"missing salon asset for {look['id']}")
        preview_digest = _sha256_bytes(preview_path.read_bytes())
        if preview_digest != look["preview_sha256"]:
            raise ValueError(f"preview hash mismatch for {look['id']}")
        raw = prompt_path.read_bytes()
        text = raw.decode("utf-8")
        digest = _sha256_bytes(raw)
        if digest != look["prompt_sha256"]:
            raise ValueError(f"frozen prompt hash mismatch for {look['id']}")
        prompts[look["id"]] = text
        hashes[look["id"]] = digest
    return prompts, hashes


def render_salon_html(collection: dict, *, private_mode: bool) -> str:
    banner = (
        '<p class="banner-private"><b>Release-candidate preview</b> — this Salon collection is not published. '
        "Simulation is not publication approval.</p>"
        if private_mode
        else ""
    )
    title = html.escape(collection.get("title") or "Hairstyle Salon")
    kicker = html.escape(collection.get("kicker") or "")
    lede = html.escape(collection.get("lede") or "")
    preview_note = html.escape(collection.get("preview_note") or "")
    licensing = html.escape(LICENSING_URL)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · AI Image Prompt Factory</title>
  <link rel="stylesheet" href="salon.css">
</head>
<body>
  <a class="skip" href="#choices">Skip to hairstyle choices</a>
  <header class="site-header">
    <nav class="topnav" aria-label="Primary">
      <a href="index.html#creative">Creative Gallery</a>
      <a href="index.html#prompts">Prompt Library</a>
      <a href="index.html#capabilities">Capability Explorer</a>
      <a href="index.html#research">Research Lab</a>
      <a href="index.html#docs">Docs / Quick Start</a>
    </nav>
    {banner}
    <p class="kicker">{kicker}</p>
    <h1>{title}</h1>
    <p class="lede">{lede}</p>
    <p class="notice">You need a reference photograph and a compatible external image editor. This page does not upload photos or generate images. AIPF supplies the prompt only.</p>
    <p class="note">{preview_note}</p>
    <p class="note">Gallery images are published for display only. Approved prompts may be copied and adapted for image creation to the extent the owner can grant. This is not a blanket license to redistribute gallery artwork. See <a href="{licensing}">public creative asset licensing</a>.</p>
  </header>
  <main>
    <section id="choices" aria-labelledby="choices-heading">
      <h2 id="choices-heading" class="sr-only">Six hairstyle choices</h2>
      <div class="gallery" id="choice-list"></div>
    </section>
    <section class="section detail" id="detail" aria-labelledby="detail-heading" hidden>
      <div class="nav-row">
        <button class="btn-secondary" type="button" id="prev-look">Previous Look</button>
        <button class="btn-secondary" type="button" id="next-look">Next Look</button>
        <a class="btn-secondary" id="back-looks" href="#choices">Back to All Looks</a>
      </div>
      <p class="group-label" id="detail-group"></p>
      <h2 id="detail-heading" tabindex="-1"></h2>
      <p class="public-name" id="detail-public"></p>
      <p class="partial-banner" id="detail-partial" hidden></p>
      <div class="detail-hero">
        <div class="detail-media">
          <img id="detail-image" alt="">
        </div>
        <div>
          <p id="detail-description"></p>
          <ul class="facts" id="detail-facts"></ul>
          <p class="limit" id="detail-limit"></p>
          <p class="copy-caution">These examples used one synthetic adult identity, once each. Exact facial preservation is not guaranteed. Your editor makes the image; this page does not.</p>
          <div class="actions">
            <button class="btn" type="button" id="copy-prompt">Copy Exact Tested Prompt</button>
          </div>
          <p class="status" id="copy-status" role="status" aria-live="polite"></p>
          <div class="fallback" id="copy-fallback" hidden>
            <label for="fallback-prompt">Manual copy fallback for the selected hairstyle</label>
            <textarea id="fallback-prompt" class="fallback-box" readonly></textarea>
          </div>
        </div>
      </div>
      <details class="provenance">
        <summary>Show the exact tested prompt</summary>
        <label class="sr-only" for="prompt-viewer">Exact tested prompt for the selected hairstyle</label>
        <textarea id="prompt-viewer" class="prompt-box" readonly></textarea>
      </details>
    </section>
    <section class="section" id="reference" aria-labelledby="reference-heading">
      <h2 id="reference-heading">Reference photograph</h2>
      <p>Use one clear adult face photo. The reference supplies intended facial identity. The hairstyle is the intended change.</p>
      <ul class="plain-list">
        <li>The tested source had long, dark-brown, loosely arranged hair.</li>
        <li>Short cuts and layered curls in these prompts are authorized changes from that source. Other starting hair conditions are untested.</li>
        <li>An updo or chignon needs enough hair in the finished hairstyle. That is a target construction requirement, not proof that the original photo must already be long. Different input lengths remain untested.</li>
        <li>Other photographs, and exact face matching, remain unverified.</li>
        <li>This gallery does not accept selfies. Use a separately available image editor that can take a reference photograph.</li>
      </ul>
    </section>
    <section class="section" id="limitations" aria-labelledby="limitations-heading">
      <h2 id="limitations-heading">What these examples do not prove</h2>
      <ul class="plain-list">
        <li>One synthetic identity was used.</li>
        <li>Each hairstyle has one tested example.</li>
        <li>Exact facial preservation is not guaranteed.</li>
        <li>Other photographs and hair conditions are unverified.</li>
        <li>The external editor performs the image transformation.</li>
        <li>This page does not upload or process photographs, and it does not generate images.</li>
        <li>The lower ends of The Weathered Halo extend beyond the example frame. The complete lower hair shape is not shown.</li>
      </ul>
    </section>
    <section class="section" id="camera-notes" aria-labelledby="camera-heading">
      <h2 id="camera-heading">Camera notes</h2>
      <p>The six looks do not share one camera angle. The Cut Line, The Set Wave, The Open Face, and The Weathered Halo use a frontal comparison. The Built Crown and The Quiet Knot use an angled view because an updo or chignon is hard to judge from the front.</p>
    </section>
  </main>
  <footer class="site-footer">
    <p><a href="index.html#creative">Back to the Creative Gallery</a>. The Unpinned Hour remains a separate published example.</p>
  </footer>
  <script src="salon-data.js"></script>
  <script src="salon.js"></script>
</body>
</html>
"""


def emit_salon(out: Path, collection: dict, *, private_mode: bool) -> None:
    preview_dir = out / "assets" / "salon" / "previews"
    prompt_dir = out / "assets" / "salon" / "prompts"
    preview_dir.mkdir(parents=True, exist_ok=True)
    prompt_dir.mkdir(parents=True, exist_ok=True)
    for look in collection["looks"]:
        preview = _repo_path(look["preview"])
        prompt = _repo_path(look["prompt_file"])
        shutil.copy2(preview, preview_dir / preview.name)
        shutil.copy2(prompt, prompt_dir / prompt.name)
    shutil.copy2(SALON_SRC / "salon.css", out / "salon.css")
    shutil.copy2(SALON_SRC / "salon.js", out / "salon.js")
    prompts, hashes = _prompt_payload(collection)
    payload = (
        "window.AIPF_SALON_LOOKS = "
        + json.dumps(_visitor_looks(collection), ensure_ascii=False, indent=2)
        + ";\nwindow.AIPF_EXACT_TESTED_PROMPTS = "
        + json.dumps(prompts, ensure_ascii=False, indent=2)
        + ";\nwindow.AIPF_EXACT_TESTED_PROMPT_SHA256 = "
        + json.dumps(hashes, ensure_ascii=False, indent=2)
        + ";\n"
    )
    (out / "salon-data.js").write_text(payload, encoding="utf-8")
    (out / "salon.html").write_text(
        render_salon_html(collection, private_mode=private_mode),
        encoding="utf-8",
    )
