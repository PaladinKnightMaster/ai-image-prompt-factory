"""Offline GPT Image 2 request-contract tests (no network, no credentials)."""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import io
import json
import sys
import types
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]

from aipf.model_adapter import (
    ACTIVE_MODEL_IDS,
    DEFAULT_MODEL_ID,
    DEPRECATED_MODEL_IDS,
    OMITTED,
    SUPPORTED_MODEL_IDS,
    AdapterContractError,
    build_generation_metadata,
    build_sdk_kwargs,
    load_gpt_image_2_adapter,
    materialize_sdk_kwargs,
    normalize_request,
    persist_api_result,
    resolve_cli_output_path,
    sniff_raster_format,
)

FIXTURES = ROOT / "tests" / "fixtures" / "raster"


def _fixture_bytes(name: str) -> bytes:
    return (FIXTURES / name).read_bytes()


def _load_generate_api():
    path = ROOT / "scripts" / "generate_api.py"
    spec = importlib.util.spec_from_file_location("generate_api_under_test", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _png_bytes() -> bytes:
    # Minimal valid 1x1 PNG
    return base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
    )


def _write_png(path: Path) -> Path:
    path.write_bytes(_png_bytes())
    return path


class FakeImages:
    def __init__(self):
        self.generate_calls = []
        self.edit_calls = []

    def generate(self, **kwargs):
        self.generate_calls.append(dict(kwargs))
        return SimpleNamespace(
            data=[SimpleNamespace(b64_json=base64.b64encode(b"fake-png").decode("ascii"), url=None)]
        )

    def edit(self, **kwargs):
        self.edit_calls.append(dict(kwargs))
        return SimpleNamespace(
            data=[SimpleNamespace(b64_json=base64.b64encode(b"fake-edit").decode("ascii"), url=None)]
        )


class FakeClient:
    def __init__(self):
        self.images = FakeImages()


def test_adapter_record_loads_and_lists_verified_targets():
    adapter = load_gpt_image_2_adapter()
    assert adapter["version"] == "2.0.1"
    assert adapter["model"] == "gpt-image-2.6-sunburst"
    assert DEFAULT_MODEL_ID == "gpt-image-2.6-sunburst"
    assert set(ACTIVE_MODEL_IDS) == {"gpt-image-2.6-sunburst", "gpt-image-2.6-flare"}
    assert set(DEPRECATED_MODEL_IDS) == {"gpt-image-2", "gpt-image-2-2026-04-21"}
    assert set(SUPPORTED_MODEL_IDS) == {
        "gpt-image-2.6-sunburst",
        "gpt-image-2.6-flare",
        "gpt-image-2",
        "gpt-image-2-2026-04-21",
    }
    contract = adapter["request_contract"]
    assert contract["default_model_id"] == "gpt-image-2.6-sunburst"
    assert set(contract["active_model_ids"]) == {"gpt-image-2.6-sunburst", "gpt-image-2.6-flare"}
    assert set(contract["deprecated_model_ids"]) == {"gpt-image-2", "gpt-image-2-2026-04-21"}
    assert set(contract["verified_model_ids"]) == {
        "gpt-image-2.6-sunburst",
        "gpt-image-2.6-flare",
        "gpt-image-2",
        "gpt-image-2-2026-04-21",
    }


def test_default_path_is_dry_run_normalize():
    req = normalize_request(
        prompt="  hello world  ",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background=None,
        images=None,
        execute=False,
    )
    assert req["dry_run"] is True
    assert req["mode"] == "generate"
    assert req["prompt"] == "hello world"
    assert req["prompt_sha256"] == hashlib.sha256(b"hello world").hexdigest()
    assert "image" not in build_sdk_kwargs(req)


def test_generate_normalization_omits_auto_transport_fields():
    req = normalize_request(
        prompt="subject",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background="auto",
        images=None,
        execute=False,
    )
    kwargs = build_sdk_kwargs(req)
    assert kwargs == {"model": "gpt-image-2", "prompt": "subject"}
    assert req["effective_request"]["model"] == "gpt-image-2"
    assert req["effective_request"]["prompt"] == "subject"
    assert "size" not in req["effective_request"]
    assert "quality" not in req["effective_request"]
    assert "background" not in req["effective_request"]


def test_edit_normalization_one_image(tmp_path):
    image = _write_png(tmp_path / "ref.png")
    req = normalize_request(
        prompt="edit me",
        model="gpt-image-2-2026-04-21",
        model_snapshot="gpt-image-2-2026-04-21",
        size="1024x1024",
        quality="high",
        background="opaque",
        images=[str(image)],
        execute=False,
    )
    assert req["mode"] == "edit"
    assert req["image_paths"] == [str(image.resolve())]
    kwargs = build_sdk_kwargs(req)
    assert kwargs["model"] == "gpt-image-2-2026-04-21"
    assert kwargs["prompt"] == "edit me"
    assert kwargs["size"] == "1024x1024"
    assert kwargs["quality"] == "high"
    assert kwargs["background"] == "opaque"
    assert kwargs["image"] == str(image.resolve())


def test_edit_normalization_multiple_images(tmp_path):
    a = _write_png(tmp_path / "a.png")
    b = _write_png(tmp_path / "b.png")
    req = normalize_request(
        prompt="compose",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="medium",
        background=None,
        images=[str(a), str(b)],
        execute=False,
    )
    kwargs = build_sdk_kwargs(req)
    assert kwargs["image"] == [str(a.resolve()), str(b.resolve())]
    assert kwargs["quality"] == "medium"
    assert "background" not in kwargs


def test_alias_versus_exact_snapshot_provenance():
    # Default CLI/env snapshot label must not make an alias look like a dated-snapshot request.
    alias_default = normalize_request(
        prompt="p",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background=None,
        images=None,
        execute=False,
        snapshot_explicit=False,
    )
    alias_explicit = normalize_request(
        prompt="p",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background=None,
        images=None,
        execute=False,
        snapshot_explicit=True,
    )
    exact = normalize_request(
        prompt="p",
        model="gpt-image-2-2026-04-21",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background=None,
        images=None,
        execute=False,
        snapshot_explicit=True,
    )
    alias_meta = build_generation_metadata(alias_default, prompt_profile="standard", compiler_version="3.2.0")
    alias_explicit_meta = build_generation_metadata(
        alias_explicit, prompt_profile="standard", compiler_version="3.2.0"
    )
    exact_meta = build_generation_metadata(exact, prompt_profile="standard", compiler_version="3.2.0")

    assert alias_meta["requested_model_id"] == "gpt-image-2"
    assert alias_meta["declared_model_snapshot"] is None
    assert alias_meta["model_snapshot"] is None
    assert alias_meta["provider_verified_model_id"] is None
    assert alias_meta["model"] == "gpt-image-2"
    assert alias_meta["dry_run"] is True
    assert alias_meta["generation_completed"] is False

    assert alias_explicit_meta["declared_model_snapshot"] == "gpt-image-2-2026-04-21"
    assert exact_meta["requested_model_id"] == "gpt-image-2-2026-04-21"
    assert exact_meta["declared_model_snapshot"] == "gpt-image-2-2026-04-21"
    assert exact_meta["provider_verified_model_id"] is None


def test_prompt_hash_matches_transmitted_prompt():
    req = normalize_request(
        prompt="  spaced  ",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background=None,
        images=None,
        execute=False,
    )
    kwargs = build_sdk_kwargs(req)
    meta = build_generation_metadata(req, prompt_profile="standard", compiler_version="3.2.0")
    assert kwargs["prompt"] == "spaced"
    assert meta["prompt_sha256"] == hashlib.sha256(kwargs["prompt"].encode("utf-8")).hexdigest()
    assert meta["prompt_sha256"] == req["prompt_sha256"]


def test_mocked_sdk_argument_equivalence(tmp_path):
    image = _write_png(tmp_path / "ref.png")
    client = FakeClient()
    req = normalize_request(
        prompt="go",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="1024x1536",
        quality="low",
        background="opaque",
        images=[str(image)],
        execute=True,
    )
    assert req["dry_run"] is False
    kwargs = build_sdk_kwargs(req)
    # Transport may open handles later; normalized image paths must match kwargs paths.
    assert kwargs["image"] == str(image.resolve())
    with open(kwargs["image"], "rb") as handle:
        client.images.edit(**{**kwargs, "image": handle})
    call = client.images.edit_calls[0]
    for key in ("model", "prompt", "size", "quality", "background"):
        assert call[key] == kwargs[key]
    assert call["image"] is not None


def test_unknown_model_rejected():
    with pytest.raises(AdapterContractError, match="unsupported model"):
        normalize_request(
            prompt="x",
            model="gpt-image-2.5",
            model_snapshot="gpt-image-2-2026-04-21",
            size="auto",
            quality="auto",
            background=None,
            images=None,
            execute=False,
        )


def test_unsupported_parameter_rejected():
    with pytest.raises(AdapterContractError, match="unsupported"):
        normalize_request(
            prompt="x",
            model="gpt-image-2",
            model_snapshot="gpt-image-2-2026-04-21",
            size="auto",
            quality="ultra",
            background=None,
            images=None,
            execute=False,
        )


def test_missing_image_rejected(tmp_path):
    missing = tmp_path / "gone.png"
    with pytest.raises(AdapterContractError, match="reference image"):
        normalize_request(
            prompt="x",
            model="gpt-image-2",
            model_snapshot="gpt-image-2-2026-04-21",
            size="auto",
            quality="auto",
            background=None,
            images=[str(missing)],
            execute=False,
        )


def test_unreadable_image_rejected(tmp_path):
    path = tmp_path / "dir_not_file"
    path.mkdir()
    with pytest.raises(AdapterContractError, match="reference image"):
        normalize_request(
            prompt="x",
            model="gpt-image-2",
            model_snapshot="gpt-image-2-2026-04-21",
            size="auto",
            quality="auto",
            background=None,
            images=[str(path)],
            execute=False,
        )


def test_empty_api_output_not_success(tmp_path):
    out = tmp_path / "out.png"
    with pytest.raises(AdapterContractError, match="empty"):
        persist_api_result(SimpleNamespace(data=[]), out)


def test_malformed_base64_not_success(tmp_path):
    out = tmp_path / "out.png"
    result = SimpleNamespace(data=[SimpleNamespace(b64_json="%%%not-base64%%%", url=None)])
    with pytest.raises(AdapterContractError, match="base64"):
        persist_api_result(result, out)
    assert not out.exists()


def test_unrecognized_response_structure_not_success(tmp_path):
    out = tmp_path / "out.png"
    result = SimpleNamespace(data=[SimpleNamespace()])
    with pytest.raises(AdapterContractError, match="recognized"):
        persist_api_result(result, out)
    assert not out.exists()


def test_url_only_output_recorded_without_claiming_saved_file(tmp_path):
    out = tmp_path / "out.png"
    result = SimpleNamespace(data=[SimpleNamespace(b64_json=None, url="https://example.test/img.png")])
    meta = persist_api_result(result, out)
    assert meta["transport"] == "url"
    assert meta["url"] == "https://example.test/img.png"
    assert meta["generation_completed"] is False
    assert "saved" not in meta
    assert not out.exists()


def test_failed_local_write_not_success(tmp_path, monkeypatch):
    out = tmp_path / "blocked" / "out.png"
    payload = base64.b64encode(b"ok").decode("ascii")
    result = SimpleNamespace(data=[SimpleNamespace(b64_json=payload, url=None)])

    def boom(*_a, **_k):
        raise OSError("disk full")

    monkeypatch.setattr(Path, "write_bytes", boom)
    with pytest.raises(AdapterContractError, match="write"):
        persist_api_result(result, out)


def test_dry_run_and_execute_share_effective_request(tmp_path):
    image = _write_png(tmp_path / "ref.png")
    common = dict(
        prompt="same",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="1024x1024",
        quality="medium",
        background="opaque",
        images=[str(image)],
    )
    dry = normalize_request(**common, execute=False)
    live = normalize_request(**common, execute=True)
    assert dry["effective_request"] == live["effective_request"]
    assert build_sdk_kwargs(dry) == build_sdk_kwargs(live)


def test_legacy_whitespace_strip_semantics_preserved():
    req = normalize_request(
        prompt="\n  line  \n",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background=None,
        images=None,
        execute=False,
    )
    assert req["prompt"] == "line"


def test_generation_completed_flag_on_saved_b64(tmp_path):
    out = tmp_path / "out.png"
    payload = base64.b64encode(b"img-bytes").decode("ascii")
    result = SimpleNamespace(data=[SimpleNamespace(b64_json=payload, url=None)])
    result_meta = persist_api_result(result, out)
    req = normalize_request(
        prompt="p",
        model="gpt-image-2",
        model_snapshot="gpt-image-2-2026-04-21",
        size="auto",
        quality="auto",
        background=None,
        images=None,
        execute=True,
    )
    meta = build_generation_metadata(
        req,
        prompt_profile="standard",
        compiler_version="3.2.0",
        result_meta=result_meta,
        provider_verified_model_id=None,
    )
    assert meta["dry_run"] is False
    assert meta["generation_completed"] is True
    assert out.exists()
    assert result_meta["output_sha256"] == hashlib.sha256(b"img-bytes").hexdigest()


def test_adapter_json_roundtrip_fields_present():
    adapter = load_gpt_image_2_adapter()
    contract = adapter["request_contract"]
    assert "modes" in contract
    assert set(contract["modes"]) == {"generate", "edit"}
    assert "quality" in contract["parameters"]
    assert "size" in contract["parameters"]
    assert "background" in contract["parameters"]
    assert contract.get("seed_supported") is False


# --- CLI entry-point regressions (scripts/generate_api.py) ---


class _RecordingImages:
    def __init__(self, result):
        self.generate_calls = []
        self.edit_calls = []
        self._result = result

    def generate(self, **kwargs):
        self.generate_calls.append(dict(kwargs))
        return self._result

    def edit(self, **kwargs):
        image = kwargs.get("image")
        recorded = dict(kwargs)
        if isinstance(image, list):
            recorded["_image_kind"] = "list"
            recorded["_image_count"] = len(image)
            recorded["_image_are_binary_io"] = all(hasattr(h, "read") for h in image)
            for h in image:
                try:
                    h.close()
                except Exception:
                    pass
        elif image is not None:
            recorded["_image_kind"] = "single"
            recorded["_image_are_binary_io"] = hasattr(image, "read")
            try:
                image.close()
            except Exception:
                pass
        self.edit_calls.append(recorded)
        return self._result


class _RecordingClient:
    def __init__(self, result):
        self.images = _RecordingImages(result)


def _install_fake_openai(monkeypatch, client):
    fake = types.ModuleType("openai")
    # Accept OpenAI(**kwargs) including max_retries=0 from build_openai_client.
    fake.OpenAI = lambda **_kwargs: client
    monkeypatch.setitem(sys.modules, "openai", fake)
    return fake


def test_cli_default_invocation_is_dry_run(monkeypatch, capsys, tmp_path):
    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_IMAGE_MODEL_SNAPSHOT", raising=False)
    meta_path = tmp_path / "meta.json"
    client = _RecordingClient(SimpleNamespace(data=[]))
    _install_fake_openai(monkeypatch, client)
    gen.main([
        "--prompt", "  synthetic dry-run  ",
        "--metadata-output", str(meta_path),
    ])
    out = json.loads(capsys.readouterr().out)
    assert out["dry_run"] is True
    assert out["prompt"] == "synthetic dry-run"
    assert out["metadata"]["dry_run"] is True
    assert out["metadata"]["generation_completed"] is False
    assert out["metadata"]["provider_verified_model_id"] is None
    assert client.images.generate_calls == []
    assert client.images.edit_calls == []
    assert meta_path.is_file()


def test_cli_env_snapshot_is_not_explicit_declaration(monkeypatch, capsys, tmp_path):
    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_IMAGE_MODEL", raising=False)
    monkeypatch.setenv("OPENAI_IMAGE_MODEL_SNAPSHOT", "gpt-image-2-2026-04-21")
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    meta_path = tmp_path / "meta.json"
    gen.main(["--prompt", "env default", "--metadata-output", str(meta_path)])
    out = json.loads(capsys.readouterr().out)
    assert out["metadata"]["requested_model_id"] == "gpt-image-2.6-sunburst"
    assert out["metadata"]["model_lifecycle"] == "active"
    assert out["metadata"]["declared_model_snapshot"] is None
    assert out["metadata"]["model_snapshot"] is None
    assert out["metadata"]["provider_verified_model_id"] is None


def test_cli_explicit_model_snapshot_is_declared_not_provider_verified(monkeypatch, capsys):
    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_IMAGE_MODEL_SNAPSHOT", raising=False)
    gen.main([
        "--prompt", "explicit",
        "--model", "gpt-image-2",
        "--model-snapshot", "gpt-image-2-2026-04-21",
    ])
    out = json.loads(capsys.readouterr().out)
    assert out["metadata"]["requested_model_id"] == "gpt-image-2"
    assert out["metadata"]["declared_model_snapshot"] == "gpt-image-2-2026-04-21"
    assert out["metadata"]["model_snapshot"] == "gpt-image-2-2026-04-21"
    assert out["metadata"]["provider_verified_model_id"] is None


def test_cli_unsupported_model_exits_before_sdk(monkeypatch):
    gen = _load_generate_api()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key-not-real")
    client = _RecordingClient(SimpleNamespace(data=[]))
    _install_fake_openai(monkeypatch, client)
    with pytest.raises(SystemExit, match="unsupported model"):
        gen.main(["--prompt", "x", "--model", "gpt-image-2.5", "--execute"])
    assert client.images.generate_calls == []
    assert client.images.edit_calls == []


def test_cli_missing_reference_image_exits_before_sdk(monkeypatch, tmp_path):
    gen = _load_generate_api()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key-not-real")
    client = _RecordingClient(SimpleNamespace(data=[]))
    _install_fake_openai(monkeypatch, client)
    missing = tmp_path / "gone.png"
    with pytest.raises(SystemExit, match="reference image"):
        gen.main([
            "--prompt", "x",
            "--image", str(missing),
            "--execute",
        ])
    assert client.images.generate_calls == []
    assert client.images.edit_calls == []


def test_cli_mocked_generate_keeps_provider_verified_null(monkeypatch, tmp_path, capsys):
    gen = _load_generate_api()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key-not-real")
    monkeypatch.delenv("OPENAI_IMAGE_MODEL_SNAPSHOT", raising=False)
    png = _fixture_bytes("valid_1x1.png")
    result = SimpleNamespace(
        data=[SimpleNamespace(b64_json=base64.b64encode(png).decode("ascii"), url=None)]
    )
    client = _RecordingClient(result)
    _install_fake_openai(monkeypatch, client)
    out = tmp_path / "out.png"
    meta_path = tmp_path / "meta.json"
    gen.main([
        "--prompt", "generate path",
        "--size", "1024x1024",
        "--quality", "high",
        "--execute",
        "--output", str(out),
        "--metadata-output", str(meta_path),
    ])
    printed = json.loads(capsys.readouterr().out)
    assert client.images.generate_calls
    assert printed["metadata"]["provider_verified_model_id"] is None
    assert printed["metadata"]["generation_completed"] is True
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    assert meta["provider_verified_model_id"] is None
    assert out.read_bytes() == png
    assert sniff_raster_format(out.read_bytes()) == "png"


def test_cli_url_only_output_exits_nonzero_incomplete(monkeypatch, tmp_path):
    gen = _load_generate_api()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key-not-real")
    result = SimpleNamespace(
        data=[SimpleNamespace(b64_json=None, url="https://example.test/img.png")]
    )
    client = _RecordingClient(result)
    _install_fake_openai(monkeypatch, client)
    out = tmp_path / "out.png"
    meta_path = tmp_path / "meta.json"
    with pytest.raises(SystemExit) as excinfo:
        gen.main([
            "--prompt", "url only",
            "--execute",
            "--output", str(out),
            "--metadata-output", str(meta_path),
        ])
    payload = json.loads(str(excinfo.value))
    assert payload["error"] == "generation_incomplete"
    assert payload["result"]["generation_completed"] is False
    assert payload["metadata"]["generation_completed"] is False
    assert "saved" not in payload["result"]
    assert not out.exists()
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    assert meta["generation_completed"] is False


def test_cli_multiple_images_sdk_handle_list_shape(monkeypatch, tmp_path, capsys):
    gen = _load_generate_api()
    monkeypatch.setenv("OPENAI_API_KEY", "test-key-not-real")
    a = _write_png(tmp_path / "a.png")
    b = _write_png(tmp_path / "b.png")
    png = _fixture_bytes("valid_1x1.png")
    result = SimpleNamespace(
        data=[SimpleNamespace(b64_json=base64.b64encode(png).decode("ascii"), url=None)]
    )
    client = _RecordingClient(result)
    _install_fake_openai(monkeypatch, client)
    out = tmp_path / "edit.png"
    gen.main([
        "--prompt", "edit many",
        "--image", str(a),
        "--image", str(b),
        "--execute",
        "--output", str(out),
    ])
    call = client.images.edit_calls[-1]
    assert call["_image_kind"] == "list"
    assert call["_image_count"] == 2
    assert call["_image_are_binary_io"] is True
    assert out.read_bytes() == png
    # Also verify materialize_sdk_kwargs shape independently.
    req = normalize_request(
        prompt="edit many",
        model="gpt-image-2",
        model_snapshot=None,
        size="auto",
        quality="auto",
        background=None,
        images=[str(a), str(b)],
        execute=True,
    )
    kwargs, handles = materialize_sdk_kwargs(req)
    try:
        assert isinstance(kwargs["image"], list)
        assert len(kwargs["image"]) == 2
        assert all(isinstance(h, io.BufferedReader) or hasattr(h, "read") for h in kwargs["image"])
    finally:
        for h in handles:
            h.close()
    _ = capsys.readouterr()


# --- Provider adapter refresh regression matrix (AIPF-PROVIDER-ADAPTER-REFRESH-01 / CVD-ENG-08) ---
# Expected values are stated independently of adapter constants to guard against tautological tests.


def test_matrix_a_sunburst_normalization():
    req = normalize_request(
        prompt="ceramic teapot on linen table",
        model="gpt-image-2.6-sunburst",
        size="1536x1024",
        quality="xhigh",
        complexity="medium",
        output_format="webp",
        output_compression=85,
        background="opaque",
        n=2,
        execute=False,
    )
    assert req["mode"] == "generate"
    assert req["requested_model_id"] == "gpt-image-2.6-sunburst"
    assert req["execution_model_id"] == "gpt-image-2.6-sunburst"
    assert req["model_lifecycle"] == "active"
    assert req["deprecation_warning"] is None
    assert req["declared_model_snapshot"] is None
    assert build_sdk_kwargs(req) == {
        "model": "gpt-image-2.6-sunburst",
        "prompt": "ceramic teapot on linen table",
        "size": "1536x1024",
        "quality": "xhigh",
        "complexity": "medium",
        "output_format": "webp",
        "output_compression": 85,
        "background": "opaque",
        "n": 2,
    }


def test_matrix_b_flare_normalization():
    req = normalize_request(
        prompt="matte stoneware bowl in soft daylight",
        model="gpt-image-2.6-flare",
        quality="max",
        complexity="high",
        output_format="png",
        background="transparent",
    )
    assert req["requested_model_id"] == "gpt-image-2.6-flare"
    assert req["execution_model_id"] == "gpt-image-2.6-flare"
    assert req["model_lifecycle"] == "active"
    assert req["deprecation_warning"] is None
    kwargs = build_sdk_kwargs(req)
    assert kwargs["model"] == "gpt-image-2.6-flare"
    assert kwargs["quality"] == "max"
    assert kwargs["complexity"] == "high"
    assert kwargs["output_format"] == "png"
    assert kwargs["background"] == "transparent"
    assert "input_fidelity" not in kwargs
    assert "seed" not in kwargs


def test_matrix_c_default_model_is_sunburst(monkeypatch, capsys):
    req = normalize_request(prompt="default target check")
    assert req["requested_model_id"] == "gpt-image-2.6-sunburst"
    assert req["execution_model_id"] == "gpt-image-2.6-sunburst"
    assert req["model_lifecycle"] == "active"

    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_IMAGE_MODEL", raising=False)
    monkeypatch.delenv("OPENAI_IMAGE_MODEL_SNAPSHOT", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    gen.main(["--prompt", "cli default target"])
    out = json.loads(capsys.readouterr().out)
    assert out["model"] == "gpt-image-2.6-sunburst"
    assert out["sdk_params"] == {
        "model": "gpt-image-2.6-sunburst",
        "prompt": "cli default target",
    }


@pytest.mark.parametrize(
    "legacy_model,expected_snapshot",
    [
        ("gpt-image-2", None),
        ("gpt-image-2-2026-04-21", "gpt-image-2-2026-04-21"),
    ],
)
def test_matrix_d_explicit_deprecated_model_not_silently_substituted(
    legacy_model, expected_snapshot, monkeypatch, capsys
):
    req = normalize_request(prompt="legacy check", model=legacy_model)
    assert req["requested_model_id"] == legacy_model
    assert req["execution_model_id"] == legacy_model
    assert req["model_lifecycle"] == "deprecated"
    assert req["deprecation_warning"] is not None
    assert "2027-02-10" in req["deprecation_warning"]
    assert req["declared_model_snapshot"] == expected_snapshot

    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    gen.main(["--prompt", "legacy cli", "--model", legacy_model])
    captured = capsys.readouterr()
    assert "2027-02-10" in captured.err
    out = json.loads(captured.out)
    assert out["model"] == legacy_model
    assert out["model_lifecycle"] == "deprecated"
    assert "2027-02-10" in out["metadata"]["deprecation_warning"]


@pytest.mark.parametrize(
    "bad_model",
    [
        "gpt-image-2.5",
        "gpt-image-2.5-2026-09-01",
        "gpt-image-2.6",
        "gpt-image-2.6-sunburst-2026-11-04",
        "gpt-image-1.5",
        "gpt-image-1-mini",
        "gpt-image-1",
        "chatgpt-image-latest",
        "gpt-image-3",
        "dall-e-3",
        "",
    ],
)
def test_matrix_e_unknown_and_unadmitted_models_rejected(bad_model):
    with pytest.raises(AdapterContractError, match="unsupported model"):
        normalize_request(prompt="x", model=bad_model)


@pytest.mark.parametrize("model", ["gpt-image-2.6-sunburst", "gpt-image-2.6-flare"])
@pytest.mark.parametrize("quality", ["low", "medium", "high", "xhigh", "max", "auto"])
def test_matrix_f_v26_qualities_accepted(model, quality):
    req = normalize_request(prompt="q", model=model, quality=quality)
    assert req["quality"] == quality
    if quality == "auto":
        assert "quality" not in req["effective_request"]
    else:
        assert req["effective_request"]["quality"] == quality


@pytest.mark.parametrize("model", ["gpt-image-2", "gpt-image-2-2026-04-21"])
@pytest.mark.parametrize("quality", ["xhigh", "max"])
def test_matrix_f_legacy_v2_rejects_v26_only_qualities(model, quality):
    with pytest.raises(AdapterContractError, match="unsupported quality"):
        normalize_request(prompt="q", model=model, quality=quality)


@pytest.mark.parametrize("model", ["gpt-image-2.6-sunburst", "gpt-image-2.6-flare"])
def test_matrix_f_complexity_supported_on_v26_only(model):
    for level in ("low", "medium", "high"):
        req = normalize_request(prompt="c", model=model, complexity=level)
        assert req["effective_request"]["complexity"] == level
    with pytest.raises(AdapterContractError, match="unsupported complexity"):
        normalize_request(prompt="c", model=model, complexity="xhigh")


@pytest.mark.parametrize("model", ["gpt-image-2", "gpt-image-2-2026-04-21"])
def test_matrix_f_complexity_rejected_on_legacy_v2(model):
    with pytest.raises(AdapterContractError, match="complexity"):
        normalize_request(prompt="c", model=model, complexity="low")


@pytest.mark.parametrize(
    "model",
    ["gpt-image-2.6-sunburst", "gpt-image-2.6-flare", "gpt-image-2", "gpt-image-2-2026-04-21"],
)
def test_matrix_g_h_portrait_and_landscape_4k_accepted(model):
    portrait = normalize_request(prompt="p", model=model, size="2160x3840")
    landscape = normalize_request(prompt="p", model=model, size="3840x2160")
    assert portrait["effective_request"]["size"] == "2160x3840"
    assert landscape["effective_request"]["size"] == "3840x2160"


def test_matrix_i_rejects_512x512():
    with pytest.raises(AdapterContractError, match="655360"):
        normalize_request(prompt="p", model="gpt-image-2.6-sunburst", size="512x512")


@pytest.mark.parametrize(
    "valid_size",
    [
        "auto",
        "1024x1024",
        "1536x1024",
        "1024x1536",
        "1024x640",   # exact minimum 655,360 px landscape
        "640x1024",   # exact minimum 655,360 px portrait
        "1280x512",   # exact minimum 655,360 px (ratio 2.5)
        "512x1280",   # exact minimum 655,360 px (ratio 1:2.5)
        "816x816",    # smallest square >= 655,360 px (665,856 px)
        "2880x2880",  # exact maximum 8,294,400 px square
        "3840x2160",  # exact maximum 8,294,400 px landscape
        "2160x3840",  # exact maximum 8,294,400 px portrait
        "3072x1024",  # exact 3:1 aspect ratio
        "1024x3072",  # exact 1:3 aspect ratio
        "3840x1280",  # exact 3:1 at max edge
        "1280x3840",  # exact 1:3 at max edge
    ],
)
def test_matrix_j_valid_size_boundaries(valid_size):
    req = normalize_request(prompt="s", model="gpt-image-2.6-sunburst", size=valid_size)
    assert req["size"] == valid_size


@pytest.mark.parametrize(
    "invalid_size,pattern",
    [
        ("512x512", "655360"),
        ("800x800", "655360"),    # 640,000 px < 655,360
        ("800x816", "655360"),    # 652,800 px < 655,360
        ("1024x624", "655360"),   # 638,976 px < 655,360
        ("624x1024", "655360"),
        ("3840x2176", "8294400"), # 8,355,840 px > 8,294,400
        ("2176x3840", "8294400"),
        ("2896x2880", "8294400"), # 8,340,480 px > 8,294,400
        ("3856x1296", "3840"),    # width > 3840
        ("1296x3856", "3840"),    # height > 3840
        ("3088x1024", "aspect ratio"),  # > 3:1
        ("1024x3088", "aspect ratio"),  # < 1:3
        ("3840x1264", "aspect ratio"),  # > 3:1
        ("1264x3840", "aspect ratio"),  # < 1:3
        ("0x1024", "unsupported size"),
        ("-1024x1024", "unsupported size"),
        ("01024x1024", "unsupported size"),
        ("1024X1024", "unsupported size"),
        ("1024x1024 ", "unsupported size"),
        ("1024×1024", "unsupported size"),
        ("1024²x1024", "unsupported size"),
        ("", "unsupported size"),
    ],
)
def test_matrix_j_invalid_size_boundaries(invalid_size, pattern):
    with pytest.raises(AdapterContractError, match=pattern):
        normalize_request(prompt="s", model="gpt-image-2.6-sunburst", size=invalid_size)


@pytest.mark.parametrize("bad_div", ["1000x1000", "1025x1024", "1024x1030", "2160x3839", "1920x1080"])
def test_matrix_k_non_multiple_of_16_rejected_without_rounding(bad_div):
    # 1920x1080: 1080 % 16 == 8 -> must be rejected, never silently rounded to 1920x1088.
    with pytest.raises(AdapterContractError, match="multiples of 16"):
        normalize_request(prompt="s", model="gpt-image-2.6-sunburst", size=bad_div)


def test_matrix_l_output_format_and_background_compatibility():
    # Transparent allowed with png, webp, or omitted (provider default png).
    for fmt in (OMITTED, None, "png", "webp"):
        req = normalize_request(prompt="t", background="transparent", output_format=fmt)
        assert req["effective_request"]["background"] == "transparent"
    # Transparent rejected with jpeg (no silent coercion).
    with pytest.raises(AdapterContractError, match="incompatible"):
        normalize_request(prompt="t", background="transparent", output_format="jpeg")
    # Opaque and auto allowed with jpeg.
    req_opaque = normalize_request(prompt="t", background="opaque", output_format="jpeg")
    assert req_opaque["effective_request"]["output_format"] == "jpeg"
    assert req_opaque["effective_request"]["background"] == "opaque"
    # Out-of-scope vector/animated formats rejected explicitly.
    for oos in ("svg", "gif"):
        with pytest.raises(AdapterContractError, match="out of scope"):
            normalize_request(prompt="t", output_format=oos)


def test_matrix_m_output_compression_applicability():
    for fmt in ("jpeg", "webp"):
        for comp in (0, 50, 100):
            req = normalize_request(prompt="c", output_format=fmt, output_compression=comp)
            assert req["effective_request"]["output_compression"] == comp
    # Rejected on png or omitted/null (default png) — no silent coercion.
    for fmt in (OMITTED, None, "png"):
        with pytest.raises(AdapterContractError, match="jpeg.*webp"):
            normalize_request(prompt="c", output_format=fmt, output_compression=80)
    # Out-of-range and non-int/bool rejected.
    for bad in (-1, 101, True, False, 50.5, "80"):
        with pytest.raises(AdapterContractError, match="output_compression"):
            normalize_request(prompt="c", output_format="webp", output_compression=bad)  # type: ignore[arg-type]


def test_matrix_n_omitted_vs_null_vs_default_and_unsupported_params():
    req_omitted = normalize_request(prompt="n")
    assert set(req_omitted["omitted_parameters"]) == {
        "background",
        "complexity",
        "images",
        "model_snapshot",
        "n",
        "output_compression",
        "output_format",
    }
    assert req_omitted["explicit_null_parameters"] == []
    assert req_omitted["effective_request"] == {"model": "gpt-image-2.6-sunburst", "prompt": "n"}

    req_null = normalize_request(
        prompt="n",
        background=None,
        complexity=None,
        output_format=None,
        output_compression=None,
        n=None,
        model_snapshot=None,
        images=None,
    )
    assert req_null["omitted_parameters"] == []
    assert set(req_null["explicit_null_parameters"]) == {
        "background",
        "complexity",
        "images",
        "model_snapshot",
        "n",
        "output_compression",
        "output_format",
    }
    assert "input_fidelity" not in req_null["effective_request"]
    assert "seed" not in req_null["effective_request"]

    # n bounds 1..10
    assert normalize_request(prompt="n", n=1)["effective_request"]["n"] == 1
    assert normalize_request(prompt="n", n=10)["effective_request"]["n"] == 10
    for bad_n in (0, 11, -1, True, 1.5, "2"):
        with pytest.raises(AdapterContractError, match="unsupported n"):
            normalize_request(prompt="n", n=bad_n)  # type: ignore[arg-type]

    # Empty and overly long prompts rejected.
    with pytest.raises(AdapterContractError, match="empty"):
        normalize_request(prompt="   ")
    with pytest.raises(AdapterContractError, match="32000"):
        normalize_request(prompt="a" * 32001)

    # Unsupported keyword arguments (seed, input_fidelity) fail closed.
    with pytest.raises(TypeError):
        normalize_request(prompt="n", seed=42)  # type: ignore[call-arg]
    with pytest.raises(TypeError):
        normalize_request(prompt="n", input_fidelity="high")  # type: ignore[call-arg]


def test_matrix_o_p_edit_image_count_limit(tmp_path):
    paths = [_write_png(tmp_path / f"img_{i}.png") for i in range(16)]
    req_16 = normalize_request(prompt="edit 16", images=[str(p) for p in paths])
    assert req_16["mode"] == "edit"
    assert len(req_16["image_paths"]) == 16
    extra = _write_png(tmp_path / "img_16.png")
    with pytest.raises(AdapterContractError, match="16"):
        normalize_request(prompt="edit 17", images=[str(p) for p in (*paths, extra)])


def test_matrix_q_r_cli_dry_run_and_mocked_v26_execute(monkeypatch, tmp_path, capsys):
    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_IMAGE_MODEL", raising=False)
    monkeypatch.delenv("OPENAI_IMAGE_MODEL_SNAPSHOT", raising=False)

    # Q: credential-free dry-run with new v2.6 flags.
    gen.main([
        "--prompt", "editorial ceramic",
        "--model", "gpt-image-2.6-flare",
        "--size", "2160x3840",
        "--quality", "xhigh",
        "--complexity", "low",
        "--output-format", "webp",
        "--output-compression", "80",
        "--background", "transparent",
    ])
    dry = json.loads(capsys.readouterr().out)
    assert dry["dry_run"] is True
    assert dry["sdk_params"] == {
        "model": "gpt-image-2.6-flare",
        "prompt": "editorial ceramic",
        "size": "2160x3840",
        "quality": "xhigh",
        "complexity": "low",
        "output_format": "webp",
        "output_compression": 80,
        "background": "transparent",
    }

    # Unsupported combination fails before checking OPENAI_API_KEY or SDK.
    with pytest.raises(SystemExit, match="incompatible"):
        gen.main([
            "--prompt", "bad",
            "--background", "transparent",
            "--output-format", "jpeg",
            "--execute",
        ])

    # R: mocked edit execution with Sunburst default (no network).
    ref = _write_png(tmp_path / "ref.png")
    out_file = tmp_path / "out.webp"
    webp = _fixture_bytes("valid_1x1.webp")
    monkeypatch.setenv("OPENAI_API_KEY", "synthetic-test-token")
    client = _RecordingClient(
        SimpleNamespace(data=[SimpleNamespace(b64_json=base64.b64encode(webp).decode("ascii"), url=None)])
    )
    _install_fake_openai(monkeypatch, client)
    gen.main([
        "--prompt", "relight gently",
        "--image", str(ref),
        "--size", "2160x3840",
        "--quality", "max",
        "--complexity", "high",
        "--output-format", "webp",
        "--output-compression", "90",
        "--execute",
        "--output", str(out_file),
    ])
    _ = capsys.readouterr()
    call = client.images.edit_calls[-1]
    assert call["model"] == "gpt-image-2.6-sunburst"
    assert call["size"] == "2160x3840"
    assert call["quality"] == "max"
    assert call["complexity"] == "high"
    assert call["output_format"] == "webp"
    assert call["output_compression"] == 90
    assert call["_image_kind"] == "single"
    assert "input_fidelity" not in call
    assert "seed" not in call
    assert out_file.read_bytes() == webp
    assert sniff_raster_format(out_file.read_bytes()) == "webp"


def test_matrix_s_packaged_adapter_resource_resolution(monkeypatch, tmp_path):
    # Explicit root works and rejects missing / invalid JSON.
    adapter_from_root = load_gpt_image_2_adapter(root=ROOT)
    assert adapter_from_root["version"] == "2.0.1"

    empty_root = tmp_path / "empty"
    empty_root.mkdir()
    with pytest.raises(AdapterContractError, match="unavailable"):
        load_gpt_image_2_adapter(root=empty_root)

    bad_root = tmp_path / "bad_json"
    bad_file = bad_root / "references" / "core" / "gpt_image_2_adapter.json"
    bad_file.parent.mkdir(parents=True)
    bad_file.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(AdapterContractError, match="invalid JSON"):
        load_gpt_image_2_adapter(root=bad_root)

    # Simulated installed wheel (no source checkout, loads via load_resource_json).
    import aipf.model_adapter as ma
    import aipf.resources as res

    staged = tmp_path / "staged_pkg" / "references" / "core" / "gpt_image_2_adapter.json"
    staged.parent.mkdir(parents=True)
    staged.write_bytes((ROOT / "references" / "core" / "gpt_image_2_adapter.json").read_bytes())

    monkeypatch.setattr(res, "source_checkout_root", lambda: None)
    monkeypatch.setattr(res, "_packaged_root", lambda: tmp_path / "staged_pkg")
    monkeypatch.setattr(ma, "__file__", str(tmp_path / "nowhere" / "aipf" / "model_adapter.py"))
    loaded = load_gpt_image_2_adapter()
    assert loaded["version"] == "2.0.1"
    assert loaded["request_contract"]["default_model_id"] == "gpt-image-2.6-sunburst"

    # Missing staged resource reports clear AdapterContractError.
    monkeypatch.setattr(res, "_packaged_root", lambda: tmp_path / "missing_pkg")
    with pytest.raises(AdapterContractError, match="unavailable"):
        load_gpt_image_2_adapter()


def test_matrix_t_historical_provenance_and_snapshot_guards():
    # Active 2.6 models have no dated snapshots: explicit legacy snapshot on 2.6 fails closed.
    with pytest.raises(AdapterContractError, match="no dated snapshot"):
        normalize_request(
            prompt="snap",
            model="gpt-image-2.6-sunburst",
            model_snapshot="gpt-image-2-2026-04-21",
            snapshot_explicit=True,
        )
    # Implicit env snapshot on 2.6 is ignored rather than fabricated as declared.
    req = normalize_request(
        prompt="snap",
        model="gpt-image-2.6-sunburst",
        model_snapshot="gpt-image-2-2026-04-21",
        snapshot_explicit=False,
    )
    assert req["declared_model_snapshot"] is None
    # Historical gpt-image-2-2026-04-21 preserves exact requested model and snapshot in metadata.
    hist = normalize_request(prompt="hist", model="gpt-image-2-2026-04-21")
    meta = build_generation_metadata(hist, prompt_profile="standard", compiler_version="3.2.0")
    assert meta["model"] == "gpt-image-2-2026-04-21"
    assert meta["requested_model_id"] == "gpt-image-2-2026-04-21"
    assert meta["declared_model_snapshot"] == "gpt-image-2-2026-04-21"
    assert meta["provider_verified_model_id"] is None
    assert meta["model_lifecycle"] == "deprecated"
    # Normalization-presence arrays are persisted as provenance, not provider identity.
    assert "omitted_parameters" in meta
    assert "explicit_null_parameters" in meta
    assert isinstance(meta["omitted_parameters"], list)
    assert meta["provider_verified_model_id"] is None


# --- PAR-HQ-02 / PAR-HQ-03 / PAR-HQ-05 successor hardening ---


@pytest.mark.parametrize(
    "fmt,expected_name",
    [
        (None, "aipf-output.png"),
        ("png", "aipf-output.png"),
        ("jpeg", "aipf-output.jpg"),
        ("webp", "aipf-output.webp"),
    ],
)
def test_hq02_default_output_filename_by_format(fmt, expected_name):
    path = resolve_cli_output_path(output=None, output_explicit=False, output_format=fmt)
    assert path.name == expected_name


@pytest.mark.parametrize(
    "fmt,path",
    [
        ("png", "out.png"),
        ("jpeg", "out.jpg"),
        ("jpeg", "out.jpeg"),
        ("jpeg", "out.jpe"),
        ("webp", "out.webp"),
    ],
)
def test_hq02_compatible_explicit_output_paths(fmt, path):
    resolved = resolve_cli_output_path(output=path, output_explicit=True, output_format=fmt)
    assert str(resolved) == path


@pytest.mark.parametrize(
    "fmt,path",
    [
        ("png", "out.jpg"),
        ("jpeg", "out.png"),
        ("webp", "out.png"),
        ("webp", "out.jpg"),
        (None, "out.webp"),  # omitted format => provider default png
    ],
)
def test_hq02_incompatible_explicit_output_paths_fail_closed(fmt, path):
    with pytest.raises(AdapterContractError, match="incompatible"):
        resolve_cli_output_path(output=path, output_explicit=True, output_format=fmt)


def test_hq02_cli_incompatible_output_exits_before_credentials(monkeypatch, capsys):
    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(SystemExit, match="incompatible"):
        gen.main([
            "--prompt", "x",
            "--output-format", "webp",
            "--output", "aipf-output.png",
            "--execute",
        ])


def test_hq02_cli_omitted_output_defaults_by_format(monkeypatch, capsys, tmp_path):
    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.chdir(tmp_path)
    gen.main(["--prompt", "jpeg default name", "--output-format", "jpeg"])
    out = json.loads(capsys.readouterr().out)
    assert out["dry_run"] is True
    assert out["output"].endswith("aipf-output.jpg")
    assert out["output_format"] == "jpeg"


def test_hq03_parser_disables_long_option_abbreviation():
    gen = _load_generate_api()
    parser = gen.build_parser()
    assert parser.allow_abbrev is False
    with pytest.raises(SystemExit):
        parser.parse_args(["--prompt", "x", "--output-f", "webp"])


def test_hq03_equals_and_separate_flag_presence(monkeypatch, capsys):
    gen = _load_generate_api()
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    gen.main(["--prompt", "eq", "--output-format=webp", "--output-compression=70"])
    out = json.loads(capsys.readouterr().out)
    assert out["sdk_params"]["output_format"] == "webp"
    assert out["sdk_params"]["output_compression"] == 70
    gen.main([
        "--prompt", "sep",
        "--background", "opaque",
        "--complexity", "low",
        "--model", "gpt-image-2.6-flare",
    ])
    out2 = json.loads(capsys.readouterr().out)
    assert out2["sdk_params"]["background"] == "opaque"
    assert out2["sdk_params"]["complexity"] == "low"
    assert out2["model"] == "gpt-image-2.6-flare"
    gen.main([
        "--prompt", "snap",
        "--model", "gpt-image-2",
        "--model-snapshot", "gpt-image-2-2026-04-21",
    ])
    captured = capsys.readouterr()
    out3 = json.loads(captured.out)
    assert out3["model"] == "gpt-image-2"
    assert out3["metadata"]["declared_model_snapshot"] == "gpt-image-2-2026-04-21"


def test_hq05_valid_fixtures_and_wrong_format_rejection(tmp_path):
    png = _fixture_bytes("valid_1x1.png")
    jpg = _fixture_bytes("valid_1x1.jpg")
    webp = _fixture_bytes("valid_1x1.webp")
    assert sniff_raster_format(png) == "png"
    assert sniff_raster_format(jpg) == "jpeg"
    assert sniff_raster_format(webp) == "webp"

    out = tmp_path / "ok.webp"
    ok = persist_api_result(
        SimpleNamespace(data=[SimpleNamespace(b64_json=base64.b64encode(webp).decode("ascii"), url=None)]),
        out,
        expected_format="webp",
    )
    assert ok["generation_completed"] is True
    assert out.read_bytes() == webp
    assert ok["image_format_validation"]["depth"] == "magic_byte_signature_only"
    assert ok["image_format_validation"]["sniffed_format"] == "webp"

    bad = tmp_path / "bad.webp"
    with pytest.raises(AdapterContractError, match="signature"):
        persist_api_result(
            SimpleNamespace(data=[SimpleNamespace(b64_json=base64.b64encode(png).decode("ascii"), url=None)]),
            bad,
            expected_format="webp",
        )
    assert not bad.exists()

    truncated = tmp_path / "trunc.png"
    with pytest.raises(AdapterContractError, match="signature"):
        persist_api_result(
            SimpleNamespace(data=[SimpleNamespace(b64_json=base64.b64encode(b"WEBP").decode("ascii"), url=None)]),
            truncated,
            expected_format="webp",
        )
    assert not truncated.exists()

    with pytest.raises(AdapterContractError, match="empty data"):
        persist_api_result(SimpleNamespace(data=[]), tmp_path / "empty.png", expected_format="png")
    with pytest.raises(AdapterContractError, match="base64"):
        persist_api_result(
            SimpleNamespace(data=[SimpleNamespace(b64_json="%%%bad%%%", url=None)]),
            tmp_path / "mal.png",
            expected_format="png",
        )
