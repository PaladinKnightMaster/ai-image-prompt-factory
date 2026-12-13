"""Tests for Agent Skills installation helpers and CLI."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from aipf.skills_install import (  # noqa: E402
    INSTALL_MARKER,
    discover_skill_sources,
    install_skills,
    status_skills,
    uninstall_skills,
)


def test_canonical_sources_present():
    sources = {s.name: s for s in discover_skill_sources(repo_root=ROOT)}
    assert "ai-image-prompt-factory" in sources
    assert "aipf-fairytale-noir" in sources
    general = sources["ai-image-prompt-factory"].path / "SKILL.md"
    text = general.read_text(encoding="utf-8")
    assert text.startswith("---")
    assert "name: ai-image-prompt-factory" in text
    assert "engine-discovery.md" in text
    assert (sources["ai-image-prompt-factory"].path / "references" / "engine-discovery.md").is_file()


def test_dry_run_and_install_uninstall(tmp_path: Path):
    project = tmp_path / "proj"
    project.mkdir()
    plan = install_skills(project_root=project, repo_root=ROOT, dry_run=True)
    assert plan["ok"]
    assert plan["dry_run"] is True
    assert not (project / ".agents" / "skills").exists()

    result = install_skills(project_root=project, repo_root=ROOT, dry_run=False)
    assert result["ok"]
    dest = project / ".agents" / "skills" / "ai-image-prompt-factory"
    assert (dest / "SKILL.md").is_file()
    assert (dest / INSTALL_MARKER).is_file()
    marker = json.loads((dest / INSTALL_MARKER).read_text(encoding="utf-8"))
    assert marker["managed"] is True
    assert marker["skill_name"] == "ai-image-prompt-factory"

    st = status_skills(project_root=project, repo_root=ROOT)
    by_name = {r["skill"]: r for r in st["skills"]}
    assert by_name["ai-image-prompt-factory"]["installed"] is True
    assert by_name["ai-image-prompt-factory"]["installer_managed"] is True

    # collision with unmanaged directory
    foreign = project / ".agents" / "skills" / "foreign-skill"
    foreign.mkdir()
    (foreign / "SKILL.md").write_text("---\nname: foreign-skill\ndescription: x\n---\n", encoding="utf-8")
    # reinstall same managed skill OK; colliding unmanaged name not in supported list

    # create unmanaged copy of supported name
    unmanaged = project / ".agents" / "skills" / "aipf-fairytale-noir"
    # remove managed then create unmanaged without marker
    uninstall_skills(project_root=project, skills=["aipf-fairytale-noir"])
    unmanaged.mkdir(parents=True, exist_ok=True)
    (unmanaged / "SKILL.md").write_text("---\nname: aipf-fairytale-noir\ndescription: x\n---\n", encoding="utf-8")
    blocked = install_skills(
        project_root=project,
        skills=["aipf-fairytale-noir"],
        repo_root=ROOT,
        force=False,
    )
    assert blocked["ok"] is False
    assert any("collision" in e for e in blocked["errors"])

    forced = install_skills(
        project_root=project,
        skills=["aipf-fairytale-noir"],
        repo_root=ROOT,
        force=True,
    )
    assert forced["ok"] is True
    assert (unmanaged / INSTALL_MARKER).is_file()

    removed = uninstall_skills(project_root=project, dry_run=False)
    assert removed["ok"] is True
    assert not (project / ".agents" / "skills" / "ai-image-prompt-factory").exists()


def test_uninstall_refuses_unmanaged(tmp_path: Path):
    project = tmp_path / "proj"
    target = project / ".agents" / "skills" / "ai-image-prompt-factory"
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text("---\nname: ai-image-prompt-factory\ndescription: x\n---\n", encoding="utf-8")
    result = uninstall_skills(project_root=project, skills=["ai-image-prompt-factory"])
    assert result["ok"] is False
    assert target.is_dir()


def test_cli_skills_dry_run():
    import os

    cmd = [
        sys.executable,
        "-m",
        "aipf.cli",
        "skills",
        "install",
        "--dry-run",
        "--project-root",
        str(ROOT),
    ]
    full = os.environ.copy()
    full["PYTHONPATH"] = str(ROOT / "src")
    proc = subprocess.run(cmd, cwd=str(ROOT), env=full, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, proc.stderr
    data = json.loads(proc.stdout)
    assert data["ok"] is True
    assert data["dry_run"] is True


def test_cli_install_into_foreign_project(tmp_path: Path):
    import os

    project = tmp_path / "foreign"
    project.mkdir()
    full = os.environ.copy()
    full["PYTHONPATH"] = str(ROOT / "src")
    cmd = [
        sys.executable,
        "-m",
        "aipf.cli",
        "skills",
        "install",
        "--project-root",
        str(project),
        "--source-root",
        str(ROOT),
    ]
    proc = subprocess.run(cmd, cwd=str(ROOT), env=full, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, proc.stderr + proc.stdout
    data = json.loads(proc.stdout)
    assert data["ok"] is True
    assert (project / ".agents" / "skills" / "ai-image-prompt-factory" / "SKILL.md").is_file()
    assert (project / ".agents" / "skills" / "aipf-fairytale-noir" / "references" / "foundation.md").is_file()
    assert (
        project / ".agents" / "skills" / "aipf-fairytale-noir" / "references" / "selective_visual_hierarchy.md"
    ).is_file()
    assert (
        project / ".agents" / "skills" / "aipf-fairytale-noir" / "references" / "positive-constraints-and-lighting.md"
    ).is_file()


def test_stage_and_packaged_skill_install(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    sys.path.insert(0, str(ROOT))
    from aipf_packaging.stage_skills import stage_skills
    from aipf import skills_install as si

    staged = stage_skills(root=ROOT)
    assert (staged / "ai-image-prompt-factory" / "SKILL.md").is_file()
    assert (staged / "skill_inventory.json").is_file()

    # Simulate wheel-only resolution: no checkout root, packaged `_skills` present.
    monkeypatch.setattr(si, "repository_root_from_package", lambda: None)
    monkeypatch.setattr(si, "packaged_skills_root", lambda: staged)
    sources = {s.name: s for s in si.discover_skill_sources(repo_root=None)}
    assert sources["aipf-fairytale-noir"].origin == "packaged"

    project = tmp_path / "wheel-user"
    project.mkdir()
    result = si.install_skills(project_root=project, repo_root=None, dry_run=False)
    assert result["ok"] is True
    assert result["installed"][0]["source_origin"] == "packaged"
    assert (project / ".agents" / "skills" / "aipf-fairytale-noir" / "references" / "foundation.md").is_file()
    assert (
        project / ".agents" / "skills" / "aipf-fairytale-noir" / "references" / "selective_visual_hierarchy.md"
    ).is_file()
