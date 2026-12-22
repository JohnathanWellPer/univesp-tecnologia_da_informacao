"""Unit and Markdown hygiene tests for Abstraction Layer Auditor (COM140)."""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest

PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from auditor import (  # noqa: E402
    export_report,
    format_markdown_report,
    main as cli_main,
    run_audit,
)
from layer_model import IncidentCase, LAYERS, classify_incident  # noqa: E402


class TestAbstractionLayerAuditor(unittest.TestCase):
    def test_default_suite_covers_all_six_layers_and_quantum_advisory(self) -> None:
        report = run_audit()
        self.assertEqual(report.layers_catalog_count, 6)
        self.assertEqual(len(LAYERS), 6)
        self.assertEqual(report.total_cases, 7)
        self.assertEqual(report.quantum_advisories, 1)

        by_id = {f.case_id: f for f in report.findings}
        self.assertEqual(by_id["inc_01_utf8_csv"].matched_layer_order, 1)
        self.assertEqual(by_id["inc_02_ssd_degradation"].matched_layer_order, 2)
        self.assertEqual(by_id["inc_03_shared_state_bug"].matched_layer_order, 3)
        self.assertEqual(by_id["inc_04_worker_deadlock"].matched_layer_order, 4)
        self.assertEqual(by_id["inc_05_pricing_guard"].matched_layer_order, 5)
        self.assertEqual(by_id["inc_06_api_gateway_timeout"].matched_layer_order, 6)

        self.assertEqual(by_id["inc_01_utf8_csv"].confidence, "HIGH")
        self.assertEqual(by_id["inc_03_shared_state_bug"].confidence, "MEDIUM")
        self.assertIn("Quantum-candidate", by_id["inc_07_quantum_niche_check"].paradigm_note)

    def test_adhoc_unknown_signal_and_blank_input_error(self) -> None:
        unknown = classify_incident(
            IncidentCase(case_id="unk", title="Mystery issue", signals=("weird_custom_event",))
        )
        self.assertIsNone(unknown.matched_layer_order)
        self.assertEqual(unknown.matched_layer_key, "unclassified")
        self.assertEqual(unknown.confidence, "LOW")

        err_buf = io.StringIO()
        with contextlib.redirect_stderr(err_buf):
            rc_err = cli_main(["--signal", "   "])
        self.assertEqual(rc_err, 1)
        self.assertIn("Invalid incident input", err_buf.getvalue())

    def test_export_and_cli_json_and_adhoc_flag(self) -> None:
        report = run_audit()
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "audit.md"
            json_path = Path(tmp) / "audit.json"

            export_report(report, md_path, fmt="markdown")
            export_report(report, json_path, fmt="json")

            md_bytes = md_path.read_bytes()
            self.assertNotIn(b"\r\n", md_bytes)
            self.assertIn("# Abstraction Layer Auditor Report", md_bytes.decode("utf-8"))

            parsed = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(parsed["total_cases"], 7)

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc_ok = cli_main(["--signal", "file-lock-contention", "--title", "Worker lock", "--json"])
        self.assertEqual(rc_ok, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["findings"][0]["matched_layer_order"], 4)

    def test_readme_and_markdown_export_hygiene(self) -> None:
        readme_text = (PROJECT_DIR / "README.md").read_text(encoding="utf-8")
        self.assertNotRegex(readme_text, r"\$[^$\n]+\$")
        for invisible in ("\u200b", "\u200c", "\u200d", "\ufeff"):
            self.assertNotIn(invisible, readme_text)
        self.assertNotRegex(readme_text, r"(?i)c:\\(?:users|johnathan_pereira)\\")
        self.assertEqual(readme_text.count("<h1>Abstraction Layer Auditor</h1>"), 1)

        pipe_case = IncidentCase(
            case_id="pipe_test",
            title="API | Gateway timeout",
            signals=("http_502_bad_gateway",),
        )
        md_report = format_markdown_report(run_audit([pipe_case]))
        self.assertNotRegex(md_report, r"\$[^$\n]+\$")
        self.assertIn(r"API \| Gateway timeout", md_report)
        table_rows = [line for line in md_report.splitlines() if line.startswith("| `pipe_test`")]
        self.assertEqual(len(table_rows), 1)
        self.assertEqual(len(re.findall(r"(?<!\\)\|", table_rows[0])), 7)


if __name__ == "__main__":
    unittest.main()
