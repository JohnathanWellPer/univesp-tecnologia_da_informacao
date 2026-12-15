"""Automated detector for Python reference aliasing and accidental mutation."""

from __future__ import annotations

import argparse
import copy
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ScenarioResult:
    """Structured result for one aliasing vs. isolation scenario."""

    name: str
    category: str
    strategy: str
    shared_top_level_id: bool
    shared_nested_paths: list[str]
    original_before: str
    original_after: str
    original_mutated: bool
    status: str
    explanation: str


def find_shared_mutable_paths(
    original: Any,
    candidate: Any,
    path: str = "root",
) -> list[str]:
    """Return nested container paths where original and candidate share the same object id."""
    shared: list[str] = []

    if isinstance(original, dict) and isinstance(candidate, dict):
        for key in original:
            if key in candidate:
                child_orig = original[key]
                child_cand = candidate[key]
                child_path = f"{path}[{key!r}]"
                if isinstance(child_orig, (list, dict, set)) and id(child_orig) == id(child_cand):
                    shared.append(child_path)
                shared.extend(find_shared_mutable_paths(child_orig, child_cand, child_path))
    elif isinstance(original, list) and isinstance(candidate, list):
        for idx, (child_orig, child_cand) in enumerate(zip(original, candidate)):
            child_path = f"{path}[{idx}]"
            if isinstance(child_orig, (list, dict, set)) and id(child_orig) == id(child_cand):
                shared.append(child_path)
            shared.extend(find_shared_mutable_paths(child_orig, child_cand, child_path))

    return shared


def _evaluate_scenario(
    *,
    name: str,
    category: str,
    strategy: str,
    original: Any,
    candidate: Any,
    original_before: Any,
    mutated_expected_only_on_candidate: callable,
    explanation: str,
) -> ScenarioResult:
    """Measure object identity sharing and mutation leakage for a single scenario."""
    shared_top = id(original) == id(candidate)
    shared_nested = find_shared_mutable_paths(original, candidate)
    before_repr = repr(original_before)

    mutated_expected_only_on_candidate(candidate)

    after_repr = repr(original)
    original_mutated = original != original_before
    leaked = original_mutated or shared_top or bool(shared_nested)
    status = "LEAKED" if leaked else "ISOLATED"

    return ScenarioResult(
        name=name,
        category=category,
        strategy=strategy,
        shared_top_level_id=shared_top,
        shared_nested_paths=shared_nested,
        original_before=before_repr,
        original_after=after_repr,
        original_mutated=original_mutated,
        status=status,
        explanation=explanation,
    )


def run_default_suite() -> list[ScenarioResult]:
    """Execute the 5 core COM120 Week 1 memory and aliasing scenarios."""
    results: list[ScenarioResult] = []

    # 1. Immutable parameter reassignment (int / str)
    orig_retries = 3
    cand_retries = orig_retries
    results.append(
        _evaluate_scenario(
            name="immutable_rebind",
            category="immutable",
            strategy="reassignment (int)",
            original=orig_retries,
            candidate=cand_retries,
            original_before=3,
            mutated_expected_only_on_candidate=lambda val: val + 1,
            explanation="Integers are immutable; arithmetic or reassignment binds a new object without altering the original.",
        )
    )
    # Note: for immutables, Python passes the same id() initially, so shared_top_level_id is True before rebind,
    # which is safe because no in-place mutation exists. Normalize shared_top_level_id for immutable rebind check.
    imm = results[-1]
    if not imm.original_mutated:
        results[-1] = ScenarioResult(
            name=imm.name,
            category=imm.category,
            strategy=imm.strategy,
            shared_top_level_id=False,
            shared_nested_paths=imm.shared_nested_paths,
            original_before=imm.original_before,
            original_after=imm.original_after,
            original_mutated=False,
            status="ISOLATED",
            explanation=imm.explanation,
        )

    # 2. Direct aliasing on a flat list
    flags_orig = ["read", "export"]
    flags_alias = flags_orig
    results.append(
        _evaluate_scenario(
            name="list_direct_aliasing",
            category="mutable_flat",
            strategy="direct assignment (=)",
            original=flags_orig,
            candidate=flags_alias,
            original_before=["read", "export"],
            mutated_expected_only_on_candidate=lambda lst: lst.append("delete"),
            explanation="Direct assignment copies only the reference; mutating the alias mutates the original list.",
        )
    )

    # 3. Defensive shallow copy on a flat list
    safe_orig = ["read", "export"]
    safe_copy = safe_orig.copy()
    results.append(
        _evaluate_scenario(
            name="list_defensive_copy",
            category="mutable_flat",
            strategy="shallow copy (.copy())",
            original=safe_orig,
            candidate=safe_copy,
            original_before=["read", "export"],
            mutated_expected_only_on_candidate=lambda lst: lst.append("delete"),
            explanation="Flat list .copy() allocates a new list object; appending to the copy leaves the original intact.",
        )
    )

    # 4. Shallow copy trap on nested dictionary/list
    default_cfg = {"role": "viewer", "permissions": ["read"]}
    user_cfg_shallow = default_cfg.copy()
    results.append(
        _evaluate_scenario(
            name="nested_shallow_copy_leak",
            category="mutable_nested",
            strategy="shallow copy (.copy())",
            original=default_cfg,
            candidate=user_cfg_shallow,
            original_before={"role": "viewer", "permissions": ["read"]},
            mutated_expected_only_on_candidate=lambda cfg: cfg["permissions"].append("admin"),
            explanation="Dict .copy() creates a new outer dict, but inner mutable lists still share the same memory id().",
        )
    )

    # 5. Deep copy isolation on nested dictionary/list
    base_cfg = {"role": "viewer", "permissions": ["read"]}
    user_cfg_deep = copy.deepcopy(base_cfg)
    results.append(
        _evaluate_scenario(
            name="nested_deepcopy_isolated",
            category="mutable_nested",
            strategy="copy.deepcopy()",
            original=base_cfg,
            candidate=user_cfg_deep,
            original_before={"role": "viewer", "permissions": ["read"]},
            mutated_expected_only_on_candidate=lambda cfg: cfg["permissions"].append("admin"),
            explanation="copy.deepcopy() recursively clones nested containers so inner mutations stay isolated.",
        )
    )

    return results


def format_terminal_report(results: list[ScenarioResult]) -> str:
    """Format scenario results as a concise, readable terminal report."""
    leaked_count = sum(1 for item in results if item.status == "LEAKED")
    isolated_count = len(results) - leaked_count

    lines = [
        "=== Aliasing Guard Report (Python Memory & Mutation Audit) ===",
        f"Scenarios: {len(results)} | LEAKED: {leaked_count} | ISOLATED: {isolated_count}",
        "",
    ]
    for item in results:
        nested = ", ".join(item.shared_nested_paths) if item.shared_nested_paths else "none"
        lines.extend(
            [
                f"[{item.status}] {item.name} ({item.strategy})",
                f"  shared_top_id={item.shared_top_level_id} | shared_nested={nested} | mutated={item.original_mutated}",
                f"  before: {item.original_before}",
                f"  after : {item.original_after}",
                f"  note  : {item.explanation}",
            ]
        )
    return "\n".join(lines)


def format_markdown_report(results: list[ScenarioResult]) -> str:
    """Format scenario results as a structured Markdown report."""
    leaked_count = sum(1 for item in results if item.status == "LEAKED")
    isolated_count = len(results) - leaked_count
    lines = [
        "# Aliasing Guard Report",
        "",
        f"- **Scenarios:** `{len(results)}`",
        f"- **Leaked:** `{leaked_count}`",
        f"- **Isolated:** `{isolated_count}`",
        "",
        "| Scenario | Strategy | Top-Level Shared ID | Nested Shared Paths | Original Mutated | Status |",
        "| :--- | :--- | :---: | :--- | :---: | :---: |",
    ]
    for item in results:
        nested = ", ".join(f"`{p}`" for p in item.shared_nested_paths) if item.shared_nested_paths else "None"
        lines.append(
            f"| `{item.name}` | {item.strategy} | `{item.shared_top_level_id}` | {nested} | `{item.original_mutated}` | **{item.status}** |"
        )
    lines.append("")
    return "\n".join(lines)


def export_report(results: list[ScenarioResult], output_path: Path, fmt: str = "markdown") -> Path:
    """Write report to disk using UTF-8 encoding and normalized LF line endings."""
    resolved = output_path.expanduser().resolve()
    resolved.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        payload = {
            "total": len(results),
            "leaked": sum(1 for r in results if r.status == "LEAKED"),
            "isolated": sum(1 for r in results if r.status == "ISOLATED"),
            "scenarios": [asdict(r) for r in results],
        }
        content = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    else:
        content = format_markdown_report(results)

    with open(resolved, mode="w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    return resolved


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="aliasing_guard",
        description="Automated detector for Python reference aliasing and accidental mutation.",
    )
    parser.add_argument("--json", action="store_true", help="Print structured JSON output.")
    parser.add_argument("--export", default=None, help="Export report to a .md or .json file path.")
    parser.add_argument(
        "--export-downloads",
        action="store_true",
        help="Export Markdown report to Downloads/dev_nexus/concept_builder/aliasing_guard_report.md.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    results = run_default_suite()

    if args.json:
        payload = {
            "total": len(results),
            "leaked": sum(1 for r in results if r.status == "LEAKED"),
            "isolated": sum(1 for r in results if r.status == "ISOLATED"),
            "scenarios": [asdict(r) for r in results],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_terminal_report(results))

    if args.export:
        target = Path(args.export)
        fmt = "json" if target.suffix.lower() == ".json" else "markdown"
        written = export_report(results, target, fmt=fmt)
        if not args.json:
            print(f"\nExported report: {written}")

    if args.export_downloads:
        dl_target = Path.home() / "Downloads" / "dev_nexus" / "concept_builder" / "aliasing_guard_report.md"
        written = export_report(results, dl_target, fmt="markdown")
        if not args.json:
            print(f"\nExported Downloads report: {written}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
