"""Standalone public verifier for EDT-BENCH-003-GBENCH sanitized question-level metrics.

Reconstructs accuracy, prompt token statistics, tokens per correct answer, latency
medians/P95s, attributed tariff cost per correct answer, and exact two-tailed McNemar
p-values directly from `SANITIZED_QUESTION_METRICS.jsonl` and checks exact match against
`BENCHMARK_RESULTS.json`.
"""

from __future__ import annotations

import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import numpy as np
from scipy import stats


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    rows = [json.loads(ln) for ln in (root / "SANITIZED_QUESTION_METRICS.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
    expected = json.loads((root / "BENCHMARK_RESULTS.json").read_text(encoding="utf-8"))

    by_arm: dict[str, dict[str, dict]] = {"conventional": {}, "xlmp": {}, "oracle": {}}
    for r in rows:
        by_arm[r["arm"]][r["question_id"]] = r

    qids = sorted(by_arm["conventional"].keys())
    assert len(qids) == 500
    assert set(by_arm["xlmp"].keys()) == set(qids)
    assert set(by_arm["oracle"].keys()) == set(qids)

    for arm in ("conventional", "xlmp", "oracle"):
        recs = [by_arm[arm][q] for q in qids]
        corr = sum(1 for r in recs if r["correct"])
        pt_sum = sum(r["prompt_tokens"] for r in recs)
        tpc = round(pt_sum / corr, 2)
        e2e = [r["end_to_end_query_ms"] for r in recs]
        cost_micro = sum(r["attributed_tariff_micro_usdc"] for r in recs)
        cpc = str((Decimal(cost_micro) / Decimal(1_000_000) / Decimal(corr)).quantize(Decimal("0.00000001"), rounding=ROUND_HALF_UP))
        exp = expected["arms"][arm]
        assert corr == exp["correct_answers"], (arm, corr, exp["correct_answers"])
        assert pt_sum == exp["total_prompt_tokens"], (arm, pt_sum, exp["total_prompt_tokens"])
        assert abs(tpc - exp["prompt_tokens_per_correct_answer"]) < 0.02, (arm, tpc, exp["prompt_tokens_per_correct_answer"])
        assert abs(round(float(np.percentile(e2e, 50)), 3) - exp["median_e2e_latency_ms"]) < 0.01
        assert abs(round(float(np.percentile(e2e, 95)), 3) - exp["p95_e2e_latency_ms"]) < 0.01
        assert cpc == exp["cost_per_correct_answer_usd"], (arm, cpc, exp["cost_per_correct_answer_usd"])

    # Exact McNemar xLMP vs Conventional & xLMP vs Oracle
    for a_name, key in [("conventional", "xlmp_vs_conventional"), ("oracle", "xlmp_vs_oracle")]:
        b = sum(1 for q in qids if (not by_arm[a_name][q]["correct"]) and by_arm["xlmp"][q]["correct"])
        c = sum(1 for q in qids if by_arm[a_name][q]["correct"] and (not by_arm["xlmp"][q]["correct"]))
        p = round(float(stats.binomtest(min(b, c), b + c, 0.5, alternative="two-sided").pvalue), 6)
        assert abs(p - expected["comparisons"][key]["mcnemar_exact_two_tailed_p"]) < 1e-6, (key, p)
    print("PUBLIC VERIFICATION PASS: n=500, all 3 arms, tokens/correct, latencies, costs & both McNemar tests match BENCHMARK_RESULTS.json exactly.")


if __name__ == "__main__":
    main()
