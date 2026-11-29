"""Command-line interface for retrieving bundled or GitHub-hosted code snippets."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from mycodes import __version__
from mycodes.retriever import (
    configure,
    export_codes,
    get_code,
    get_data_root,
    list_codes,
    search_codes,
)


def _print_entries(entries: dict[str, dict]) -> None:
    if not entries:
        print("No matching codes found.")
        return

    for code_id, meta in entries.items():
        status = meta.get("available")
        status_label = "" if status is None else (" [available]" if status else " [missing file]")
        name = meta.get("name", "")
        category = meta.get("category", "")
        file_rel = meta.get("file", "")
        desc = meta.get("description", "")
        tags = ", ".join(str(t) for t in meta.get("tags", []))
        print(f"[{code_id}] {name} ({category}) - {file_rel}{status_label}")
        if desc:
            print(f"    {desc}")
        if tags:
            print(f"    tags: {tags}")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mycodes",
        description="Retrieve indexed code snippets from bundled data or GitHub.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument("--user", help="GitHub username to fetch snippets from.")
    parser.add_argument("--repo", help="GitHub repository name to fetch snippets from.")
    parser.add_argument("--branch", help="GitHub branch name (default: main).")

    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="List indexed code snippets.")
    list_parser.add_argument("--category", help="Filter by category name.")
    list_parser.add_argument("--tag", help="Filter by tag.")

    search_parser = subparsers.add_parser("search", help="Search snippets by keyword.")
    search_parser.add_argument("query", help="Search text.")

    get_parser = subparsers.add_parser("get", help="Print or save a snippet by ID.")
    get_parser.add_argument("id", help="Snippet ID from index.json.")
    get_parser.add_argument(
        "--out",
        type=Path,
        help="Optional output file path instead of printing to stdout.",
    )

    export_parser = subparsers.add_parser(
        "export",
        help="Export bundled or remote codes and index.json to a directory.",
    )
    export_parser.add_argument(
        "--dir",
        dest="directory",
        default="./retrieved_codes",
        help="Target directory (default: ./retrieved_codes).",
    )
    export_parser.add_argument(
        "--id",
        dest="ids",
        action="append",
        help="Specific snippet ID to export (repeatable). Defaults to all.",
    )
    export_parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing files in the target directory.",
    )

    subparsers.add_parser("path", help="Print the local directory of bundled codes.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point for the ``mycodes`` / ``my-codes`` CLI."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.user or args.repo:
            if not (args.user and args.repo):
                parser.error("Both --user and --repo must be provided together.")
            configure(username=args.user, repository=args.repo, branch=args.branch)

        if args.command == "list":
            _print_entries(list_codes(category=args.category, tag=args.tag, quiet=True))
            return 0

        if args.command == "search":
            _print_entries(search_codes(args.query, quiet=True))
            return 0

        if args.command == "get":
            content = get_code(args.id)
            if args.out is not None:
                args.out.parent.mkdir(parents=True, exist_ok=True)
                args.out.write_text(content, encoding="utf-8")
                print(f"Saved snippet {args.id} to {args.out}")
            else:
                sys.stdout.write(content)
                if content and not content.endswith("\n"):
                    sys.stdout.write("\n")
            return 0

        if args.command == "export":
            result = export_codes(
                destination=args.directory,
                ids=args.ids,
                overwrite=args.overwrite,
            )
            print(f"Exported ({len(result['exported'])}): {', '.join(result['exported']) or 'none'}")
            if result["skipped"]:
                print(f"Skipped existing ({len(result['skipped'])}): {', '.join(result['skipped'])}")
            if result["missing"]:
                print(f"Missing in repo ({len(result['missing'])}): {', '.join(result['missing'])}")
            return 0

        if args.command == "path":
            print(get_data_root())
            return 0
    except (ConnectionError, FileNotFoundError, KeyError, RuntimeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
