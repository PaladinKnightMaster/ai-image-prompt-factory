"""Native StylePack registry load, resolve, and list helpers."""
from __future__ import annotations

from jsonschema import Draft202012Validator

from .io import load_json

REGISTRY_PATH = "references/styles/registry.json"
SCHEMA_PATH = "data/schemas/style_pack.schema.json"


def style_registry() -> dict:
    return load_json(REGISTRY_PATH)


def list_style_packs() -> list[dict]:
    """Return registered StylePack summary rows (id, path, version, name, status)."""
    registry = style_registry()
    rows: list[dict] = []
    seen: set[str] = set()
    for entry in registry.get("packs", []):
        pid = entry.get("id")
        if not isinstance(pid, str) or not pid:
            raise ValueError("StylePack registry entry missing id")
        if pid in seen:
            raise ValueError(f"Duplicate StylePack registry id: {pid}")
        seen.add(pid)
        doc = load_style_pack_document(entry["path"])
        if doc.get("id") != pid:
            raise ValueError(
                f"StylePack document id {doc.get('id')!r} does not match registry id {pid!r}"
            )
        rows.append(
            {
                "id": pid,
                "path": entry["path"],
                "version": doc["version"],
                "name": doc["name"],
                "status": doc["status"],
            }
        )
    return rows


def load_style_pack_document(path: str) -> dict:
    doc = load_json(path)
    schema = load_json(SCHEMA_PATH)
    errors = sorted(Draft202012Validator(schema).iter_errors(doc), key=lambda e: list(e.path))
    if errors:
        msgs = "; ".join(
            f"{'.'.join(str(x) for x in e.path) or '$'}: {e.message}" for e in errors
        )
        raise ValueError(f"Invalid StylePack at {path}: {msgs}")
    return doc


def parse_style_ref(ref: str) -> tuple[str, str | None]:
    """Parse ``id`` or ``id@version`` selection tokens."""
    if not isinstance(ref, str) or not ref.strip():
        raise ValueError("StylePack reference must be a nonempty string")
    text = ref.strip()
    if "@" not in text:
        return text, None
    pid, _, ver = text.partition("@")
    if not pid or not ver:
        raise ValueError(f"Invalid StylePack reference {ref!r}; expected id or id@version")
    return pid, ver


def resolve_style_packs(spec: dict) -> list[dict]:
    """Resolve explicitly selected StylePacks from ``spec['style']['packs']``.

    Returns loaded pack documents. Does not emit. Callers must gate validity first
    for user-facing lint errors; this helper raises ValueError on hard failures.
    """
    style = spec.get("style") or {}
    refs = style.get("packs") or []
    if not refs:
        return []
    registry = {row["id"]: row for row in style_registry().get("packs", [])}
    loaded: list[dict] = []
    for ref in refs:
        pid, want_version = parse_style_ref(ref)
        if pid not in registry:
            raise ValueError(f"Unknown StylePack: {pid}")
        doc = load_style_pack_document(registry[pid]["path"])
        if want_version is not None and doc.get("version") != want_version:
            raise ValueError(
                f"Unknown StylePack version for {pid}: requested {want_version}, "
                f"registered {doc.get('version')}"
            )
        loaded.append(doc)
    return loaded
