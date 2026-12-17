"""Advisory task-route classifier (CVD-ENG-01).

Role
----
``classify()`` is an advisory helper used by ``aipf classify``. Compilation
never invokes it. An explicitly supplied valid ``spec.route`` is never overridden
here (callers must preserve explicit route authority).

Supported language scope
------------------------
Matching is English-oriented (ASCII/Latin keywords and common English loanwords
such as ``hanfu`` / ``ukiyo-e``). Non-English requests without those tokens fall
through to ``new_generation``. This is an intentional limitation, not multilingual
coverage.

Precedence (reconciled with ``references/core/task_classifier.json``)
---------------------------------------------------------------------
1. evaluation_revision — clear evaluate/revise-of-existing-output intent
2. storyboard_or_grid / design_layout — dominant layout / multi-panel challenge
3. artifact_transform — final thing is a physical artifact + ref or transform verbs
4. historical_portrait — historical era/period with living-subject cues
5. art_style_transform / reference_transform — pictorial/craft method
6. reference_transform — references present or generic edit/transform verbs
7. new_generation — fallback

Layout precedes artifact when both are present so commercial poster/layout briefs
are not short-circuited by incidental material nouns (see SYN-14 / SYN-26).

Historical portrait requires living-subject cues so era+object still-life requests
(e.g. Ming porcelain vase) are not misrouted as portraits.

Matching uses Unicode-aware word boundaries for short tokens and phrase matches
for multi-word terms. Incidental substrings (han in handle, tang in rectangular,
edo in tuxedo, tile in versatile, plate in template, etc.) do not match.
"""
from __future__ import annotations

import re

# Multi-word / hyphenated phrases first; short tokens matched with word boundaries.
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

HISTORY_PHRASES = (
    "classical greek",
    "hanfu",
    "han-fu",
)
HISTORY_WORDS = (
    "han",
    "tang",
    "song",
    "ming",
    "qing",
    "heian",
    "edo",
    "hellenistic",
    "roman",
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
)
LAYOUT_WORDS = (
    "poster",
    "infographic",
    "calendar",
    "catalog",
    "catalogue",
    "lookbook",
    "layout",
    "storyboard",
    "grid",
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
)

TRANSFORM_VERBS = (
    "turn",
    "transform",
    "make me",
    "make this",
)

# Clear evaluation/revision of an existing output — not incidental "review" of a new brief.
_EVAL_REVISION_RE = re.compile(
    r"(?:"
    r"\bevaluate\s+and\s+revise\b|"
    r"\brevise\s+(?:and\s+evaluate\s+)?this\s+(?:generated|existing|prior|previous|current)\b|"
    r"\bevaluate\s+this\s+(?:generated|existing|prior|previous|current|output|image|result|portrait)\b|"
    r"\bsurgical\s+revision\b|"
    r"\bevaluation\s+revision\b|"
    r"\brevise\s+(?:the\s+)?(?:generated|existing)\s+(?:output|image|result|portrait)\b"
    r")",
    re.IGNORECASE,
)


def _norm(text: str) -> str:
    # Casefold and normalize common punctuation so hyphenated phrases still match.
    t = text.casefold()
    t = t.replace("\u2019", "'").replace("\u2018", "'")
    return t


def _phrase_present(t: str, phrase: str) -> bool:
    """Match a multi-word/hyphenated phrase with flexible separators."""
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
    return _any_phrase(t, LAYOUT_PHRASES) or _any_word(t, LAYOUT_WORDS)


def _has_artifact(t: str) -> bool:
    return _any_phrase(t, ARTIFACT_PHRASES) or _any_word(t, ARTIFACT_WORDS)


def _has_history(t: str) -> bool:
    return _any_phrase(t, HISTORY_PHRASES) or _any_word(t, HISTORY_WORDS)


def _has_style(t: str) -> bool:
    return _any_phrase(t, STYLE_PHRASES) or _any_word(t, STYLE_WORDS)


def _has_living_subject(t: str) -> bool:
    if _any_phrase(t, ("court woman", "court lady")):
        return True
    return _any_word(t, LIVING_SUBJECT_CUES)


def _has_transform_verb(t: str) -> bool:
    if _any_phrase(t, ("make me", "make this")):
        return True
    return bool(re.search(r"\b(turn|transform)\b", t, flags=re.UNICODE))


def classify(text: str, has_references: bool = False) -> str:
    """Return one advisory primary route id for *text*.

    Does not override an explicitly supplied route; callers that already have a
    valid route should keep it.
    """
    t = _norm(text)

    # 1. Evaluation / revision of an existing output.
    if _EVAL_REVISION_RE.search(t):
        return "evaluation_revision"

    # 2. Dominant layout / multi-panel challenge.
    if _has_layout(t):
        if _word_present(t, "storyboard") or _word_present(t, "grid"):
            return "storyboard_or_grid"
        return "design_layout"

    # 3. Physical artifact as the final thing.
    if _has_artifact(t):
        if has_references or _has_transform_verb(t):
            return "artifact_transform"
        # Artifact still-life / object imagery without transform: fall through so
        # living historical portraits can still win; otherwise new_generation.

    # 4. Historical living-subject placement (not era+object alone).
    if _has_history(t) and _has_living_subject(t):
        return "historical_portrait"

    # 5. Pictorial / craft method.
    if _has_style(t):
        return "reference_transform" if has_references else "art_style_transform"

    # Historical era without living-subject cues and without style method:
    # treat as ordinary generation / object imagery (conservative).
    # Do not claim historical_portrait for architectural still-life alone.

    # 6. Generic reference / edit intent.
    if has_references or re.search(r"\b(turn|transform|edit|change)\b", t, flags=re.UNICODE):
        return "reference_transform"

    # Artifact object without ref/transform already fell through → new_generation.
    return "new_generation"


__all__ = [
    "classify",
    "ARTIFACT_WORDS",
    "STYLE_WORDS",
    "HISTORY_WORDS",
    "LAYOUT_WORDS",
]
