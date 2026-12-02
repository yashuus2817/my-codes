from __future__ import annotations

import io
import json
import tempfile
import unittest
import urllib.error
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from mycodes import (
    code_exists,
    configure,
    export_codes,
    get_code,
    get_config,
    get_data_root,
    list_codes,
    load_index,
    reset_config,
    search_codes,
)
from mycodes.cli import main


class _FakeResponse:
    def __init__(self, text: str) -> None:
        self._data = text.encode("utf-8")

    def read(self) -> bytes:
        return self._data

    def __enter__(self) -> _FakeResponse:
        return self

    def __exit__(self, *args: object) -> None:
        return None


class MyCodesTests(unittest.TestCase):
    def tearDown(self) -> None:
        reset_config()

    def test_repo_index_and_get_code_int_or_str(self) -> None:
        root = get_data_root()
        self.assertTrue((root / "index.json").is_file())

        index = load_index()
        self.assertIn("1", index)
        # All indexed entries should exist as files now
        expected_ids = [str(i) for i in range(1, 19)] + [str(i) for i in range(20, 35)]
        for code_id in expected_ids:
            self.assertTrue(code_exists(code_id), f"Code {code_id} should exist")

        self.assertEqual(get_code(1), get_code("1"))
        self.assertIn("import pandas as pd", get_code(1))

        with self.assertRaises(KeyError):
            get_code(999)

    def test_list_codes_prints_and_returns_dict(self) -> None:
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            all_items = list_codes()
        expected_keys = {str(i) for i in range(1, 19)} | {str(i) for i in range(20, 35)}
        self.assertEqual(set(all_items.keys()), expected_keys)
        for code_id in all_items:
            self.assertTrue(all_items[code_id]["available"])
        self.assertIn("[1] Student Performance", stdout.getvalue())

        by_tag = list_codes(tag="regression", quiet=True)
        self.assertIn("2", by_tag)
        self.assertIn("3", by_tag)

        by_category = list_codes(category="ML Lab", quiet=True)
        self.assertEqual(set(by_category.keys()), {str(i) for i in range(1, 19)})

        matches = search_codes("clustering")
        self.assertIn("7", matches)
        self.assertIn("8", matches)

    def test_configure_remote_github_and_master_fallback(self) -> None:
        remote_index = {
            "1": {
                "name": "Demo",
                "description": "Remote snippet",
                "category": "Demo",
                "file": "codes/demo 1.py",
            }
        }
        seen_urls: list[str] = []

        def fake_urlopen(request, timeout=15.0):
            url = request.full_url
            seen_urls.append(url)
            if "/main/index.json" in url:
                raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
            if "/master/index.json" in url:
                return _FakeResponse(json.dumps(remote_index))
            if "/master/codes/demo%201.py" in url:
                return _FakeResponse("print('from github')\n")
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)

        cfg = configure(username="Yuvaaaa02", repository="my-code-library")
        self.assertEqual(cfg["username"], "Yuvaaaa02")
        self.assertEqual(cfg["repository"], "my-code-library")

        with patch("urllib.request.urlopen", side_effect=fake_urlopen):
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                entries = list_codes()
            self.assertIn("[1] Demo", stdout.getvalue())
            self.assertEqual(list(entries.keys()), ["1"])
            self.assertEqual(get_config()["branch"], "master")

            code = get_code(1)
            self.assertEqual(code, "print('from github')\n")

            with tempfile.TemporaryDirectory() as tmp:
                exported = export_codes(tmp)
                self.assertIn("index.json", exported["exported"])
                self.assertIn("codes/demo 1.py", exported["exported"])
                self.assertEqual(
                    (Path(tmp) / "codes" / "demo 1.py").read_text(encoding="utf-8"),
                    "print('from github')\n",
                )

        self.assertEqual(
            seen_urls[0],
            "https://raw.githubusercontent.com/Yuvaaaa02/my-code-library/main/index.json",
        )

    def test_configure_validation(self) -> None:
        with self.assertRaises(ValueError):
            configure(username="bad/user", repository="repo")
        with self.assertRaises(ValueError):
            configure(username="user", repository="")

    def test_path_traversal_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            (tmp_path / "index.json").write_text(
                json.dumps({"bad": {"name": "Bad", "file": "../outside.py"}}),
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                get_code("bad", data_root=tmp_path)

    def test_export_codes_local(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "out"
            first = export_codes(dest)
            self.assertIn("index.json", first["exported"])
            self.assertIn("codes/1.py", first["exported"])
            self.assertIn("codes/7.py", first["exported"])
            self.assertEqual(first["missing"], [])
            self.assertTrue((dest / "codes" / "1.py").is_file())
            self.assertTrue((dest / "codes" / "9.py").is_file())
            self.assertTrue((dest / "codes" / "18.py").is_file())
            self.assertTrue((dest / "codes" / "26.py").is_file())
            self.assertTrue((dest / "codes" / "34.py").is_file())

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
        self.assertIn("[1] Student Performance", stdout.getvalue())
        self.assertIn("[9] Exp-9", stdout.getvalue())

        stdout = io.StringIO()
        with redirect_stdout(stdout):
            rc = main(["get", "1"])
        self.assertEqual(rc, 0)
        self.assertIn("import pandas as pd", stdout.getvalue())

        stdout = io.StringIO()
        with redirect_stdout(stdout):
            rc = main(["search", "ARIMA"])
        self.assertEqual(rc, 0)
        self.assertIn("[9]", stdout.getvalue())

        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "saved.py"
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                rc = main(["get", "1", "--out", str(out_file)])
            self.assertEqual(rc, 0)
            self.assertTrue(out_file.is_file())

        stderr = io.StringIO()
        with redirect_stderr(stderr):
            rc = main(["get", "999"])
        self.assertEqual(rc, 1)
        self.assertIn("Error:", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
