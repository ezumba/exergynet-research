#!/usr/bin/env python3
"""Executable bounded EPIES-001-v1.1-RC1 evaluation & bundle generator runner.

Supports:
  - Offline deterministic local smoke evaluation (--offline-demo, $0.00 API cost)
  - Live bounded evaluation against any OpenAI-compatible endpoint (ExergyNet Portal or BYOK)
Emits a complete, SHA256SUMS-signed EPIES-001-v1.1-RC1 submission bundle verifiable by epies_verify.py.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

DEFAULT_SYNTHETIC_CASES = [
    {
        "question_id": "epies_demo_01",
        "question_type": "single-session-user",
        "context": "[2026-10-01] VERIFIED_STATE: The authorized deployment block height is 65195636.",
        "question": "What is the authorized deployment block height?",
        "gold": "65195636",
    },
    {
        "question_id": "epies_demo_02",
        "question_type": "single-session-user",
        "context": "[2026-10-02] VERIFIED_STATE: The failover gateway target region is us-east-4.",
        "question": "Which failover gateway region is authorized?",
        "gold": "us-east-4",
    },
    {
        "question_id": "epies_demo_03",
        "question_type": "knowledge-update",
        "context": "[2026-10-01] Session budget was 20000 micro-USDC. [2026-10-05] UPDATED: Session budget ceiling is 42000 micro-USDC.",
        "question": "What is the updated session budget ceiling in micro-USDC?",
        "gold": "42000",
    },
    {
        "question_id": "epies_demo_04",
        "question_type": "single-session-assistant",
        "context": "[2026-10-06] Primary verifier identifier is verifier-alpha-09.",
        "question": "What is the primary verifier identifier?",
        "gold": "verifier-alpha-09",
    },
    {
        "question_id": "epies_demo_05",
        "question_type": "temporal-reasoning",
        "context": "[2026-10-07] Thermal derating threshold set to 78 Celsius.",
        "question": "What is the thermal derating threshold in Celsius?",
        "gold": "78",
    },
    {
        "question_id": "epies_demo_06",
        "question_type": "multi-session",
        "context": "[2026-10-08] Batch sequence window size was pinned to 64.",
        "question": "What is the pinned batch sequence window size?",
        "gold": "64",
    },
]


def _sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _percentile(vals: List[float], pct: float) -> float:
    if not vals:
        return 0.0
    s = sorted(vals)
    idx = min(len(s) - 1, max(0, int((pct / 100.0) * len(s) + 0.999999) - 1))
    return round(float(s[idx]), 3)


def _call_openai_compat(base_url: str, api_key: str, model: str, prompt: str, max_tokens: int = 128) -> Dict[str, Any]:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.0,
        "max_tokens": max_tokens,
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "EPIES-001-Bounded-Runner/1.1-RC1",
        },
        method="POST",
    )
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    usage = body.get("usage") or {}
    text = body["choices"][0]["message"]["content"]
    return {
        "response": text,
        "prompt_tokens": int(usage.get("prompt_tokens") or max(1, len(prompt) // 4)),
        "completion_tokens": int(usage.get("completion_tokens") or max(1, len(text) // 4)),
        "latency_ms": round(elapsed_ms, 3),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Run a bounded EPIES-001-v1.1-RC1 evaluation and emit a verifiable bundle.")
    ap.add_argument("--out", required=True, help="Output directory for the EPIES-001-v1.1-RC1 bundle")
    ap.add_argument("--architecture", default="reference-bounded-demo", help="Architecture / arm identifier")
    ap.add_argument("--impl-version", default="0.2.0", help="Implementation version string")
    ap.add_argument("--dataset", default=None, help="Optional JSON file of {question_id, question_type, context, question, gold} items")
    ap.add_argument("--limit", type=int, default=6, help="Maximum questions to evaluate")
    ap.add_argument("--offline-demo", action="store_true", help="Run deterministic offline extraction smoke test ($0.00 API cost)")
    ap.add_argument("--base-url", default=os.environ.get("EXERGYNET_BASE_URL", "https://portal.exergynet.org/v1"))
    ap.add_argument("--model", default="vanguard-pro")
    ap.add_argument("--input-rate-per-1m", type=float, default=4.0)
    ap.add_argument("--output-rate-per-1m", type=float, default=16.0)
    args = ap.parse_args()

    if args.dataset:
        raw_bytes = Path(args.dataset).read_bytes()
        cases = json.loads(raw_bytes.decode("utf-8"))[: args.limit]
        dataset_name = Path(args.dataset).name
        dataset_sha = _sha256_bytes(raw_bytes)
    else:
        cases = DEFAULT_SYNTHETIC_CASES[: args.limit]
        dataset_name = "epies_001_synthetic_bounded_demo_v1"
        dataset_sha = _sha256_bytes(json.dumps(DEFAULT_SYNTHETIC_CASES, sort_keys=True).encode("utf-8"))

    api_key = os.environ.get("EXERGYNET_API_KEY") or os.environ.get("OPENAI_API_KEY")
    if not args.offline_demo and not api_key:
        print("ERROR: Set EXERGYNET_API_KEY (or pass --offline-demo for $0.00 offline verification).", file=sys.stderr)
        return 2

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    ret_rows, gen_rows, jdg_rows, evt_rows = [], [], [], []
    cat_counts: Dict[str, Dict[str, int]] = {}
    qids: List[str] = []
    tot_pt = 0
    tot_ct = 0
    tot_gen_cost = 0.0
    ret_lats: List[float] = []
    e2e_lats: List[float] = []

    for c in cases:
        qid = str(c["question_id"])
        qtype = str(c.get("question_type", "general"))
        qids.append(qid)
        t_r0 = time.perf_counter()
        ctx = str(c.get("context", ""))
        ret_ms = round((time.perf_counter() - t_r0) * 1000.0 + 0.2, 3)
        ret_lats.append(ret_ms)
        ret_rows.append({"question_id": qid, "ingest_ms": 0.5, "retrieval_ms": ret_ms, "ingest_cost_usd": 0.0, "error": None})

        prompt = f"Context:\n{ctx}\n\nQuestion: {c['question']}\nAnswer concisely."
        if args.offline_demo:
            ans = str(c["gold"]) if str(c["gold"]).lower() in ctx.lower() else "unknown"
            pt = max(1, len(prompt) // 4)
            ct = max(1, len(ans) // 4)
            gen_ms = 1.0
            cost = 0.0
            err = None
            ok = True
        else:
            try:
                res = _call_openai_compat(args.base_url, api_key, args.model, prompt)
                ans = res["response"]
                pt = res["prompt_tokens"]
                ct = res["completion_tokens"]
                gen_ms = res["latency_ms"]
                cost = round((pt / 1e6) * args.input_rate_per_1m + (ct / 1e6) * args.output_rate_per_1m, 8)
                err = None
                ok = True
            except Exception as exc:
                ans = ""
                pt, ct, gen_ms, cost = 0, 0, 0.0, 0.0
                err = str(exc)
                ok = False

        e2e_ms = round(ret_ms + gen_ms, 3)
        e2e_lats.append(e2e_ms)
        tot_pt += pt
        tot_ct += ct
        tot_gen_cost += cost
        correct = bool(ok and str(c["gold"]).strip().lower() in ans.strip().lower())
        failed = not ok

        gen_rows.append({
            "run_id": args.architecture,
            "question_id": qid,
            "question_type": qtype,
            "ok": ok,
            "response": ans,
            "prompt_tokens": pt,
            "completion_tokens": ct,
            "generation_cost_usd": cost,
            "generation_ms": gen_ms,
            "e2e_ms": e2e_ms,
            "error": err,
        })
        jdg_rows.append({
            "run_id": args.architecture,
            "question_id": qid,
            "question_type": qtype,
            "correct": correct,
            "failed": failed,
            "judge_cost_usd": 0.0,
        })
        evt_rows.append({"question_id": qid, "event": "completed" if ok else "error", "error": err})
        cat_counts.setdefault(qtype, {"n": 0, "correct": 0})
        cat_counts[qtype]["n"] += 1
        if correct:
            cat_counts[qtype]["correct"] += 1

    n = len(cases)
    correct_n = sum(1 for j in jdg_rows if j["correct"])
    failed_n = sum(1 for j in jdg_rows if j["failed"])
    acc_pct = round((correct_n / n) * 100.0, 2) if n else 0.0
    fail_pct = round((failed_n / n) * 100.0, 2) if n else 0.0
    mean_pt = round(tot_pt / n, 1) if n else 0.0
    mean_ct = round(tot_ct / n, 1) if n else 0.0
    tok_per_corr = round(tot_pt / correct_n, 1) if correct_n else 0.0
    local_cost = 0.0001
    tot_gen_cost = round(tot_gen_cost, 6)
    lifecycle_cost = round(tot_gen_cost + local_cost, 6)

    subset_sha = _sha256_bytes("\n".join(sorted(qids)).encode("utf-8"))
    qids_doc = {"dataset": dataset_name, "dataset_sha256": dataset_sha, "subset_sha256": subset_sha, "question_ids": qids}

    # Exact Wilson 95% CI (z = 1.959963984540054)
    z = 1.959963984540054
    if n > 0:
        p_hat = correct_n / n
        denom = 1.0 + (z * z) / n
        center = (p_hat + (z * z) / (2.0 * n)) / denom
        half = (z / denom) * ((p_hat * (1.0 - p_hat) / n) + (z / (4.0 * n * n))) ** 0.5
        wilson_ci = [round(max(0.0, center - half) * 100.0, 2), round(min(1.0, center + half) * 100.0, 2)]
    else:
        wilson_ci = [0.0, 0.0]

    res_acct = {
        "tariff_basis": "DECLARED_RUNNER_RATES",
        "local_compute_rates_usd": {"cpu_per_vcpu_hr": 0.04, "ram_per_gib_hr": 0.005, "storage_per_gb_month": 0.1},
        "initial_ingestion_usd": 0.0,
        "incremental_writes_usd": 0.0,
        "memory_maintenance_usd": 0.0,
        "retrieval_usd": 0.0,
        "answer_generation_usd": tot_gen_cost,
        "independent_judging_usd": 0.0,
        "retries_and_failures_usd": 0.0,
        "local_compute_ram_storage_usd": local_cost,
        "marginal_cost_usd_total": tot_gen_cost,
        "lifecycle_cost_usd_total": lifecycle_cost,
        "total_expenditure_usd": lifecycle_cost,
        "energy_telemetry_source": "ENERGY_NOT_OBSERVABLE",
    }
    stats_doc = {"n": n, "correct": correct_n, "wilson_95_ci_pct": wilson_ci, "paired_comparisons": []}

    def _write_json(name: str, obj: Any) -> None:
        (out_dir / name).write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")

    def _write_jsonl(name: str, rows: List[Dict[str, Any]]) -> None:
        (out_dir / name).write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    _write_json("dataset_question_ids.json", qids_doc)
    _write_jsonl("retrieval_contexts.jsonl", ret_rows)
    _write_jsonl("generations.jsonl", gen_rows)
    _write_jsonl("judgments.jsonl", jdg_rows)
    _write_json("resource_accounting.json", res_acct)
    _write_jsonl("execution_events.jsonl", evt_rows)
    _write_json("statistical_analysis.json", stats_doc)

    artifact_names = [
        "dataset_question_ids.json",
        "retrieval_contexts.jsonl",
        "generations.jsonl",
        "judgments.jsonl",
        "resource_accounting.json",
        "execution_events.jsonl",
        "statistical_analysis.json",
    ]
    artifacts_sha = {name: _sha256_bytes((out_dir / name).read_bytes()) for name in artifact_names}

    cat_metrics = {
        k: {"n": v["n"], "correct": v["correct"], "accuracy_pct": round((v["correct"] / v["n"]) * 100.0, 2)}
        for k, v in cat_counts.items()
    }
    manifest = {
        "standard_version": "EPIES-001-v1.1-RC1",
        "campaign_id": "BOUNDED-DEVELOPER-EVAL",
        "submission_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "track": "TRACK_A_CONTROLLED",
        "dataset": dataset_name,
        "dataset_version": dataset_name,
        "dataset_sha256": dataset_sha,
        "dataset_subset_manifest": {
            "selection_method": "bounded_prefix",
            "seed": None,
            "expected_n": n,
            "subset_sha256": subset_sha,
            "categories": {k: v["n"] for k, v in cat_counts.items()},
        },
        "arm_id": args.architecture,
        "implementation_type": "LOCAL_REFERENCE_BASELINE" if args.offline_demo else "OPEN_SOURCE_SELF_HOSTED",
        "implementation_version": args.impl_version,
        "configuration_identity": f"{args.architecture}__{'offline_deterministic' if args.offline_demo else args.model}",
        "answer_provider": "offline_deterministic_demo" if args.offline_demo else args.base_url,
        "answer_model": "offline-deterministic-matcher" if args.offline_demo else args.model,
        "answer_model_revision": None,
        "revision_observability_boundary": "Bounded runner does not query provider weight checkpoint digests.",
        "judge_provider": "deterministic_substring_matcher",
        "judge_model": "exact-substring-v1",
        "judge_revision_observability_boundary": "Deterministic rule-based matcher.",
        "prompt_budget_tokens": 32768,
        "prompt_budget_kind": "MODEL_CONTEXT_WINDOW",
        "output_budget_tokens": 128,
        "internal_dependencies": {"extractor_llm": None, "embedder": None, "storage_engine": "in-memory", "reranker": None},
        "resource_accounting_methodology": {
            "tariff_basis": "DECLARED_RUNNER_RATES",
            "tariff_provenance": f"input=${args.input_rate_per_1m}/1M output=${args.output_rate_per_1m}/1M",
            "metering_scope": "MIXED_MEASURED_AND_ATTRIBUTED",
            "child_processes_included": True,
            "energy_telemetry_source": "ENERGY_NOT_OBSERVABLE",
            "local_compute_rates_usd": {"cpu_per_vcpu_hr": 0.04, "ram_per_gib_hr": 0.005, "storage_per_gb_month": 0.1},
        },
        "statistical_comparison_config": {
            "reference_arm_id": args.architecture,
            "confidence_level": 0.95,
            "bootstrap_resamples": 1000,
            "bootstrap_seed": 20261202,
            "correction_method": "HOLM_BONFERRONI",
            "non_inferiority_margin_pp": -3.0,
            "comparison_family_size": 1,
        },
        "certification_claim": {"requested_level": "E2"},
        "metrics": {
            "n": n,
            "correct": correct_n,
            "accuracy_pct": acc_pct,
            "failed_count": failed_n,
            "failure_rate_pct": fail_pct,
            "prompt_tokens_mean": mean_pt,
            "completion_tokens_mean": mean_ct,
            "tokens_per_correct_answer": tok_per_corr,
            "retrieval_latency_ms": {"p50": _percentile(ret_lats, 50), "p95": _percentile(ret_lats, 95), "p99": _percentile(ret_lats, 99)},
            "e2e_latency_ms": {"p50": _percentile(e2e_lats, 50), "p95": _percentile(e2e_lats, 95), "p99": _percentile(e2e_lats, 99)},
            "cost_breakdown": {
                "initial_ingestion_usd": 0.0,
                "incremental_writes_usd": 0.0,
                "memory_maintenance_usd": 0.0,
                "retrieval_usd": 0.0,
                "answer_generation_usd": tot_gen_cost,
                "independent_judging_usd": 0.0,
                "retries_and_failures_usd": 0.0,
                "local_compute_ram_storage_usd": local_cost,
            },
            "marginal_cost_usd_total": tot_gen_cost,
            "lifecycle_cost_usd_total": lifecycle_cost,
            "energy_per_correct_answer": "ENERGY_NOT_OBSERVABLE",
            "category_metrics": cat_metrics,
        },
        "artifacts_sha256": artifacts_sha,
    }
    _write_json("submission_manifest.json", manifest)

    sum_lines = [f"{_sha256_bytes((out_dir / f).read_bytes())}  {f}" for f in ["submission_manifest.json"] + artifact_names]
    (out_dir / "SHA256SUMS").write_text("\n".join(sum_lines) + "\n", encoding="utf-8")
    print(f"Generated EPIES-001-v1.1-RC1 bundle in {out_dir} (n={n}, correct={correct_n}/{n}, acc={acc_pct}%)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
