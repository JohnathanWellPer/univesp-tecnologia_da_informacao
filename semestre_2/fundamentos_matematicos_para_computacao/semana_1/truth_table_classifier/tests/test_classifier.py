"""Unit tests for Truth Table Classifier (COM150)."""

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

from classifier import (  # noqa: E402
    DEFAULT_FORMULAS,
    build_truth_table,
    export_report,
    format_markdown_report,
    format_terminal_report,
    main as cli_main,
)
from logic_parser import Binary, Not, Var, evaluate, parse_formula  # noqa: E402


class TestTruthTableClassifier(unittest.TestCase):
    def test_precedence_and_right_associative_implication(self) -> None:
        # ! binds tighter than &, & binds tighter than |, -> binds tighter than <->
        ast = parse_formula("!P & Q | R -> S <-> T")
        self.assertIsInstance(ast, Binary)
        self.assertEqual(ast.op, "<->")
        self.assertIsInstance(ast.left, Binary)
        self.assertEqual(ast.left.op, "->")
        self.assertIsInstance(ast.left.left, Binary)
        self.assertEqual(ast.left.left.op, "|")
        self.assertIsInstance(ast.left.left.left, Binary)
        self.assertEqual(ast.left.left.left.op, "&")
        self.assertIsInstance(ast.left.left.left.left, Not)
        self.assertEqual(ast.left.left.left.left.operand, Var("P"))

        # P -> Q -> R must parse as P -> (Q -> R), not (P -> Q) -> R
        imp_ast = parse_formula("P -> Q -> R")
        self.assertIsInstance(imp_ast, Binary)
        self.assertEqual(imp_ast.op, "->")
        self.assertEqual(imp_ast.left, Var("P"))
        self.assertIsInstance(imp_ast.right, Binary)
        self.assertEqual(imp_ast.right.op, "->")
        # For P=False, Q=False, R=False: P -> (Q -> R) is True, whereas (P -> Q) -> R would be False.
        self.assertTrue(evaluate(imp_ast, {"P": False, "Q": False, "R": False}))

    def test_unicode_keywords_and_double_negation(self) -> None:
        ascii_rep = build_truth_table("!(P | Q) <-> (!P & !Q)")
        uni_rep = build_truth_table("¬(P ∨ Q) ↔ (¬P ∧ ¬Q)")
        kw_rep = build_truth_table("NOT (P OR Q) IFF (NOT P AND NOT Q)")
        self.assertEqual(ascii_rep.classification, "TAUTOLOGY")
        self.assertEqual(uni_rep.classification, "TAUTOLOGY")
        self.assertEqual(kw_rep.classification, "TAUTOLOGY")

        double_neg = build_truth_table("!!P <-> P")
        self.assertEqual(double_neg.classification, "TAUTOLOGY")
        self.assertEqual(double_neg.row_count, 2)

    def test_invalid_fbf_rejected_cleanly(self) -> None:
        invalid_cases = (
            "",
            "   ",
            "()",
            "P Q",
            "P ->",
            "& P",
            "(P | Q",
            "P | Q)",
            "P $ Q",
        )
        for bad in invalid_cases:
            with self.subTest(formula=bad):
                with self.assertRaises(ValueError):
                    parse_formula(bad)

        with self.assertRaises(ValueError):
            build_truth_table("A & B & C", max_vars=2)

    def test_default_suite_classifications_and_va1_three_vars_row_count(self) -> None:
        reports = [build_truth_table(f) for f in DEFAULT_FORMULAS]
        by_formula = {r.formula: r for r in reports}

        self.assertEqual(by_formula["P | !P"].classification, "TAUTOLOGY")
        self.assertEqual(by_formula["P & !P"].classification, "CONTRADICTION")
        self.assertEqual(by_formula["(P -> Q) <-> (!P | Q)"].classification, "TAUTOLOGY")
        self.assertEqual(by_formula["!(P | Q) <-> (!P & !Q)"].classification, "TAUTOLOGY")

        va1 = by_formula["(P & Q) -> R"]
        self.assertEqual(va1.classification, "CONTINGENCY")
        self.assertEqual(va1.row_count, 8)
        self.assertEqual(va1.true_count, 7)
        self.assertEqual(va1.false_count, 1)

    def test_export_and_cli_json_and_error_exit(self) -> None:
        reports = [build_truth_table("(P & Q) -> R")]
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "table.md"
            json_path = Path(tmp) / "table.json"

            export_report(reports, md_path, fmt="markdown")
            export_report(reports, json_path, fmt="json")

            md_bytes = md_path.read_bytes()
            self.assertNotIn(b"\r\n", md_bytes)
            self.assertIn("# Truth Table Classifier Report", md_bytes.decode("utf-8"))

            parsed = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(parsed["total"], 1)
            self.assertEqual(parsed["reports"][0]["row_count"], 8)

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc_ok = cli_main(["--formula", "(P -> Q) <-> (!Q -> !P)", "--json"])
        self.assertEqual(rc_ok, 0)
        cli_payload = json.loads(buf.getvalue())
        self.assertEqual(cli_payload["reports"][0]["classification"], "TAUTOLOGY")

        err_buf = io.StringIO()
        with contextlib.redirect_stderr(err_buf):
            rc_err = cli_main(["--formula", "P ->"])
        self.assertEqual(rc_err, 1)
        self.assertIn("Invalid formula", err_buf.getvalue())

    def test_readme_and_markdown_export_hygiene(self) -> None:
        readme_text = (PROJECT_DIR / "README.md").read_text(encoding="utf-8")
        self.assertNotRegex(readme_text, r"\$[^$\n]+\$")
        for invisible in ("\u200b", "\u200c", "\u200d", "\ufeff"):
            self.assertNotIn(invisible, readme_text)
        self.assertNotRegex(readme_text, r"(?i)c:\\(?:users|johnathan_pereira)\\")
        self.assertEqual(readme_text.count("<h1>Truth Table Classifier</h1>"), 1)

        reports = [build_truth_table(f) for f in DEFAULT_FORMULAS]
        md_report = format_markdown_report(reports)
        self.assertNotRegex(md_report, r"\$[^$\n]+\$")
        self.assertIn(r"`P \| !P`", md_report)
        summary_rows = [
            line for line in md_report.splitlines()
            if line.startswith("| ") and ("TAUTOLOGY" in line or "CONTRADICTION" in line or "CONTINGENCY" in line)
        ]
        self.assertEqual(len(summary_rows), len(DEFAULT_FORMULAS))
        for row in summary_rows:
            unescaped_pipes = len(re.findall(r"(?<!\\)\|", row))
            self.assertEqual(unescaped_pipes, 6)

    def test_terminal_alignment_and_max_vars_guard(self) -> None:
        with self.assertRaises(ValueError):
            build_truth_table("P", max_vars=0)

        rep = build_truth_table("auth & is_admin -> allow")
        rendered = format_terminal_report([rep])
        table_lines = [line for line in rendered.splitlines() if "||" in line]
        self.assertEqual(len(table_lines), 9)
        pipe_positions = {line.index("||") for line in table_lines}
        self.assertEqual(len(pipe_positions), 1)


if __name__ == "__main__":
    unittest.main()
