"""Six-layer computing abstraction model and incident triage engine (UNIVESP COM140)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LayerSpec:
    """One canonical computing layer from Dale & Lewis (Chapter 1)."""

    order: int
    key: str
    title: str
    pillar: str  # Carvalho & Lorena 3 pillars: Data | Hardware | Software
    summary: str
    signals: tuple[str, ...]
    first_check: str


@dataclass(frozen=True)
class IncidentCase:
    """Structured incident or workload submitted for layer triage."""

    case_id: str
    title: str
    signals: tuple[str, ...]
    workload_type: str = "classical"  # "classical" | "quantum_candidate"


@dataclass(frozen=True)
class AuditFinding:
    """Deterministic classification result linking symptoms to an abstraction layer."""

    case_id: str
    title: str
    matched_layer_order: int | None
    matched_layer_key: str
    matched_layer_title: str
    pillar: str
    matched_signals: list[str]
    confidence: str  # HIGH | MEDIUM | LOW
    first_check: str
    rationale: str
    paradigm_note: str


LAYERS: tuple[LayerSpec, ...] = (
    LayerSpec(
        order=1,
        key="information",
        title="Information",
        pillar="Data",
        summary="Binary encoding, character sets, numeric precision, and raw data representation.",
        signals=(
            "encoding_mismatch",
            "mojibake_utf8",
            "float_precision_loss",
            "corrupted_binary_payload",
            "invalid_schema_bytes",
        ),
        first_check="Verify source encoding (UTF-8), data types, and numeric precision before changing business logic.",
    ),
    LayerSpec(
        order=2,
        key="hardware",
        title="Hardware",
        pillar="Hardware",
        summary="Physical CPU, RAM, storage devices, thermal limits, and electronic circuits.",
        signals=(
            "cpu_thermal_throttle",
            "disk_smart_error",
            "ram_ecc_fault",
            "power_rail_drop",
            "io_controller_timeout",
        ),
        first_check="Inspect SMART disk health, memory diagnostics, temperatures, and power delivery.",
    ),
    LayerSpec(
        order=3,
        key="programming",
        title="Programming",
        pillar="Software",
        summary="Algorithms, data structures, control flow, memory references, and syntax/type errors.",
        signals=(
            "aliasing_mutation_bug",
            "null_pointer_exception",
            "off_by_one_loop",
            "infinite_recursion",
            "type_mismatch_error",
        ),
        first_check="Reproduce with a minimal unit test, inspect state transitions, and check variable references.",
    ),
    LayerSpec(
        order=4,
        key="operating_system",
        title="Operating System",
        pillar="Software",
        summary="Process scheduling, memory management, file locks, permissions, and syscalls.",
        signals=(
            "file_lock_contention",
            "oom_killer_triggered",
            "permission_denied_syscall",
            "thread_deadlock",
            "process_zombie_exhaustion",
        ),
        first_check="Inspect OS process table, open file descriptors, permissions, and memory pressure logs.",
    ),
    LayerSpec(
        order=5,
        key="application",
        title="Application",
        pillar="Software",
        summary="Domain rules, user workflows, pricing/business constraints, and UX validation.",
        signals=(
            "business_rule_violation",
            "wrong_discount_calculation",
            "duplicate_order_workflow",
            "invalid_ui_state",
            "missing_domain_guard",
        ),
        first_check="Validate domain contract and acceptance rules with stakeholders before touching lower layers.",
    ),
    LayerSpec(
        order=6,
        key="communication",
        title="Communication",
        pillar="Hardware/Software",
        summary="Networks, DNS, TCP/IP latency, packet loss, TLS handshakes, and API transport.",
        signals=(
            "network_latency_spike",
            "dns_resolution_failure",
            "packet_loss_detected",
            "tls_handshake_timeout",
            "http_502_bad_gateway",
        ),
        first_check="Check DNS resolution, RTT latency, packet loss, and gateway/upstream connectivity.",
    ),
)

_QUANTUM_NOTE = (
    "Quantum-candidate workload: keep daily CRUD/API paths on classical bits (0/1). "
    "Evaluate quantum superposition strictly as a niche accelerator for large combinatorial "
    "optimization or specialized cryptography."
)
_CLASSICAL_NOTE = "Classical digital execution (bits 0/1) fits this workload directly."


def _normalize_signal(raw: str) -> str:
    return raw.strip().lower().replace("-", "_").replace(" ", "_")


def classify_incident(case: IncidentCase) -> AuditFinding:
    """Map incident signals deterministically to the best-matching Dale & Lewis layer."""
    cleaned_signals = [_normalize_signal(s) for s in case.signals if s.strip()]
    if not cleaned_signals:
        raise ValueError(f"Incident {case.case_id!r} must include at least one non-empty signal.")

    best_layer: LayerSpec | None = None
    best_matches: list[str] = []
    for layer in LAYERS:
        layer_set = set(layer.signals)
        matches = [sig for sig in cleaned_signals if sig in layer_set]
        if len(matches) > len(best_matches):
            best_layer = layer
            best_matches = matches

    paradigm_note = _QUANTUM_NOTE if case.workload_type == "quantum_candidate" else _CLASSICAL_NOTE

    if best_layer is None:
        return AuditFinding(
            case_id=case.case_id,
            title=case.title,
            matched_layer_order=None,
            matched_layer_key="unclassified",
            matched_layer_title="Unclassified",
            pillar="Unknown",
            matched_signals=[],
            confidence="LOW",
            first_check="Collect reproducible logs across Information, OS, Application, and Network before escalating.",
            rationale="No canonical symptom signal matched the 6-layer catalog.",
            paradigm_note=paradigm_note,
        )

    confidence = "HIGH" if len(best_matches) >= 2 else "MEDIUM"
    rationale = (
        f"Matched {len(best_matches)} signal(s) in Layer {best_layer.order} "
        f"({best_layer.title} / {best_layer.pillar} pillar)."
    )
    return AuditFinding(
        case_id=case.case_id,
        title=case.title,
        matched_layer_order=best_layer.order,
        matched_layer_key=best_layer.key,
        matched_layer_title=best_layer.title,
        pillar=best_layer.pillar,
        matched_signals=best_matches,
        confidence=confidence,
        first_check=best_layer.first_check,
        rationale=rationale,
        paradigm_note=paradigm_note,
    )
