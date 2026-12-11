#!/usr/bin/env python3
"""Generate the AIPF public website (Creative Gallery + Prompt Library + Capability Explorer + Research Lab).

Fail-closed publication boundary:
  Default public builds emit only creative cards with
  publication_authorization_status == OWNER_PUBLIC_AUTHORIZED.
  Private preview mode writes to an explicit external output directory and never
  mutates website/generated unless --out points there deliberately for public builds.
"""
from __future__ import annotations

import argparse
import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "website" / "generated"
DEFAULT_CREATIVE = ROOT / "website" / "data" / "creative_cards.public.json"
PUBLIC_STATUSES = {"publishable", "first_party", "generated_by_project"}
AUTHORIZED = "OWNER_PUBLIC_AUTHORIZED"
GROUPS = ["golden", "public", "experimental", "regression"]


def _read(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _output_public(case, p: Path):
    rec = case.get("case_record", {})
    image = rec.get("output_image")
    if not image:
        return None
    status = rec.get("output_publication_status") or rec.get("redistribution_status")
    if status not in PUBLIC_STATUSES:
        return None
    target = p.parent / image
    return str(target.relative_to(ROOT)).replace("\\", "/") if target.exists() else None


def research_records():
    out = []
    for group in GROUPS:
        for p in sorted((ROOT / "cases" / group).glob("*/case.json")):
            case = _read(p)
            rec = case.get("case_record", {})
            prompt_path = p.parent / (rec.get("compiled_prompt") or "compiled_prompt.md")
            snap_path = p.parent / (rec.get("evidence_snapshot") or "evidence_snapshot.json")
            audit_path = p.parent / (rec.get("compatibility_audit") or "compatibility_audit.json")
            ev_path = p.parent / (rec.get("evaluation") or "evaluation.json") if rec.get("evaluation") else None
            snapshot = _read(snap_path) if snap_path.exists() else None
            audit = _read(audit_path) if audit_path.exists() else None
            evaluation = _read(ev_path) if ev_path and ev_path.exists() else None
            claims = [x["claim_id"] for x in (snapshot or {}).get("claims", [])]
            sources = [x.get("institution") or x.get("title") for x in (snapshot or {}).get("sources", [])]
            out.append(
                {
                    "group": group,
                    "id": case.get("id"),
                    "title": case.get("title", case.get("id")),
                    "status": case.get("status", "unknown"),
                    "request": case.get("request"),
                    "route": case.get("route"),
                    "historical": case.get("historical", {}),
                    "art": case.get("art", {}),
                    "profile": case.get("output", {}).get("profile"),
                    "aspect_ratio": case.get("output", {}).get("aspect_ratio"),
                    "references": case.get("references", []),
                    "compiled_prompt": prompt_path.read_text(encoding="utf-8") if prompt_path.exists() else None,
                    "evidence": {
                        "claim_ids": claims,
                        "source_labels": list(dict.fromkeys(x for x in sources if x)),
                        "snapshot_sha256": (snapshot or {}).get("snapshot_sha256"),
                    },
                    "compatibility_summary": (audit or {}).get("summary"),
                    "evaluation_scores": (evaluation or {}).get("scores"),
                    "revision_count": len(rec.get("revision_history", [])),
                    "model": {
                        "alias": rec.get("model_version"),
                        "snapshot": rec.get("model_snapshot"),
                        "compiler": rec.get("compiler_version"),
                        "skill": rec.get("skill_version"),
                    },
                    "output_image": _output_public(case, p),
                    "relative_case": str(p.relative_to(ROOT)).replace("\\", "/"),
                }
            )
    return out


def load_creative_cards(path: Path, *, require_authorized: bool) -> list[dict]:
    raw = _read(path) or {}
    cards = raw.get("cards") if isinstance(raw, dict) else raw
    if not isinstance(cards, list):
        raise ValueError(f"creative cards file must contain a list or cards[]: {path}")
    accepted = []
    for card in cards:
        status = card.get("publication_authorization_status")
        if require_authorized and status != AUTHORIZED:
            continue
        img = (card.get("image") or {}).get("path")
        if img:
            img_path = ROOT / img if not Path(img).is_absolute() else Path(img)
            if require_authorized and not img_path.exists():
                raise ValueError(f"authorized creative card missing image: {card.get('id')} -> {img}")
        accepted.append(card)
    return accepted


def capability_records() -> dict:
    """Build a website-facing capability index from authoritative registries (no CLI mutation)."""
    eras = _read(ROOT / "references" / "eras" / "registry.json") or {}
    styles = _read(ROOT / "references" / "styles" / "registry.json") or {}
    arts = _read(ROOT / "references" / "art-methods" / "registry.json") or {}
    transforms = _read(ROOT / "references" / "transformations" / "registry.json") or {}
    manual = _read(ROOT / "references" / "discovery" / "manual_authoring_index.json") or {}

    def pack_list(reg, key_candidates=("packs", "methods")):
        for k in key_candidates:
            if isinstance(reg.get(k), list):
                return reg[k]
        return []

    era_packs = [{"id": p.get("id"), "title": p.get("title") or p.get("id"), "family": "EraPack", "version": p.get("version")} for p in pack_list(eras)]
    style_packs = [{"id": p.get("id"), "title": p.get("title") or p.get("id"), "family": "StylePack", "version": p.get("version")} for p in pack_list(styles)]
    art_methods = [{"id": p.get("id"), "title": p.get("title") or p.get("id"), "family": "ArtMethod", "version": p.get("version")} for p in pack_list(arts, ("methods", "packs"))]
    transform_packs = [{"id": p.get("id"), "title": p.get("title") or p.get("id"), "family": "TransformationPack", "version": p.get("version")} for p in pack_list(transforms)]
    manual_resources = []
    for r in manual.get("resources") or []:
        manual_resources.append(
            {
                "id": r.get("id"),
                "title": r.get("title") or r.get("id"),
                "classification": r.get("classification"),
                "path": r.get("path"),
            }
        )
    skills = [
        {"id": "ai-image-prompt-factory", "title": "AI Image Prompt Factory", "kind": "root_skill", "path": "skills/ai-image-prompt-factory/SKILL.md"},
        {"id": "aipf-fairytale-noir", "title": "Fairytale Noir", "kind": "portable_skill", "version": "0.1.2", "path": "skills/aipf-fairytale-noir/SKILL.md"},
    ]
    native = era_packs + style_packs + art_methods + transform_packs
    return {
        "product_version": "3.4.0",
        "compiler_default": "3.2.0",
        "compiler_stylepack_route": "3.7.0",
        "counts": {
            "EraPack": len(era_packs),
            "StylePack": len(style_packs),
            "ArtMethod": len(art_methods),
            "TransformationPack": len(transform_packs),
            "native_runtime": len(native),
            "manual_index": len(manual_resources),
            "skills": len(skills),
            "discovery_entries": len(native) + len(manual_resources),
        },
        "native": native,
        "manual_authoring": manual_resources,
        "skills": skills,
        "docs": {
            "discovery": "docs/CREATIVE_CAPABILITY_DISCOVERY.md",
            "quick_start": "SKILL.md",
            "public_gallery_policy": "docs/PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md",
        },
    }


def _copy_public_images(cards: list[dict], out: Path) -> dict[str, str]:
    """Copy authorized card images into out/assets/creative/ using stable relative names."""
    mapping = {}
    dest_root = out / "assets" / "creative"
    dest_root.mkdir(parents=True, exist_ok=True)
    for card in cards:
        img = (card.get("image") or {}).get("path")
        if not img:
            continue
        src = Path(img) if Path(img).is_absolute() else ROOT / img
        if not src.exists():
            continue
        dest_name = f"{card['id']}{src.suffix.lower() or '.img'}"
        dest = dest_root / dest_name
        shutil.copy2(src, dest)
        mapping[card["id"]] = f"assets/creative/{dest_name}"
    return mapping


def public_creative_index(cards: list[dict], image_map: dict[str, str]) -> dict:
    entries = []
    for c in cards:
        prompt = c.get("approved_prompt") or {}
        entries.append(
            {
                "id": c["id"],
                "title": c.get("title"),
                "categories": c.get("categories") or [],
                "artistic_style": c.get("artistic_style"),
                "medium_or_method": c.get("medium_or_method"),
                "subject": c.get("subject"),
                "historical_context": c.get("historical_context"),
                "image": image_map.get(c["id"]),
                "prompt_identity": prompt.get("identity"),
                "has_approved_prompt": bool(prompt.get("text")),
                "recipe_reference": c.get("recipe_reference"),
                "historically_selected_capabilities": c.get("historically_selected_capabilities") or [],
                "modern_related_capabilities": c.get("modern_related_capabilities") or [],
                "related_skills": c.get("related_skills") or [],
                "prompt_image_correspondence": c.get("prompt_image_correspondence"),
                "provider_submission_verification_status": c.get("provider_submission_verification_status"),
                "rights_and_reuse": c.get("rights_and_reuse"),
                "publication_authorization_status": c.get("publication_authorization_status"),
                "output_classification": c.get("output_classification"),
            }
        )
    return {
        "version": "1.0.0",
        "product_version": "3.4.0",
        "kind": "aipf_public_creative_index",
        "cards": entries,
    }


def _css() -> str:
    return """
:root{--bg:#f3efe7;--ink:#1c232b;--muted:#5c6570;--card:#fffdf8;--line:#d9d0c3;--accent:#6a4e35;--accent2:#2f4a5f}
*{box-sizing:border-box}body{margin:0;background:linear-gradient(180deg,#efe8dc,#f7f4ee 28%,#f3efe7);color:var(--ink);font:16px/1.55 Georgia,"Times New Roman",serif}
a{color:var(--accent2)}header,main,footer{max-width:1180px;margin:auto;padding:28px 22px}
.topnav{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:18px}
.topnav a{text-decoration:none;border:1px solid var(--line);background:var(--card);padding:8px 12px;border-radius:999px;font:13px/1.2 system-ui,Segoe UI,sans-serif;color:var(--ink)}
.topnav a.active{background:var(--ink);color:#fff;border-color:var(--ink)}
.eyebrow{text-transform:uppercase;letter-spacing:.08em;font:12px/1.2 system-ui,Segoe UI,sans-serif;color:var(--muted)}
h1{font-size:clamp(34px,6vw,64px);letter-spacing:-.03em;line-height:1.02;margin:.2em 0}
.lede{max-width:46rem;color:var(--muted);font-size:18px}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 8px}
input[type=search],select,button{font:14px/1.2 system-ui,Segoe UI,sans-serif;padding:9px 12px;border:1px solid var(--line);border-radius:10px;background:#fff;max-width:100%;min-width:0}
.toolbar input[type=search],.toolbar select{flex:1 1 160px;width:100%}
button{cursor:pointer;background:var(--ink);color:#fff;border-color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px;margin-top:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;box-shadow:0 10px 28px rgba(40,30,20,.05);display:flex;flex-direction:column}
.card .media{background:#e8e1d5;aspect-ratio:4/5;display:flex;align-items:center;justify-content:center}
.card img{width:100%;height:100%;object-fit:cover;display:block}
.card.landscape .media{aspect-ratio:16/9}.card.square .media{aspect-ratio:1/1}.card.portrait23 .media{aspect-ratio:2/3}
.card .body{padding:16px 18px 18px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h2{font-size:22px;line-height:1.2;margin:0}
.meta{color:var(--muted);font:12px/1.4 system-ui,Segoe UI,sans-serif}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chips span{border:1px solid var(--line);border-radius:999px;padding:3px 8px;font:11px/1.2 system-ui,Segoe UI,sans-serif;color:var(--accent)}
details{margin-top:6px}summary{cursor:pointer;font-weight:650}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:12.5px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;background:#f4f0e8;padding:12px;border-radius:10px;max-height:320px;overflow:auto}
code,.meta{overflow-wrap:anywhere;word-break:break-word}
.copyrow{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.empty{border:1px dashed var(--line);border-radius:14px;padding:22px;color:var(--muted);background:rgba(255,255,255,.45)}
.section{display:none}.section.active{display:block}
.panel{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;margin-top:14px}
.list{display:grid;gap:10px}.list article{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#fff}
footer{color:var(--muted);font:13px/1.45 system-ui,Segoe UI,sans-serif}
:focus-visible{outline:3px solid #1d4f91;outline-offset:2px}
a:focus:not(:focus-visible),button:focus:not(:focus-visible),input:focus:not(:focus-visible),select:focus:not(:focus-visible),summary:focus:not(:focus-visible){outline:none}
@media (max-width:640px){header,main,footer{padding:20px 14px}.card h2{font-size:20px}}
"""


def _nav(active: str) -> str:
    items = [
        ("creative", "Creative Gallery"),
        ("prompts", "Prompt Library"),
        ("capabilities", "Capability Explorer"),
        ("research", "Research Lab"),
        ("docs", "Docs / Quick Start"),
    ]
    links = []
    for key, label in items:
        cls = "active" if key == active else ""
        links.append(f'<a class="{cls}" href="#{key}" data-nav="{key}">{html.escape(label)}</a>')
    return '<nav class="topnav" aria-label="Primary">' + "".join(links) + "</nav>"


def _card_aspect_class(card: dict) -> str:
    """Map recorded aspect / id hints to CSS frame classes."""
    raw = str(card.get("aspect_ratio") or "").strip().lower().replace(" ", "")
    cid = str(card.get("id") or "").lower()
    hints = f"{raw} {cid}"
    if any(x in hints for x in ("16:9", "16x9", "landscape")):
        return "landscape"
    if any(x in hints for x in ("1:1", "1x1", "square")):
        return "square"
    if any(x in hints for x in ("2:3", "2x3")):
        return "portrait23"
    if any(x in hints for x in ("3:2", "3x2")):
        return "landscape"
    if any(x in hints for x in ("9:16", "9x16")):
        return "portrait23"
    # default vertical gallery frame
    return "portrait"


def render_html(research, creative, caps, image_map, *, private_mode: bool) -> str:
    creative_cards = []
    for c in creative:
        aspect = _card_aspect_class(c)
        title = c.get("title") or c["id"]
        desc = c.get("short_description") or ""
        img_rel = image_map.get(c["id"])
        media = (
            f'<img src="{html.escape(img_rel)}" alt="{html.escape((c.get("image") or {}).get("alt") or title)}">'
            if img_rel
            else '<div class="empty">Image unavailable</div>'
        )
        cats = "".join(f"<span>{html.escape(str(x))}</span>" for x in (c.get("categories") or []))
        prompt = (c.get("approved_prompt") or {}).get("text") or ""
        prompt_id = (c.get("approved_prompt") or {}).get("identity") or "UNSPECIFIED"
        hist_caps = ", ".join(
            f'{x.get("family")}:{x.get("id")}' for x in (c.get("historically_selected_capabilities") or [])
        ) or "none recorded"
        modern = ", ".join(
            f'{x.get("family")}:{x.get("id")}' for x in (c.get("modern_related_capabilities") or [])
        ) or "none"
        skills = ", ".join(x.get("id") for x in (c.get("related_skills") or [])) or "none"
        recipe = c.get("recipe_reference") or "none"
        data_attrs = " ".join(
            [
                f'data-style="{html.escape(str(c.get("artistic_style") or ""))}"',
                f'data-medium="{html.escape(str(c.get("medium_or_method") or ""))}"',
                f'data-subject="{html.escape(str(c.get("subject") or ""))}"',
                f'data-era="{html.escape(str(c.get("historical_context") or ""))}"',
                f'data-categories="{html.escape(" ".join(c.get("categories") or []))}"',
                f'data-text="{html.escape((title + " " + desc).lower())}"',
            ]
        )
        creative_cards.append(
            f'''<article class="card {aspect}" {data_attrs} data-card-id="{html.escape(c["id"])}">
  <div class="media">{media}</div>
  <div class="body">
    <div class="eyebrow">{html.escape(c.get("output_classification") or "creative")}</div>
    <h2>{html.escape(title)}</h2>
    <p>{html.escape(desc)}</p>
    <div class="chips">{cats}<span>{html.escape(str(c.get("medium_or_method") or ""))}</span></div>
    <div class="meta">Correspondence: {html.escape(str(c.get("prompt_image_correspondence") or "—"))} · Provider verification: {html.escape(str(c.get("provider_submission_verification_status") or "—"))}</div>
    <div class="copyrow"><button type="button" data-copy="{html.escape(prompt)}">Copy prompt</button><span class="meta">{html.escape(prompt_id)}</span></div>
    <details><summary>Prompt</summary><pre>{html.escape(prompt)}</pre></details>
    <details><summary>Provenance</summary>
      <p><b>Historical capabilities:</b> {html.escape(hist_caps)}</p>
      <p><b>Modern related (discovery only):</b> {html.escape(modern)}</p>
      <p><b>Skills:</b> {html.escape(skills)}</p>
      <p><b>Recipe:</b> {html.escape(str(recipe))}</p>
      <p><b>Compiler (historical):</b> {html.escape(str(c.get("historical_compiler_identity") or "not recorded"))}</p>
      <p><b>Rights:</b> {html.escape(str(c.get("rights_and_reuse") or "—"))}</p>
      <p><b>Limitations:</b> {html.escape("; ".join(c.get("known_limitations") or []) or "—")}</p>
    </details>
  </div>
</article>'''
        )

    research_cards = []
    for c in research:
        packs = ", ".join(c["historical"].get("packs", [])) or "none"
        method = c["art"].get("method") or "living / non-artifact"
        form = c["art"].get("artifact_form") or "—"
        strict = c["historical"].get("strictness") or "—"
        prompt = (c["compiled_prompt"] or "Not compiled yet").replace("# Compiled Prompt", "").strip()
        claims = ", ".join(c["evidence"]["claim_ids"]) or "none selected"
        sources = ", ".join(c["evidence"]["source_labels"]) or "none selected"
        cs = c["compatibility_summary"] or {}
        score = c["evaluation_scores"] or {}
        image = (
            f'<img src="../../{html.escape(c["output_image"])}" alt="{html.escape(c["title"])}">'
            if c["output_image"]
            else '<div class="empty">No publishable output image attached</div>'
        )
        research_cards.append(
            f'''<article class="card case" data-group="{html.escape(c["group"])}" data-era="{html.escape(" ".join(c["historical"].get("packs", [])))}" data-method="{html.escape(method)}">
  <div class="body">
    <div class="eyebrow">{html.escape(c["group"])} · {html.escape(c["route"])}</div>
    <h2>{html.escape(c["title"])}</h2>
    <div class="media" style="aspect-ratio:auto;min-height:120px">{image}</div>
    <p class="request">“{html.escape(c["request"])}”</p>
    <div class="chips"><span>{html.escape(packs)}</span><span>{html.escape(strict)}</span><span>{html.escape(method)}</span><span>{html.escape(form)}</span><span>{html.escape(c["aspect_ratio"] or "")}</span></div>
    <details><summary>Compiled prompt</summary><pre>{html.escape(prompt)}</pre></details>
    <details><summary>Evidence &amp; audit</summary><p><b>Claims:</b> {html.escape(claims)}</p><p><b>Sources:</b> {html.escape(sources)}</p><p><b>Compatibility:</b> {html.escape(json.dumps(cs, ensure_ascii=False))}</p></details>
    <div class="meta">Model: {html.escape(str(c["model"].get("snapshot") or c["model"].get("alias") or "not generated"))} · Evaluation: {html.escape(json.dumps(score, ensure_ascii=False) if score else "not run")} · Revisions: {c["revision_count"]}<br>Spec: <code>{html.escape(c["relative_case"])}</code></div>
  </div>
</article>'''
        )

    cap_native = "".join(
        f'<article><div class="eyebrow">{html.escape(x["family"])}</div><h3 style="margin:4px 0">{html.escape(str(x.get("title") or x.get("id")))}</h3><div class="meta"><code>{html.escape(str(x.get("id")))}</code> · v{html.escape(str(x.get("version") or "—"))}</div></article>'
        for x in caps.get("native") or []
    )
    cap_manual = "".join(
        f'<article><div class="eyebrow">{html.escape(str(x.get("classification") or "manual"))}</div><h3 style="margin:4px 0">{html.escape(str(x.get("title") or x.get("id")))}</h3><div class="meta"><code>{html.escape(str(x.get("id")))}</code></div></article>'
        for x in caps.get("manual_authoring") or []
    )
    cap_skills = "".join(
        f'<article><div class="eyebrow">{html.escape(str(x.get("kind") or "skill"))}</div><h3 style="margin:4px 0">{html.escape(str(x.get("title") or x.get("id")))}</h3><div class="meta"><code>{html.escape(str(x.get("id")))}</code>{(" · v" + html.escape(str(x.get("version")))) if x.get("version") else ""}</div></article>'
        for x in caps.get("skills") or []
    )

    mode_banner = (
        '<p class="panel" style="border-color:#a15c38;background:#fff6ef"><b>Private owner preview</b> — contains records not authorized for public Pages deployment.</p>'
        if private_mode
        else ""
    )
    creative_empty = (
        '<div class="empty" id="creative-empty" hidden>No creative cards match the current filters.</div>'
        if creative
        else '<div class="empty">No owner-authorized public creative cards yet. Research Lab remains available.</div>'
    )

    counts = caps.get("counts") or {}
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Image Prompt Factory {html.escape(str(caps.get("product_version") or "3.4.0"))}</title>
<style>{_css()}</style></head><body>
<header>
{_nav("creative")}
{mode_banner}
<div class="eyebrow">Public creative product · AIPF v{html.escape(str(caps.get("product_version") or "3.4.0"))}</div>
<h1>Creative Factory Gallery</h1>
<p class="lede">Browse authorized creative examples, copy approved prompts, discover capabilities and skills, and keep the research benchmark lab intact. Private corpora are never published by the default site build.</p>
</header>
<main>
<section id="creative" class="section active" aria-label="Creative Gallery">
  <h2>Creative Gallery</h2>
  <p class="meta">Image-led authorized creative cards. Historical production capabilities stay distinct from modern related discovery links.</p>
  <div class="toolbar">
    <input type="search" id="q" placeholder="Search titles and descriptions" aria-label="Search creative cards">
    <select id="f-style" aria-label="Filter style"><option value="">All styles</option></select>
    <select id="f-medium" aria-label="Filter medium"><option value="">All media</option></select>
    <select id="f-cat" aria-label="Filter category"><option value="">All categories</option></select>
    <button type="button" id="reset-filters">Reset</button>
  </div>
  <div class="grid" id="creative-grid">{''.join(creative_cards)}</div>
  {creative_empty}
</section>

<section id="prompts" class="section" aria-label="Prompt Library">
  <h2>Prompt Library</h2>
  <p class="meta">Approved prompts from authorized cards. Copy text locally; recipe links are repository-relative references.</p>
  <div class="list" id="prompt-list"></div>
</section>

<section id="capabilities" class="section" aria-label="Capability Explorer">
  <h2>Capability Explorer</h2>
  <p class="meta">Authoritative registry summary — EraPacks {counts.get("EraPack")}, StylePacks {counts.get("StylePack")}, ArtMethods {counts.get("ArtMethod")}, TransformationPacks {counts.get("TransformationPack")}, native {counts.get("native_runtime")}, discovery entries {counts.get("discovery_entries")}. Compilers: default {html.escape(str(caps.get("compiler_default")))}; StylePack route {html.escape(str(caps.get("compiler_stylepack_route")))}.</p>
  <div class="panel"><h3>Native runtime</h3><div class="list">{cap_native}</div></div>
  <div class="panel"><h3>Manual / shared authoring</h3><div class="list">{cap_manual}</div></div>
  <div class="panel"><h3>Installable skills</h3><div class="list">{cap_skills}</div></div>
</section>

<section id="research" class="section" aria-label="Research Lab">
  <h2>Research Lab</h2>
  <p class="meta">Preserved scientific / engineering / benchmark cases from project case records. Not creative-gallery admissions.</p>
  <div class="toolbar">
    <select id="r-group"><option value="">All groups</option>{''.join(f'<option>{g}</option>' for g in GROUPS)}</select>
    <select id="r-era"><option value="">All eras/overlays</option>{''.join(f'<option>{html.escape(x)}</option>' for x in sorted({p for c in research for p in c["historical"].get("packs", [])}))}</select>
    <select id="r-method"><option value="">All art methods</option>{''.join(f'<option>{html.escape(x)}</option>' for x in sorted({c["art"].get("method") for c in research if c["art"].get("method")}))}</select>
  </div>
  <div class="grid">{''.join(research_cards)}</div>
</section>

<section id="docs" class="section" aria-label="Documentation">
  <h2>Documentation and Quick Start</h2>
  <div class="panel">
    <ul>
      <li><a href="../SKILL.md">Root skill / quick start</a> (<code>skills/ai-image-prompt-factory</code> in repository)</li>
      <li><a href="../docs/CREATIVE_CAPABILITY_DISCOVERY.md">Creative capability discovery</a></li>
      <li><a href="../docs/PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md">Public gallery and prompt library policy</a></li>
      <li><a href="../docs/PROMPT_RECIPE.md">PromptRecipe</a></li>
      <li><a href="creative_index.json">Machine-readable public creative index</a></li>
      <li><a href="cases.json">Research cases JSON</a></li>
      <li><a href="capabilities.json">Capabilities JSON</a></li>
    </ul>
    <p class="meta">Host skill discovery is not claimed by this website. Installable skills: <code>ai-image-prompt-factory</code>, <code>aipf-fairytale-noir@0.1.2</code>.</p>
  </div>
</section>
</main>
<footer>
  <p>AI Image Prompt Factory v{html.escape(str(caps.get("product_version") or "3.4.0"))}. Default public build fails closed for unauthorized creative records. Internal source corpora are never copied by this generator.</p>
</footer>
<script>
const $ = (id) => document.getElementById(id);
const sections = [...document.querySelectorAll('.section')];
const nav = [...document.querySelectorAll('[data-nav]')];
function show(key){{
  sections.forEach(s => s.classList.toggle('active', s.id === key));
  nav.forEach(a => a.classList.toggle('active', a.dataset.nav === key));
}}
nav.forEach(a => a.addEventListener('click', (e) => {{ e.preventDefault(); show(a.dataset.nav); history.replaceState(null,'','#'+a.dataset.nav); }}));
if (location.hash) show(location.hash.slice(1));

function fillSelect(sel, values){{
  const cur = sel.value;
  for (const v of [...values].sort()) {{
    const o = document.createElement('option'); o.value = v; o.textContent = v; sel.appendChild(o);
  }}
  sel.value = cur;
}}
const cards = [...document.querySelectorAll('#creative-grid .card')];
fillSelect($('f-style'), new Set(cards.map(c => c.dataset.style).filter(Boolean)));
fillSelect($('f-medium'), new Set(cards.map(c => c.dataset.medium).filter(Boolean)));
fillSelect($('f-cat'), new Set(cards.flatMap(c => (c.dataset.categories||'').split(/\\s+/)).filter(Boolean)));
function applyCreativeFilters(){{
  const q = ($('q').value || '').trim().toLowerCase();
  const st = $('f-style').value, md = $('f-medium').value, cat = $('f-cat').value;
  let shown = 0;
  for (const c of cards) {{
    const ok = (!q || (c.dataset.text||'').includes(q))
      && (!st || c.dataset.style === st)
      && (!md || c.dataset.medium === md)
      && (!cat || (c.dataset.categories||'').split(/\\s+/).includes(cat));
    c.style.display = ok ? '' : 'none';
    if (ok) shown += 1;
  }}
  const empty = $('creative-empty'); if (empty) empty.hidden = shown !== 0 || cards.length === 0;
}}
['q','f-style','f-medium','f-cat'].forEach(id => $(id).addEventListener('input', applyCreativeFilters));
$('reset-filters').addEventListener('click', () => {{ $('q').value=''; $('f-style').value=''; $('f-medium').value=''; $('f-cat').value=''; applyCreativeFilters(); }});

// Prompt library derived from creative cards
const plist = $('prompt-list');
for (const c of cards) {{
  const title = c.querySelector('h2')?.textContent || c.dataset.cardId;
  const pre = c.querySelector('details pre');
  const prompt = pre ? pre.textContent : '';
  const art = document.createElement('article');
  art.innerHTML = `<h3>${{title}}</h3><div class="meta">Card <code>${{c.dataset.cardId}}</code></div><div class="copyrow"><button type="button" data-copy="">Copy prompt</button><a href="#creative">View artwork</a></div><pre></pre>`;
  art.querySelector('pre').textContent = prompt;
  art.querySelector('button').dataset.copy = prompt;
  plist.appendChild(art);
}}

async function copyText(text) {{
  if (navigator.clipboard && window.isSecureContext) {{
    try {{ await navigator.clipboard.writeText(text); return true; }} catch {{}}
  }}
  const ta = document.createElement('textarea');
  ta.value = text;
  ta.setAttribute('readonly', '');
  ta.style.position = 'fixed';
  ta.style.left = '-9999px';
  document.body.appendChild(ta);
  ta.select();
  let ok = false;
  try {{ ok = document.execCommand('copy'); }} catch {{ ok = false; }}
  ta.remove();
  return ok;
}}
document.body.addEventListener('click', async (e) => {{
  const btn = e.target.closest('[data-copy]');
  if (!btn) return;
  const text = btn.getAttribute('data-copy') || '';
  const ok = await copyText(text);
  btn.textContent = ok ? 'Copied' : 'Copy failed';
  setTimeout(() => btn.textContent = 'Copy prompt', 1200);
}});

for (const id of ['r-group','r-era','r-method']) {{
  $(id).addEventListener('change', () => {{
    const g=$('r-group').value, e=$('r-era').value, m=$('r-method').value;
    for (const c of document.querySelectorAll('#research .case')) {{
      c.style.display = (!g||c.dataset.group===g)&&(!e||c.dataset.era.split(' ').includes(e))&&(!m||c.dataset.method===m) ? '' : 'none';
    }}
  }});
}}
</script>
</body></html>
"""


def build(out: Path, creative_path: Path, *, require_authorized: bool, private_mode: bool) -> dict:
    out = out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    research = research_records()
    creative = load_creative_cards(creative_path, require_authorized=require_authorized)
    caps = capability_records()
    image_map = _copy_public_images(creative, out)
    index = public_creative_index(creative, image_map)

    (out / "cases.json").write_text(json.dumps(research, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "capabilities.json").write_text(json.dumps(caps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "creative_cards.json").write_text(json.dumps(creative, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "creative_index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "index.html").write_text(render_html(research, creative, caps, image_map, private_mode=private_mode), encoding="utf-8")

    # Boundary self-check for default public outputs
    blob = "\n".join(
        [
            (out / "index.html").read_text(encoding="utf-8"),
            (out / "creative_index.json").read_text(encoding="utf-8"),
            (out / "creative_cards.json").read_text(encoding="utf-8"),
        ]
    )
    if require_authorized and ("CONFIDENTIAL PROBE" in blob or "unapproved-private-probe-01" in blob):
        raise RuntimeError("publication boundary violated: unauthorized probe leaked into public outputs")

    return {
        "out": str(out),
        "research_cases": len(research),
        "creative_cards": len(creative),
        "publishable_research_images": sum(bool(x["output_image"]) for x in research),
        "capabilities": caps["counts"],
        "private_mode": private_mode,
        "require_authorized": require_authorized,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate AIPF public website outputs")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory (default: website/generated)")
    parser.add_argument("--creative-cards", type=Path, default=DEFAULT_CREATIVE, help="Creative cards JSON")
    parser.add_argument(
        "--include-unauthorized",
        action="store_true",
        help="Include cards lacking OWNER_PUBLIC_AUTHORIZED (private preview only)",
    )
    parser.add_argument(
        "--private-mode",
        action="store_true",
        help="Mark HTML as private owner preview; pair with external --out",
    )
    args = parser.parse_args(argv)

    require_authorized = not args.include_unauthorized
    if args.private_mode and require_authorized is False:
        # ok
        pass
    if args.include_unauthorized and args.out.resolve() == DEFAULT_OUT.resolve():
        raise SystemExit("Refusing to write unauthorized creative cards into website/generated. Use an external --out.")

    summary = build(
        args.out,
        args.creative_cards,
        require_authorized=require_authorized,
        private_mode=args.private_mode or args.include_unauthorized,
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
