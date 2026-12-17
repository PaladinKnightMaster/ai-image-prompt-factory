#!/usr/bin/env python3
"""Explicit GPT Image raster API executor with reproducibility metadata.

Compilation is separate from execution. Without --execute this script performs a
credential-free dry run. No unsupported seed, input_fidelity, SVG/GIF format,
or fallback model is invented.

Dry-run and SDK execution share the same normalized request representation from
aipf.model_adapter. Admitted execution targets:
  Active:
    - gpt-image-2.6-sunburst (default)
    - gpt-image-2.6-flare
  Deprecated legacy transition (announced shutdown 2027-02-10; never substituted):
    - gpt-image-2
    - gpt-image-2-2026-04-21

This CLI remains a single-output executor (persists data[0] to --output) and
does not expose multi-output --n. Long-option abbreviation is disabled so
argv presence tracking cannot silently omit accepted flags. Live SDK calls use
max_retries=0 to prevent unauthorized automatic paid retries.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from aipf.model_adapter import (
    DEFAULT_MODEL_ID,
    OMITTED,
    AdapterContractError,
    build_generation_metadata,
    build_openai_client,
    materialize_sdk_kwargs,
    normalize_request,
    persist_api_result,
    resolve_cli_output_path,
)


def read_prompt(args) -> str:
    # strip() preserved for backward-compatible CLI whitespace semantics;
    # normalize_request also strips so both paths stay consistent.
    if args.prompt_file:
        return Path(args.prompt_file).read_text(encoding="utf-8").strip()
    if args.prompt:
        return args.prompt.strip()
    raise SystemExit("Provide --prompt or --prompt-file")


def _flag_present(argv: list[str], flag: str) -> bool:
    """Exact long-option presence (safe because allow_abbrev=False on the parser)."""
    return any(t == flag or t.startswith(f"{flag}=") for t in argv)


def _snapshot_was_explicit(argv: list[str]) -> bool:
    return _flag_present(argv, "--model-snapshot")


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description=(
            "GPT Image raster dry-run / single-output execute helper "
            "(no network unless --execute)."
        ),
        # Disable long-option abbreviation so exact argv presence tracking
        # (e.g. --output-format vs a truncated --output-f) cannot diverge from
        # what ArgumentParser accepted.
        allow_abbrev=False,
    )
    ap.add_argument("--prompt")
    ap.add_argument("--prompt-file")
    ap.add_argument(
        "--image",
        action="append",
        help="Reference image path; 1 to 16 images switch API call to edit mode",
    )
    ap.add_argument(
        "--model",
        default=os.getenv("OPENAI_IMAGE_MODEL", DEFAULT_MODEL_ID),
        help=(
            "Admitted execution model id. Active: gpt-image-2.6-sunburst (default), "
            "gpt-image-2.6-flare. Deprecated legacy (shutdown 2027-02-10): "
            "gpt-image-2, gpt-image-2-2026-04-21."
        ),
    )
    # Provenance marks a snapshot as declared only when --model-snapshot appears
    # on argv (see _snapshot_was_explicit). An env label alone is not an explicit
    # declaration and is never treated as provider-verified.
    ap.add_argument(
        "--model-snapshot",
        default=os.getenv("OPENAI_IMAGE_MODEL_SNAPSHOT"),
        help=(
            "Optional snapshot label for provenance (legacy gpt-image-2 supports "
            "gpt-image-2-2026-04-21; gpt-image-2.6-* publish no dated snapshots)."
        ),
    )
    ap.add_argument("--size", default="auto")
    ap.add_argument(
        "--quality",
        choices=["low", "medium", "high", "xhigh", "max", "auto"],
        default="auto",
        help="xhigh and max are supported on gpt-image-2.6-* models only.",
    )
    ap.add_argument(
        "--complexity",
        choices=["low", "medium", "high"],
        help="Optional reasoning complexity on gpt-image-2.6-* models only.",
    )
    ap.add_argument(
        "--output-format",
        choices=["png", "webp", "jpeg"],
        help="Optional raster output format (provider default: png). svg/gif out of scope.",
    )
    ap.add_argument(
        "--output-compression",
        type=int,
        help="Optional compression (0-100); requires --output-format jpeg or webp.",
    )
    ap.add_argument("--background", choices=["transparent", "opaque", "auto"])
    # Default is resolved after format normalization when --output is omitted.
    ap.add_argument(
        "--output",
        default=None,
        help=(
            "Single output path. When omitted: aipf-output.png|.jpg|.webp from "
            "effective output_format (png default). Explicit paths must use a "
            "compatible extension."
        ),
    )
    ap.add_argument(
        "--prompt-profile",
        choices=["compact", "standard", "extended"],
        default="standard",
    )
    ap.add_argument("--compiler-version", default="3.2.0")
    ap.add_argument("--metadata-output", help="Write generation/dry-run metadata JSON")
    ap.add_argument(
        "--execute",
        action="store_true",
        help="Actually call the API. Omit for dry-run payload inspection.",
    )
    return ap


def _write_metadata_file(path: str | None, metadata: dict) -> None:
    if not path:
        return
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)
    prompt = read_prompt(args)
    # Only an explicit --model-snapshot CLI flag counts as a declared snapshot.
    # Env labels must not make alias requests look dated-snapshot-verified.
    snapshot_explicit = _snapshot_was_explicit(argv)
    output_explicit = _flag_present(argv, "--output")

    try:
        req = normalize_request(
            prompt=prompt,
            model=args.model,
            model_snapshot=args.model_snapshot if snapshot_explicit or args.model_snapshot is not None else OMITTED,
            size=args.size,
            quality=args.quality,
            background=args.background if _flag_present(argv, "--background") else OMITTED,
            output_format=args.output_format if _flag_present(argv, "--output-format") else OMITTED,
            output_compression=(
                args.output_compression if _flag_present(argv, "--output-compression") else OMITTED
            ),
            complexity=args.complexity if _flag_present(argv, "--complexity") else OMITTED,
            images=args.image if _flag_present(argv, "--image") else OMITTED,
            execute=bool(args.execute),
            snapshot_explicit=snapshot_explicit,
        )
        output_path = resolve_cli_output_path(
            output=args.output,
            output_explicit=output_explicit,
            output_format=req.get("output_format"),
        )
    except AdapterContractError as exc:
        raise SystemExit(str(exc)) from exc

    if req.get("deprecation_warning"):
        print(f"WARNING: {req['deprecation_warning']}", file=sys.stderr)

    payload = {
        "mode": req["mode"],
        "model": req["execution_model_id"],
        "model_lifecycle": req["model_lifecycle"],
        "model_snapshot": req["declared_model_snapshot"],
        "prompt": req["prompt"],
        "size": req["size"],
        "quality": req["quality"],
        "output": str(output_path),
        "sdk_params": dict(req["effective_request"]),
    }
    if req.get("deprecation_warning"):
        payload["deprecation_warning"] = req["deprecation_warning"]
    for opt in ("background", "output_format", "output_compression", "complexity"):
        if req.get(opt) is not None:
            payload[opt] = req[opt]
    if req["image_paths"]:
        payload["images"] = list(req["image_paths"])

    if not args.execute:
        metadata = build_generation_metadata(
            req,
            prompt_profile=args.prompt_profile,
            compiler_version=args.compiler_version,
        )
        _write_metadata_file(args.metadata_output, metadata)
        print(json.dumps({"dry_run": True, **payload, "metadata": metadata}, ensure_ascii=False, indent=2))
        return

    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY is required with --execute")
    try:
        client = build_openai_client()
    except AdapterContractError as exc:
        raise SystemExit(str(exc)) from exc

    try:
        kwargs, handles = materialize_sdk_kwargs(req)
    except OSError as exc:
        raise SystemExit(f"reference image unreadable: {exc}") from exc
    try:
        if req["mode"] == "edit":
            result = client.images.edit(**kwargs)
        else:
            result = client.images.generate(**kwargs)
    finally:
        for handle in handles:
            handle.close()

    try:
        result_meta = persist_api_result(
            result,
            output_path,
            expected_format=req.get("output_format"),
        )
    except AdapterContractError as exc:
        raise SystemExit(str(exc)) from exc

    generation_completed = bool(result_meta.get("generation_completed"))
    metadata = build_generation_metadata(
        req,
        prompt_profile=args.prompt_profile,
        compiler_version=args.compiler_version,
        result_meta=result_meta,
        provider_verified_model_id=None,
    )
    _write_metadata_file(args.metadata_output, metadata)
    if not generation_completed:
        raise SystemExit(
            json.dumps(
                {
                    "error": "generation_incomplete",
                    "result": result_meta,
                    "metadata": metadata,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    print(json.dumps({"result": result_meta, "metadata": metadata}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
