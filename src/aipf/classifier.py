"""Advisory task-route classifier (CVD-ENG-01 / CRH-HQ refinements).

Role
----
``classify()`` is a lightweight advisory helper used by ``aipf classify``.
Compilation never invokes it. Explicitly supplied valid routes are never
overridden here. This is not a general natural-language understanding system;
the underlying LLM remains responsible for nuanced intent. Remaining ambiguity
is documented and left for agent-level interpretation.

Supported language scope
------------------------
English-oriented keyword/phrase heuristics with a few common loanwords
(``hanfu``, ``ukiyo-e``). Non-English text without those tokens falls through
to ``new_generation``.

Precedence
----------
1. evaluation_revision — evaluate/revise an *existing* output (not teaching
   about evaluation)
2. storyboard_or_grid / design_layout — *output-level* layout / multi-panel
   intent (not grid-shaped objects in the scene)
3. artifact_transform — requested *final representation* is a physical
   artifact via into-transform language (not incidental props or “make me a …”)
4. historical_portrait — historical era placement of a living subject (not
   ordinary words like song, roman serif, or roman-inspired styling)
5. art_style_transform / reference_transform — pictorial/craft method
6. reference_transform — references present or generic edit verbs
7. new_generation — conservative fallback
"""
from __future__ import annotations

import re

ARTIFACT_PHRASES = (
    "manuscript miniature",
)
ARTIFACT_WORDS = (
    "marble",
    "bronze",
    "statue",
    "bust",
    "relief",
    "stele",
    "frieze",
    "ceramic",
    "porcelain",
    "vase",
    "plate",
    "bowl",
    "jar",
    "tile",
    "artifact",
    "sculpture",
)

STYLE_PHRASES = (
    "ink painting",
    "ukiyo-e",
    "ukiyo e",
    "paper-cut",
    "paper cut",
    "manuscript miniature",
)
STYLE_WORDS = (
    "watercolor",
    "woodblock",
    "gongbi",
    "mural",
    "embroidery",
)

# Multi-word / less-ambiguous historical phrases.
HISTORY_PHRASES = (
    "classical greek",
    "hanfu",
    "han-fu",
    "song dynasty",
    "tang dynasty",
    "ming dynasty",
    "qing dynasty",
    "han dynasty",
    "roman empire",
    "ancient roman",
    "roman period",
)

# Short era tokens. "song" and "roman" are handled specially (too common in English).
HISTORY_WORDS = (
    "han",
    "tang",
    "ming",
    "qing",
    "heian",
    "edo",
    "hellenistic",
    "dunhuang",
    "wuxia",
    "xianxia",
)

LAYOUT_PHRASES = (
    "look book",
    "look-book",
    "flat lay",
    "flat-lay",
    "contact board",
    "contact-board",
    "product grid",
    "panel grid",
    "detail grid",
)
# Note: bare "grid" is NOT included — scene grids (window grid, electric grid)
# must not trigger output-level storyboard/grid routing.
LAYOUT_WORDS = (
    "poster",
    "infographic",
    "calendar",
    "catalog",
    "catalogue",
    "lookbook",
    "layout",
    "storyboard",
    "collage",
)

LIVING_SUBJECT_CUES = (
    "woman",
    "women",
    "man",
    "men",
    "person",
    "people",
    "portrait",
    "scholar",
    "courtier",
    "court woman",
    "court lady",
    "warrior",
    "figure",
    "maiden",
    "emperor",
    "empress",
    "king",
    "queen",
    "prince",
    "princess",
    "soldier",
    "girl",
    "boy",
    "child",
    "human",
    "model",
    "sitter",
    "musician",
    "lady",
    "lord",
)

# Evaluate/revise an existing artifact — not "how to evaluate and revise" teaching copy.
_EVAL_REVISION_RE = re.compile(
    r"(?:"
    r"\bevaluate\s+and\s+revise\s+this\b|"
    r"\bevaluate\s+and\s+revise\s+the\s+(?:generated|existing|prior|previous|current|output|image|result|portrait)\b|"
    r"\brevise\s+(?:and\s+evaluate\s+)?this\s+(?:generated|existing|prior|previous|current)\b|"
    r"\bevaluate\s+this\s+(?:generated|existing|prior|previous|current|output|image|result|portrait)\b|"
    r"\bsurgical\s+revision\b|"
    r"\bevaluation\s+revision\b|"
    r"\brevise\s+(?:the\s+)?(?:generated|existing)\s+(?:output|image|result|portrait)\b"
    r")",
    re.IGNORECASE,
)

# Final representation becomes a physical artifact.
_INTO_ARTIFACT_RE = re.compile(
    r"\b(?:turn|transform|convert)\b.{0,80}\binto\b|"
    r"\bmake\s+(?:me|this|it)\s+into\b",
    re.IGNORECASE | re.DOTALL,
)

# Output-level grid / multi-panel (not window grid / electric grid / tiled pattern).
_OUTPUT_GRID_RE = re.compile(
    r"(?:"
    r"\b\d+\s*[x×]\s*\d+\s+grid\b|"
    r"\bgrid\s+of\s+\d+\b|"
    r"\b\d+[\s\-]?panel\b|"
    r"\b(?:product|panel|contact|storyboard|detail)\s+grid\b|"
    r"\bgrid\s+(?:layout|board)\b|"
    r"\bas\s+a\s+(?:clean\s+)?grid\b"
    r")",
    re.IGNORECASE,
)

# Roman used as typographic/styling cue, not era placement.
_ROMAN_NON_ERA_RE = re.compile(
    r"\broman[\s\-]*(?:inspired|serif|type|letter|numeral|font|typography)\b",
    re.IGNORECASE,
)


def _norm(text: str) -> str:
    t = text.casefold()
    t = t.replace("\u2019", "'").replace("\u2018", "'")
    return t


def _phrase_present(t: str, phrase: str) -> bool:
    parts = [re.escape(p) for p in re.split(r"[\s\-]+", phrase) if p]
    if not parts:
        return False
    pat = r"\b" + r"[\s\-]+".join(parts) + r"\b"
    return re.search(pat, t, flags=re.UNICODE) is not None


def _word_present(t: str, word: str) -> bool:
    return re.search(rf"\b{re.escape(word)}\b", t, flags=re.UNICODE) is not None


def _any_phrase(t: str, phrases: tuple[str, ...]) -> bool:
    return any(_phrase_present(t, p) for p in phrases)


def _any_word(t: str, words: tuple[str, ...]) -> bool:
    return any(_word_present(t, w) for w in words)


def _has_layout(t: str) -> bool:
    if _OUTPUT_GRID_RE.search(t):
        return True
    return _any_phrase(t, LAYOUT_PHRASES) or _any_word(t, LAYOUT_WORDS)


def _layout_is_storyboard_or_grid(t: str) -> bool:
    if _word_present(t, "storyboard"):
        return True
    if _OUTPUT_GRID_RE.search(t):
        return True
    return False


def _has_artifact(t: str) -> bool:
    return _any_phrase(t, ARTIFACT_PHRASES) or _any_word(t, ARTIFACT_WORDS)


def _has_history(t: str) -> bool:
    if _any_phrase(t, HISTORY_PHRASES):
        return True
    if _any_word(t, HISTORY_WORDS):
        return True
    # Bare "roman" only when not typographic/styling usage.
    if _word_present(t, "roman") and not _ROMAN_NON_ERA_RE.search(t):
        return True
    # Bare "song" is never enough (song dynasty is in HISTORY_PHRASES).
    return False


def _has_style(t: str) -> bool:
    return _any_phrase(t, STYLE_PHRASES) or _any_word(t, STYLE_WORDS)


def _has_living_subject(t: str) -> bool:
    if _any_phrase(t, ("court woman", "court lady")):
        return True
    return _any_word(t, LIVING_SUBJECT_CUES)


def _into_artifact(t: str) -> bool:
    return _INTO_ARTIFACT_RE.search(t) is not None


def classify(text: str, has_references: bool = False) -> str:
    """Return one advisory primary route id for *text*."""
    t = _norm(text)

    # 1. Evaluation / revision of an existing output.
    if _EVAL_REVISION_RE.search(t):
        return "evaluation_revision"

    # 2. Output-level layout / multi-panel challenge.
    if _has_layout(t):
        if _layout_is_storyboard_or_grid(t):
            return "storyboard_or_grid"
        return "design_layout"

    # 3. Final representation is a physical artifact (into-transform only).
    if _has_artifact(t) and _into_artifact(t):
        return "artifact_transform"

    # 4. Historical living-subject placement.
    if _has_history(t) and _has_living_subject(t):
        return "historical_portrait"

    # 5. Pictorial / craft method.
    if _has_style(t):
        return "reference_transform" if has_references else "art_style_transform"

    # 6. Generic reference / edit intent (includes product presentation with refs).
    if has_references or re.search(r"\b(turn|transform|edit|change)\b", t, flags=re.UNICODE):
        return "reference_transform"

    return "new_generation"


__all__ = [
    "classify",
    "ARTIFACT_WORDS",
    "STYLE_WORDS",
    "HISTORY_WORDS",
    "LAYOUT_WORDS",
]
