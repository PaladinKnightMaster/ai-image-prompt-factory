"""Shared public-safe gallery UI snippets (static architecture; no framework).

Patterns adapted from the private CR Gallery presentation (chips, contain frames,
prompt header + Copy) without importing private data or absolute paths.
"""
from __future__ import annotations

import html
import re

GENERIC_STYLE_LABELS = {
    "",
    "unspecified",
    "creative research original",
    "n/a",
    "none",
}


def humanize_token(value: str | None) -> str:
    raw = (value or "").strip()
    if not raw:
        return ""
    if "_" in raw or raw.islower():
        return raw.replace("_", " ").strip()
    return raw


def display_style_label(card: dict) -> str:
    """Prefer concrete style/medium/era over generic research placeholders."""
    style = (card.get("artistic_style") or "").strip()
    if style and style.lower() not in GENERIC_STYLE_LABELS and len(style) <= 48 and not style.isupper():
        return humanize_token(style)
    medium = humanize_token(card.get("medium_or_method"))
    era = humanize_token(card.get("historical_context"))
    cats = [humanize_token(x) for x in (card.get("categories") or []) if str(x).lower() not in {"new_generation"}]
    parts = [p for p in [era, medium] if p and p.lower() not in GENERIC_STYLE_LABELS]
    if not parts and cats:
        # Prefer art-method-like category tokens
        for c in cats:
            if c and c.lower() not in {"scroll", "bust", "relief", "book page", "book_page"}:
                parts.append(c)
                break
    if parts:
        return " · ".join(dict.fromkeys(parts))
    if style and style.lower() not in GENERIC_STYLE_LABELS:
        # Long aesthetic principle — shorten for chip
        return (style[:42] + "…") if len(style) > 44 else style
    return "Unclassified style"


def aesthetic_principle(card: dict) -> str:
    style = (card.get("artistic_style") or "").strip()
    if style and (style.isupper() or len(style) > 48) and style.lower() not in GENERIC_STYLE_LABELS:
        return style
    return ""


def short_subject(card: dict) -> str:
    """Avoid duplicating the short_description as subject."""
    subj = (card.get("subject") or "").strip()
    desc = (card.get("short_description") or "").strip()
    if not subj:
        return ""
    if desc and (subj == desc or subj.startswith(desc[:60]) or desc.startswith(subj[:60])):
        return ""
    if len(subj) > 160:
        return subj[:157].rstrip() + "…"
    return subj


def chip_html(labels: list[str]) -> str:
    bits = []
    for lab in labels:
        lab = (lab or "").strip()
        if not lab:
            continue
        bits.append(f'<span class="chip">{html.escape(lab)}</span>')
    return "".join(bits)


def card_aspect_class(card: dict) -> str:
    raw = str(card.get("aspect_ratio") or card.get("composition") or "").strip().lower().replace(" ", "")
    cid = str(card.get("id") or "").lower()
    hints = f"{raw} {cid}"
    if any(x in hints for x in ("16:9", "16x9", "landscape", "3:2", "3x2")):
        return "landscape"
    if any(x in hints for x in ("1:1", "1x1", "square")):
        return "square"
    if any(x in hints for x in ("2:3", "2x3", "9:16", "9x16")):
        return "portrait23"
    if "contain" in hints:
        # Prefer contain presentation; default portrait frame with contain fit
        return "portrait contain"
    return "portrait"


def media_object_fit(aspect_class: str) -> str:
    if "landscape" in aspect_class or "square" in aspect_class or "contain" in aspect_class or "portrait23" in aspect_class:
        return "contain"
    return "cover"


PROMPT_VIEWER_JS = r"""
(function (global) {
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).then(function () { return true; }).catch(function () {
        return legacyCopy(text);
      });
    }
    return Promise.resolve(legacyCopy(text));
  }
  function legacyCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.left = '-9999px';
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    ta.remove();
    return ok;
  }
  function selectForManual(el) {
    if (!el) return;
    var range = document.createRange();
    range.selectNodeContents(el);
    var sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
  }
  function bindPromptViewers(root) {
    root = root || document;
    root.querySelectorAll('[data-prompt-viewer]').forEach(function (panel) {
      if (panel.dataset.bound === '1') return;
      panel.dataset.bound = '1';
      var btn = panel.querySelector('[data-copy-prompt]');
      var pre = panel.querySelector('[data-prompt-text]');
      var status = panel.querySelector('[data-copy-status]');
      var expand = panel.querySelector('[data-prompt-expand]');
      var frame = panel.querySelector('[data-prompt-frame]');
      var count = panel.querySelector('[data-prompt-count]');
      var full = panel.getAttribute('data-prompt-full') || (pre ? pre.textContent : '');
      if (pre && !pre.textContent && full) pre.textContent = full;
      if (count) {
        var t = full || (pre ? pre.textContent : '') || '';
        var words = t.trim() ? t.trim().split(/\s+/).length : 0;
        count.textContent = words + ' words · ' + t.length + ' chars';
      }
      if (btn) {
        btn.addEventListener('click', function () {
          var text = panel.getAttribute('data-prompt-full') || (pre ? pre.textContent : '') || '';
          copyText(text).then(function (ok) {
            if (ok) {
              btn.dataset.state = 'ok';
              btn.textContent = 'Copied';
              if (status) status.textContent = 'Copied to clipboard';
              setTimeout(function () {
                btn.dataset.state = 'idle';
                btn.textContent = 'Copy prompt';
                if (status) status.textContent = '';
              }, 1400);
            } else {
              btn.dataset.state = 'fail';
              btn.textContent = 'Copy failed — select text';
              if (status) status.textContent = 'Clipboard unavailable. Prompt text is selected for manual copy (Ctrl/Cmd+C).';
              selectForManual(pre);
            }
          });
        });
      }
      if (expand && frame) {
        expand.addEventListener('click', function () {
          var open = frame.classList.toggle('is-expanded');
          expand.textContent = open ? 'Collapse' : 'Expand';
          expand.setAttribute('aria-expanded', open ? 'true' : 'false');
        });
      }
    });
  }
  function bindLightbox(root) {
    root = root || document;
    var lb = document.getElementById('aipf-lightbox');
    if (!lb) {
      lb = document.createElement('div');
      lb.id = 'aipf-lightbox';
      lb.className = 'aipf-lightbox';
      lb.hidden = true;
      lb.innerHTML = '<button type="button" class="aipf-lightbox-close" aria-label="Close image viewer">Close</button><img alt=""><p class="aipf-lightbox-cap"></p>';
      document.body.appendChild(lb);
      lb.querySelector('.aipf-lightbox-close').addEventListener('click', close);
      lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
      document.addEventListener('keydown', function (e) {
        if (lb.hidden) return;
        if (e.key === 'Escape') close();
      });
    }
    function open(src, alt, cap) {
      var img = lb.querySelector('img');
      img.src = src;
      img.alt = alt || '';
      lb.querySelector('.aipf-lightbox-cap').textContent = cap || alt || '';
      lb.hidden = false;
      lb.querySelector('.aipf-lightbox-close').focus();
    }
    function close() { lb.hidden = true; }
    root.querySelectorAll('[data-lightbox-src]').forEach(function (el) {
      if (el.dataset.lbBound === '1') return;
      el.dataset.lbBound = '1';
      el.addEventListener('click', function () {
        open(el.getAttribute('data-lightbox-src'), el.getAttribute('data-lightbox-alt') || '', el.getAttribute('data-lightbox-cap') || '');
      });
      el.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          open(el.getAttribute('data-lightbox-src'), el.getAttribute('data-lightbox-alt') || '', el.getAttribute('data-lightbox-cap') || '');
        }
      });
    });
  }
  global.AIPFUI = { copyText: copyText, bindPromptViewers: bindPromptViewers, bindLightbox: bindLightbox };
  document.addEventListener('DOMContentLoaded', function () {
    bindPromptViewers(document);
    bindLightbox(document);
  });
})(window);
"""


def prompt_viewer_html(*, prompt_text: str, prompt_identity: str, heading: str = "Prompt") -> str:
    """Accessible prompt panel with visible Copy adjacent to heading."""
    esc_attr = html.escape(prompt_text, quote=True)
    label = html.escape(prompt_identity or "UNSPECIFIED")
    human = {
        "HISTORICAL_SOURCE_PROMPT": "Historical source prompt",
        "ADAPTED_PROMPT_CANDIDATE": "Adapted prompt candidate",
        "SYNTHETIC_PUBLIC_FIXTURE": "Synthetic demonstration prompt",
        "EXACT_TESTED_PROMPT": "Exact tested prompt",
    }.get(prompt_identity or "", label)
    words = len(prompt_text.split()) if prompt_text.strip() else 0
    return f"""
<div class="prompt-viewer" data-prompt-viewer data-prompt-full="{esc_attr}">
  <div class="prompt-header">
    <h3 class="prompt-heading">{html.escape(heading)}</h3>
    <div class="prompt-actions">
      <button type="button" class="btn-secondary" data-copy-prompt data-state="idle">Copy prompt</button>
      <button type="button" class="btn-ghost" data-prompt-expand aria-expanded="false">Expand</button>
    </div>
  </div>
  <div class="prompt-meta"><span class="chip">{html.escape(human)}</span><span class="meta" data-prompt-count>{words} words · {len(prompt_text)} chars</span></div>
  <p class="copy-status meta" data-copy-status role="status" aria-live="polite"></p>
  <div class="prompt-frame" data-prompt-frame><pre data-prompt-text tabindex="0">{html.escape(prompt_text)}</pre></div>
</div>
"""


SHARED_CSS = """
:root{
  --bg:#f5f6f8;--ink:#14171c;--muted:#5a6472;--card:#ffffff;--line:#d5dae2;
  --accent:#1b5f5a;--accent-soft:#eef5f4;--chip-border:#b7d0cd;--warn:#8a3b12;
  --warn-bg:#fff6ef;--graphite:#0e1014;--focus:#1d4f91;
  --sans:"Segoe UI",system-ui,sans-serif;--display:Georgia,"Iowan Old Style","Palatino Linotype",serif;--mono:ui-monospace,Cascadia Code,Menlo,monospace;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 var(--sans);-webkit-font-smoothing:antialiased}
a{color:var(--accent)}
:focus-visible{outline:3px solid var(--focus);outline-offset:2px}
a:focus:not(:focus-visible),button:focus:not(:focus-visible),input:focus:not(:focus-visible),select:focus:not(:focus-visible),summary:focus:not(:focus-visible){outline:none}
header,main,footer{max-width:1180px;margin:auto;padding:24px 22px}
.topnav{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:14px}
.topnav a{text-decoration:none;border:1px solid var(--line);background:var(--card);padding:8px 12px;border-radius:999px;font:13px/1.2 var(--sans);color:var(--ink)}
.topnav a.active{background:var(--ink);color:#fff;border-color:var(--ink)}
.eyebrow{text-transform:uppercase;letter-spacing:.06em;font:12px/1.2 var(--sans);color:var(--muted)}
h1,h2,h3{font-family:var(--display);font-weight:650;letter-spacing:-.02em}
h1{font-size:clamp(28px,5vw,48px);line-height:1.08;margin:.15em 0}
.lede{max-width:46rem;color:var(--muted);font-size:1.02rem}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 8px}
input[type=search],select,button,.btn-secondary,.btn-ghost{font:14px/1.2 var(--sans);padding:9px 12px;border:1px solid var(--line);border-radius:8px;background:#fff;max-width:100%;min-width:0}
.toolbar input[type=search],.toolbar select{flex:1 1 160px;width:100%}
button{cursor:pointer;background:var(--ink);color:#fff;border-color:var(--ink)}
.btn-secondary{background:var(--card);color:var(--ink);cursor:pointer}
.btn-secondary[data-state=ok]{border-color:var(--chip-border);color:var(--accent)}
.btn-secondary[data-state=fail]{color:var(--muted)}
.btn-ghost{background:transparent;color:var(--accent);border-color:transparent;cursor:pointer;padding:9px 8px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px;margin-top:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden;display:flex;flex-direction:column}
.card:hover{border-color:var(--chip-border);box-shadow:0 10px 28px rgba(14,16,20,.06)}
.card .media{background:var(--graphite);aspect-ratio:4/5;display:flex;align-items:center;justify-content:center;cursor:zoom-in}
.card img{width:100%;height:100%;object-fit:cover;object-position:center top;display:block}
.card.landscape .media{aspect-ratio:16/9}.card.square .media{aspect-ratio:1/1}.card.portrait23 .media{aspect-ratio:2/3}
.card.landscape img,.card.square img,.card.portrait23 img,.card.contain img{object-fit:contain;object-position:center center}
.card .body{padding:14px 16px 16px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h2{font-size:1.2rem;line-height:1.2;margin:0}
.meta{color:var(--muted);font:12px/1.4 var(--sans)}
.chips,.chip-row{display:flex;flex-wrap:wrap;gap:6px}
.chip{display:inline-block;border:1px solid var(--chip-border);border-radius:999px;padding:3px 8px;font:11px/1.2 var(--sans);color:var(--accent);background:var(--accent-soft)}
.prompt-viewer{margin-top:8px}
.prompt-header{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;margin:0 0 6px}
.prompt-heading{margin:0;font-size:1rem}
.prompt-actions{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.prompt-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:6px}
.prompt-frame{background:var(--card);border:1px solid var(--line);border-radius:8px;max-height:min(18rem,50vh);overflow:auto}
.prompt-frame.is-expanded{max-height:min(36rem,80vh)}
.prompt-frame pre{margin:0;padding:12px 14px;white-space:pre-wrap;overflow-wrap:anywhere;font:13px/1.5 var(--mono)}
.copy-status:empty{display:none}
.empty{border:1px dashed var(--line);border-radius:10px;padding:22px;color:var(--muted);background:rgba(255,255,255,.45)}
.section{display:none}.section.active{display:block}
.panel{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px;margin-top:12px}
.panel pre{margin:8px 0 12px;padding:12px 14px;white-space:pre-wrap;overflow-wrap:anywhere;background:var(--bg);border:1px solid var(--line);border-radius:8px;font:13px/1.5 var(--mono)}
.panel h3{margin:1em 0 .4em;font-size:1.05rem}
.list{display:grid;gap:10px}.list article{border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:#fff}
footer{color:var(--muted);font:13px/1.45 var(--sans)}
.banner-private{border:1px solid #e0b48f;background:var(--warn-bg);border-radius:10px;padding:12px 14px;margin:0 0 14px}
.suitability{border:1px solid #e0b48f;background:var(--warn-bg);border-radius:8px;padding:10px 12px;font:14px/1.45 var(--sans)}
.visitor-note{font:14px/1.5 var(--sans)}
.untested-label{color:var(--warn);font-weight:650}
.visitor-block{display:flex;flex-direction:column;gap:8px}
.visitor-block pre{margin:0;max-width:100%;white-space:pre-wrap;overflow-wrap:anywhere;font:13px/1.5 var(--mono)}
.aipf-lightbox{position:fixed;inset:0;z-index:1000;background:rgba(14,16,20,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:24px;gap:12px}
.aipf-lightbox[hidden]{display:none!important}
.aipf-lightbox img{max-width:min(96vw,1400px);max-height:82vh;object-fit:contain;background:#000}
.aipf-lightbox-cap{color:#c5ccd6;font:13px/1.4 var(--sans);margin:0;text-align:center}
.aipf-lightbox-close{position:absolute;top:16px;right:16px}
details.tech{margin-top:8px}details.tech>summary{cursor:pointer;color:var(--accent);font:600 13px/1.3 var(--sans)}
@media (max-width:640px){header,main,footer{padding:18px 14px}.card h2{font-size:1.1rem}}
"""
