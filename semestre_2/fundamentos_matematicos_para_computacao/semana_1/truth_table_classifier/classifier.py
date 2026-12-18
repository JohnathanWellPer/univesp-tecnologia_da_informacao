"""Deterministic truth table generator and classifier for propositional logic."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import itertools
import json
from pathlib import Path
import sys

MODULE_DIR = Path(__file__).resolve().parent
if str(MODULE_DIR) not in sys.path:
    sys.path.insert(0, str(MODULE_DIR))

from logic_parser import evaluate, extract_variables, parse_formula  # noqa: E402

DEFAULT_FORMULAS: tuple[str, ...] = (
    "P | !P",
    "P & !P",
    "(P -> Q) <-> (!P | Q)",
    "!(P | Q) <-> (!P & !Q)",
    "(P & Q) -> R",
)


@dataclass(frozen=True)
class TruthTableRow:
    """Single valuation row in a 2^n truth table."""

    valuation: dict[str, bool]
    result: bool


@dataclass(frozen=True)
class TruthTableReport:
    """Complete truth table evaluation and semantic classification."""

    formula: str
    variables: list[str]
    row_count: int
    classification: str
    true_count: int
    false_count: int
    rows: list[TruthTableRow]


def build_truth_table(formula: str, *, max_vars: int = 10) -> TruthTableReport:
    """Generate all 2^n valuations for a valid FBF and classify it."""
    if max_vars < 1:
        raise ValueError("max_vars must be at least 1.")
    ast = parse_formula(formula)
    variables = extract_variables(ast)
    if len(variables) > max_vars:
        raise ValueError(f"Formula has {len(variables)} variables, exceeding max_vars={max_vars}.")

    rows: list[TruthTableRow] = []
    true_count = 0
    for combo in itertools.product((True, False), repeat=len(variables)):
        valuation = dict(zip(variables, combo))
        outcome = evaluate(ast, valuation)
        if outcome:
            true_count += 1
        rows.append(TruthTableRow(valuation=valuation, result=outcome))

    row_count = len(rows)
    false_count = row_count - true_count
    if true_count == row_count:
        classification = "TAUTOLOGY"
    elif true_count == 0:
        classification = "CONTRADICTION"
    else:
        classification = "CONTINGENCY"

    return TruthTableReport(
        formula=formula.strip(),
        variables=variables,
        row_count=row_count,
        classification=classification,
        true_count=true_count,
        false_count=false_count,
        rows=rows,
    )


def _bool_label(val: bool) -> str:
    return "V" if val else "F"


def format_terminal_report(reports: list[TruthTableReport]) -> str:
    """Render truth table reports for terminal readability."""
    lines = [
        "=== Truth Table Classifier (COM150 Propositional Audit) ===",
        f"Formulas evaluated: {len(reports)}",
        "",
    ]
    for rep in reports:
        lines.append(f"[{rep.classification}] {rep.formula}")
        lines.append(
            f"  vars={','.join(rep.variables)} | rows=2^{len(rep.variables)}={rep.row_count} "
            f"| V={rep.true_count} | F={rep.false_count}"
        )
        header = "  " + " | ".join(rep.variables) + " || OUT"
        lines.append(header)
        lines.append("  " + "-" * (len(header) - 2))
        for row in rep.rows:
            vals = " | ".join(
                _bool_label(row.valuation[v]).ljust(len(v)) for v in rep.variables
            )
            lines.append(f"  {vals} || {_bool_label(row.result)}")
        lines.append("")
    return "\n".join(lines).rstrip()


def format_markdown_report(reports: list[TruthTableReport]) -> str:
    """Render truth table reports as structured Markdown."""
    lines = [
        "# Truth Table Classifier Report",
        "",
        f"- **Formulas evaluated:** `{len(reports)}`",
        "",
        "| Formula | Variables | Rows (2<sup>n</sup>) | V / F | Classification |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for rep in reports:
        vars_str = ", ".join(f"`{v}`" for v in rep.variables)
        escaped_formula = rep.formula.replace("|", r"\|")
        lines.append(
            f"| `{escaped_formula}` | {vars_str} | `{rep.row_count}` | `{rep.true_count} / {rep.false_count}` | **{rep.classification}** |"
        )
    lines.append("")
    for rep in reports:
        lines.append(f"## `{rep.formula}` — `{rep.classification}`")
        lines.append("")
        cols = rep.variables + ["OUT"]
        lines.append("| " + " | ".join(cols) + " |")
        lines.append("| " + " | ".join(":---:" for _ in cols) + " |")
        for row in rep.rows:
            cells = [_bool_label(row.valuation[v]) for v in rep.variables] + [_bool_label(row.result)]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    return "\n".join(lines)


def export_report(reports: list[TruthTableReport], output_path: Path, fmt: str = "markdown") -> Path:
    """Write report to disk using UTF-8 encoding and normalized LF endings."""
    resolved = output_path.expanduser().resolve()
    resolved.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        payload = {
            "total": len(reports),
            "reports": [asdict(r) for r in reports],
        }
        content = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    else:
        content = format_markdown_report(reports)

    with open(resolved, mode="w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    return resolved


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="truth_table_classifier",
        description="Deterministic 2^n truth table generator and classifier for propositional logic.",
    )
    parser.add_argument(
        "--formula",
        action="append",
        default=None,
        help="Propositional formula to evaluate (repeatable). Defaults to COM150 core suite.",
    )
    parser.add_argument("--json", action="store_true", help="Print structured JSON output.")
    parser.add_argument("--export", default=None, help="Export report to a .md or .json file path.")
    parser.add_argument(
        "--export-downloads",
        action="store_true",
        help="Export Markdown report to Downloads/dev_nexus/concept_builder/truth_table_classifier_report.md.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    formulas = args.formula if args.formula else list(DEFAULT_FORMULAS)

    try:
        reports = [build_truth_table(f) for f in formulas]
    except ValueError as exc:
        print(f"[ERROR] Invalid formula: {exc}", file=sys.stderr)
        return 1

    if args.json:
        payload = {"total": len(reports), "reports": [asdict(r) for r in reports]}
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_terminal_report(reports))

    if args.export:
        target = Path(args.export)
        fmt = "json" if target.suffix.lower() == ".json" else "markdown"
        written = export_report(reports, target, fmt=fmt)
        if not args.json:
            print(f"\nExported report: {written}")

    if args.export_downloads:
        dl_target = Path.home() / "Downloads" / "dev_nexus" / "concept_builder" / "truth_table_classifier_report.md"
        written = export_report(reports, dl_target, fmt="markdown")
        if not args.json:
            print(f"\nExported Downloads report: {written}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
