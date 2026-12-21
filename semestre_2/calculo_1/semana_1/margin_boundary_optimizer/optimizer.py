"""CLI optimizer and domain-boundary auditor for constrained pricing (MCA501)."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import sys

import numpy as np

MODULE_DIR = Path(__file__).resolve().parent
if str(MODULE_DIR) not in sys.path:
    sys.path.insert(0, str(MODULE_DIR))

from pricing_model import PointAudit, PricingModel  # noqa: E402


@dataclass(frozen=True)
class OptimizationReport:
    """Complete optimization and domain boundary audit report."""

    domain_y_min: float
    domain_y_max: float
    quadratic_coeffs: list[float]
    grid_steps: int
    candidate: PointAudit
    grid_optimum: PointAudit
    analytical_constrained_optimum: PointAudit
    unconstrained_vertex: PointAudit
    profit_gap_vs_candidate: float
    sensitivity_samples: list[PointAudit]


def run_optimization(
    model: PricingModel | None = None,
    *,
    candidate_x: float = 250.0,
    candidate_y: float = 125.0,
    steps: int = 1501,
) -> OptimizationReport:
    """Audit candidate point and compare against grid, constrained, and algebraic optima."""
    if steps < 2:
        raise ValueError("steps must be at least 2.")
    if candidate_x < 0 or candidate_y < 0:
        raise ValueError("Candidate prices must be non-negative.")

    active_model = model or PricingModel()
    y_min, y_max = active_model.valid_y_domain()
    a, b, c = active_model.reduced_quadratic_coeffs()

    y_grid = np.linspace(y_min, y_max, steps)
    x_grid = active_model.price_ratio * y_grid
    q_g = active_model.gold_intercept - active_model.gold_slope * x_grid
    q_p = active_model.popular_intercept - active_model.popular_slope * y_grid
    cost = (active_model.cost_base - active_model.gold_slope * x_grid - active_model.popular_slope * y_grid) ** 2
    profits = q_g * x_grid + q_p * y_grid - cost

    best_idx = int(np.argmax(profits))
    best_y_grid = float(y_grid[best_idx])
    best_x_grid = float(x_grid[best_idx])

    vertex_x, vertex_y = active_model.unconstrained_vertex()
    clamped_y = max(y_min, min(y_max, vertex_y))
    clamped_x = active_model.gold_price(clamped_y)

    candidate_audit = active_model.audit_point("candidate", candidate_x, candidate_y)
    grid_opt_audit = active_model.audit_point("grid_optimum", best_x_grid, best_y_grid)
    analytical_opt_audit = active_model.audit_point("constrained_optimum", clamped_x, clamped_y)
    vertex_audit = active_model.audit_point("unconstrained_vertex", vertex_x, vertex_y)

    sample_ys = (0.0, 50.0, 100.0, 125.0, 140.0, 150.0, 155.0)
    samples = [
        active_model.audit_point(f"y={y_val:.0f}", active_model.gold_price(y_val), y_val)
        for y_val in sample_ys
    ]

    gap = round(analytical_opt_audit.profit - candidate_audit.profit, 6)
    return OptimizationReport(
        domain_y_min=round(y_min, 6),
        domain_y_max=round(y_max, 6),
        quadratic_coeffs=[round(a, 6), round(b, 6), round(c, 6)],
        grid_steps=steps,
        candidate=candidate_audit,
        grid_optimum=grid_opt_audit,
        analytical_constrained_optimum=analytical_opt_audit,
        unconstrained_vertex=vertex_audit,
        profit_gap_vs_candidate=gap,
        sensitivity_samples=samples,
    )


def format_terminal_report(report: OptimizationReport) -> str:
    """Render report as a clear, column-aligned terminal summary."""
    a, b, c = report.quadratic_coeffs
    lines = [
        "=== Margin Boundary Optimizer (MCA501 Pricing Audit) ===",
        f"Reduced profit: L(y) = {a:.2f}*y^2 + {b:.2f}*y + {c:.2f}",
        f"Valid domain  : {report.domain_y_min:.2f} <= y <= {report.domain_y_max:.2f} (0.00 <= x <= {2*report.domain_y_max:.2f})",
        f"Grid search   : {report.grid_steps} points (NumPy linspace)",
        "",
        "Key Points:",
    ]
    for pt in (
        report.candidate,
        report.grid_optimum,
        report.analytical_constrained_optimum,
        report.unconstrained_vertex,
    ):
        flag = "FEASIBLE" if pt.feasible else "INFEASIBLE"
        lines.append(
            f"  [{flag:<10}] {pt.label:<20} x={pt.price_gold:>6.2f} y={pt.price_popular:>6.2f} "
            f"q_g={pt.demand_gold:>6.2f} q_p={pt.demand_popular:>6.2f} L={pt.profit:>9.2f} | {pt.violation_reason}"
        )

    lines.extend(
        [
            "",
            f"Profit gap (constrained optimum - candidate): {report.profit_gap_vs_candidate:+.2f}",
            "",
            "Sensitivity Sweep (x = 2y):",
            "  y      | x      | q_gold | q_pop  | profit    | status",
            "  -------+--------+--------+--------+-----------+-----------",
        ]
    )
    for row in report.sensitivity_samples:
        st = "FEASIBLE" if row.feasible else "INFEASIBLE"
        lines.append(
            f"  {row.price_popular:>6.2f} | {row.price_gold:>6.2f} | {row.demand_gold:>6.2f} | "
            f"{row.demand_popular:>6.2f} | {row.profit:>9.2f} | {st}"
        )
    return "\n".join(lines)


def format_markdown_report(report: OptimizationReport) -> str:
    """Render report as GitHub-safe Markdown (zero raw LaTeX)."""
    a, b, c = report.quadratic_coeffs
    lines = [
        "# Margin Boundary Optimizer Report",
        "",
        f"- **Reduced Profit Model:** `L(y) = {a:.2f} * y^2 + {b:.2f} * y + {c:.2f}` (constraint: `x = 2y`)",
        f"- **Valid Demand Domain:** `{report.domain_y_min:.2f} ≤ y ≤ {report.domain_y_max:.2f}` (`0.00 ≤ x ≤ {2*report.domain_y_max:.2f}`)",
        f"- **Grid Resolution:** `{report.grid_steps}` points",
        f"- **Profit Gap (Optimum − Candidate):** `{report.profit_gap_vs_candidate:+.2f}`",
        "",
        "## Key Points Audit",
        "",
        "| Point | x (Gold) | y (Popular) | q_gold | q_popular | Profit L(x,y) | Status | Notes |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for pt in (
        report.candidate,
        report.grid_optimum,
        report.analytical_constrained_optimum,
        report.unconstrained_vertex,
    ):
        status = "**FEASIBLE**" if pt.feasible else "**INFEASIBLE**"
        safe_reason = pt.violation_reason.replace("|", r"\|")
        lines.append(
            f"| `{pt.label}` | `{pt.price_gold:.2f}` | `{pt.price_popular:.2f}` | "
            f"`{pt.demand_gold:.2f}` | `{pt.demand_popular:.2f}` | `{pt.profit:.2f}` | {status} | {safe_reason} |"
        )

    lines.extend(
        [
            "",
            "## Sensitivity Sweep (x = 2y)",
            "",
            "| y | x | q_gold | q_popular | Profit L(y) | Status |",
            "| :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
    )
    for row in report.sensitivity_samples:
        st = "FEASIBLE" if row.feasible else "INFEASIBLE"
        lines.append(
            f"| `{row.price_popular:.2f}` | `{row.price_gold:.2f}` | `{row.demand_gold:.2f}` | "
            f"`{row.demand_popular:.2f}` | `{row.profit:.2f}` | {st} |"
        )
    lines.append("")
    return "\n".join(lines)


def export_report(report: OptimizationReport, output_path: Path, fmt: str = "markdown") -> Path:
    """Write report to disk using UTF-8 encoding and normalized LF line endings."""
    resolved = output_path.expanduser().resolve()
    resolved.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        content = json.dumps(asdict(report), ensure_ascii=False, indent=2) + "\n"
    else:
        content = format_markdown_report(report)

    with open(resolved, mode="w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    return resolved


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="margin_boundary_optimizer",
        description="Constrained pricing optimizer and domain boundary auditor (UNIVESP MCA501).",
    )
    parser.add_argument("--candidate-x", type=float, default=250.0, help="Candidate Gold price x.")
    parser.add_argument("--candidate-y", type=float, default=125.0, help="Candidate Popular price y.")
    parser.add_argument("--steps", type=int, default=1501, help="Number of NumPy grid points (>= 2).")
    parser.add_argument("--json", action="store_true", help="Print structured JSON output.")
    parser.add_argument("--export", default=None, help="Export report to a .md or .json file path.")
    parser.add_argument(
        "--export-downloads",
        action="store_true",
        help="Export Markdown report to Downloads/dev_nexus/concept_builder/margin_boundary_optimizer_report.md.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        report = run_optimization(
            candidate_x=args.candidate_x,
            candidate_y=args.candidate_y,
            steps=args.steps,
        )
    except ValueError as exc:
        print(f"[ERROR] Invalid parameters: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(asdict(report), ensure_ascii=False, indent=2))
    else:
        print(format_terminal_report(report))

    if args.export:
        target = Path(args.export)
        fmt = "json" if target.suffix.lower() == ".json" else "markdown"
        written = export_report(report, target, fmt=fmt)
        if not args.json:
            print(f"\nExported report: {written}")

    if args.export_downloads:
        dl_target = Path.home() / "Downloads" / "dev_nexus" / "concept_builder" / "margin_boundary_optimizer_report.md"
        written = export_report(report, dl_target, fmt="markdown")
        if not args.json:
            print(f"\nExported Downloads report: {written}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
