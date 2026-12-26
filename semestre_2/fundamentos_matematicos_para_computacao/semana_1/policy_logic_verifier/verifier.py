"""CLI for verifying access policies and logic rules (UNIVESP COM150)."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import sys
from typing import Any, Sequence

from logic_engine import (
    are_equivalent,
    check_existential,
    check_universal,
    truth_table,
    verify_argument,
)


@dataclass(frozen=True)
class PolicyCase:
    case_id: str
    kind: str
    description: str
    formula: str = ""
    compare_to: str = ""
    premises: tuple[str, ...] = ()
    conclusion: str = ""


DEFAULT_POLICY_CASES: tuple[PolicyCase, ...] = (
    PolicyCase(
        case_id="case_01_tautology_guard",
        kind="formula",
        description="Redundant always-true access guard",
        formula="(admin | !admin)",
    ),
    PolicyCase(
        case_id="case_02_contradiction_rule",
        kind="formula",
        description="Unreachable dead guest condition",
        formula="(is_guest & !is_guest)",
    ),
    PolicyCase(
        case_id="case_03_three_var_access",
        kind="formula",
        description="Three-variable access rule (2^3 = 8 rows)",
        formula="(auth & active) -> !blocked",
    ),
    PolicyCase(
        case_id="case_04_demorgan_equiv",
        kind="equivalence",
        description="De Morgan equivalence for disabled MFA/SSO",
        formula="!(mfa | sso)",
        compare_to="(!mfa & !sso)",
    ),
    PolicyCase(
        case_id="case_05_modus_ponens_valid",
        kind="argument",
        description="Valid Modus Ponens production deploy rule",
        premises=("prod_deploy -> tests_green", "prod_deploy"),
        conclusion="tests_green",
    ),
    PolicyCase(
        case_id="case_06_policy_gap_invalid",
        kind="argument",
        description="Invalid converse fallacy exposing policy gap",
        premises=("paid -> access",),
        conclusion="access -> paid",
    ),
)

DEFAULT_SERVICES: tuple[dict[str, Any], ...] = (
    {"name": "auth_api", "tls_enabled": True, "backup_verified": True},
    {"name": "billing_api", "tls_enabled": True, "backup_verified": False},
    {"name": "reports_worker", "tls_enabled": True, "backup_verified": True},
)


def run_default_suite() -> dict[str, Any]:
    """Run built-in policy verification cases plus finite-domain quantifier checks."""
    results: list[dict[str, Any]] = []
    for case in DEFAULT_POLICY_CASES:
        if case.kind == "formula":
            tt = truth_table(case.formula)
            results.append(
                {
                    "case_id": case.case_id,
                    "kind": case.kind,
                    "description": case.description,
                    "formula": case.formula,
                    "variables": list(tt.variables),
                    "row_count": tt.row_count,
                    "true_count": tt.true_count,
                    "classification": tt.classification,
                }
            )
        elif case.kind == "equivalence":
            eq, counterexample = are_equivalent(case.formula, case.compare_to)
            results.append(
                {
                    "case_id": case.case_id,
                    "kind": case.kind,
                    "description": case.description,
                    "formula_a": case.formula,
                    "formula_b": case.compare_to,
                    "equivalent": eq,
                    "counterexample": counterexample,
                }
            )
        elif case.kind == "argument":
            arg = verify_argument(case.premises, case.conclusion)
            results.append(
                {
                    "case_id": case.case_id,
                    "kind": case.kind,
                    "description": case.description,
                    "premises": list(arg.premises),
                    "conclusion": arg.conclusion,
                    "row_count": arg.row_count,
                    "valid": arg.valid,
                    "counterexample": arg.counterexample,
                }
            )

    all_tls, tls_counterexample = check_universal(DEFAULT_SERVICES, lambda s: bool(s["tls_enabled"]))
    all_backup, backup_counterexample = check_universal(
        DEFAULT_SERVICES, lambda s: bool(s["backup_verified"])
    )
    exists_no_backup, no_backup_witness = check_existential(
        DEFAULT_SERVICES, lambda s: not bool(s["backup_verified"])
    )

    quantifiers = {
        "domain_size": len(DEFAULT_SERVICES),
        "forall_tls_enabled": {
            "holds": all_tls,
            "counterexample": tls_counterexample["name"] if tls_counterexample else None,
        },
        "forall_backup_verified": {
            "holds": all_backup,
            "counterexample": backup_counterexample["name"] if backup_counterexample else None,
        },
        "exists_missing_backup": {
            "holds": exists_no_backup,
            "witness": no_backup_witness["name"] if no_backup_witness else None,
        },
    }
    return {
        "suite": "policy_logic_verifier",
        "cases_total": len(results),
        "results": results,
        "quantifiers": quantifiers,
    }


def format_report(payload: dict[str, Any]) -> str:
    """Format verification output for human-readable terminal display."""
    lines = [
        "=== Policy Logic Verifier (COM150 Propositional & Predicate Logic) ===",
        f"Cases: {payload['cases_total']} | Domain services: {payload['quantifiers']['domain_size']}",
        "",
    ]
    for item in payload["results"]:
        cid = item["case_id"]
        if item["kind"] == "formula":
            lines.append(
                f"  {cid:<28} | {item['classification']:<13} | rows={item['row_count']} | {item['description']}"
            )
        elif item["kind"] == "equivalence":
            status = "EQUIVALENT" if item["equivalent"] else f"NOT_EQUIV {item['counterexample']}"
            lines.append(f"  {cid:<28} | {status:<13} | {item['description']}")
        elif item["kind"] == "argument":
            status = "VALID" if item["valid"] else f"INVALID {item['counterexample']}"
            lines.append(f"  {cid:<28} | {status:<13} | {item['description']}")

    q = payload["quantifiers"]
    lines.extend(
        [
            "",
            "Quantifier Checks (Finite Service Domain):",
            f"  forall x, tls_enabled(x)     = {q['forall_tls_enabled']['holds']} (counterexample={q['forall_tls_enabled']['counterexample']})",
            f"  forall x, backup_verified(x) = {q['forall_backup_verified']['holds']} (counterexample={q['forall_backup_verified']['counterexample']})",
            f"  exists x, !backup_verified(x)= {q['exists_missing_backup']['holds']} (witness={q['exists_missing_backup']['witness']})",
        ]
    )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Verify backend access policies using propositional and predicate logic."
    )
    parser.add_argument("--formula", help="Classify a single propositional formula.")
    parser.add_argument("--equiv", nargs=2, metavar=("A", "B"), help="Check equivalence of two formulas.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--output", help="Optional UTF-8 file path to save the report.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.formula:
            tt = truth_table(args.formula)
            payload: dict[str, Any] = {
                "formula": tt.formula,
                "variables": list(tt.variables),
                "row_count": tt.row_count,
                "true_count": tt.true_count,
                "false_count": tt.false_count,
                "classification": tt.classification,
            }
            rendered = (
                json.dumps(payload, indent=2)
                if args.json
                else (
                    f"{tt.formula} -> {tt.classification} "
                    f"(vars={list(tt.variables)}, rows={tt.row_count}, true={tt.true_count})"
                )
            )
        elif args.equiv:
            eq, counterexample = are_equivalent(args.equiv[0], args.equiv[1])
            payload = {
                "formula_a": args.equiv[0],
                "formula_b": args.equiv[1],
                "equivalent": eq,
                "counterexample": counterexample,
            }
            rendered = (
                json.dumps(payload, indent=2)
                if args.json
                else (
                    f"{args.equiv[0]} <=> {args.equiv[1]} : "
                    f"{'EQUIVALENT' if eq else f'NOT_EQUIVALENT (counterexample={counterexample})'}"
                )
            )
        else:
            payload = run_default_suite()
            rendered = json.dumps(payload, indent=2) if args.json else format_report(payload)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered + "\n", encoding="utf-8", newline="\n")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
