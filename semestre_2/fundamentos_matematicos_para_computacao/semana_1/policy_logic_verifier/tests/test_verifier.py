"""Unit tests for Policy Logic Verifier (UNIVESP COM150)."""

from __future__ import annotations

import io
import json
from pathlib import Path
import sys
import unittest
from contextlib import redirect_stdout, redirect_stderr

PROJECT_DIR = Path(__file__).resolve().parent.parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from logic_engine import (  # noqa: E402
    are_equivalent,
    check_existential,
    check_universal,
    parse_formula,
    truth_table,
    verify_argument,
)
from verifier import main, run_default_suite  # noqa: E402


class TestPolicyLogicVerifier(unittest.TestCase):
    def test_parsing_and_invalid_syntax(self) -> None:
        self.assertIsNotNone(parse_formula("(p & q) -> (r | !s)"))
        for bad in ("", "   ", "p &", "(p | q", "p @ q", "p q"):
            with self.subTest(formula=bad):
                with self.assertRaises(ValueError):
                    parse_formula(bad)

    def test_truth_table_three_vars_and_classifications(self) -> None:
        taut = truth_table("p | !p")
        self.assertEqual(taut.classification, "TAUTOLOGY")
        self.assertEqual(taut.row_count, 2)

        contr = truth_table("p & !p")
        self.assertEqual(contr.classification, "CONTRADICTION")
        self.assertEqual(contr.true_count, 0)

        three = truth_table("(auth & active) -> !blocked")
        self.assertEqual(three.row_count, 8)
        self.assertEqual(three.classification, "CONTINGENT")
        self.assertEqual(three.true_count, 7)
        self.assertEqual(three.false_count, 1)

    def test_gersting_table_1_14_equivalences(self) -> None:
        pairs = [
            ("!(p | q)", "!p & !q"),  # De Morgan
            ("!(p & q)", "!p | !q"),  # De Morgan
            ("p -> q", "!p | q"),  # Implication
            ("p -> q", "!q -> !p"),  # Contrapositive
            ("!!p", "p"),  # Double negation
        ]
        for a, b in pairs:
            with self.subTest(a=a, b=b):
                eq, counterexample = are_equivalent(a, b)
                self.assertTrue(eq)
                self.assertIsNone(counterexample)

        eq_bad, cex = are_equivalent("p -> q", "q -> p")
        self.assertFalse(eq_bad)
        self.assertIsNotNone(cex)

    def test_valid_and_invalid_deductions(self) -> None:
        # Modus Ponens
        self.assertTrue(verify_argument(["p -> q", "p"], "q").valid)
        # Modus Tollens
        self.assertTrue(verify_argument(["p -> q", "!q"], "!p").valid)
        # Hypothetical Syllogism
        self.assertTrue(verify_argument(["p -> q", "q -> r"], "p -> r").valid)
        # Disjunctive Syllogism
        self.assertTrue(verify_argument(["p | q", "!p"], "q").valid)
        # Converse fallacy
        bad = verify_argument(["paid -> access"], "access -> paid")
        self.assertFalse(bad.valid)
        self.assertEqual(bad.counterexample, {"access": True, "paid": False})

    def test_quantifiers_and_duality(self) -> None:
        services = [
            {"name": "auth_api", "backup": True},
            {"name": "billing_api", "backup": False},
        ]
        holds_all, cex = check_universal(services, lambda s: s["backup"])
        self.assertFalse(holds_all)
        self.assertEqual(cex["name"], "billing_api")

        holds_exists_missing, witness = check_existential(services, lambda s: not s["backup"])
        self.assertTrue(holds_exists_missing)
        self.assertEqual(witness["name"], "billing_api")

    def test_cli_json_and_error_exit(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["--json"])
        self.assertEqual(code, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed["cases_total"], 6)
        self.assertEqual(run_default_suite()["quantifiers"]["domain_size"], 3)

        err_buf = io.StringIO()
        with redirect_stderr(err_buf):
            bad_code = main(["--formula", "p ->"])
        self.assertEqual(bad_code, 1)

    def test_readme_hygiene(self) -> None:
        readme_path = PROJECT_DIR / "README.md"
        text = readme_path.read_text(encoding="utf-8")
        for ch in ("\u200b", "\u200c", "\u200d", "\ufeff", "\u2014", "\u2013"):
            self.assertNotIn(ch, text, f"Disallowed character {ch!r} in README.md")
        self.assertEqual(text.count("<h1>"), 1)
        self.assertIn("<h1>Policy Logic Verifier</h1>", text)
        self.assertIn('<div id="english"></div>', text)
        self.assertIn('<div id="portuguese"></div>', text)


if __name__ == "__main__":
    unittest.main()
