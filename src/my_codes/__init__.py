"""Retrieve indexed code snippets bundled with the my-codes package."""

from __future__ import annotations

from my_codes.retriever import (
    code_exists,
    export_codes,
    get_code,
    get_code_path,
    get_data_root,
    get_entry,
    list_codes,
    load_index,
    search_codes,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "code_exists",
    "export_codes",
    "get_code",
    "get_code_path",
    "get_data_root",
    "get_entry",
    "list_codes",
    "load_index",
    "search_codes",
]
