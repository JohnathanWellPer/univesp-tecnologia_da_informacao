"""Unit and hygiene tests for Margin Boundary Optimizer (MCA501)."""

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

from optimizer import (  # noqa: E402
    export_report,
    format_markdown_report,
    main as cli_main,
    run_optimization,
)
from pricing_model import PricingModel  # noqa: E402


class TestMarginBoundaryOptimizer(unittest.TestCase):
    def test_exact_mca501_quadratic_and_domain(self) -> None:
        model = PricingModel()
        a, b, c = model.reduced_quadratic_coeffs()
        self.assertEqual((a, b, c), (-7.0, 2170.0, -160000.0))
        self.assertEqual(model.valid_y_domain(), (0.0, 150.0))

        for y_val in (0.0, 50.0, 100.0, 125.0, 150.0, 155.0):
            poly = a * (y_val**2) + b * y_val + c
            self.assertAlmostEqual(model.profit_reduced(y_val), poly, places=6)

    def test_candidate_vs_constrained_optimum_vs_infeasible_vertex(self) -> None:
        report = run_optimization(candidate_x=250.0, candidate_y=125.0, steps=1501)

        self.assertTrue(report.candidate.feasible)
        self.assertEqual(report.candidate.profit, 1875.0)
        self.assertEqual(report.candidate.demand_gold, 25.0)
        self.assertEqual(report.candidate.demand_popular, 145.0)

        self.assertTrue(report.analytical_constrained_optimum.feasible)
        self.assertEqual(report.analytical_constrained_optimum.price_gold, 300.0)
        self.assertEqual(report.analytical_constrained_optimum.price_popular, 150.0)
        self.assertEqual(report.analytical_constrained_optimum.demand_gold, 0.0)
        self.assertEqual(report.analytical_constrained_optimum.demand_popular, 120.0)
        self.assertEqual(report.analytical_constrained_optimum.profit, 8000.0)

        self.assertTrue(report.grid_optimum.feasible)
        self.assertAlmostEqual(report.grid_optimum.price_popular, 150.0, places=6)
        self.assertAlmostEqual(report.grid_optimum.profit, 8000.0, places=6)

        self.assertFalse(report.unconstrained_vertex.feasible)
        self.assertEqual(report.unconstrained_vertex.price_gold, 310.0)
        self.assertEqual(report.unconstrained_vertex.price_popular, 155.0)
        self.assertEqual(report.unconstrained_vertex.demand_gold, -5.0)
        self.assertEqual(report.unconstrained_vertex.profit, 8175.0)
        self.assertIn("negative Gold demand", report.unconstrained_vertex.violation_reason)

        self.assertEqual(report.profit_gap_vs_candidate, 6125.0)

    def test_constraint_violation_and_invalid_inputs(self) -> None:
        model = PricingModel()
        bad_pt = model.audit_point("bad", 200.0, 125.0)
        self.assertFalse(bad_pt.satisfies_constraint)
        self.assertFalse(bad_pt.feasible)
        self.assertIn("constraint violated", bad_pt.violation_reason)

        with self.assertRaises(ValueError):
            PricingModel(gold_slope=0.0)
        with self.assertRaises(ValueError):
            PricingModel(price_ratio=-1.0)
        with self.assertRaises(ValueError):
            run_optimization(steps=1)

        err_buf = io.StringIO()
        with contextlib.redirect_stderr(err_buf):
            rc_err = cli_main(["--steps", "1"])
        self.assertEqual(rc_err, 1)
        self.assertIn("Invalid parameters", err_buf.getvalue())

    def test_export_and_cli_json(self) -> None:
        report = run_optimization()
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "opt.md"
            json_path = Path(tmp) / "opt.json"

            export_report(report, md_path, fmt="markdown")
            export_report(report, json_path, fmt="json")

            md_bytes = md_path.read_bytes()
            self.assertNotIn(b"\r\n", md_bytes)
            self.assertIn("# Margin Boundary Optimizer Report", md_bytes.decode("utf-8"))

            parsed = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(parsed["analytical_constrained_optimum"]["profit"], 8000.0)

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc_ok = cli_main(["--json"])
        self.assertEqual(rc_ok, 0)
        cli_payload = json.loads(buf.getvalue())
        self.assertEqual(cli_payload["profit_gap_vs_candidate"], 6125.0)

    def test_readme_and_markdown_export_hygiene(self) -> None:
        readme_text = (PROJECT_DIR / "README.md").read_text(encoding="utf-8")
        self.assertNotRegex(readme_text, r"\$[^$\n]+\$")
        for invisible in ("\u200b", "\u200c", "\u200d", "\ufeff"):
            self.assertNotIn(invisible, readme_text)
        self.assertNotRegex(readme_text, r"(?i)c:\\(?:users|johnathan_pereira)\\")
        self.assertEqual(readme_text.count("<h1>Margin Boundary Optimizer</h1>"), 1)

        md_report = format_markdown_report(run_optimization())
        self.assertNotRegex(md_report, r"\$[^$\n]+\$")
        key_rows = [
            line for line in md_report.splitlines()
            if line.startswith("| `candidate`")
            or line.startswith("| `grid_optimum`")
            or line.startswith("| `constrained_optimum`")
            or line.startswith("| `unconstrained_vertex`")
        ]
        self.assertEqual(len(key_rows), 4)
        for row in key_rows:
            self.assertEqual(len(re.findall(r"(?<!\\)\|", row)), 9)


if __name__ == "__main__":
    unittest.main()
