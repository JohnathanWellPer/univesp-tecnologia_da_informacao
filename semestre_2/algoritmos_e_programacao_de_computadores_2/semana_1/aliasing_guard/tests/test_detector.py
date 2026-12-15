"""Unit tests for Aliasing Guard detector."""

from __future__ import annotations

import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from detector import (  # noqa: E402
    export_report,
    find_shared_mutable_paths,
    main as cli_main,
    run_default_suite,
)


class TestAliasingGuard(unittest.TestCase):
    def test_default_suite_detects_leaks_and_isolations(self) -> None:
        results = run_default_suite()
        by_name = {item.name: item for item in results}

        self.assertEqual(len(results), 5)
        self.assertEqual(by_name["immutable_rebind"].status, "ISOLATED")
        self.assertFalse(by_name["immutable_rebind"].original_mutated)

        self.assertEqual(by_name["list_direct_aliasing"].status, "LEAKED")
        self.assertTrue(by_name["list_direct_aliasing"].shared_top_level_id)
        self.assertTrue(by_name["list_direct_aliasing"].original_mutated)

        self.assertEqual(by_name["list_defensive_copy"].status, "ISOLATED")
        self.assertFalse(by_name["list_defensive_copy"].shared_top_level_id)
        self.assertFalse(by_name["list_defensive_copy"].original_mutated)

        self.assertEqual(by_name["nested_shallow_copy_leak"].status, "LEAKED")
        self.assertFalse(by_name["nested_shallow_copy_leak"].shared_top_level_id)
        self.assertEqual(by_name["nested_shallow_copy_leak"].shared_nested_paths, ["root['permissions']"])
        self.assertTrue(by_name["nested_shallow_copy_leak"].original_mutated)

        self.assertEqual(by_name["nested_deepcopy_isolated"].status, "ISOLATED")
        self.assertFalse(by_name["nested_deepcopy_isolated"].shared_top_level_id)
        self.assertEqual(by_name["nested_deepcopy_isolated"].shared_nested_paths, [])
        self.assertFalse(by_name["nested_deepcopy_isolated"].original_mutated)

    def test_find_shared_mutable_paths_handles_nested_lists_and_dicts(self) -> None:
        original = {"matrix": [[1, 2], [3, 4]], "tags": {"a"}}
        shallow = original.copy()
        deep = copy.deepcopy(original)

        shallow_paths = find_shared_mutable_paths(original, shallow)
        self.assertIn("root['matrix']", shallow_paths)
        self.assertIn("root['matrix'][0]", shallow_paths)
        self.assertIn("root['tags']", shallow_paths)
        self.assertEqual(find_shared_mutable_paths(original, deep), [])

    def test_export_report_writes_utf8_markdown_and_json_with_lf(self) -> None:
        results = run_default_suite()
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "report.md"
            json_path = Path(tmp) / "report.json"

            export_report(results, md_path, fmt="markdown")
            export_report(results, json_path, fmt="json")

            md_bytes = md_path.read_bytes()
            self.assertNotIn(b"\r\n", md_bytes)
            self.assertIn("# Aliasing Guard Report", md_bytes.decode("utf-8"))

            parsed = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(parsed["total"], 5)
            self.assertEqual(parsed["leaked"], 2)
            self.assertEqual(parsed["isolated"], 3)

    def test_cli_json_output(self) -> None:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = cli_main(["--json"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["total"], 5)
        self.assertEqual(len(payload["scenarios"]), 5)


if __name__ == "__main__":
    unittest.main()
