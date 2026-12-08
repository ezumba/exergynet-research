#!/usr/bin/env python3
"""
EDT-BENCH-009-R3 Order 6: Mandatory Reusable Pre-Execution Benchmark Fidelity Gate.
No future EDT benchmark may receive production architectural qualification without
passing all 8 deterministic checks (fail-closed on adapter/scoring/routing/budget defects).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class FidelityGateSpec:
    benchmark_id: str
    adapter_mode: str  # must be canonical_turn_vmn_003 or canonical_hybrid_rrf_008
    vmn_core_path: str
    expected_vmn_core_sha256: str
    runner_path: str
    model_id: str
    architecture_claim: str  # NATIVE | GEN0_CANONICAL | GEN1_PRODUCTION | GEN1_LOCAL_REFERENCE
    production_equivalence_claimed: bool
    architecture_routing_receipt_verified: bool
    granularity: str  # must be "turn" for LongMemEval-S
    evidence_window_on_multi_turn_session: bool  # MUST be False
    scoring_method: str  # must be "official_llm_rubric_judge"
    matched_question_count: int
    estimated_spend_usd: float
    remaining_authorized_usd: float


CANONICAL_ADAPTER_MODES = {"canonical_turn_vmn_003", "canonical_hybrid_rrf_008", "native_full_context"}


def evaluate_benchmark_fidelity_gate(spec: FidelityGateSpec) -> dict[str, Any]:
    failures: list[str] = []

    # 1. Canonical implementation identity
    if spec.adapter_mode not in CANONICAL_ADAPTER_MODES:
        failures.append(f"NON_CANONICAL_ADAPTER: {spec.adapter_mode} not in {sorted(CANONICAL_ADAPTER_MODES)}")
    if spec.granularity != "turn" and spec.adapter_mode != "native_full_context":
        failures.append(f"INVALID_GRANULARITY: expected 'turn', got '{spec.granularity}'")

    # 2. Source & runtime digest verification
    vmn_p = Path(spec.vmn_core_path)
    run_p = Path(spec.runner_path)
    if not vmn_p.exists():
        failures.append(f"MISSING_VMN_CORE: {spec.vmn_core_path}")
        vmn_sha = None
    else:
        vmn_sha = hashlib.sha256(vmn_p.read_bytes()).hexdigest()
        if vmn_sha != spec.expected_vmn_core_sha256:
            failures.append(f"VMN_DIGEST_MISMATCH: {vmn_sha} != {spec.expected_vmn_core_sha256}")
    runner_sha = hashlib.sha256(run_p.read_bytes()).hexdigest() if run_p.exists() else None
    if not runner_sha:
        failures.append(f"MISSING_RUNNER_FILE: {spec.runner_path}")

    # 3. Architecture routing receipts & 7. Production vs reference classification
    if spec.architecture_claim == "GEN1_PRODUCTION" and not spec.architecture_routing_receipt_verified:
        failures.append("MISSING_GEN1_PRODUCTION_ROUTING_RECEIPT")
    if spec.production_equivalence_claimed and spec.architecture_claim == "GEN1_LOCAL_REFERENCE":
        failures.append("INVALID_PRODUCTION_EQUIVALENCE_FOR_LOCAL_REFERENCE")

    # 4. Evidence integrity verification (blocks whole-session 900-char slicing defect)
    if spec.evidence_window_on_multi_turn_session:
        failures.append("EVIDENCE_TRUNCATION_DEFECT: 900-char windowing on whole-session shards is prohibited")

    # 5. Official scoring compatibility
    if spec.scoring_method != "official_llm_rubric_judge":
        failures.append(f"INVALID_SCORING_METHOD: '{spec.scoring_method}' fails LongMemEval preference rubric fidelity")

    # 6. Matched experimental conditions
    if spec.matched_question_count <= 0:
        failures.append("INVALID_MATCHED_COUNT: matched_question_count must be > 0")

    # 8. Expenditure authorization
    if spec.estimated_spend_usd > spec.remaining_authorized_usd:
        failures.append(
            f"EXPENDITURE_EXCEEDS_AUTHORIZATION: ${spec.estimated_spend_usd:.4f} > ${spec.remaining_authorized_usd:.4f}"
        )

    return {
        "schema_version": "EDT_BENCHMARK_FIDELITY_GATE_V1",
        "benchmark_id": spec.benchmark_id,
        "passed": len(failures) == 0,
        "failure_count": len(failures),
        "failures": failures,
        "verified_digests": {"vmn_core_js_sha256": vmn_sha, "runner_sha256": runner_sha},
        "classification": spec.architecture_claim,
        "production_equivalence_claimed": spec.production_equivalence_claimed,
    }


def self_test() -> None:
    vmn_path = "vanguard_memory_node/dist/core.js"
    vmn_sha = hashlib.sha256(Path(vmn_path).read_bytes()).hexdigest()

    # Negative Control 1: Defective 009 adapter MUST FAIL CLOSED
    bad_009 = evaluate_benchmark_fidelity_gate(FidelityGateSpec(
        benchmark_id="test_bad_009",
        adapter_mode="whole_session_retrieve_evidence_900char",
        vmn_core_path=vmn_path,
        expected_vmn_core_sha256=vmn_sha,
        runner_path=__file__,
        model_id="us.amazon.ergo-1.0",
        architecture_claim="GEN0_CANONICAL",
        production_equivalence_claimed=True,
        architecture_routing_receipt_verified=True,
        granularity="session",
        evidence_window_on_multi_turn_session=True,
        scoring_method="lexical_f1_045",
        matched_question_count=100,
        estimated_spend_usd=1.0,
        remaining_authorized_usd=8.49,
    ))
    assert not bad_009["passed"] and len(bad_009["failures"]) >= 4, bad_009

    # Negative Control 2: Claiming GEN1 production equivalence on local reference MUST FAIL CLOSED
    bad_gen1 = evaluate_benchmark_fidelity_gate(FidelityGateSpec(
        benchmark_id="test_bad_gen1",
        adapter_mode="canonical_hybrid_rrf_008",
        vmn_core_path=vmn_path,
        expected_vmn_core_sha256=vmn_sha,
        runner_path=__file__,
        model_id="us.amazon.ergo-1.0",
        architecture_claim="GEN1_LOCAL_REFERENCE",
        production_equivalence_claimed=True,
        architecture_routing_receipt_verified=False,
        granularity="turn",
        evidence_window_on_multi_turn_session=False,
        scoring_method="official_llm_rubric_judge",
        matched_question_count=36,
        estimated_spend_usd=1.0,
        remaining_authorized_usd=8.49,
    ))
    assert not bad_gen1["passed"] and "INVALID_PRODUCTION_EQUIVALENCE_FOR_LOCAL_REFERENCE" in bad_gen1["failures"]

    # Positive Control: Canonical R3 config PASSES
    good_r3 = evaluate_benchmark_fidelity_gate(FidelityGateSpec(
        benchmark_id="EDT-BENCH-009-R3",
        adapter_mode="canonical_hybrid_rrf_008",
        vmn_core_path=vmn_path,
        expected_vmn_core_sha256=vmn_sha,
        runner_path=__file__,
        model_id="us.amazon.ergo-1.0",
        architecture_claim="GEN0_CANONICAL",
        production_equivalence_claimed=True,
        architecture_routing_receipt_verified=True,
        granularity="turn",
        evidence_window_on_multi_turn_session=False,
        scoring_method="official_llm_rubric_judge",
        matched_question_count=36,
        estimated_spend_usd=6.20,
        remaining_authorized_usd=8.498863,
    ))
    assert good_r3["passed"], good_r3
    print("BENCHMARK FIDELITY GATE SELF-TEST PASSED (2 negative fail-closed + 1 positive control).")


if __name__ == "__main__":
    self_test()
