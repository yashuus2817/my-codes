from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from my_codes import (
    code_exists,
    export_codes,
    get_code,
    get_data_root,
    list_codes,
    load_index,
    search_codes,
)
from my_codes.cli import main


class MyCodesTests(unittest.TestCase):
    def test_repo_index_and_get_code(self) -> None:
        root = get_data_root()
        self.assertTrue((root / "index.json").is_file())

        index = load_index()
        self.assertIn("1", index)
        self.assertTrue(code_exists("1"))
        self.assertFalse(code_exists("2"))

        code_1 = get_code("1")
        self.assertIn("import pandas as pd", code_1)

        with self.assertRaises(FileNotFoundError):
            get_code("2")

        with self.assertRaises(KeyError):
            get_code("999")

    def test_list_and_search_filters(self) -> None:
        all_items = list_codes()
        self.assertEqual(set(all_items.keys()), {"1", "2"})
        self.assertTrue(all_items["1"]["available"])
        self.assertFalse(all_items["2"]["available"])

        by_tag = list_codes(tag="basics")
        self.assertEqual(list(by_tag.keys()), ["1"])

        by_category = list_codes(category="basic python")
        self.assertEqual(set(by_category.keys()), {"1", "2"})

        matches = search_codes("even")
        self.assertEqual(list(matches.keys()), ["2"])

    def test_path_traversal_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            (tmp_path / "index.json").write_text(
                json.dumps({"bad": {"name": "Bad", "file": "../outside.py"}}),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                get_code("bad", data_root=tmp_path)

    def test_export_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "out"
            first = export_codes(dest)
            self.assertIn("index.json", first["exported"])
            self.assertIn("codes/1.py", first["exported"])
            self.assertIn("codes/2.py", first["missing"])
            self.assertTrue((dest / "codes" / "1.py").is_file())

            second = export_codes(dest, overwrite=False)
            self.assertEqual(second["exported"], [])
            self.assertIn("codes/1.py", second["skipped"])

            third = export_codes(dest, overwrite=True)
            self.assertIn("codes/1.py", third["exported"])

    def test_cli_commands(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            rc = main(["list"])
        self.assertEqual(rc, 0)
        self.assertIn("[1] Addition", stdout.getvalue())

        stdout = io.StringIO()
        with redirect_stdout(stdout):
            rc = main(["get", "1"])
        self.assertEqual(rc, 0)
        self.assertIn("import pandas as pd", stdout.getvalue())

        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "saved.py"
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                rc = main(["get", "1", "--out", str(out_file)])
            self.assertEqual(rc, 0)
            self.assertTrue(out_file.is_file())

            export_dir = Path(tmp) / "bundle"
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                rc = main(["export", "--dir", str(export_dir)])
            self.assertEqual(rc, 0)
            self.assertTrue((export_dir / "codes" / "1.py").is_file())

        stderr = io.StringIO()
        with redirect_stderr(stderr):
            rc = main(["get", "999"])
        self.assertEqual(rc, 1)
        self.assertIn("Error:", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
