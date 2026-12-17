"""CRH-HQ-07: focused negative coverage for check_route_loads()."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))


def _run_check(tmp_path: Path, monkeypatch, map_obj=None, registry=None, route_files=None):
    """Execute check_route_loads against an isolated temp repo layout."""
    import validate_repo as vr

    routes_dir = tmp_path / "references" / "routes"
    routes_dir.mkdir(parents=True)
    core = tmp_path / "references" / "core"
    core.mkdir(parents=True)
    (core / "dummy.json").write_text("{}\n", encoding="utf-8")
    (tmp_path / "evaluation").mkdir()

    if map_obj is None:
        map_obj = {
            "tokens": {
                "core": {"path": "references/core", "kind": "directory"},
                "layout": {"path": "references/core/dummy.json", "kind": "file"},
                "evaluation": {"path": "evaluation", "kind": "directory"},
            }
        }
    (routes_dir / "loads_map.json").write_text(json.dumps(map_obj, indent=2) + "\n", encoding="utf-8")

    if registry is None:
        registry = {
            "routes": [
                {"id": "new_generation", "path": "references/routes/new_generation.json"},
                {"id": "design_layout", "path": "references/routes/design_layout.json"},
            ]
        }
    (routes_dir / "registry.json").write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")

    defaults = {
        "new_generation": {"id": "new_generation", "loads": ["core"]},
        "design_layout": {"id": "design_layout", "loads": ["layout"]},
    }
    route_files = route_files or defaults
    for name, obj in route_files.items():
        (routes_dir / f"{name}.json").write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")

    monkeypatch.setattr(vr, "ROOT", tmp_path)
    # load_json uses ROOT-relative paths
    errors: list[str] = []
    vr.check_route_loads(errors)
    return errors


def test_check_route_loads_ok_on_valid_fixture(tmp_path, monkeypatch):
    errors = _run_check(tmp_path, monkeypatch)
    assert errors == []


def test_unknown_loads_token(tmp_path, monkeypatch):
    errors = _run_check(
        tmp_path,
        monkeypatch,
        route_files={
            "new_generation": {"id": "new_generation", "loads": ["core"]},
            "design_layout": {"id": "design_layout", "loads": ["not_a_real_token"]},
        },
    )
    assert any("unknown loads token" in e for e in errors)


def test_missing_mapped_target(tmp_path, monkeypatch):
    errors = _run_check(
        tmp_path,
        monkeypatch,
        map_obj={
            "tokens": {
                "core": {"path": "references/core", "kind": "directory"},
                "layout": {"path": "references/core/does_not_exist.json", "kind": "file"},
            }
        },
    )
    assert any("maps to missing path" in e or "resolves to missing" in e for e in errors)


def test_invalid_mapping_metadata(tmp_path, monkeypatch):
    errors = _run_check(
        tmp_path,
        monkeypatch,
        map_obj={"tokens": {"core": "not-an-object", "layout": {"kind": "file"}}},
    )
    assert any("must be an object" in e or "missing path metadata" in e for e in errors)


def test_kind_mismatch_file_vs_directory(tmp_path, monkeypatch):
    errors = _run_check(
        tmp_path,
        monkeypatch,
        map_obj={
            "tokens": {
                "core": {"path": "references/core", "kind": "file"},
                "layout": {"path": "references/core/dummy.json", "kind": "directory"},
                "evaluation": {"path": "evaluation", "kind": "directory"},
            }
        },
    )
    assert any("kind=file but path is not a file" in e for e in errors)
    assert any("kind=directory but path is not a directory" in e for e in errors)


def test_duplicate_registry_route_id(tmp_path, monkeypatch):
    errors = _run_check(
        tmp_path,
        monkeypatch,
        registry={
            "routes": [
                {"id": "new_generation", "path": "references/routes/new_generation.json"},
                {"id": "new_generation", "path": "references/routes/design_layout.json"},
            ]
        },
    )
    assert any("duplicate route id" in e for e in errors)


def test_registry_declaration_identity_mismatch(tmp_path, monkeypatch):
    errors = _run_check(
        tmp_path,
        monkeypatch,
        route_files={
            "new_generation": {"id": "new_generation", "loads": ["core"]},
            "design_layout": {"id": "wrong_id", "loads": ["layout"]},
        },
    )
    assert any("contradicts registry id" in e for e in errors)


def test_invalid_kind_value(tmp_path, monkeypatch):
    errors = _run_check(
        tmp_path,
        monkeypatch,
        map_obj={
            "tokens": {
                "core": {"path": "references/core", "kind": "symlink"},
                "layout": {"path": "references/core/dummy.json", "kind": "file"},
            }
        },
    )
    assert any("invalid kind" in e for e in errors)
