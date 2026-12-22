"""CLI auditor mapping real engineering incidents to the 6 computing layers (COM140)."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import sys

MODULE_DIR = Path(__file__).resolve().parent
if str(MODULE_DIR) not in sys.path:
    sys.path.insert(0, str(MODULE_DIR))

from layer_model import AuditFinding, IncidentCase, LAYERS, classify_incident  # noqa: E402

DEFAULT_INCIDENTS: tuple[IncidentCase, ...] = (
    IncidentCase(
        case_id="inc_01_utf8_csv",
        title="Corrupted accented characters in imported CSV",
        signals=("mojibake_utf8", "encoding_mismatch"),
    ),
    IncidentCase(
        case_id="inc_02_ssd_degradation",
        title="Host storage read errors under load",
        signals=("disk_smart_error", "io_controller_timeout"),
    ),
    IncidentCase(
        case_id="inc_03_shared_state_bug",
        title="User permissions mutated by shallow copy",
        signals=("aliasing_mutation_bug",),
    ),
    IncidentCase(
        case_id="inc_04_worker_deadlock",
        title="Background worker stuck on locked log file",
        signals=("file_lock_contention", "thread_deadlock"),
    ),
    IncidentCase(
        case_id="inc_05_pricing_guard",
        title="Checkout accepted negative-margin discount",
        signals=("business_rule_violation", "missing_domain_guard"),
    ),
    IncidentCase(
        case_id="inc_06_api_gateway_timeout",
        title="Intermittent external API gateway failures",
        signals=("network_latency_spike", "http_502_bad_gateway"),
    ),
    IncidentCase(
        case_id="inc_07_quantum_niche_check",
        title="Large combinatorial route scheduling evaluation",
        signals=("business_rule_violation",),
        workload_type="quantum_candidate",
    ),
)


@dataclass(frozen=True)
class AuditReport:
    """Aggregated audit report across all evaluated incidents."""

    total_cases: int
    layers_catalog_count: int
    quantum_advisories: int
    findings: list[AuditFinding]


def run_audit(cases: list[IncidentCase] | tuple[IncidentCase, ...] | None = None) -> AuditReport:
    """Classify every supplied incident case and summarize findings."""
    active_cases = list(cases) if cases is not None else list(DEFAULT_INCIDENTS)
    findings = [classify_incident(case) for case in active_cases]
    quantum_count = sum(1 for item in active_cases if item.workload_type == "quantum_candidate")
    return AuditReport(
        total_cases=len(findings),
        layers_catalog_count=len(LAYERS),
        quantum_advisories=quantum_count,
        findings=findings,
    )


def format_terminal_report(report: AuditReport) -> str:
    """Render audit findings as aligned, readable terminal output."""
    lines = [
        "=== Abstraction Layer Auditor (COM140 6-Layer Triage) ===",
        f"Cases: {report.total_cases} | Layers cataloged: {report.layers_catalog_count} | Quantum advisories: {report.quantum_advisories}",
        "",
        "  case_id                    | layer                | pillar            | conf   | title",
        "  ---------------------------+----------------------+-------------------+--------+-----------------------------------------------",
    ]
    for f in report.findings:
        layer_lbl = f"L{f.matched_layer_order} {f.matched_layer_title}" if f.matched_layer_order else f.matched_layer_title
        lines.append(
            f"  {f.case_id:<26} | {layer_lbl:<20} | {f.pillar:<17} | {f.confidence:<6} | {f.title}"
        )
    lines.append("")
    lines.append("Actionable First Checks:")
    for f in report.findings:
        lines.append(f"  - [{f.case_id}] {f.first_check}")
        if "Quantum-candidate" in f.paradigm_note:
            lines.append(f"    [PARADIGM] {f.paradigm_note}")
    return "\n".join(lines)


def _esc(text: str) -> str:
    """Escape pipe characters for safe GitHub Flavored Markdown table cells."""
    return text.replace("|", r"\|")


def format_markdown_report(report: AuditReport) -> str:
    """Render audit findings as GitHub-safe Markdown (zero raw LaTeX, escaped pipes)."""
    lines = [
        "# Abstraction Layer Auditor Report",
        "",
        f"- **Cases Audited:** `{report.total_cases}`",
        f"- **Layers Cataloged (Dale & Lewis):** `{report.layers_catalog_count}`",
        f"- **Quantum Advisories:** `{report.quantum_advisories}`",
        "",
        "| Case ID | Layer | Pillar | Confidence | Title | First Check |",
        "| :--- | :--- | :--- | :---: | :--- | :--- |",
    ]
    for f in report.findings:
        layer_lbl = f"L{f.matched_layer_order} {f.matched_layer_title}" if f.matched_layer_order else f.matched_layer_title
        lines.append(
            f"| `{_esc(f.case_id)}` | {_esc(layer_lbl)} | {_esc(f.pillar)} | **{f.confidence}** | "
            f"{_esc(f.title)} | {_esc(f.first_check)} |"
        )
    lines.append("")
    quantum_items = [f for f in report.findings if "Quantum-candidate" in f.paradigm_note]
    if quantum_items:
        lines.append("## Paradigm Advisories (Classical vs. Quantum)")
        lines.append("")
        for f in quantum_items:
            lines.append(f"- **`{_esc(f.case_id)}`:** {f.paradigm_note}")
        lines.append("")
    return "\n".join(lines)


def export_report(report: AuditReport, output_path: Path, fmt: str = "markdown") -> Path:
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
        prog="abstraction_layer_auditor",
        description="Deterministic 6-layer incident triage auditor (UNIVESP COM140).",
    )
    parser.add_argument(
        "--signal",
        action="append",
        default=None,
        help="Symptom signal for ad-hoc triage (repeatable). Defaults to 7 built-in cases.",
    )
    parser.add_argument("--title", default="Ad-hoc incident", help="Title for ad-hoc --signal triage.")
    parser.add_argument(
        "--quantum-check",
        action="store_true",
        help="Flag ad-hoc incident as a quantum-candidate workload for classical vs. quantum advisory.",
    )
    parser.add_argument("--json", action="store_true", help="Print structured JSON output.")
    parser.add_argument("--export", default=None, help="Export report to a .md or .json file path.")
    parser.add_argument(
        "--export-downloads",
        action="store_true",
        help="Export Markdown report to Downloads/dev_nexus/concept_builder/abstraction_layer_auditor_report.md.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.signal is not None:
            case = IncidentCase(
                case_id="adhoc_01",
                title=args.title,
                signals=tuple(args.signal),
                workload_type="quantum_candidate" if args.quantum_check else "classical",
            )
            report = run_audit([case])
        else:
            report = run_audit()
    except ValueError as exc:
        print(f"[ERROR] Invalid incident input: {exc}", file=sys.stderr)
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
        dl_target = Path.home() / "Downloads" / "dev_nexus" / "concept_builder" / "abstraction_layer_auditor_report.md"
        written = export_report(report, dl_target, fmt="markdown")
        if not args.json:
            print(f"\nExported Downloads report: {written}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
