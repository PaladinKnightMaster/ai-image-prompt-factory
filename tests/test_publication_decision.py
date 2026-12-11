"""Publication decision validation contract."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "website"))

from publication_decision import normalize_candidate_decision, validate_candidate_decision  # noqa: E402


def test_no_preselected_approvals_in_normalize():
    d = normalize_candidate_decision({"candidate_id": "x"})
    assert all(v == "pending" for v in d["fields"].values())
    assert d["disposition"] == "none"


def test_legacy_checkbox_migration():
    d = normalize_candidate_decision(
        {
            "candidate_id": "x",
            "decisions": {
                "APPROVE_IMAGE_PUBLICATION": True,
                "HOLD": True,
                "owner_notes": "note",
            },
        }
    )
    assert d["fields"]["image_publication"] == "approved"
    assert d["disposition"] == "hold"
    assert d["owner_notes"] == "note"


def test_hold_blocks_publication_approvals():
    raw = {
        "candidate_id": "x",
        "fields": {
            "image_publication": "approved",
            "prompt_publication": "pending",
            "recipe_metadata_publication": "pending",
            "rights_confirmation": "pending",
            "reuse_terms": "pending",
            "likeness_privacy": "pending",
            "provenance_limitation_ack": "pending",
        },
        "disposition": "hold",
    }
    v = validate_candidate_decision(raw, reuse_terms_established=False, rights_unresolved=True)
    assert not v["ok"]
    assert v["status"] == "held"
    assert v["publication_authorized"] is False


def test_reuse_terms_not_established_cannot_approve():
    raw = {
        "candidate_id": "x",
        "fields": {
            "image_publication": "pending",
            "prompt_publication": "pending",
            "recipe_metadata_publication": "pending",
            "rights_confirmation": "pending",
            "reuse_terms": "approved",
            "likeness_privacy": "pending",
            "provenance_limitation_ack": "pending",
        },
        "disposition": "none",
    }
    v = validate_candidate_decision(raw, reuse_terms_established=False, rights_unresolved=True)
    assert not v["ok"]
    assert any("Reuse terms are not established" in i for i in v["issues"])


def test_review_completion_is_not_publication_authorization():
    fields = {
        "image_publication": "declined",
        "prompt_publication": "declined",
        "recipe_metadata_publication": "declined",
        "rights_confirmation": "declined",
        "reuse_terms": "declined",
        "likeness_privacy": "declined",
        "provenance_limitation_ack": "declined",
    }
    v = validate_candidate_decision(
        {"candidate_id": "x", "fields": fields, "disposition": "none"},
        reuse_terms_established=True,
        rights_unresolved=False,
    )
    assert v["ok"]
    assert v["status"] == "review_completed"
    assert v["publication_authorized"] is False
