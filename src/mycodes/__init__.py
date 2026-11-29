"""Retrieve indexed code snippets from bundled data or any configured GitHub repository."""

from __future__ import annotations

from mycodes.retriever import (
    code_exists,
    configure,
    export_codes,
    get_code,
    get_code_path,
    get_config,
    get_data_root,
    get_entry,
    list_codes,
    load_index,
    reset_config,
    search_codes,
)

__version__ = "0.1.1"

__all__ = [
    "__version__",
    "code_exists",
    "configure",
    "export_codes",
    "get_code",
    "get_code_path",
    "get_config",
    "get_data_root",
    "get_entry",
    "list_codes",
    "load_index",
    "reset_config",
    "search_codes",
]
