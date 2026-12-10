"""Project-local Agent Skills installation helpers for AIPF.

Canonical skill sources live under repository ``skills/``. Host discovery
paths such as ``.agents/skills/`` receive installer-owned copies. Python
wheel installation does not register Cursor/Agent Skills by itself.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

INSTALL_MARKER = ".aipf-skill-install.json"
DEFAULT_PROJECT_REL = Path(".agents") / "skills"
SUPPORTED_SKILLS = ("ai-image-prompt-factory", "aipf-fairytale-noir")


@dataclass(frozen=True)
class SkillSource:
    name: str
    path: Path


def repository_root_from_package() -> Path | None:
    """Best-effort checkout root when running from an editable/source tree."""
    # src/aipf/skills_install.py -> src/aipf -> src -> root
    candidate = Path(__file__).resolve().parents[2]
    if (candidate / "skills").is_dir() and (candidate / "pyproject.toml").is_file():
        return candidate
    return None


def discover_skill_sources(repo_root: Path | None = None) -> list[SkillSource]:
    root = repo_root or repository_root_from_package()
    if root is None:
        return []
    skills_dir = root / "skills"
    out: list[SkillSource] = []
    for name in SUPPORTED_SKILLS:
        path = skills_dir / name
        if (path / "SKILL.md").is_file():
            out.append(SkillSource(name=name, path=path))
    return out


def resolve_project_destination(project_root: Path, dest_rel: Path | None = None) -> Path:
    rel = dest_rel or DEFAULT_PROJECT_REL
    if rel.is_absolute():
        raise ValueError("destination must be a project-relative path")
    return (project_root / rel).resolve()


def _marker_payload(skill: SkillSource, destination: Path) -> dict[str, Any]:
    return {
        "installer": "aipf.skills_install",
        "skill_name": skill.name,
        "canonical_source": str(skill.path.as_posix()),
        "installed_path": str(destination.as_posix()),
        "managed": True,
    }


def _copy_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def plan_install(
    *,
    project_root: Path,
    skills: Iterable[str] | None = None,
    destination_rel: Path | None = None,
    force: bool = False,
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Return an inspectable installation plan (dry-run friendly)."""
    root = Path(project_root).resolve()
    sources = {s.name: s for s in discover_skill_sources(repo_root=repo_root or root)}
    wanted = list(skills) if skills else list(SUPPORTED_SKILLS)
    dest_root = resolve_project_destination(root, destination_rel)
    actions: list[dict[str, Any]] = []
    errors: list[str] = []

    for name in wanted:
        src = sources.get(name)
        if src is None:
            errors.append(f"unknown or missing canonical skill: {name}")
            continue
        target = dest_root / name
        marker = target / INSTALL_MARKER
        exists = target.exists()
        managed = marker.is_file() if exists else False
        if exists and not managed and not force:
            actions.append(
                {
                    "skill": name,
                    "action": "collision",
                    "source": str(src.path),
                    "destination": str(target),
                    "error": "destination exists and is not installer-managed; refuse without --force",
                }
            )
            errors.append(f"collision: {target}")
            continue
        actions.append(
            {
                "skill": name,
                "action": "replace" if exists else "create",
                "source": str(src.path),
                "destination": str(target),
                "managed_overwrite": bool(exists and managed),
                "forced_overwrite": bool(exists and not managed and force),
            }
        )

    return {
        "project_root": str(root),
        "destination_root": str(dest_root),
        "dry_run": True,
        "actions": actions,
        "errors": errors,
        "ok": not errors,
    }


def install_skills(
    *,
    project_root: Path,
    skills: Iterable[str] | None = None,
    destination_rel: Path | None = None,
    force: bool = False,
    dry_run: bool = False,
    repo_root: Path | None = None,
) -> dict[str, Any]:
    plan = plan_install(
        project_root=project_root,
        skills=skills,
        destination_rel=destination_rel,
        force=force,
        repo_root=repo_root,
    )
    if dry_run:
        return plan
    if not plan["ok"]:
        plan["dry_run"] = False
        return plan

    root = Path(project_root).resolve()
    sources = {s.name: s for s in discover_skill_sources(repo_root=repo_root or root)}
    dest_root = Path(plan["destination_root"])
    dest_root.mkdir(parents=True, exist_ok=True)
    installed: list[dict[str, Any]] = []

    for action in plan["actions"]:
        if action["action"] == "collision":
            continue
        name = action["skill"]
        src = sources[name]
        target = dest_root / name
        _copy_tree(src.path, target)
        marker = target / INSTALL_MARKER
        marker.write_text(
            json.dumps(_marker_payload(src, target), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        installed.append(
            {
                "skill": name,
                "destination": str(target),
                "action": action["action"],
            }
        )

    return {
        "project_root": str(root),
        "destination_root": str(dest_root),
        "dry_run": False,
        "installed": installed,
        "errors": [],
        "ok": True,
    }


def status_skills(
    *,
    project_root: Path,
    destination_rel: Path | None = None,
    repo_root: Path | None = None,
) -> dict[str, Any]:
    root = Path(project_root).resolve()
    sources = discover_skill_sources(repo_root=repo_root or root)
    dest_root = resolve_project_destination(root, destination_rel)
    rows = []
    for src in sources:
        target = dest_root / src.name
        marker = target / INSTALL_MARKER
        rows.append(
            {
                "skill": src.name,
                "canonical": str(src.path),
                "installed": target.is_dir() and (target / "SKILL.md").is_file(),
                "installed_path": str(target) if target.exists() else None,
                "installer_managed": marker.is_file(),
            }
        )
    return {
        "project_root": str(root),
        "destination_root": str(dest_root),
        "skills": rows,
    }


def uninstall_skills(
    *,
    project_root: Path,
    skills: Iterable[str] | None = None,
    destination_rel: Path | None = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    root = Path(project_root).resolve()
    dest_root = resolve_project_destination(root, destination_rel)
    wanted = list(skills) if skills else list(SUPPORTED_SKILLS)
    actions: list[dict[str, Any]] = []
    errors: list[str] = []

    for name in wanted:
        target = dest_root / name
        marker = target / INSTALL_MARKER
        if not target.exists():
            actions.append({"skill": name, "action": "skip_missing", "destination": str(target)})
            continue
        if not marker.is_file():
            errors.append(f"refusing to remove non-managed skill directory: {target}")
            actions.append(
                {
                    "skill": name,
                    "action": "refuse_unmanaged",
                    "destination": str(target),
                }
            )
            continue
        actions.append({"skill": name, "action": "remove", "destination": str(target)})
        if not dry_run:
            shutil.rmtree(target)

    return {
        "project_root": str(root),
        "destination_root": str(dest_root),
        "dry_run": dry_run,
        "actions": actions,
        "errors": errors,
        "ok": not errors,
    }
