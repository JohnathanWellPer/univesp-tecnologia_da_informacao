"""Unit tests for lab_equipment_borrower OOP models."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from models import Equipment, LoanRegistry  # noqa: E402


class TestLabEquipmentBorrower(unittest.TestCase):
    """Verify encapsulation, property validation, and loan lifecycle rules."""

    def test_valid_creation_and_encapsulated_properties(self) -> None:
        item = Equipment("LAB-010", "Logic Analyzer", "Electronics")
        self.assertEqual(item.asset_code, "LAB-010")
        self.assertEqual(item.name, "Logic Analyzer")
        self.assertEqual(item.category, "Electronics")
        self.assertEqual(item.condition, "ok")
        self.assertTrue(item.available)
        self.assertIsNone(item.borrower)
        with self.assertRaises(AttributeError):
            item.asset_code = "OTHER"  # type: ignore[misc]

    def test_validation_errors_on_empty_fields_and_invalid_condition(self) -> None:
        with self.assertRaises(ValueError):
            Equipment("", "Multimeter", "Measurement")
        with self.assertRaises(ValueError):
            Equipment("LAB-011", " ", "Measurement")
        with self.assertRaises(ValueError):
            Equipment("LAB-012", "Multimeter", "Measurement", condition="broken")

        item = Equipment("LAB-013", "Multimeter", "Measurement")
        with self.assertRaises(ValueError):
            item.condition = "retired"

    def test_checkout_and_return_lifecycle_with_condition_update(self) -> None:
        item = Equipment("LAB-020", "Soldering Station", "Hardware")
        item.checkout("Maria Souza")
        self.assertFalse(item.available)
        self.assertEqual(item.borrower, "Maria Souza")

        item.return_item(new_condition="maintenance")
        self.assertTrue(item.available)
        self.assertIsNone(item.borrower)
        self.assertEqual(item.condition, "maintenance")

    def test_blocks_double_checkout_and_unfit_condition_checkout(self) -> None:
        item = Equipment("LAB-030", "Oscilloscope", "Electronics")
        item.checkout("Joao Pedro")
        with self.assertRaises(ValueError):
            item.checkout("Outro Usuario")

        damaged_item = Equipment("LAB-031", "Power Supply", "Electronics", condition="damaged")
        with self.assertRaises(ValueError):
            damaged_item.checkout("Maria Souza")

    def test_loan_registry_prevents_duplicates_and_filters_lists(self) -> None:
        registry = LoanRegistry()
        eq1 = Equipment("LAB-100", "Crimper", "Networking")
        eq2 = Equipment("LAB-101", "Cable Tester", "Networking")
        registry.register(eq1)
        registry.register(eq2)

        with self.assertRaises(ValueError):
            registry.register(Equipment("LAB-100", "Duplicate", "Networking"))

        registry.borrow("LAB-100", "Lucas")
        self.assertEqual([e.asset_code for e in registry.list_available()], ["LAB-101"])
        self.assertEqual([e.asset_code for e in registry.list_borrowed()], ["LAB-100"])

        registry.return_equipment("LAB-100")
        self.assertEqual(len(registry.list_available()), 2)
        self.assertEqual(len(registry.list_borrowed()), 0)

    def test_return_when_not_borrowed_and_list_all(self) -> None:
        registry = LoanRegistry()
        eq1 = Equipment("LAB-200", "Crimper", "Networking")
        eq2 = Equipment("LAB-201", "Tone Generator", "Networking")
        registry.register(eq1)
        registry.register(eq2)

        with self.assertRaises(ValueError):
            eq1.return_item()
        with self.assertRaises(KeyError):
            registry.get("LAB-999")
        self.assertEqual(
            [e.asset_code for e in registry.list_all()], ["LAB-200", "LAB-201"]
        )


if __name__ == "__main__":
    unittest.main()
