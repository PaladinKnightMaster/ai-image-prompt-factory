"""Project-local Agent Skills installation helpers for AIPF.

Canonical skill sources live under repository ``skills/``. Installed wheels
may also ship a derived copy under ``aipf/_skills`` for installer use.
Host discovery paths such as ``.agents/skills/`` receive installer-owned
copies. Python package installation does not register Cursor/Agent Skills by
itself — run ``aipf skills install`` after installing the engine.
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
    origin: str = "checkout"  # checkout | packaged | source-root


def repository_root_from_package() -> Path | None:
    """Best-effort checkout root when running from an editable/source tree."""
    candidate = Path(__file__).resolve().parents[2]
    if (candidate / "skills").is_dir() and (candidate / "pyproject.toml").is_file():
        return candidate
    return None


def packaged_skills_root() -> Path | None:
    """Filesystem path to wheel-staged skills under ``aipf/_skills``, if present."""
    root = Path(__file__).resolve().parent / "_skills"
    if (root / "ai-image-prompt-factory" / "SKILL.md").is_file():
        return root
    return None


def _sources_from_skills_dir(skills_dir: Path, *, origin: str) -> list[SkillSource]:
    out: list[SkillSource] = []
    for name in SUPPORTED_SKILLS:
        path = skills_dir / name
        if (path / "SKILL.md").is_file():
            out.append(SkillSource(name=name, path=path, origin=origin))
    return out


def discover_skill_sources(repo_root: Path | None = None) -> list[SkillSource]:
    """Resolve skill sources with precedence: explicit root → checkout → packaged."""
    if repo_root is not None:
        root = Path(repo_root)
        skills_dir = root / "skills"
        if skills_dir.is_dir():
            found = _sources_from_skills_dir(skills_dir, origin="source-root")
            if found:
                return found
        # Allow pointing --source-root directly at a directory that already
        # contains skill folders (including packaged `_skills` materializations).
        direct = _sources_from_skills_dir(root, origin="source-root")
        if direct:
            return direct

    checkout = repository_root_from_package()
    if checkout is not None:
        found = _sources_from_skills_dir(checkout / "skills", origin="checkout")
        if found:
            return found

    packaged = packaged_skills_root()
    if packaged is not None:
        return _sources_from_skills_dir(packaged, origin="packaged")
    return []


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
        "source_origin": skill.origin,
        "installed_path": str(destination.as_posix()),
        "managed": True,
    }


def _copy_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(
        src,
        dst,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".aipf-skill-install.json"),
    )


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
    sources = {s.name: s for s in discover_skill_sources(repo_root=repo_root)}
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
                    "source_origin": src.origin,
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
                "source_origin": src.origin,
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
    sources = {s.name: s for s in discover_skill_sources(repo_root=repo_root)}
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
                "source_origin": src.origin,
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
    sources = discover_skill_sources(repo_root=repo_root)
    dest_root = resolve_project_destination(root, destination_rel)
    rows = []
    # Always report supported skill slots, even if a source is missing.
    by_name = {s.name: s for s in sources}
    for name in SUPPORTED_SKILLS:
        src = by_name.get(name)
        target = dest_root / name
        marker = target / INSTALL_MARKER
        rows.append(
            {
                "skill": name,
                "canonical": str(src.path) if src else None,
                "source_origin": src.origin if src else None,
                "source_available": src is not None,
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
