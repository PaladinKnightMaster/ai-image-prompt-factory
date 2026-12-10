"""Build-time staging of canonical Agent Skills into the installable package.

Canonical ownership remains ``skills/<name>/`` in the repository. Wheels and
sdists receive a derived copy under ``src/aipf/_skills/`` for installer use
without a checkout. Artistic skill content is not rewritten.
"""
from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import json
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
STAGE_ROOT = ROOT / "src" / "aipf" / "_skills"
SUPPORTED_SKILLS = ("ai-image-prompt-factory", "aipf-fairytale-noir")


def _iter_skill_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name == ".aipf-skill-install.json":
            continue
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        files.append(path)
    return files


def verify_skill_sources(*, root: Path | None = None) -> list[str]:
    root = ROOT if root is None else root
    errors: list[str] = []
    for name in SUPPORTED_SKILLS:
        skill_md = root / "skills" / name / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"missing canonical skill: skills/{name}/SKILL.md")
    return errors


def stage_skills(*, clean: bool = True, root: Path | None = None) -> Path:
    root = ROOT if root is None else root
    stage_root = (root / "src" / "aipf" / "_skills") if root != ROOT else STAGE_ROOT
    errors = verify_skill_sources(root=root)
    if errors:
        raise SystemExit("Skill staging failed:\n- " + "\n- ".join(errors))
    if clean and stage_root.exists():
        shutil.rmtree(stage_root)
    stage_root.mkdir(parents=True, exist_ok=True)
    (stage_root / "README").write_text(
        "Derived copy of canonical Agent Skills for wheel/sdist installers.\n"
        "Canonical sources remain under repository skills/.\n"
        "pip/wheel installation does not register skills with Cursor by itself;\n"
        "run `aipf skills install` into a project `.agents/skills/` directory.\n",
        encoding="utf-8",
    )
    inventory: list[dict[str, str | int]] = []
    for name in SUPPORTED_SKILLS:
        src = root / "skills" / name
        dest = stage_root / name
        shutil.copytree(
            src,
            dest,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".aipf-skill-install.json"),
        )
        for path in _iter_skill_files(dest):
            rel = path.relative_to(stage_root).as_posix()
            data = path.read_bytes()
            inventory.append(
                {
                    "path": rel,
                    "bytes": len(data),
                    "sha256": sha256(data).hexdigest(),
                }
            )
    manifest = {
        "description": "Staged Agent Skills derived from repository skills/",
        "skills": list(SUPPORTED_SKILLS),
        "file_count": len(inventory),
        "total_bytes": sum(int(row["bytes"]) for row in inventory),
        "files": inventory,
    }
    (stage_root / "skill_inventory.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return stage_root


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "verify":
        errors = verify_skill_sources()
        if errors:
            print("FAIL")
            for err in errors:
                print("-", err)
            return 1
        print(f"OK {len(SUPPORTED_SKILLS)} skills")
        return 0
    stage_skills()
    print(f"staged skills into {STAGE_ROOT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
