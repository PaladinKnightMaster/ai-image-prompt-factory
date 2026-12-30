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
sys.path.insert(0, str(ROOT / "website"))
from aipf_ui import (  # noqa: E402
    SHARED_CSS,
    PROMPT_VIEWER_JS,
    aesthetic_principle,
    card_aspect_class,
    chip_html,
    display_style_label,
    humanize_token,
    prompt_viewer_html,
    short_subject,
)
from salon_release import (  # noqa: E402
    DEFAULT_SALON,
    clear_salon_outputs,
    emit_salon,
    load_salon_collection,
    salon_discovery_html,
)
from ming_inspirations_release import (  # noqa: E402
    DEFAULT_COLLECTION as DEFAULT_MING,
    clear_collection_outputs,
    discovery_html as ming_discovery_html,
    emit_collection,
    load_collection,
)

DEFAULT_OUT = ROOT / "website" / "generated"
DEFAULT_CREATIVE = ROOT / "website" / "data" / "creative_cards.public.json"
PUBLIC_STATUSES = {"publishable", "first_party", "generated_by_project"}
AUTHORIZED = "OWNER_PUBLIC_AUTHORIZED"
GROUPS = ["golden", "public", "experimental", "regression"]
GITHUB_BLOB = "https://github.com/PaladinKnightMaster/ai-image-prompt-factory/blob/main"


def gh_blob(path: str) -> str:
    return f"{GITHUB_BLOB}/{path.lstrip('/')}"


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
            img_ref = Path(img)
            if img_ref.is_absolute() or img_ref.drive or str(img).startswith(("\\\\", "/")):
                raise ValueError(f"creative card image path must be repository-relative: {card.get('id')} -> {img}")
            img_path = ROOT / img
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
        {"id": "aipf-fairytale-noir", "title": "Fairytale Noir", "kind": "portable_skill", "version": "0.1.3", "path": "skills/aipf-fairytale-noir/SKILL.md"},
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
            "quick_start": "docs/QUICK_START.md",
            "public_gallery_policy": "docs/PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md",
        },
    }


def _copy_public_images(cards: list[dict], out: Path) -> dict[str, str]:
    """Copy authorized card images into out/assets/creative/ using stable relative names."""
    mapping = {}
    dest_root = out / "assets" / "creative"
    dest_root.mkdir(parents=True, exist_ok=True)
    keep_names: set[str] = set()
    for card in cards:
        img = (card.get("image") or {}).get("path")
        if not img:
            continue
        src = ROOT / img
        if not src.exists():
            continue
        dest_name = f"{card['id']}{src.suffix.lower() or '.img'}"
        dest = dest_root / dest_name
        shutil.copy2(src, dest)
        mapping[card["id"]] = f"assets/creative/{dest_name}"
        keep_names.add(dest_name)
    # Drop stale fixtures (e.g. retired synthetic demo) from the launch asset dir.
    for stale in dest_root.iterdir():
        if stale.is_file() and stale.name not in keep_names:
            stale.unlink()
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
    return SHARED_CSS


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
    return card_aspect_class(card)


def _visitor_experience_html(card: dict) -> tuple[str, str, bool, str]:
    """Optional visitor-facing notes. Absent on ordinary public cards."""
    visitor = card.get("visitor_experience") or {}
    if not visitor:
        return "", "Prompt", False, ""
    before_bits = ['<div class="visitor-block">']
    suitability = (visitor.get("source_photo_suitability") or "").strip()
    if suitability:
        before_bits.append(
            '<div class="suitability" data-source-photo-suitability="1">'
            f"<b>Source-photo suitability.</b> {html.escape(suitability)}</div>"
        )
    for key, label in (
        ("personalize", "Personalize"),
        ("understand", "Understand"),
    ):
        text = (visitor.get(key) or "").strip()
        if text:
            before_bits.append(
                f'<p class="visitor-note"><b>{html.escape(label)}.</b> {html.escape(text)}</p>'
            )
    before_bits.append("</div>")
    after_bits = ['<div class="visitor-block">']
    remix = [str(x).strip() for x in (visitor.get("untested_remix") or []) if str(x).strip()]
    variant = (visitor.get("untested_variant_prompt") or "").strip()
    if remix or variant:
        after_bits.append('<p class="untested-label">UNTESTED VARIANT — not used to make this example image</p>')
        if remix:
            items = "".join(f"<li>{html.escape(item)}</li>" for item in remix)
            after_bits.append(f'<ul class="visitor-note">{items}</ul>')
        if variant:
            after_bits.append(
                '<p class="visitor-note">A shorter Quick Copy also exists. It is an untested editorial variant '
                "and did not produce this image.</p>"
            )
            after_bits.append(f'<pre class="visitor-note">{html.escape(variant)}</pre>')
    after_bits.append("</div>")
    heading = visitor.get("prompt_heading") or "Exact tested prompt"
    hide_engineering = bool(visitor.get("hide_engineering_on_card", True))
    return "".join(before_bits), heading, hide_engineering, "".join(after_bits)


def render_html(research, creative, caps, image_map, *, private_mode: bool, salon_discovery_block: str = "") -> str:
    creative_cards = []
    for c in creative:
        aspect = _card_aspect_class(c)
        title = c.get("title") or c["id"]
        desc = c.get("short_description") or ""
        style_label = display_style_label(c)
        principle = aesthetic_principle(c)
        subj = short_subject(c)
        img_rel = image_map.get(c["id"])
        alt = (c.get("image") or {}).get("alt") or title
        if img_rel:
            media = (
                f'<div class="media" role="button" tabindex="0" data-lightbox-src="{html.escape(img_rel)}" '
                f'data-lightbox-alt="{html.escape(alt)}" data-lightbox-cap="{html.escape(title)}">'
                f'<img src="{html.escape(img_rel)}" alt="{html.escape(alt)}" loading="lazy"></div>'
            )
        else:
            media = '<div class="media"><div class="empty">Image unavailable</div></div>'
        chip_labels = [
            style_label,
            humanize_token(c.get("medium_or_method")),
            humanize_token(c.get("historical_context")),
            humanize_token(str(c.get("aspect_ratio") or c.get("composition") or "")),
        ]
        for cat in c.get("categories") or []:
            h = humanize_token(str(cat))
            if h and h.lower() not in {x.lower() for x in chip_labels if x} and h.lower() != "new generation":
                chip_labels.append(h)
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
                f'data-style="{html.escape(style_label)}"',
                f'data-medium="{html.escape(humanize_token(c.get("medium_or_method")))}"',
                f'data-subject="{html.escape(subj or desc[:80])}"',
                f'data-era="{html.escape(humanize_token(c.get("historical_context")))}"',
                f'data-categories="{html.escape(" ".join(c.get("categories") or []))}"',
                f'data-text="{html.escape((title + " " + desc).lower())}"',
            ]
        )
        principle_html = f'<p class="meta"><b>Aesthetic principle:</b> {html.escape(principle)}</p>' if principle else ""
        subj_html = f'<p class="meta"><b>Subject:</b> {html.escape(subj)}</p>' if subj else ""
        visitor_html, prompt_heading, hide_engineering, visitor_after_html = _visitor_experience_html(c)
        eng_meta = (
            ""
            if hide_engineering
            else (
                f'<div class="meta">Correspondence: {html.escape(str(c.get("prompt_image_correspondence") or "—"))} · '
                f'Provider verification: {html.escape(str(c.get("provider_submission_verification_status") or "—"))}</div>'
            )
        )
        creative_cards.append(
            f'''<article class="card {aspect}" {data_attrs} data-card-id="{html.escape(c["id"])}">
  {media}
  <div class="body">
    <div class="eyebrow">{html.escape(c.get("output_classification") or "creative")}</div>
    <h2>{html.escape(title)}</h2>
    <p>{html.escape(desc)}</p>
    {principle_html}{subj_html}
    <div class="chips">{chip_html(chip_labels)}</div>
    {eng_meta}
    {visitor_html}
    {prompt_viewer_html(prompt_text=prompt, prompt_identity=prompt_id, heading=prompt_heading)}
    {visitor_after_html}
    <details class="tech"><summary>Recipe &amp; capabilities</summary>
      <p><b>Historical capabilities:</b> {html.escape(hist_caps)}</p>
      <p><b>Modern related (discovery only):</b> {html.escape(modern)}</p>
      <p><b>Skills:</b> {html.escape(skills)}</p>
      <p><b>Recipe:</b> {html.escape(str(recipe))}</p>
      <p><b>Compiler (historical):</b> {html.escape(str(c.get("historical_compiler_identity") or "not recorded"))}</p>
    </details>
    <details class="tech"><summary>Provenance &amp; rights</summary>
      <p><b>Summary:</b> {html.escape("; ".join(c.get("provenance_summary") or []) or "—")}</p>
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
        '<p class="banner-private"><b>Private owner preview</b> — contains records not authorized for public Pages deployment.</p>'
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
<h1>AI Image Prompt Factory</h1>
<p class="lede">AIPF is an agentic creative intelligence factory and reusable image-authoring skill. It helps turn an ordinary creative request into a coherent, research-informed image-generation prompt. Start with the <a href="#docs" data-nav="docs">Quick Start</a>, then browse authorized examples. AIPF produces a prompt; image generation happens in a separately available tool. Private corpora are never published by the default site build.</p>
</header>
<main>
<section id="creative" class="section active" aria-label="Creative Gallery">
  <h2>Creative Gallery</h2>
  <p class="meta">Image-led authorized creative cards. Historical production capabilities stay distinct from modern related discovery links.</p>
{salon_discovery_block}  <div class="toolbar">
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
  <h2>Quick Start</h2>
  <div class="panel">
    <p>Describe the picture you want in ordinary language. AIPF helps develop a usable image-generation prompt. You do not need SemanticSpec, capability taxonomies, or compiler internals to begin. Ordinary authoring understands the request, retrieves specialist knowledge only when needed, writes a coherent prompt, and checks for contradictions.</p>
    <h3>1. Keep four steps distinct</h3>
    <ul>
      <li><strong>Install the creative skill</strong> into the project you will chat in, typically that project's <code>.agents/skills/</code> directory.</li>
      <li><strong>Keep the installation project-scoped</strong> to the folder you will open in the agent host.</li>
      <li><strong>Optional:</strong> install the AIPF engine and CLI if you want structured compile. Python 3.10+ is needed only for this step.</li>
      <li><strong>Select or invoke the skill</strong> in a supported host. Prefer <code>/ai-image-prompt-factory</code>.</li>
    </ul>
    <p>An Agent Skills-compatible host is needed for skill invocation. Cursor-style project installation is the documented workflow. Other hosts are not claimed as verified. A separately available image-generation tool is needed only if you want a picture. AIPF does not generate images as part of ordinary skill use.</p>
    <h3>2. Standard creative skill installation</h3>
    <p>Python and the compiler are not required for ordinary authoring. Requires Node.js 22.20.0 or later, subject to the installer version in use. From the project you will chat in:</p>
    <pre>npx skills add PaladinKnightMaster/ai-image-prompt-factory/skills/ai-image-prompt-factory -a cursor --copy</pre>
    <p>This installs the public general creative skill only. It does not install the AIPF Python engine, compiler, specialist skills, or an offline AIPF package. Use the nested skill path above. Do not install from the repository-root shorthand <code>PaladinKnightMaster/ai-image-prompt-factory</code>, which currently selects a different development contract. A commit-pinned install and the manual copy fallback are documented in Quick Start. Manual fallback: copy <code>skills/ai-image-prompt-factory/</code> into the project as <code>.agents/skills/ai-image-prompt-factory/</code>, keeping the skill's relative <code>references/</code> files.</p>
    <h3>3. Optional engine install from current source</h3>
    <p>AIPF is not published on PyPI. <code>pip install</code> also does not register Agent Skills with a host. The engine is optional for ordinary creative authoring.</p>
    <pre>git clone https://github.com/PaladinKnightMaster/ai-image-prompt-factory.git
cd ai-image-prompt-factory
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# POSIX: source .venv/bin/activate
pip install .</pre>
    <p>If the engine is already installed, <code>aipf skills install</code> can also copy packaged skill sources into the current project. If the intended project is elsewhere, pass <code>--project-root</code>.</p>
    <p class="meta">The published <a href="https://github.com/PaladinKnightMaster/ai-image-prompt-factory/releases/tag/v3.4.0">v3.4.0 GitHub Release wheel</a> is a real artifact, but it is older than current <code>main</code>. Prefer current source for the latest skill text and authoring guidance.</p>
    <h3>4. Invoke the skill where supported</h3>
    <p>Open a fresh agent chat in the project where the skill was installed. Prefer named invocation: <code>/ai-image-prompt-factory</code>. Automatic host discovery is not verified. If the skill does not appear, select or name it explicitly.</p>
    <h3>5. Start with a simple request</h3>
    <pre>A quiet cafe corner with one ceramic cup and morning sidelight.
No historical costume, no noir styling.</pre>
    <p>Expect a provider-ready prompt. Copy it into a separately available image-generation tool. Ask for historical, photographic, pose, or material direction when you want more specialist authoring. Structured recipes and compilation are optional.</p>
    <p class="meta">These public notes are onboarding guidance, not independently tested live-agent output and not a claim of generated-image effectiveness. Full first-use text, authored demonstrations, and gallery learning notes: <a href="{html.escape(gh_blob("docs/QUICK_START.md"))}">docs/QUICK_START.md</a>.</p>
  </div>
  <div class="panel">
    <h3>Documentation</h3>
    <ul>
      <li><a href="{html.escape(gh_blob("docs/QUICK_START.md"))}">Quick Start</a></li>
      <li><a href="{html.escape(gh_blob("skills/ai-image-prompt-factory/SKILL.md"))}">General skill entry point</a> (<code>skills/ai-image-prompt-factory</code>)</li>
      <li><a href="{html.escape(gh_blob("docs/AGENT_SKILL_INSTALLATION.md"))}">Agent skill installation</a></li>
      <li><a href="{html.escape(gh_blob("docs/CREATIVE_CAPABILITY_DISCOVERY.md"))}">Creative capability discovery</a></li>
      <li><a href="{html.escape(gh_blob("docs/PUBLIC_GALLERY_AND_PROMPT_LIBRARY.md"))}">Public gallery and prompt library policy</a></li>
      <li><a href="{html.escape(gh_blob("docs/PUBLIC_CREATIVE_ASSET_LICENSING.md"))}">Public creative asset licensing notice</a></li>
      <li><a href="{html.escape(gh_blob("docs/PROMPT_RECIPE.md"))}">PromptRecipe</a> (optional structured authoring)</li>
      <li><a href="{html.escape(gh_blob("SKILL.md"))}">In-checkout runtime contract</a></li>
      <li><a href="creative_index.json">Machine-readable public creative index</a></li>
      <li><a href="cases.json">Research cases JSON</a></li>
      <li><a href="capabilities.json">Capabilities JSON</a></li>
    </ul>
    <p class="meta">Host skill discovery is not claimed by this website. Installable skills: <code>ai-image-prompt-factory</code>, <code>aipf-fairytale-noir@0.1.3</code>. GitHub Pages publishes only <code>website/generated</code>, so documentation links point at the public repository.</p>
  </div>
</section>
</main>
<footer>
  <p>AI Image Prompt Factory v{html.escape(str(caps.get("product_version") or "3.4.0"))}. Default public build fails closed for unauthorized creative records. Internal source corpora are never copied by this generator.</p>
  <p class="meta">Software/docs/recipes: MIT (<a href="{html.escape(gh_blob("LICENSE"))}">LICENSE</a>). Creative Gallery artworks: public display only — no blanket artwork reuse license. Approved prompts may be copied/adapted for image creation to the extent the owner can grant. See <a href="{html.escape(gh_blob("docs/PUBLIC_CREATIVE_ASSET_LICENSING.md"))}">public creative asset licensing</a>.</p>
</footer>
<script>{PROMPT_VIEWER_JS}</script>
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

// Prompt library derived from creative cards (full prompt via data-prompt-full)
const plist = $('prompt-list');
for (const c of cards) {{
  const title = c.querySelector('h2')?.textContent || c.dataset.cardId;
  const viewer = c.querySelector('[data-prompt-viewer]');
  const prompt = viewer ? (viewer.getAttribute('data-prompt-full') || '') : '';
  const identity = viewer?.querySelector('.chip')?.textContent || 'Prompt';
  const art = document.createElement('article');
  art.innerHTML = `<h3></h3><div class="meta">Card <code></code> · <a href="#creative">View artwork</a></div><div class="prompt-slot"></div>`;
  art.querySelector('h3').textContent = title;
  art.querySelector('code').textContent = c.dataset.cardId || '';
  const slot = art.querySelector('.prompt-slot');
  if (viewer) {{
    const clone = viewer.cloneNode(true);
    clone.querySelectorAll('[data-prompt-viewer], [data-prompt-viewer] *').forEach(() => {{}});
    delete clone.dataset.bound;
    slot.appendChild(clone);
  }} else slot.innerHTML = `<pre></pre>`;
  plist.appendChild(art);
}}
if (window.AIPFUI) {{
  document.querySelectorAll('[data-prompt-viewer]').forEach(el => {{ delete el.dataset.bound; }});
  AIPFUI.bindPromptViewers(document);
  AIPFUI.bindLightbox(document);
}}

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


def build(
    out: Path,
    creative_path: Path,
    *,
    require_authorized: bool,
    private_mode: bool,
    salon_path: Path | None = None,
    ming_path: Path | None = None,
) -> dict:
    out = out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    research = research_records()
    creative = load_creative_cards(creative_path, require_authorized=require_authorized)
    caps = capability_records()
    image_map = _copy_public_images(creative, out)
    index = public_creative_index(creative, image_map)
    salon = load_salon_collection(salon_path or DEFAULT_SALON, require_authorized=require_authorized)
    ming = load_collection(ming_path or DEFAULT_MING, require_authorized=require_authorized)
    salon_discovery_block = ""
    if salon:
        emit_salon(out, salon, private_mode=private_mode)
        salon_discovery_block += "  " + salon_discovery_html(salon) + "\n"
    else:
        clear_salon_outputs(out)
    if ming:
        emit_collection(out, ming, private_mode=private_mode)
        salon_discovery_block += "  " + ming_discovery_html(ming) + "\n"
    else:
        clear_collection_outputs(out)

    (out / "cases.json").write_text(json.dumps(research, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "capabilities.json").write_text(json.dumps(caps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "creative_cards.json").write_text(json.dumps(creative, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "creative_index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "index.html").write_text(
        render_html(
            research,
            creative,
            caps,
            image_map,
            private_mode=private_mode,
            salon_discovery_block=salon_discovery_block,
        ),
        encoding="utf-8",
    )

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
        "salon_included": bool(salon),
        "ming_inspirations_included": bool(ming),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate AIPF public website outputs")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory (default: website/generated)")
    parser.add_argument("--creative-cards", type=Path, default=DEFAULT_CREATIVE, help="Creative cards JSON")
    parser.add_argument("--salon-candidate", type=Path, default=DEFAULT_SALON, help="Hairstyle Salon candidate JSON")
    parser.add_argument("--ming-candidate", type=Path, default=DEFAULT_MING, help="Ming Inspirations candidate JSON")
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
        salon_path=args.salon_candidate,
        ming_path=args.ming_candidate,
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
