"""Minimal GPT Image raster request normalization for scripts/generate_api.py.

Not a multi-provider framework. The sole adapter record remains
references/core/gpt_image_2_adapter.json (filename and loader name retained for
backward compatibility).
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .resources import ResourceError, load_resource_json

DEFAULT_MODEL_ID = "gpt-image-2.6-sunburst"
ACTIVE_MODEL_IDS = frozenset({
    "gpt-image-2.6-sunburst",
    "gpt-image-2.6-flare",
})
ALIAS_MODEL_ID = "gpt-image-2"
DATED_SNAPSHOT_MODEL_ID = "gpt-image-2-2026-04-21"
DEPRECATED_MODEL_IDS = frozenset({
    ALIAS_MODEL_ID,
    DATED_SNAPSHOT_MODEL_ID,
})
SUPPORTED_MODEL_IDS = ACTIVE_MODEL_IDS | DEPRECATED_MODEL_IDS

LEGACY_DEPRECATION_NOTICE_DATE = "2026-11-10"
LEGACY_SHUTDOWN_DATE = "2027-02-10"

SUPPORTED_QUALITIES_V2 = frozenset({"low", "medium", "high", "auto"})
SUPPORTED_QUALITIES_V26 = frozenset({"low", "medium", "high", "xhigh", "max", "auto"})
SUPPORTED_QUALITIES = SUPPORTED_QUALITIES_V26
MODEL_QUALITIES: dict[str, frozenset[str]] = {
    "gpt-image-2.6-sunburst": SUPPORTED_QUALITIES_V26,
    "gpt-image-2.6-flare": SUPPORTED_QUALITIES_V26,
    ALIAS_MODEL_ID: SUPPORTED_QUALITIES_V2,
    DATED_SNAPSHOT_MODEL_ID: SUPPORTED_QUALITIES_V2,
}

SUPPORTED_COMPLEXITIES = frozenset({"low", "medium", "high"})
SUPPORTED_OUTPUT_FORMATS = frozenset({"png", "webp", "jpeg"})
OUT_OF_SCOPE_OUTPUT_FORMATS = frozenset({"svg", "gif"})
COMPRESSION_OUTPUT_FORMATS = frozenset({"jpeg", "webp"})
SUPPORTED_BACKGROUNDS = frozenset({"transparent", "opaque", "auto"})

PRESET_SIZES = frozenset({"1024x1024", "1536x1024", "1024x1536"})
SIZE_MULTIPLE = 16
MAX_SIZE_EDGE = 3840
MIN_SIZE_PIXELS = 655_360
MAX_SIZE_PIXELS = 8_294_400
MAX_ASPECT_RATIO = 3
_CUSTOM_SIZE_RE = re.compile(r"^[1-9][0-9]*x[1-9][0-9]*$")

MAX_PROMPT_CHARS = 32_000
MAX_EDIT_IMAGES = 16
MIN_N = 1
MAX_N = 10
MIN_OUTPUT_COMPRESSION = 0
MAX_OUTPUT_COMPRESSION = 100

# Default single-output filenames when --output is omitted from the CLI.
DEFAULT_OUTPUT_FILENAMES: dict[str, str] = {
    "png": "aipf-output.png",
    "jpeg": "aipf-output.jpg",
    "webp": "aipf-output.webp",
}
JPEG_OUTPUT_EXTENSIONS = frozenset({".jpg", ".jpeg", ".jpe"})
OUTPUT_FORMAT_EXTENSIONS: dict[str, frozenset[str]] = {
    "png": frozenset({".png"}),
    "jpeg": JPEG_OUTPUT_EXTENSIONS,
    "webp": frozenset({".webp"}),
}

# Narrow magic-byte signatures used for returned-image format checks.
# This is format-signature validation only — not full image-integrity verification.
_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_JPEG_SIGNATURE = b"\xff\xd8\xff"
_WEBP_RIFF = b"RIFF"
_WEBP_WEBP = b"WEBP"

ADAPTER_RELATIVE_PATH = Path("references/core/gpt_image_2_adapter.json")

# Sentinel distinguishing an omitted optional parameter from an explicit None (null).
OMITTED: Any = object()

# Official OpenAI Python SDK retries connection/408/409/429/5xx by default (max_retries=2).
# The direct-API executor must disable automatic paid retries.
EXECUTOR_MAX_RETRIES = 0

# Backward-compatible aliases used by callers and the executor script.
VERIFIED_MODEL_IDS = SUPPORTED_MODEL_IDS
AdapterValidationError = None  # set below after class definition
GenerationIncompleteError = None


class AdapterContractError(ValueError):
    """Request or result violates the GPT Image executor contract."""


AdapterValidationError = AdapterContractError
GenerationIncompleteError = AdapterContractError


def sniff_raster_format(raw: bytes) -> str | None:
    """Return 'png', 'jpeg', or 'webp' from magic bytes, else None.

    Validation depth: format signature only (first few bytes / RIFF FourCC).
    Does not decode pixels, validate chunk structure, or prove image integrity.
    """
    if not isinstance(raw, (bytes, bytearray)) or not raw:
        return None
    if raw.startswith(_PNG_SIGNATURE):
        return "png"
    if raw.startswith(_JPEG_SIGNATURE):
        return "jpeg"
    if len(raw) >= 12 and raw[:4] == _WEBP_RIFF and raw[8:12] == _WEBP_WEBP:
        return "webp"
    return None


def default_output_filename(output_format: str | None) -> str:
    """Default single-output filename for an effective raster format (None → png)."""
    fmt = output_format or "png"
    if fmt not in DEFAULT_OUTPUT_FILENAMES:
        raise AdapterContractError(
            f"unsupported output_format for default filename: {fmt!r}"
        )
    return DEFAULT_OUTPUT_FILENAMES[fmt]


def validate_output_path_for_format(
    output: str | Path,
    *,
    output_format: str | None,
) -> Path:
    """Require that an explicit output path extension matches the effective format.

    Effective format is ``output_format`` when set, otherwise the provider default
    ``png``. JPEG accepts ``.jpg``, ``.jpeg``, and ``.jpe``.
    """
    path = Path(output)
    fmt = output_format or "png"
    if fmt not in OUTPUT_FORMAT_EXTENSIONS:
        raise AdapterContractError(
            f"unsupported output_format for path validation: {fmt!r}"
        )
    ext = path.suffix.lower()
    allowed = OUTPUT_FORMAT_EXTENSIONS[fmt]
    if ext not in allowed:
        raise AdapterContractError(
            f"output path extension {ext!r} is incompatible with output_format={fmt!r}; "
            f"allowed extensions: {', '.join(sorted(allowed))} "
            "(no silent format coercion or path rewrite)"
        )
    return path


def resolve_cli_output_path(
    *,
    output: str | Path | None,
    output_explicit: bool,
    output_format: str | None,
) -> Path:
    """Resolve the single CLI output path.

    When ``--output`` is omitted, choose ``aipf-output.png|.jpg|.webp`` from the
    effective format. When ``--output`` is supplied, validate extension coherence
    and keep the exact path (never rewrite or transcode).
    """
    if not output_explicit or output is None:
        return Path(default_output_filename(output_format))
    return validate_output_path_for_format(output, output_format=output_format)


def _validate_adapter_payload(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise AdapterContractError("Adapter record must be a JSON object.")
    contract = data.get("request_contract")
    if not isinstance(contract, dict):
        raise AdapterContractError("Adapter record is missing a valid request_contract object.")
    verified = set(contract.get("verified_model_ids") or data.get("verified_execution_model_ids") or [])
    if verified != set(SUPPORTED_MODEL_IDS):
        raise AdapterContractError(
            f"Adapter verified model ids mismatch: expected {sorted(SUPPORTED_MODEL_IDS)}, "
            f"got {sorted(verified)}"
        )
    if "active_model_ids" in contract:
        active = set(contract.get("active_model_ids") or [])
        if active != set(ACTIVE_MODEL_IDS):
            raise AdapterContractError(
                f"Adapter active_model_ids mismatch: expected {sorted(ACTIVE_MODEL_IDS)}, "
                f"got {sorted(active)}"
            )
    if "deprecated_model_ids" in contract:
        deprecated = set(contract.get("deprecated_model_ids") or [])
        if deprecated != set(DEPRECATED_MODEL_IDS):
            raise AdapterContractError(
                f"Adapter deprecated_model_ids mismatch: expected {sorted(DEPRECATED_MODEL_IDS)}, "
                f"got {sorted(deprecated)}"
            )
    if "default_model_id" in contract and contract.get("default_model_id") != DEFAULT_MODEL_ID:
        raise AdapterContractError(
            f"Adapter default_model_id mismatch: expected {DEFAULT_MODEL_ID!r}, "
            f"got {contract.get('default_model_id')!r}"
        )
    return data


def load_gpt_image_2_adapter(root: Path | None = None) -> dict[str, Any]:
    """Load and validate the canonical GPT Image adapter record.

    When ``root`` is provided, reads ``Path(root) / references/core/gpt_image_2_adapter.json``
    without falling back to parent directories or packaged data. When ``root`` is ``None``,
    resolves the resource via ``aipf.resources.load_resource_json`` (source checkout when
    available, otherwise staged package data inside an installed wheel).
    """
    if root is not None:
        path = Path(root) / ADAPTER_RELATIVE_PATH
        try:
            raw = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise AdapterContractError(
                f"Adapter resource unavailable at explicit root: {path}: {exc}"
            ) from exc
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise AdapterContractError(
                f"Adapter resource at {path} contains invalid JSON: {exc}"
            ) from exc
    else:
        rel = ADAPTER_RELATIVE_PATH.as_posix()
        try:
            data = load_resource_json(rel)
        except ResourceError as exc:
            raise AdapterContractError(
                f"Adapter resource unavailable ({rel}): {exc}"
            ) from exc
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            raise AdapterContractError(
                f"Adapter resource ({rel}) contains invalid JSON: {exc}"
            ) from exc
    return _validate_adapter_payload(data)


def _validate_size(size: Any) -> None:
    if not isinstance(size, str) or not size:
        raise AdapterContractError(f"unsupported size: {size!r} (expected string)")
    if size == "auto" or size in PRESET_SIZES:
        return
    if not _CUSTOM_SIZE_RE.fullmatch(size):
        raise AdapterContractError(
            f"unsupported size: {size!r} (expected 'auto', a preset {sorted(PRESET_SIZES)}, "
            "or ASCII 'WIDTHxHEIGHT' without leading zeros)"
        )
    left, _, right = size.partition("x")
    width, height = int(left), int(right)
    if width % SIZE_MULTIPLE or height % SIZE_MULTIPLE:
        raise AdapterContractError(
            f"unsupported size: {size!r} (both width and height must be multiples of {SIZE_MULTIPLE}; "
            "dimensions are never rounded automatically)"
        )
    if width > MAX_SIZE_EDGE or height > MAX_SIZE_EDGE:
        raise AdapterContractError(
            f"unsupported size: {size!r} (neither edge may exceed {MAX_SIZE_EDGE} pixels)"
        )
    if width > MAX_ASPECT_RATIO * height or height > MAX_ASPECT_RATIO * width:
        raise AdapterContractError(
            f"unsupported size: {size!r} (aspect ratio must be between 1:{MAX_ASPECT_RATIO} "
            f"and {MAX_ASPECT_RATIO}:1 inclusive)"
        )
    pixels = width * height
    if pixels < MIN_SIZE_PIXELS or pixels > MAX_SIZE_PIXELS:
        raise AdapterContractError(
            f"unsupported size: {size!r} ({pixels} pixels; total pixels must be between "
            f"{MIN_SIZE_PIXELS} and {MAX_SIZE_PIXELS} inclusive)"
        )


def _resolve_readable_images(images: list[str] | None) -> list[str]:
    if images is None:
        return []
    if len(images) > MAX_EDIT_IMAGES:
        raise AdapterContractError(
            f"too many reference images: {len(images)} (maximum supported for edit is {MAX_EDIT_IMAGES})"
        )
    resolved: list[str] = []
    for raw in images:
        path = Path(raw)
        if not path.is_file():
            raise AdapterContractError(
                f"reference image missing or unreadable: {raw}"
            )
        try:
            with path.open("rb") as fh:
                fh.read(1)
        except OSError as exc:
            raise AdapterContractError(
                f"reference image missing or unreadable: {raw}: {exc}"
            ) from exc
        resolved.append(str(path.resolve()))
    return resolved


def _declared_snapshot(
    *,
    model: str,
    model_snapshot: str | None,
    snapshot_explicit: bool,
) -> str | None:
    if model == DATED_SNAPSHOT_MODEL_ID:
        if (
            snapshot_explicit
            and model_snapshot is not None
            and model_snapshot not in {DATED_SNAPSHOT_MODEL_ID, ALIAS_MODEL_ID}
        ):
            raise AdapterContractError(
                f"unsupported declared model snapshot {model_snapshot!r} for model {model!r}"
            )
        return DATED_SNAPSHOT_MODEL_ID
    if not snapshot_explicit or model_snapshot is None:
        return None
    if model == ALIAS_MODEL_ID:
        if model_snapshot == DATED_SNAPSHOT_MODEL_ID:
            return DATED_SNAPSHOT_MODEL_ID
        if model_snapshot == ALIAS_MODEL_ID:
            return None
        raise AdapterContractError(
            f"unsupported declared model snapshot: {model_snapshot!r}"
        )
    # Active gpt-image-2.6-* models have no published dated snapshots as of 2026-12-16.
    if model_snapshot == model:
        return None
    raise AdapterContractError(
        f"unsupported declared model snapshot {model_snapshot!r} for model {model!r} "
        "(no dated snapshot is published for this model)"
    )


def _model_lifecycle(model: str) -> str:
    return "deprecated" if model in DEPRECATED_MODEL_IDS else "active"


def _deprecation_warning(model: str) -> str | None:
    if model not in DEPRECATED_MODEL_IDS:
        return None
    return (
        f"Model {model!r} is deprecated (notice {LEGACY_DEPRECATION_NOTICE_DATE}, "
        f"announced API shutdown {LEGACY_SHUTDOWN_DATE}). It is retained here without "
        "silent substitution for explicit legacy calls and provenance. Recommended active "
        f"replacements: {', '.join(sorted(ACTIVE_MODEL_IDS))}."
    )


def _validate_int_range(name: str, value: Any, *, minimum: int, maximum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise AdapterContractError(
            f"unsupported {name}: {value!r} (expected integer between {minimum} and {maximum})"
        )
    if value < minimum or value > maximum:
        raise AdapterContractError(
            f"unsupported {name}: {value!r} (expected integer between {minimum} and {maximum})"
        )
    return value


def normalize_request(
    *,
    prompt: str,
    model: str = DEFAULT_MODEL_ID,
    model_snapshot: str | None = OMITTED,
    size: str = "auto",
    quality: str = "auto",
    background: str | None = OMITTED,
    output_format: str | None = OMITTED,
    output_compression: int | None = OMITTED,
    complexity: str | None = OMITTED,
    n: int | None = OMITTED,
    images: list[str] | None = OMITTED,
    execute: bool = False,
    snapshot_explicit: bool = False,
) -> dict[str, Any]:
    if not isinstance(prompt, str):
        raise AdapterContractError("prompt must be a string")
    # Preserve legacy CLI .strip() whitespace semantics inside normalization.
    prompt = prompt.strip()
    if not prompt:
        raise AdapterContractError("prompt must not be empty")
    if len(prompt) > MAX_PROMPT_CHARS:
        raise AdapterContractError(
            f"prompt exceeds maximum length of {MAX_PROMPT_CHARS} characters (got {len(prompt)})"
        )

    if not isinstance(model, str) or model not in SUPPORTED_MODEL_IDS:
        raise AdapterContractError(
            f"unsupported model identifier: {model!r}. "
            f"Active: {', '.join(sorted(ACTIVE_MODEL_IDS))}; "
            f"deprecated legacy (shutdown {LEGACY_SHUTDOWN_DATE}): {', '.join(sorted(DEPRECATED_MODEL_IDS))}"
        )

    omitted_parameters: list[str] = []
    explicit_null_parameters: list[str] = []

    def _unwrap_optional(name: str, val: Any) -> Any:
        if val is OMITTED:
            omitted_parameters.append(name)
            return None
        if val is None:
            explicit_null_parameters.append(name)
            return None
        return val

    snapshot_val = _unwrap_optional("model_snapshot", model_snapshot)
    background_val = _unwrap_optional("background", background)
    output_format_val = _unwrap_optional("output_format", output_format)
    output_compression_val = _unwrap_optional("output_compression", output_compression)
    complexity_val = _unwrap_optional("complexity", complexity)
    n_val = _unwrap_optional("n", n)
    images_val = _unwrap_optional("images", images)

    allowed_qualities = MODEL_QUALITIES[model]
    if not isinstance(quality, str) or quality not in allowed_qualities:
        raise AdapterContractError(
            f"unsupported quality {quality!r} for model {model!r}. "
            f"Allowed: {', '.join(sorted(allowed_qualities))}"
        )

    if background_val is not None:
        if not isinstance(background_val, str) or background_val not in SUPPORTED_BACKGROUNDS:
            raise AdapterContractError(
                f"unsupported background: {background_val!r}. "
                f"Allowed: {', '.join(sorted(SUPPORTED_BACKGROUNDS))}"
            )

    if output_format_val is not None:
        if not isinstance(output_format_val, str) or output_format_val not in SUPPORTED_OUTPUT_FORMATS:
            if isinstance(output_format_val, str) and output_format_val in OUT_OF_SCOPE_OUTPUT_FORMATS:
                raise AdapterContractError(
                    f"unsupported output_format: {output_format_val!r}. "
                    "Vector ('svg') and animated ('gif') formats are out of scope for this "
                    f"raster adapter. Allowed: {', '.join(sorted(SUPPORTED_OUTPUT_FORMATS))}"
                )
            raise AdapterContractError(
                f"unsupported output_format: {output_format_val!r}. "
                f"Allowed: {', '.join(sorted(SUPPORTED_OUTPUT_FORMATS))}"
            )

    if background_val == "transparent" and output_format_val == "jpeg":
        raise AdapterContractError(
            "background='transparent' is incompatible with output_format='jpeg'; "
            "use 'png' or 'webp' (no silent format coercion)"
        )

    if output_compression_val is not None:
        output_compression_val = _validate_int_range(
            "output_compression",
            output_compression_val,
            minimum=MIN_OUTPUT_COMPRESSION,
            maximum=MAX_OUTPUT_COMPRESSION,
        )
        if output_format_val not in COMPRESSION_OUTPUT_FORMATS:
            effective_fmt = output_format_val or "png (provider default)"
            raise AdapterContractError(
                f"output_compression is only supported when output_format is 'jpeg' or 'webp' "
                f"(got {effective_fmt}; no silent format coercion)"
            )

    if complexity_val is not None:
        if model not in ACTIVE_MODEL_IDS:
            raise AdapterContractError(
                f"unsupported parameter 'complexity' for model {model!r}; "
                f"complexity is only supported on {', '.join(sorted(ACTIVE_MODEL_IDS))}"
            )
        if not isinstance(complexity_val, str) or complexity_val not in SUPPORTED_COMPLEXITIES:
            raise AdapterContractError(
                f"unsupported complexity: {complexity_val!r}. "
                f"Allowed: {', '.join(sorted(SUPPORTED_COMPLEXITIES))}"
            )

    if n_val is not None:
        n_val = _validate_int_range("n", n_val, minimum=MIN_N, maximum=MAX_N)

    if snapshot_val is not None and not isinstance(snapshot_val, str):
        raise AdapterContractError(f"unsupported declared model snapshot: {snapshot_val!r}")

    _validate_size(size)

    image_paths = _resolve_readable_images(images_val)
    mode = "edit" if image_paths else "generate"
    declared = _declared_snapshot(
        model=model,
        model_snapshot=snapshot_val,
        snapshot_explicit=snapshot_explicit,
    )

    effective: dict[str, Any] = {
        "model": model,
        "prompt": prompt,
    }
    if size != "auto":
        effective["size"] = size
    if quality != "auto":
        effective["quality"] = quality
    if background_val is not None and background_val != "auto":
        effective["background"] = background_val
    if output_format_val is not None:
        effective["output_format"] = output_format_val
    if output_compression_val is not None:
        effective["output_compression"] = output_compression_val
    if complexity_val is not None:
        effective["complexity"] = complexity_val
    if n_val is not None:
        effective["n"] = n_val
    if image_paths:
        effective["image"] = image_paths if len(image_paths) > 1 else image_paths[0]

    lifecycle = _model_lifecycle(model)
    warning = _deprecation_warning(model)

    return {
        "dry_run": not execute,
        "mode": mode,
        "prompt": prompt,
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "requested_model_id": model,
        "execution_model_id": model,
        "model_lifecycle": lifecycle,
        "deprecation_warning": warning,
        "declared_model_snapshot": declared,
        "size": size,
        "quality": quality,
        "background": background_val,
        "output_format": output_format_val,
        "output_compression": output_compression_val,
        "complexity": complexity_val,
        "n": n_val,
        "omitted_parameters": sorted(omitted_parameters),
        "explicit_null_parameters": sorted(explicit_null_parameters),
        "image_paths": image_paths,
        "effective_request": effective,
        "sdk_params": dict(effective),
    }


def build_sdk_kwargs(req: dict[str, Any]) -> dict[str, Any]:
    """Serializable SDK kwargs derived from the normalized effective request.

    Image values remain filesystem paths here; open file handles are a
    transport concern for the executor only.
    """
    return dict(req["effective_request"])


def materialize_sdk_kwargs(req: dict[str, Any]) -> tuple[dict[str, Any], list[Any]]:
    """Open reference-image handles for live SDK calls."""
    kwargs = build_sdk_kwargs(req)
    handles: list[Any] = []
    if req["mode"] == "edit":
        paths = req["image_paths"]
        handles = [open(p, "rb") for p in paths]
        kwargs["image"] = handles if len(handles) > 1 else handles[0]
    return kwargs, handles


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def persist_api_result(
    result: Any,
    output: Path,
    *,
    expected_format: Any = OMITTED,
) -> dict[str, Any]:
    """Persist ``data[0]`` from an Images API result.

    When ``expected_format`` is passed (including explicit ``None``, which means
    the provider default ``png``), decoded bytes must match the corresponding
    magic-byte signature before the file is written. Omitting the keyword keeps
    legacy unit-test behavior that persists arbitrary decoded bytes without a
    signature gate. Validation depth is format-signature only — not full
    decode/integrity verification.
    """
    data = getattr(result, "data", None)
    if not data:
        raise AdapterContractError("API returned empty data; no image to save.")
    datum = data[0]
    b64 = getattr(datum, "b64_json", None)
    if b64:
        try:
            raw = base64.b64decode(b64, validate=True)
        except Exception as exc:
            raise AdapterContractError(
                f"Invalid base64 image payload from API: {exc}"
            ) from exc
        if not raw:
            raise AdapterContractError("Decoded API image payload was empty.")
        enforce_signature = expected_format is not OMITTED
        fmt = None if expected_format is OMITTED else expected_format
        return _persist_decoded_image(
            raw,
            Path(output),
            expected_format=fmt,
            enforce_signature=enforce_signature,
        )
    url = getattr(datum, "url", None)
    if url:
        return {
            "url": url,
            "transport": "url",
            "note": "Remote URL returned; no local image was saved.",
            "generation_completed": False,
        }
    raise AdapterContractError(
        "API returned no recognized b64_json/url field; generation incomplete."
    )


def _persist_decoded_image(
    raw: bytes,
    output: Path,
    *,
    expected_format: str | None,
    enforce_signature: bool,
) -> dict[str, Any]:
    sniffed = sniff_raster_format(raw)
    effective_expected = expected_format or "png"
    if enforce_signature:
        if sniffed is None:
            raise AdapterContractError(
                "Decoded API image payload has no recognized PNG/JPEG/WebP signature; "
                "refusing to mark generation completed."
            )
        if sniffed != effective_expected:
            raise AdapterContractError(
                f"Decoded API image signature is {sniffed!r} but expected "
                f"output_format={effective_expected!r}; refusing to persist "
                "(no silent format coercion)."
            )
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(raw)
    except OSError as exc:
        raise AdapterContractError(
            f"Failed to write output image: {exc}"
        ) from exc
    return {
        "saved": str(output),
        "transport": "b64_json",
        "output_sha256": sha256_file(output),
        "generation_completed": True,
        "image_format_validation": {
            "depth": "magic_byte_signature_only",
            "sniffed_format": sniffed,
            "expected_format": effective_expected if enforce_signature else None,
            "enforced": enforce_signature,
        },
    }


def build_generation_metadata(
    req: dict[str, Any],
    *,
    prompt_profile: str,
    compiler_version: str,
    result_meta: dict[str, Any] | None = None,
    provider_verified_model_id: str | None = None,
    skill_version: str = "3.2.0",
) -> dict[str, Any]:
    refs = []
    for path_str in req.get("image_paths") or []:
        path = Path(path_str)
        refs.append({
            "path": str(path),
            "sha256": sha256_file(path) if path.is_file() else None,
        })
    result = result_meta or {}
    generation_completed = bool(result.get("generation_completed")) if result else False
    if req.get("dry_run"):
        generation_completed = False
    declared = req.get("declared_model_snapshot")
    model_id = req["requested_model_id"]
    lifecycle = req.get("model_lifecycle") or _model_lifecycle(model_id)
    warning = req.get("deprecation_warning") if "deprecation_warning" in req else _deprecation_warning(model_id)
    meta: dict[str, Any] = {
        "schema_version": "3.1",
        "provider": "openai",
        "model": model_id,
        "model_snapshot": declared,
        "requested_model_id": model_id,
        "model_lifecycle": lifecycle,
        "deprecation_warning": warning,
        "declared_model_snapshot": declared,
        "provider_verified_model_id": provider_verified_model_id,
        "generation_date_utc": datetime.now(timezone.utc).isoformat(),
        "mode": req["mode"],
        "prompt_profile": prompt_profile,
        "prompt_sha256": req["prompt_sha256"],
        "input_references": refs,
        "size": req["size"],
        "quality": req["quality"],
        "background": req.get("background"),
        "output_format": req.get("output_format"),
        "output_compression": req.get("output_compression"),
        "complexity": req.get("complexity"),
        # Normalization-presence provenance (compatible with generation_metadata.schema.json
        # which does not set additionalProperties:false). These arrays distinguish omitted
        # optional parameters from explicit nulls; they are not provider-verified fields.
        "omitted_parameters": list(req.get("omitted_parameters") or []),
        "explicit_null_parameters": list(req.get("explicit_null_parameters") or []),
        "compiler_version": compiler_version,
        "skill_version": skill_version,
        "seed": None,
        "dry_run": bool(req.get("dry_run")),
        "generation_completed": generation_completed,
        "result": result,
    }
    if req.get("n") is not None:
        meta["n"] = req["n"]
    return meta


def build_openai_client(**overrides: Any) -> Any:
    """Construct the official OpenAI client with AIPF executor safety defaults.

    Always forces ``max_retries=EXECUTOR_MAX_RETRIES`` (0) so the official SDK
    default of two automatic retries cannot authorize repeated paid requests.
    Credentials and optional ``http_client`` / ``base_url`` overrides are the
    caller's responsibility; this helper never reads secret stores.
    """
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise AdapterContractError(
            "OpenAI Python SDK is required for live/mocked SDK execution. "
            "Install with: pip install -e .[api]"
        ) from exc
    kwargs = dict(overrides)
    kwargs["max_retries"] = EXECUTOR_MAX_RETRIES
    return OpenAI(**kwargs)
