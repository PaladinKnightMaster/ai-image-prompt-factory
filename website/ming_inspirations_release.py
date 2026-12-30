"""Ming Inspirations collection integration. Fail-closed: pending collections stay unpublished."""
from __future__ import annotations

import hashlib
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_COLLECTION = ROOT / "website" / "data" / "ming_inspirations.candidate.json"
DEFAULT_AUTHORIZATION = ROOT / "website" / "data" / "ming_inspirations.authorization.json"
AUTHORIZED = "OWNER_PUBLIC_AUTHORIZED"
SRC = ROOT / "website" / "ming_inspirations"
OWNED_FILES = (
    "ming-inspirations.html",
    "ming-inspirations-data.js",
    "ming-inspirations.css",
    "ming-inspirations.js",
)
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
        raise ValueError(f"collection asset path must be repository-relative: {rel}")
    return ROOT / rel


def clear_collection_outputs(out: Path) -> None:
    """Remove only generator-owned Ming Inspirations outputs."""
    for name in OWNED_FILES:
        path = out / name
        if path.exists():
            path.unlink()
    assets = out / "assets" / "ming-inspirations"
    if assets.exists():
        shutil.rmtree(assets)


def load_collection(path: Path, *, require_authorized: bool) -> dict | None:
    if not path.exists():
        return None
    raw = _read_json(path)
    status = raw.get("publication_authorization_status")
    works = raw.get("works") or []
    if require_authorized:
        if status != AUTHORIZED:
            return None
        if any(work.get("publication_authorization_status") != AUTHORIZED for work in works):
            return None
        if DEFAULT_AUTHORIZATION.exists():
            authorization = _read_json(DEFAULT_AUTHORIZATION)
            if authorization.get("publication_authorization_status") != AUTHORIZED:
                return None
            bound = {item["id"]: item for item in authorization.get("works") or []}
            for work in works:
                record = bound.get(work["id"])
                if not record:
                    return None
                if record.get("preview_sha256") != work.get("preview_sha256"):
                    raise ValueError(f"authorization preview hash mismatch for {work['id']}")
                if record.get("prompt_sha256") != work.get("prompt_sha256"):
                    raise ValueError(f"authorization prompt hash mismatch for {work['id']}")
                if record.get("original_source_sha256") != work.get("image_sha256"):
                    raise ValueError(f"authorization original hash mismatch for {work['id']}")
    if len(works) != 3:
        raise ValueError("Ming Inspirations collection must contain exactly three works")
    return raw


def discovery_html(collection: dict) -> str:
    title = html.escape(collection.get("title") or "Ming Inspirations")
    lede = html.escape(collection.get("lede") or "")
    return (
        "<style>"
        ".ming-discovery{background:#f7faf8;border:1px solid #c5d1cb;padding:12px 14px;margin:0 0 14px}"
        ".ming-discovery h3{margin:0 0 6px;font-family:Palatino,Georgia,serif}"
        ".ming-discovery p{margin:0 0 8px}"
        "</style>"
        '<aside class="ming-discovery" id="ming-inspirations-discovery">'
        f"<h3>{title}</h3>"
        f"<p>{lede}</p>"
        '<p><a href="ming-inspirations.html">Open Ming Inspirations</a></p>'
        "</aside>"
    )


def _visitor_works(collection: dict) -> list[dict]:
    works = []
    for work in collection["works"]:
        preview = Path(work["preview"]).name
        prompt_name = Path(work["prompt_file"]).name
        works.append(
            {
                "id": work["id"],
                "name": work["name"],
                "chineseTitle": work["chinese_title"],
                "category": work["category"],
                "image": f"assets/ming-inspirations/previews/{preview}",
                "promptFile": f"assets/ming-inspirations/prompts/{prompt_name}",
                "description": work["description"],
                "inspiration": work["inspiration"],
                "limitation": work["limitation"],
                "alt": work["alt"],
            }
        )
    return works


def _prompt_payload(collection: dict) -> tuple[dict, dict]:
    prompts = {}
    hashes = {}
    for work in collection["works"]:
        preview_path = _repo_path(work["preview"])
        prompt_path = _repo_path(work["prompt_file"])
        if not preview_path.exists() or not prompt_path.exists():
            raise ValueError(f"missing collection asset for {work['id']}")
        preview_digest = _sha256_bytes(preview_path.read_bytes())
        if preview_digest != work["preview_sha256"]:
            raise ValueError(f"preview hash mismatch for {work['id']}")
        raw = prompt_path.read_bytes()
        text = raw.decode("utf-8")
        digest = _sha256_bytes(raw)
        if digest != work["prompt_sha256"]:
            raise ValueError(f"frozen prompt hash mismatch for {work['id']}")
        prompts[work["id"]] = text
        hashes[work["id"]] = digest
    return prompts, hashes


def render_html(collection: dict, *, private_mode: bool) -> str:
    banner = (
        '<p class="banner-private"><b>Release-candidate preview</b> — this collection is not published. '
        "Simulation is not publication approval.</p>"
        if private_mode
        else ""
    )
    title = html.escape(collection.get("title") or "Ming Inspirations")
    kicker = html.escape(collection.get("kicker") or "")
    lede = html.escape(collection.get("lede") or "")
    preview_note = html.escape(collection.get("preview_note") or "")
    licensing = html.escape(LICENSING_URL)
    compare_rows = []
    for work in collection["works"]:
        compare_rows.append(
            "<tr>"
            f"<td>{html.escape(work['name'])}</td>"
            f"<td>{html.escape(work['category'])}</td>"
            f"<td>{html.escape(work['description'])}</td>"
            "</tr>"
        )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · AI Image Prompt Factory</title>
  <link rel="stylesheet" href="ming-inspirations.css">
</head>
<body>
  <a class="skip" href="#choices">Skip to the three works</a>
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
    <section class="section" id="compare" aria-labelledby="compare-heading">
      <h2 id="compare-heading">Compare creative directions</h2>
      <p>These three works use different creative approaches. They are not interchangeable historical reconstructions.</p>
      <div class="table-wrap">
        <table class="compare">
          <thead>
            <tr><th>Work</th><th>Direction</th><th>What the example emphasizes</th></tr>
          </thead>
          <tbody>
            {''.join(compare_rows)}
          </tbody>
        </table>
      </div>
    </section>
    <section id="choices" aria-labelledby="choices-heading">
      <h2 id="choices-heading">Select a work</h2>
      <div class="gallery" id="choice-list"></div>
    </section>
    <section class="section detail" id="detail" aria-labelledby="detail-heading" hidden>
      <div class="nav-row">
        <button class="btn-secondary" type="button" id="prev-work">Previous Work</button>
        <button class="btn-secondary" type="button" id="next-work">Next Work</button>
        <a class="btn-secondary" id="back-works" href="#choices">Back to All Works</a>
      </div>
      <p class="group-label" id="detail-category"></p>
      <h2 id="detail-heading" tabindex="-1"></h2>
      <p class="public-name" id="detail-chinese"></p>
      <div class="detail-hero">
        <div class="detail-media">
          <img id="detail-image" alt="">
        </div>
        <div>
          <h3>Understand the inspiration</h3>
          <p id="detail-description"></p>
          <p id="detail-inspiration"></p>
          <p class="limit" id="detail-limit"></p>
          <p class="copy-caution">These examples used one synthetic adult identity, once each. Exact facial preservation is not guaranteed. Your editor makes the image; this page does not.</p>
          <p class="note">The prompt below is the exact text used to produce the displayed example. Any change you make is an untested adaptation.</p>
          <div class="actions">
            <button class="btn" type="button" id="copy-prompt">Copy Exact Tested Prompt</button>
          </div>
          <p class="status" id="copy-status" role="status" aria-live="polite"></p>
          <div class="fallback" id="copy-fallback" hidden>
            <label for="fallback-prompt">Manual copy fallback for the selected work</label>
            <textarea id="fallback-prompt" class="fallback-box" readonly></textarea>
          </div>
          <label for="prompt-viewer">Exact tested prompt for the selected work</label>
          <textarea id="prompt-viewer" class="prompt-box" readonly></textarea>
          <p class="note">The linked prompt file preserves the exact tested bytes. Use that file if you need the original line endings.</p>
          <p><a id="prompt-file-link" href="#">Open the exact tested prompt file</a></p>
        </div>
      </div>
    </section>
    <section class="section" id="research" aria-labelledby="research-heading">
      <h2 id="research-heading">Research inspiration</h2>
      <p>Historical evidence, cinematic interpretation, and original artistic invention are kept separate. Linked museum and scholarly pages are sources of description, not redistributed images.</p>
      <h3>Historical evidence</h3>
      <ul class="plain-list">
        <li><a href="https://www.shanghaimuseum.net/mu/frontend/pg/m/article/id/RI00004037">Shanghai Museum: Jiangnan craft exhibition notes</a> describe metal-thread hair-covering construction and attached ornaments. Some specialist ornament names remain unsettled in the sources.</li>
        <li><a href="https://www.metmuseum.org/art/collection/search/36082">Metropolitan Museum of Art: Portrait of the wife of Yizhai</a> is a formal commemorative portrait type, not a daily-life reconstruction.</li>
        <li><a href="https://doi.org/10.1080/1362704X.2021.1972631">Li, Liang, and Zhang, Fashion Theory (2021)</a> discuss Ming women’s headdress as formal dress and consumption.</li>
        <li><a href="https://www.wxmuseum.cn/News/Details/35767c18-0771-44fe-b0a1-249573753ec9">Wuxi Museum: Ming hairpins and head ornaments</a> describe festive formal sets and covering practice.</li>
      </ul>
      <h3>Cinematic interpretation</h3>
      <ul class="plain-list">
        <li><a href="https://www.jiemian.com/article/1365979.html">Jiemian interview with costume designer Liang Tingting</a> discusses muted literary-woman styling in a late-Ming screen setting. That interview is cinematic context, not historical proof.</li>
        <li>The Ink Between Seasons does not reproduce a film character and does not include production imagery.</li>
      </ul>
      <h3>Original artistic invention</h3>
      <ul class="plain-list">
        <li>The Architecture of Gold transfers covering-and-ornament construction grammar onto a fictional contemporary garment. It is not a claim that a Ming jacket used this exact construction.</li>
      </ul>
    </section>
    <section class="section" id="reference" aria-labelledby="reference-heading">
      <h2 id="reference-heading">Reference photograph and editor requirements</h2>
      <p>Use one clear adult face photo. The reference supplies intended facial identity. Hair, wardrobe, pose, and setting are intended changes.</p>
      <ul class="plain-list">
        <li>The tested source had long, dark-brown hair. Other starting hair conditions are untested.</li>
        <li>Exact face matching remains unverified.</li>
        <li>This gallery does not accept selfies. Use a separately available image editor that can take a reference photograph.</li>
        <li>Copying a prompt does not guarantee the same image. Visitor adaptations are untested.</li>
      </ul>
    </section>
    <section class="section" id="limitations" aria-labelledby="limitations-heading">
      <h2 id="limitations-heading">What these examples do not prove</h2>
      <ul class="plain-list">
        <li>One synthetic identity was used.</li>
        <li>Each work has one tested example.</li>
        <li>Historical authenticity is not established.</li>
        <li>Exact facial preservation is not guaranteed.</li>
        <li>Physical garment feasibility is not established.</li>
        <li>The external editor performs the image transformation.</li>
        <li>This page does not upload or process photographs, and it does not generate images.</li>
        <li>No exclusive copyright or guaranteed rendering performance is claimed.</li>
      </ul>
    </section>
  </main>
  <footer class="site-footer">
    <p><a href="index.html#creative">Back to the Creative Gallery</a>. The Hairstyle Salon and The Unpinned Hour remain separate published examples.</p>
  </footer>
  <script src="ming-inspirations-data.js"></script>
  <script src="ming-inspirations.js"></script>
</body>
</html>
"""


def emit_collection(out: Path, collection: dict, *, private_mode: bool) -> None:
    preview_dir = out / "assets" / "ming-inspirations" / "previews"
    prompt_dir = out / "assets" / "ming-inspirations" / "prompts"
    preview_dir.mkdir(parents=True, exist_ok=True)
    prompt_dir.mkdir(parents=True, exist_ok=True)
    for work in collection["works"]:
        preview = _repo_path(work["preview"])
        prompt = _repo_path(work["prompt_file"])
        shutil.copy2(preview, preview_dir / preview.name)
        shutil.copy2(prompt, prompt_dir / prompt.name)
    shutil.copy2(SRC / "ming-inspirations.css", out / "ming-inspirations.css")
    shutil.copy2(SRC / "ming-inspirations.js", out / "ming-inspirations.js")
    prompts, hashes = _prompt_payload(collection)
    payload = (
        "window.AIPF_MING_WORKS = "
        + json.dumps(_visitor_works(collection), ensure_ascii=False, indent=2)
        + ";\nwindow.AIPF_MING_EXACT_TESTED_PROMPTS = "
        + json.dumps(prompts, ensure_ascii=False, indent=2)
        + ";\nwindow.AIPF_MING_EXACT_TESTED_PROMPT_SHA256 = "
        + json.dumps(hashes, ensure_ascii=False, indent=2)
        + ";\n"
    )
    (out / "ming-inspirations-data.js").write_text(payload, encoding="utf-8")
    (out / "ming-inspirations.html").write_text(
        render_html(collection, private_mode=private_mode),
        encoding="utf-8",
    )
