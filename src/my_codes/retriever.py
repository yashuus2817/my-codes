"""Core utilities for discovering and retrieving bundled code snippets."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any


def get_data_root() -> Path:
    """Return the root directory containing ``index.json`` and ``codes/``.

    Checks the wheel-bundled ``_bundled`` directory inside the installed
    package first, then falls back to the repository root for editable
    installs and direct source execution.
    """
    package_dir = Path(__file__).resolve().parent
    bundled = package_dir / "_bundled"
    if (bundled / "index.json").is_file():
        return bundled

    repo_root = package_dir.parents[1]
    if (repo_root / "index.json").is_file():
        return repo_root

    raise FileNotFoundError(
        "Could not locate bundled index.json. Reinstall the package or run from the repository root."
    )


def _resolve_safe_path(data_root: Path, relative_path: str) -> Path:
    """Resolve *relative_path* inside *data_root* while preventing traversal."""
    root_resolved = data_root.resolve()
    candidate = (root_resolved / relative_path).resolve()
    if not candidate.is_relative_to(root_resolved):
        raise ValueError(f"Refusing path outside data root: {relative_path!r}")
    return candidate


def load_index(data_root: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load and return the snippet index dictionary from ``index.json``."""
    root = data_root or get_data_root()
    index_path = root / "index.json"
    with index_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("index.json must contain a JSON object keyed by snippet ID.")
    return data


def get_entry(code_id: str, data_root: Path | None = None) -> dict[str, Any]:
    """Return the metadata entry for *code_id*."""
    key = str(code_id)
    index = load_index(data_root=data_root)
    if key not in index:
        available = ", ".join(index.keys()) or "(none)"
        raise KeyError(f"Code ID {key!r} not found in index.json. Available IDs: {available}")
    return dict(index[key])


def get_code_path(code_id: str, data_root: Path | None = None) -> Path:
    """Return the resolved filesystem path for snippet *code_id*."""
    root = data_root or get_data_root()
    entry = get_entry(code_id, data_root=root)
    rel_file = entry.get("file")
    if not isinstance(rel_file, str) or not rel_file:
        raise ValueError(f"Entry {code_id!r} in index.json has no valid 'file' field.")
    return _resolve_safe_path(root, rel_file)


def code_exists(code_id: str, data_root: Path | None = None) -> bool:
    """Return True when the target file for *code_id* exists on disk."""
    try:
        return get_code_path(code_id, data_root=data_root).is_file()
    except (KeyError, ValueError):
        return False


def get_code(code_id: str, data_root: Path | None = None) -> str:
    """Read and return the source code text for snippet *code_id*."""
    path = get_code_path(code_id, data_root=data_root)
    if not path.is_file():
        raise FileNotFoundError(
            f"Snippet file for ID {code_id!r} does not exist at {path}"
        )
    return path.read_text(encoding="utf-8")


def list_codes(
    category: str | None = None,
    tag: str | None = None,
    data_root: Path | None = None,
) -> dict[str, dict[str, Any]]:
    """Return indexed snippets, optionally filtered by *category* or *tag*."""
    root = data_root or get_data_root()
    index = load_index(data_root=root)
    results: dict[str, dict[str, Any]] = {}

    cat_norm = category.casefold() if category else None
    tag_norm = tag.casefold() if tag else None

    for code_id, meta in index.items():
        if cat_norm is not None:
            entry_cat = str(meta.get("category", "")).casefold()
            if entry_cat != cat_norm:
                continue
        if tag_norm is not None:
            entry_tags = [str(t).casefold() for t in meta.get("tags", [])]
            if tag_norm not in entry_tags:
                continue

        enriched = dict(meta)
        enriched["available"] = code_exists(code_id, data_root=root)
        results[code_id] = enriched

    return results


def search_codes(query: str, data_root: Path | None = None) -> dict[str, dict[str, Any]]:
    """Search snippets by ID, name, description, category, or tags."""
    needle = query.strip().casefold()
    all_entries = list_codes(data_root=data_root)
    if not needle:
        return all_entries

    matches: dict[str, dict[str, Any]] = {}
    for code_id, meta in all_entries.items():
        haystack_parts = [
            code_id,
            str(meta.get("name", "")),
            str(meta.get("description", "")),
            str(meta.get("category", "")),
            " ".join(str(t) for t in meta.get("tags", [])),
        ]
        if needle in " ".join(haystack_parts).casefold():
            matches[code_id] = meta
    return matches


def export_codes(
    destination: str | Path = "./retrieved_codes",
    ids: list[str] | None = None,
    overwrite: bool = False,
    include_index: bool = True,
    data_root: Path | None = None,
) -> dict[str, list[str]]:
    """Copy bundled code files (and optionally ``index.json``) into *destination*.

    Returns a dictionary with ``"exported"``, ``"skipped"``, and ``"missing"`` lists.
    """
    root = data_root or get_data_root()
    index = load_index(data_root=root)
    dest_root = Path(destination).resolve()
    dest_root.mkdir(parents=True, exist_ok=True)

    target_ids = [str(i) for i in ids] if ids is not None else list(index.keys())
    exported: list[str] = []
    skipped: list[str] = []
    missing: list[str] = []

    if include_index:
        dest_index = dest_root / "index.json"
        if dest_index.exists() and not overwrite:
            skipped.append("index.json")
        else:
            shutil.copy2(root / "index.json", dest_index)
            exported.append("index.json")

    for code_id in target_ids:
        entry = get_entry(code_id, data_root=root)
        rel_file = str(entry.get("file", ""))
        src_path = get_code_path(code_id, data_root=root)
        if not src_path.is_file():
            missing.append(rel_file or code_id)
            continue

        dest_path = _resolve_safe_path(dest_root, rel_file)
        if dest_path.exists() and not overwrite:
            skipped.append(rel_file)
            continue

        dest_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dest_path)
        exported.append(rel_file)

    return {"exported": exported, "skipped": skipped, "missing": missing}
