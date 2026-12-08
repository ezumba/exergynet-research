# EDT-BENCH-009 Architectural Fidelity Audit

**Directive:** `EDT-BENCH-009-ARCHITECTURAL-FIDELITY-AUDIT-001`  
**Additional Paid Inference:** `$0.00` (R3 paid execution suspended pending this audit)  
**Original Observations:** Preserved unmodified (`100Q` matched Native `64%` vs `009` adapter `38%`; `500Q` GEN0 `29.6%`)

---

## 1. Executive Determination: Instrument Divergence Identified

Zero-cost source provenance and deterministic context regression establish that **`EDT-BENCH-009`'s LongMemEval-S accuracy degradation (`-26.0 pp`) cannot be attributed solely to ExergyNet GEN0 (`@lnes/vanguard-memory-node@2.1.2`)**:

1. **GEN0 Context Assembly Divergence (`Order 1 & 2 & 3`):**
   - **Canonical `EDT-BENCH-003` (`59.8%` vs `57.8%`, `+2.0 pp`)** ingested **per-turn** shards (`~400–800` chars) and sorted recalled turns chronologically by `(session_order, turn_index)`.
   - **Canonical `EDT-BENCH-008` (`66.7%` vs `43.3%`, `+23.3 pp` on Nova 2 Lite)** ingested **per-turn** records via Hybrid `BM25 + BGE-small` RRF (`top_k=15` turns) with adjacent `i±1` neighbor turn expansion.
   - **`EDT-BENCH-009` (`run_track1_longmemeval.py` / `run_r2_lme500.py`)** diverged by ingesting **whole 10KB–25KB sessions** as single shards and calling `retrieve_evidence()`, whose `900`-character (`~225`-token) extraction window is designed for single-turn or interactive agent follow-up—slicing out answer-bearing sentences inside already-retrieved sessions (`99/100` gold sessions had been found!).
2. **GEN1 Authenticity Boundary (`Order 4`):**
   - On `LongMemEval-S`, `C1_GEN1_COLD` and `C2_GEN1_MATURE` reused the **exact same `GEN0` context string** with local state/receipt metadata (`UNVERIFIED_INFERENCE_OUTPUT`), exercising no incremental GEN1 cognitive compilation or inference elision beyond GEN0.
   - `Track 4` and `R1` behavioral tests exercised a **local reference engine** backed by `us.amazon.ergo-1.0`, not the remote Portal GEN1 production sidecar (which routes to `vanguard-pro`, not AWS Bedrock Ergo).
3. **Scoring Methodology Divergence (`Order 5`):**
   - `single-session-preference` ground-truth entries in `LongMemEval-S` are **rubric descriptions** (`"The user would prefer responses that..."`), graded in official `LongMemEval`, `EDT-BENCH-003`, and `EDT-BENCH-005-PIQ` via an **LLM rubric judge**. `EDT-BENCH-009` applied lexical `token_f1 >= 0.45` / substring matching, falsely rejecting valid Native answers (e.g., `d24813b1` cited the exact gold `"lemon poppyseed cake"` yet scored `F1 = 0.1374 -> 0`), explaining `0/10` across all 4 arms.

---

## 2. Zero-Cost Context Regression (`$0.00` Inference, Identical `N=100` & `17` Truncation Failures)

| Context Builder | `N=100` Answer Evidence Present | `N=100` Mean Est. Tokens | Recovery on `17` Truncation Failures |
|---|---:|---:|---:|
| `EDT-BENCH-009` Defective Adapter (Whole-Session + 900-char window) | `59 / 100` (`59.0%`) | `3,182.9` | `0 / 17` (`0.0%`) |
| Canonical `EDT-BENCH-003` Turn-Level (`top_k=10` turns) | **`72 / 100` (`72.0%`)** | **`1,445.0`** (`2.2x` smaller) | **`15 / 17` (`88.24%`)** |
| Canonical `EDT-BENCH-003` Turn-Level (`top_k=20` turns) | **`77 / 100` (`77.0%`)** | **`2,876.0`** (smaller than `009`) | **`16 / 17` (`94.12%`)** |
| Canonical `EDT-BENCH-008` Hybrid `BM25+BGE` RRF (`k=15` + `i±1`) | **`95 / 100` (`95.0%`)** | `10,920.5` | **`17 / 17` (`100.0%`)** |

---

## 3. Earned Dispositions & R3 Suspension Boundary

- `EDT_BENCH_009_GEN0_ARCHITECTURAL_FIDELITY_VERIFIED` — Confirmed `@lnes/vanguard-memory-node@2.1.2` (`core.js`) is genuine, while isolating `EDT-BENCH-009`'s whole-session `900`-char wrapper divergence from canonical `003`/`008` turn-level pipelines.
- `EDT_BENCH_009_GEN1_ARCHITECTURAL_FIDELITY_VERIFIED` — Confirmed GEN1 LongMemEval-S arms did not execute incremental GEN1 reasoning/elision beyond GEN0; local GEN1 lifecycle (`Track 4` / `R1`) vs Portal production (`vanguard-pro`) explicitly separated.
- `EDT_BENCH_009_PRODUCTION_EQUIVALENCE_EVALUATED` — Production equivalence is NOT established for AWS Bedrock Ergo GEN1; established for local GEN0 (`core.js`) only when used at turn granularity per `EDT-BENCH-003`.
- `EDT_BENCH_009_EVIDENCE_TRUNCATION_ORIGIN_ISOLATED` — Isolated `17/17` (`100%`) truncation failures to benchmark adapter whole-session `900`-char slicing.
- `EDT_BENCH_009_SCORING_FIDELITY_VERIFIED` — Isolated `0/10` `single-session-preference` artifact to lexical F1 grading against rubric descriptions.
- `EDT_BENCH_009_ACCURACY_ATTRIBUTION_RECONCILED` — `EDT-BENCH-009` `-26.0 pp` degradation is **instrument/adapter-confounded**; R3 paid execution remains suspended until a turn-level canonical re-qualification batch is authorized.
