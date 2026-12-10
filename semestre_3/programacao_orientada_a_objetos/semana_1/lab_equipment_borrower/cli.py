"""Interactive and demo CLI for Lab Equipment Borrower."""

from __future__ import annotations

import argparse
from models import Equipment, LoanRegistry


def build_sample_registry() -> LoanRegistry:
    """Create a sample registry with three technical lab assets."""
    registry = LoanRegistry()
    registry.register(Equipment("LAB-001", "Oscilloscope DS1054Z", "Electronics"))
    registry.register(Equipment("LAB-002", "Fluke 117 Multimeter", "Measurement"))
    registry.register(
        Equipment("LAB-003", "Thermal Camera E4", "Diagnostics", condition="maintenance")
    )
    return registry


def run_demo() -> int:
    """Execute a deterministic demonstration of OOP encapsulation and loan rules."""
    registry = build_sample_registry()
    print("=== Lab Equipment Borrower (Demo) ===")
    print("Initial available equipment:")
    for item in registry.list_available():
        print(" ", item.summary())

    print("\n1) Checking out LAB-001 to Ana Silva...")
    borrowed = registry.borrow("LAB-001", "Ana Silva")
    print(" ", borrowed.summary())

    print("\n2) Attempting double checkout on LAB-001 (expected block)...")
    try:
        registry.borrow("LAB-001", "Carlos Lima")
    except ValueError as exc:
        print(f"  Blocked as expected: {exc}")

    print("\n3) Attempting checkout on LAB-003 in maintenance (expected block)...")
    try:
        registry.borrow("LAB-003", "Carlos Lima")
    except ValueError as exc:
        print(f"  Blocked as expected: {exc}")

    print("\n4) Returning LAB-001 in 'ok' condition...")
    returned = registry.return_equipment("LAB-001", new_condition="ok")
    print(" ", returned.summary())
    return 0


def run_interactive() -> int:
    """Run a minimal interactive menu for manual practice."""
    registry = build_sample_registry()
    while True:
        print("\n=== Lab Equipment Borrower ===")
        print("1. List available | 2. List borrowed | 3. Checkout | 4. Return | 0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "0":
            return 0
        if choice == "1":
            for item in registry.list_available():
                print(" ", item.summary())
        elif choice == "2":
            borrowed = registry.list_borrowed()
            if not borrowed:
                print("  No borrowed items.")
            for item in borrowed:
                print(" ", item.summary())
        elif choice == "3":
            code = input("Asset code: ")
            borrower = input("Borrower name: ")
            try:
                item = registry.borrow(code, borrower)
                print("  Checked out:", item.summary())
            except (KeyError, ValueError) as exc:
                print(f"  Error: {exc}")
        elif choice == "4":
            code = input("Asset code: ")
            cond = input("New condition (ok/maintenance/damaged, Enter to keep): ").strip()
            try:
                item = registry.return_equipment(code, new_condition=cond or None)
                print("  Returned:", item.summary())
            except (KeyError, ValueError) as exc:
                print(f"  Error: {exc}")
        else:
            print("  Invalid option.")


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="Manage technical lab equipment loans.")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a non-interactive demonstration of loan rules.",
    )
    args = parser.parse_args(argv)
    return run_demo() if args.demo else run_interactive()


if __name__ == "__main__":
    raise SystemExit(main())
