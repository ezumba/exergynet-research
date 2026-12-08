# EDT-BENCH-009-R3: Canonical Architecture Requalification & Official Scoring Restoration

**Directive:** `EDT-BENCH-009-R3-CANONICAL-ARCHITECTURE-REQUALIFICATION-001`  
**Pilot Archive (Immutable):** `10.5281/zenodo.24944380` (Concept `10.5281/zenodo.24944379`)  
**Foundation Model:** `aws-bedrock/us.amazon.ergo-1.0`  
**Official Judge:** Blinded `vanguard-ultra` running upstream LongMemEval `get_anscheck_prompt()` (`0` HTTP errors)  
**Disclosure Policy:** `WHAT-NOT-HOW`

---

## 1. Prior R2 Disposition Corrections (Order 1)

All historical `R2` measurements are preserved unmodified, with formal governance classification updated:
- `EDT_BENCH_009_ARCHITECTURAL_FIDELITY_AUDIT_COMPLETE`
- `EDT_BENCH_009_GEN0_ADAPTER_FIDELITY_FAILED` (R2 used whole-session 900-char slicing instead of turn-level VMN)
- `EDT_BENCH_009_GEN1_PRODUCTION_EQUIVALENCE_NOT_ESTABLISHED` (`us.amazon.ergo-1.0` blocked on Portal GEN1 `HTTP 403 STANDARD_INTERNAL_ONLY`)
- `EDT_BENCH_009_SCORING_FIDELITY_FAILED` (R2 used lexical F1 on preference rubrics)
- `EDT_BENCH_009_R2_PRODUCTION_ACCURACY_UNQUALIFIED`

---

## 2. Empirical Truncation Recovery (`17` Matched `009`-Truncation Failures, `A_NATIVE=1, B_009=0`)

| Canonical Configuration | Recovered (Official Judge) | Recovered (Lexical F1) | Input+Cache Tok | AWS US Std USD | $/Correct | Median Latency |
|---|---:|---:|---:|---:|---:|---:|
| Defective `009` Adapter (Baseline) | `0 / 17` (`0.00%`) | `0 / 17` (`0.00%`) | `51,209` | — | — | — |
| Canonical `EDT-BENCH-003` Turn-Level `VMN@2.1.2` (`top_k=20`) | **`16 / 17` (`94.12%`)** | `16 / 17` (`94.12%`) | `56,650` | `$0.085692` | `$0.005356` | `1,748.96 ms` |
| Canonical `EDT-BENCH-008` Hybrid RRF (`k=15` + neighbors) | **`17 / 17` (`100.00%`)** | `17 / 17` (`100.00%`) | `150,866` | `$0.215410` | `$0.012671` | `1,951.76 ms` |

---

## 3. Held-Out Disjoint `30`-Question Canonical Evaluation (Strict Zero Overlap with Pilot & `N=100`)

| Condition (`N=30` Disjoint Held-Out) | Official Judge Accuracy | Preserved Lexical F1 Acc | Preference (`ssp`) Official | Input+Cache Tok | AWS US Std USD | Official $/Correct | Median Latency |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A_ERGO_NATIVE` (Full Context) | **25/30 (`83.33%`)** | 14/30 (`46.67%`) | `2/5` (vs `0/5` lex) | `3,275,590` | `$4.555426` | `$0.182217` | `5,684.82 ms` |
| `B_CANONICAL_003` (Turn `VMN@2.1.2`, `k=20`) | **22/30 (`73.33%`)** | 12/30 (`40.00%`) | `2/5` (vs `0/5` lex) | `104,570` (`-96.81%`) | **`$0.191997`** (`-95.79%`) | **`$0.008727`** (**20.88x**) | `2,068.79 ms` |
| `B_CANONICAL_008` (Turn Hybrid RRF, `k=15`) | **22/30 (`73.33%`)** | 13/30 (`43.33%`) | `2/5` (vs `0/5` lex) | `300,069` (`-90.84%`) | **`$0.454536`** (`-90.02%`) | **`$0.020661`** (**8.82x**) | `2,235.35 ms` |

- **Exact Paired McNemar (Held-Out `N=30`, Official Judge):**
  - `B_CANONICAL_003` vs `A_NATIVE`: discordant `(a_only=5, b_only=2)`, exact **`p = 0.453125`** (`-10.00 pp`).
  - `B_CANONICAL_008` vs `A_NATIVE`: discordant `(a_only=4, b_only=1)`, exact **`p = 0.375`** (`-10.00 pp`).
- **Negative Finding Preserved:** Even after restoring canonical turn-level GEN0 + official rubric judging (`+36.66 pp` recovery over the `009` pilot's `36.67%` official judge score), `us.amazon.ergo-1.0` on canonical GEN0 trails full-context Native by `-10.00 pp` (`22/30` vs `25/30`, not significant at `n=30`) while cutting total spend by **`-95.79%`** (`20.88x` lower cost per correct)!

---

## 4. Historical `30Q` Pilot Official Blinded Rescore (Order 4, `0` Extra Bedrock Spend)

- `A_NATIVE_30Q`: Lexical `13/30 (43.33%)` -> **Official Judge `23/30 (76.67%)`** (`single-session-preference`: `0/5 -> 3/5`)
- `B_GEN0_009_30Q` (defective adapter): Lexical `7/30 (23.33%)` -> **Official Judge `11/30 (36.67%)`** (`single-session-preference`: `0/5 -> 2/5`)
- `C1_GEN1_COLD_30Q` / `C2_GEN1_MATURE_30Q`: Lexical `8/30` / `7/30` -> **Official Judge `11/30 (36.67%)`**

---

## 5. Authentic GEN1 Production Verification & Blocker (`Order 3`)

- **Portal Production GEN1 (`vanguard-pro`) Verified Live:** Cold (`N=1,2` `MODEL_ONLY_BYPASS`) -> `N*=3` (`ADMIT_COMPILE`, `2-of-3` witnesses `aws,gcp`, `FINALIZED`) -> Step 4 (`elision_source=JIT_REUSE`, `model_invoked=false`, `217.76 ms`).
- **Amazon Ergo Production GEN1 Blocker Registered (`BLK-046`):** Probing `us.amazon.ergo-1.0` via the Portal GEN1 production route returned **`HTTP 403 STANDARD_INTERNAL_ONLY`**. Production GEN1 equivalence on `us.amazon.ergo-1.0` is **NOT CLAIMED**.

---

## 6. Mandatory Pre-Execution Benchmark Fidelity Gate & Final Expenditure

- **Fidelity Gate (`benchmark_fidelity_gate.py`):** Self-tested (`2` fail-closed negative controls + `1` positive control PASS) and enforced before R3 execution.
- **Grand Cumulative Campaign Expenditure (`$65.00` Shared Ceiling):** `$56.501137` (prior through R2) + `$5.520357` (R3 inference `$5.503061` + ExergyCode driver `$0.017296`) = **`$62.021494`** (**`$2.978506` remaining**; AWS CE `$0.00` separate; `ENERGY_NOT_OBSERVABLE`).
