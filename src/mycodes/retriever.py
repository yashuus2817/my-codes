"""Core utilities for retrieving code snippets from bundled data or GitHub."""

from __future__ import annotations

import json
import shutil
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

CodeId = int | str


@dataclass
class _GitHubConfig:
    username: str
    repository: str
    branch: str = "main"
    branch_explicit: bool = False
    token: str | None = None
    timeout: float = 15.0


_active_config: _GitHubConfig | None = None


def configure(
    username: str,
    repository: str,
    branch: str | None = None,
    token: str | None = None,
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Configure a GitHub repository to retrieve ``index.json`` and code files from.

    Example:
        >>> from mycodes import configure, list_codes, get_code
        >>> configure(username="yashuus2817", repository="my-codes")
        >>> list_codes()
        >>> code = get_code(1)
    """
    global _active_config

    clean_user = username.strip().strip("/")
    clean_repo = repository.strip().strip("/")
    if not clean_user or "/" in clean_user:
        raise ValueError(f"Invalid GitHub username: {username!r}")
    if not clean_repo or "/" in clean_repo:
        raise ValueError(f"Invalid GitHub repository name: {repository!r}")

    explicit = branch is not None
    clean_branch = branch.strip().strip("/") if branch is not None else "main"
    if not clean_branch:
        raise ValueError("Branch name cannot be empty.")

    _active_config = _GitHubConfig(
        username=clean_user,
        repository=clean_repo,
        branch=clean_branch,
        branch_explicit=explicit,
        token=token,
        timeout=timeout,
    )
    return get_config() or {}


def reset_config() -> None:
    """Clear any GitHub configuration and revert to bundled local snippets."""
    global _active_config
    _active_config = None


def get_config() -> dict[str, Any] | None:
    """Return the active GitHub configuration, or ``None`` if using bundled files."""
    if _active_config is None:
        return None
    return {
        "username": _active_config.username,
        "repository": _active_config.repository,
        "branch": _active_config.branch,
        "timeout": _active_config.timeout,
        "has_token": bool(_active_config.token),
    }


def get_data_root() -> Path:
    """Return the local root directory containing ``index.json`` and ``codes/``."""
    package_dir = Path(__file__).resolve().parent
    bundled = package_dir / "_bundled"
    if (bundled / "index.json").is_file():
        return bundled

    repo_root = package_dir.parents[1]
    if (repo_root / "index.json").is_file():
        return repo_root

    raise FileNotFoundError(
        "Could not locate bundled index.json. Reinstall the package or call configure(username=..., repository=...)."
    )


def _resolve_safe_local_path(data_root: Path, relative_path: str) -> Path:
    """Resolve *relative_path* inside *data_root* while preventing traversal."""
    root_resolved = data_root.resolve()
    candidate = (root_resolved / relative_path).resolve()
    if not candidate.is_relative_to(root_resolved):
        raise ValueError(f"Refusing path outside data root: {relative_path!r}")
    return candidate


def _normalize_remote_path(relative_path: str) -> str:
    """Validate and normalize a repository-relative POSIX path."""
    cleaned = relative_path.replace("\\", "/").strip()
    if not cleaned or cleaned.startswith("/"):
        raise ValueError(f"Refusing invalid repository path: {relative_path!r}")
    parts = PurePosixPath(cleaned).parts
    if any(part in ("..", "") for part in parts):
        raise ValueError(f"Refusing path outside repository root: {relative_path!r}")
    return "/".join(parts)


def _build_raw_url(cfg: _GitHubConfig, relative_path: str, branch: str | None = None) -> str:
    norm = _normalize_remote_path(relative_path)
    encoded_path = "/".join(urllib.parse.quote(segment, safe="") for segment in norm.split("/"))
    target_branch = urllib.parse.quote(branch or cfg.branch, safe="/")
    user = urllib.parse.quote(cfg.username, safe="")
    repo = urllib.parse.quote(cfg.repository, safe="")
    return f"https://raw.githubusercontent.com/{user}/{repo}/{target_branch}/{encoded_path}"


def _fetch_remote_text(url: str, cfg: _GitHubConfig) -> str:
    headers = {"User-Agent": "mycodes/0.1.1"}
    if cfg.token:
        headers["Authorization"] = f"Bearer {cfg.token}"

    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=cfg.timeout) as response:
            return response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        status_code = exc.code
        exc.close()
        if status_code == 404:
            raise FileNotFoundError(f"Not found on GitHub: {url}") from exc
        raise RuntimeError(f"GitHub request failed with HTTP {status_code} for {url}") from exc
    except urllib.error.URLError as exc:
        raise ConnectionError(f"Could not connect to GitHub ({url}): {exc.reason}") from exc


def _load_remote_index(cfg: _GitHubConfig) -> dict[str, dict[str, Any]]:
    try:
        raw_text = _fetch_remote_text(_build_raw_url(cfg, "index.json"), cfg)
    except FileNotFoundError:
        if not cfg.branch_explicit and cfg.branch == "main":
            fallback_url = _build_raw_url(cfg, "index.json", branch="master")
            raw_text = _fetch_remote_text(fallback_url, cfg)
            cfg.branch = "master"
        else:
            raise

    data = json.loads(raw_text)
    if not isinstance(data, dict):
        raise ValueError("Remote index.json must contain a JSON object keyed by snippet ID.")
    return data


def _use_remote(data_root: Path | None) -> bool:
    return data_root is None and _active_config is not None


def load_index(data_root: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load and return the snippet index dictionary from ``index.json``."""
    if _use_remote(data_root):
        assert _active_config is not None
        return _load_remote_index(_active_config)

    root = data_root or get_data_root()
    index_path = root / "index.json"
    with index_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("index.json must contain a JSON object keyed by snippet ID.")
    return data


def get_entry(code_id: CodeId, data_root: Path | None = None) -> dict[str, Any]:
    """Return the metadata entry for *code_id* (int or str)."""
    key = str(code_id)
    index = load_index(data_root=data_root)
    if key not in index:
        available = ", ".join(index.keys()) or "(none)"
        raise KeyError(f"Code ID {key!r} not found in index.json. Available IDs: {available}")
    return dict(index[key])


def get_code_path(code_id: CodeId, data_root: Path | None = None) -> Path:
    """Return the resolved local filesystem path for snippet *code_id*."""
    root = data_root or get_data_root()
    entry = get_entry(code_id, data_root=root)
    rel_file = entry.get("file")
    if not isinstance(rel_file, str) or not rel_file:
        raise ValueError(f"Entry {str(code_id)!r} in index.json has no valid 'file' field.")
    return _resolve_safe_local_path(root, rel_file)


def code_exists(code_id: CodeId, data_root: Path | None = None) -> bool:
    """Return True when the target file for *code_id* is available."""
    if _use_remote(data_root):
        try:
            get_code(code_id)
            return True
        except (FileNotFoundError, KeyError, ValueError):
            return False

    try:
        return get_code_path(code_id, data_root=data_root).is_file()
    except (KeyError, ValueError):
        return False


def get_code(code_id: CodeId, data_root: Path | None = None) -> str:
    """Read and return the source code text for snippet *code_id*."""
    if _use_remote(data_root):
        assert _active_config is not None
        entry = get_entry(code_id)
        rel_file = entry.get("file")
        if not isinstance(rel_file, str) or not rel_file:
            raise ValueError(f"Entry {str(code_id)!r} in index.json has no valid 'file' field.")
        url = _build_raw_url(_active_config, rel_file)
        return _fetch_remote_text(url, _active_config)

    path = get_code_path(code_id, data_root=data_root)
    if not path.is_file():
        raise FileNotFoundError(
            f"Snippet file for ID {str(code_id)!r} does not exist at {path}"
        )
    return path.read_text(encoding="utf-8")


def _print_entries(entries: dict[str, dict[str, Any]]) -> None:
    if not entries:
        print("No matching codes found.")
        return

    for code_id, meta in entries.items():
        name = meta.get("name", "")
        category = meta.get("category", "")
        file_rel = meta.get("file", "")
        desc = meta.get("description", "")
        status = meta.get("available")
        suffix = "" if status is None else (" [available]" if status else " [missing file]")
        header = f"[{code_id}] {name}"
        if category:
            header += f" ({category})"
        if file_rel:
            header += f" - {file_rel}"
        print(f"{header}{suffix}")
        if desc:
            print(f"    {desc}")


def list_codes(
    category: str | None = None,
    tag: str | None = None,
    quiet: bool = False,
    data_root: Path | None = None,
) -> dict[str, dict[str, Any]]:
    """List indexed snippets (prints a formatted summary unless ``quiet=True``)."""
    remote = _use_remote(data_root)
    root = None if remote else (data_root or get_data_root())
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
        if not remote:
            enriched["available"] = code_exists(code_id, data_root=root)
        results[code_id] = enriched

    if not quiet:
        _print_entries(results)

    return results


def search_codes(
    query: str,
    quiet: bool = True,
    data_root: Path | None = None,
) -> dict[str, dict[str, Any]]:
    """Search snippets by ID, name, description, category, or tags."""
    needle = query.strip().casefold()
    all_entries = list_codes(quiet=True, data_root=data_root)
    if not needle:
        matches = all_entries
    else:
        matches = {}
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

    if not quiet:
        _print_entries(matches)

    return matches


def export_codes(
    destination: str | Path = "./retrieved_codes",
    ids: list[CodeId] | None = None,
    overwrite: bool = False,
    include_index: bool = True,
    data_root: Path | None = None,
) -> dict[str, list[str]]:
    """Save snippets (and optionally ``index.json``) into *destination*."""
    remote = _use_remote(data_root)
    root = None if remote else (data_root or get_data_root())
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
            if remote:
                dest_index.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
            else:
                assert root is not None
                shutil.copy2(root / "index.json", dest_index)
            exported.append("index.json")

    for code_id in target_ids:
        entry = get_entry(code_id, data_root=root)
        rel_file = str(entry.get("file", ""))
        if remote:
            norm_rel = _normalize_remote_path(rel_file)
            dest_path = _resolve_safe_local_path(dest_root, norm_rel)
            if dest_path.exists() and not overwrite:
                skipped.append(norm_rel)
                continue
            try:
                content = get_code(code_id)
            except FileNotFoundError:
                missing.append(norm_rel or code_id)
                continue
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            dest_path.write_text(content, encoding="utf-8")
            exported.append(norm_rel)
            continue

        assert root is not None
        src_path = get_code_path(code_id, data_root=root)
        if not src_path.is_file():
            missing.append(rel_file or code_id)
            continue

        dest_path = _resolve_safe_local_path(dest_root, rel_file)
        if dest_path.exists() and not overwrite:
            skipped.append(rel_file)
            continue

        dest_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dest_path)
        exported.append(rel_file)

    return {"exported": exported, "skipped": skipped, "missing": missing}
