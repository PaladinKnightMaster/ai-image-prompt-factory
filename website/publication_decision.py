"""Publication decision validation (shared contract; no private data)."""
from __future__ import annotations

FIELD_KEYS = (
    "image_publication",
    "prompt_publication",
    "recipe_metadata_publication",
    "rights_confirmation",
    "reuse_terms",
    "likeness_privacy",
    "provenance_limitation_ack",
)

ALLOWED_FIELD_STATES = {"pending", "approved", "declined"}
ALLOWED_DISPOSITIONS = {"none", "hold", "reject"}


def normalize_candidate_decision(raw: dict | None) -> dict:
    raw = raw or {}
    fields = {}
    src_fields = raw.get("fields") or {}
    # Compatible migration from checkbox export
    legacy = raw.get("decisions") or {}
    legacy_map = {
        "APPROVE_IMAGE_PUBLICATION": "image_publication",
        "APPROVE_PROMPT_PUBLICATION": "prompt_publication",
        "APPROVE_RECIPE_METADATA_PUBLICATION": "recipe_metadata_publication",
        "CONFIRM_RELEVANT_RIGHTS": "rights_confirmation",
        "APPROVE_PROPOSED_REUSE_TERMS": "reuse_terms",
    }
    for key in FIELD_KEYS:
        val = src_fields.get(key)
        if val in ALLOWED_FIELD_STATES:
            fields[key] = val
        else:
            fields[key] = "pending"
    for legacy_key, field in legacy_map.items():
        if legacy.get(legacy_key) is True and fields[field] == "pending":
            fields[field] = "approved"
    disposition = raw.get("disposition") or "none"
    if legacy.get("HOLD") is True:
        disposition = "hold"
    if legacy.get("REJECT") is True:
        disposition = "reject"
    if disposition not in ALLOWED_DISPOSITIONS:
        disposition = "none"
    return {
        "candidate_id": raw.get("candidate_id"),
        "fields": fields,
        "disposition": disposition,
        "owner_notes": (raw.get("owner_notes") or legacy.get("owner_notes") or "").strip(),
        "asset_revisions": raw.get("asset_revisions") or {},
    }


def validate_candidate_decision(decision: dict, *, reuse_terms_established: bool, rights_unresolved: bool) -> dict:
    d = normalize_candidate_decision(decision)
    fields = d["fields"]
    issues: list[str] = []
    if d["disposition"] == "hold" and d["disposition"] == "reject":
        issues.append("HOLD and REJECT cannot both apply")
    if d["disposition"] in {"hold", "reject"}:
        # Contradiction: disposition blocks publication authorization
        for key in ("image_publication", "prompt_publication", "recipe_metadata_publication"):
            if fields.get(key) == "approved":
                issues.append(f"{key} cannot be approved while disposition is {d['disposition'].upper()}")
    if fields.get("image_publication") == "approved" or fields.get("prompt_publication") == "approved":
        if rights_unresolved and fields.get("rights_confirmation") != "approved":
            issues.append("Rights confirmation required before image/prompt publication approval can authorize publication")
        if fields.get("rights_confirmation") == "declined":
            issues.append("Rights confirmation declined blocks publication authorization")
    if fields.get("reuse_terms") == "approved" and not reuse_terms_established:
        issues.append("Reuse terms are not established; cannot approve proposed reuse terms")
    if fields.get("rights_confirmation") == "approved" and rights_unresolved:
        # Allow only if explicitly acknowledging — still warn that unresolved holds remain
        pass
    reviewed = any(fields[k] != "pending" for k in FIELD_KEYS) or d["disposition"] != "none" or bool(d["owner_notes"])
    complete = all(fields[k] != "pending" for k in FIELD_KEYS) or d["disposition"] in {"hold", "reject"}
    eligible = (
        d["disposition"] == "none"
        and fields["image_publication"] == "approved"
        and fields["prompt_publication"] == "approved"
        and fields["recipe_metadata_publication"] == "approved"
        and fields["rights_confirmation"] == "approved"
        and fields["reuse_terms"] == "approved"
        and fields["likeness_privacy"] == "approved"
        and fields["provenance_limitation_ack"] == "approved"
        and reuse_terms_established
        and not rights_unresolved
        and not issues
    )
    if eligible and rights_unresolved:
        eligible = False
        issues.append("Unresolved rights hold prevents publication-integration eligibility")
    status = "not_reviewed"
    if d["disposition"] == "hold":
        status = "held"
    elif d["disposition"] == "reject":
        status = "rejected"
    elif eligible:
        status = "eligible_for_publication_integration"
    elif complete and not issues:
        status = "review_completed"
    elif reviewed:
        status = "in_progress"
    return {
        "ok": not issues,
        "issues": issues,
        "status": status,
        "decision": d,
        "publication_authorized": False,  # never implied by review completion alone
    }
