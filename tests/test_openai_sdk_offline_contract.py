"""PAR-HQ-04: real OpenAI Python SDK offline contract verification.

Uses the official ``openai`` package with ``httpx.MockTransport`` so no network
access occurs. Synthetic credentials only. Requires the optional ``[api]`` extra
(``openai>=2.0``). LIVE_PROVIDER_EXECUTION_NOT_VERIFIED.
"""
from __future__ import annotations

import base64
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

openai = pytest.importorskip("openai")
httpx = pytest.importorskip("httpx")

from aipf.model_adapter import (  # noqa: E402
    EXECUTOR_MAX_RETRIES,
    AdapterContractError,
    build_openai_client,
    materialize_sdk_kwargs,
    normalize_request,
    persist_api_result,
)

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "raster"


def _fixture(name: str) -> bytes:
    return (FIXTURES / name).read_bytes()


def _b64(name: str) -> str:
    return base64.b64encode(_fixture(name)).decode("ascii")


class RecordingTransport:
    """httpx-compatible mock transport that records serialized requests."""

    def __init__(self, responder):
        self.calls: list[dict] = []
        self._responder = responder
        self._transport = httpx.MockTransport(self._handle)

    def _handle(self, request: httpx.Request) -> httpx.Response:
        ctype = request.headers.get("content-type", "")
        body = request.content or b""
        rec: dict = {
            "method": request.method,
            "url": str(request.url),
            "path": request.url.path,
            "content_type": ctype,
            "body_len": len(body),
        }
        if "application/json" in ctype:
            rec["json"] = json.loads(body.decode("utf-8"))
        else:
            text = body.decode("latin-1", errors="replace")
            rec["multipart_disposition_headers"] = [
                line for line in text.split("\r\n") if line.lower().startswith("content-disposition:")
            ]
        self.calls.append(rec)
        return self._responder(request, rec)

    @property
    def transport(self) -> httpx.MockTransport:
        return self._transport


def _client(recording: RecordingTransport) -> openai.OpenAI:
    return build_openai_client(
        api_key="sk-test-offline-only-not-a-real-credential",
        http_client=httpx.Client(transport=recording.transport),
    )


def test_sdk_version_and_executor_max_retries_zero():
    assert openai.__version__
    # Official docs: default max_retries=2; AIPF forces 0.
    client = build_openai_client(api_key="sk-test-offline-only")
    assert client.max_retries == EXECUTOR_MAX_RETRIES == 0


def test_build_openai_client_forces_zero_even_if_override_requested():
    client = build_openai_client(api_key="sk-test-offline-only", max_retries=5)
    assert client.max_retries == 0


@pytest.mark.parametrize(
    "model,quality,complexity,output_format,size,background,compression",
    [
        ("gpt-image-2.6-sunburst", "xhigh", "low", "jpeg", "2160x3840", "opaque", 85),
        ("gpt-image-2.6-flare", "max", "high", "webp", "3840x2160", "transparent", 75),
    ],
)
def test_real_sdk_generate_serialization_offline(
    model, quality, complexity, output_format, size, background, compression, tmp_path
):
    fixture_name = {"png": "valid_1x1.png", "jpeg": "valid_1x1.jpg", "webp": "valid_1x1.webp"}[output_format]

    def respond(request, rec):
        assert request.method == "POST"
        assert request.url.path.endswith("/images/generations")
        payload = rec["json"]
        assert payload["model"] == model
        assert payload["prompt"] == "sdk generate"
        assert payload["size"] == size
        assert payload["quality"] == quality
        assert payload["complexity"] == complexity
        assert payload["output_format"] == output_format
        assert payload["output_compression"] == compression
        assert payload["background"] == background
        assert "input_fidelity" not in payload
        assert "seed" not in payload
        return httpx.Response(200, json={"created": 1, "data": [{"b64_json": _b64(fixture_name)}]})

    recording = RecordingTransport(respond)
    client = _client(recording)
    req = normalize_request(
        prompt="sdk generate",
        model=model,
        size=size,
        quality=quality,
        complexity=complexity,
        output_format=output_format,
        output_compression=compression,
        background=background,
        execute=True,
    )
    kwargs = dict(req["effective_request"])
    result = client.images.generate(**kwargs)
    out = tmp_path / f"out.{ 'jpg' if output_format == 'jpeg' else output_format }"
    meta = persist_api_result(result, out, expected_format=output_format)
    assert meta["generation_completed"] is True
    assert out.read_bytes() == _fixture(fixture_name)
    assert len(recording.calls) == 1
    assert recording.calls[0]["json"]["model"] == model


@pytest.mark.parametrize("model", ["gpt-image-2.6-sunburst", "gpt-image-2.6-flare"])
def test_real_sdk_edit_multipart_serialization_offline(model, tmp_path):
    ref = FIXTURES / "ref_edit.png"
    webp_b64 = _b64("valid_1x1.webp")

    def respond(request, rec):
        assert request.method == "POST"
        assert request.url.path.endswith("/images/edits")
        assert "multipart" in (rec["content_type"] or "")
        headers = "\n".join(rec["multipart_disposition_headers"]).lower()
        assert 'name="model"' in headers
        assert 'name="prompt"' in headers
        assert 'name="image"' in headers or 'name="image[]"' in headers
        assert "input_fidelity" not in headers
        assert "seed" not in headers
        return httpx.Response(200, json={"created": 1, "data": [{"b64_json": webp_b64}]})

    recording = RecordingTransport(respond)
    client = _client(recording)
    req = normalize_request(
        prompt="sdk edit",
        model=model,
        size="2160x3840",
        quality="max",
        complexity="high",
        output_format="webp",
        output_compression=90,
        background="transparent",
        images=[str(ref)],
        execute=True,
    )
    kwargs, handles = materialize_sdk_kwargs(req)
    try:
        result = client.images.edit(**kwargs)
    finally:
        for h in handles:
            h.close()
    out = tmp_path / "edit.webp"
    meta = persist_api_result(result, out, expected_format="webp")
    assert meta["generation_completed"] is True
    assert out.read_bytes() == _fixture("valid_1x1.webp")
    assert len(recording.calls) == 1


def test_real_sdk_max_retries_zero_on_429(tmp_path):
    attempts = []

    def respond(request, rec):
        attempts.append(str(request.url))
        return httpx.Response(
            429,
            json={"error": {"message": "rate limited", "type": "rate_limit_error"}},
        )

    recording = RecordingTransport(respond)
    client = _client(recording)
    with pytest.raises(openai.RateLimitError):
        client.images.generate(model="gpt-image-2.6-sunburst", prompt="retry probe")
    assert len(attempts) == 1


def test_default_sdk_would_retry_without_aipf_helper():
    """Control: official SDK default max_retries=2 yields 3 attempts on 429."""
    attempts = []

    def respond(request: httpx.Request) -> httpx.Response:
        attempts.append(str(request.url))
        return httpx.Response(
            429,
            json={"error": {"message": "rate limited", "type": "rate_limit_error"}},
        )

    client = openai.OpenAI(
        api_key="sk-test-offline-only",
        http_client=httpx.Client(transport=httpx.MockTransport(respond), timeout=1.0),
    )
    assert client.max_retries == 2
    with pytest.raises(openai.RateLimitError):
        client.images.generate(model="gpt-image-2.6-sunburst", prompt="default retry")
    assert len(attempts) == 3
