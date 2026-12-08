# EDT-BENCH-009 Consolidated Scientific Requalification & Supersession Notice (R3 Canonical)

**Directive:** `EDT-SCIENTIFIC-INTEGRITY-REQUALIFICATION-004` (`BLK-042` Resolution)  
**Concept DOI:** `10.5281/zenodo.24944379`  
**Canonical Revision:** `EDT-BENCH-009-R3` (`v2.0.0-r3-canonical-requalified-20261208`)  
**Foundation Model:** `aws-bedrock/us.amazon.ergo-1.0`  
**Architecture Evaluated:** **Canonical GEN0 (`@lnes/vanguard-memory-node@2.1.2`, turn-level `top_k=20`) — NOT GEN1**  
**Independent Claim-to-Evidence Audit:** `PASS` (`ses_da8301717ffeJ3kpnfeLYplMSm`, `PUB-GATE-01..08` `8/8 PASS`)

---

## 1. Explicit Supersession Designation (Historical Observations Preserved Unmodified)

| Revision / Record | Disposition | Reason |
|---|---|---|
| `10.5281/zenodo.24944380` (`EDT-BENCH-009` Pilot v1, `N=30`) | **SUPERSEDED (Historical Preserved)** | Whole-session 900-char slicing truncated turn-level facts (`B_GEN0` official rubric `11/30 = 36.67%`), and lexical `F1 >= 0.45` mis-scored preference rubrics (`0/5`). |
| `EDT-BENCH-009-R2` (`N=100` internal slice) | **SUPERSEDED (`UNQUALIFIED`)** | Retained whole-session 900-char slicing and lexical F1 scoring; formally designated `EDT_BENCH_009_R2_PRODUCTION_ACCURACY_UNQUALIFIED`. |
| `10.5281/zenodo.24974310` (`v1.0.1-erratum-20261208`) | **HISTORICAL_PRESERVED** | Interim containment notice preserved in version chain. |
| **`EDT-BENCH-009-R3` (This Consolidated Release)** | **CANONICAL QUALIFIED (GEN0)** | Disjoint held-out `N=30` (`dev_trunc17 ∩ heldout30 = ∅`), canonical `@lnes/vanguard-memory-node@2.1.2` (`core.js` `c046fbe5...`, turn-level `top_k=20`), blinded `vanguard-ultra` official LongMemEval `get_anscheck_prompt()` judge. |

---

## 2. Canonical Held-Out Results (`N=30` Strictly Disjoint Matched Questions, `us.amazon.ergo-1.0`)

| Metric | Native Ergo (`A_ERGO_NATIVE`) | Ergo + Canonical GEN0 (`VMN@2.1.2`, `k=20`) | Ergo + Hybrid RRF (`k=15`) |
|---|---:|---:|---:|
| Official Rubric Correct | `25 / 30` | `22 / 30` | `22 / 30` |
| Official Rubric Accuracy | **83.33%** | **73.33%** (`-10.00 pp`) | **73.33%** (`-10.00 pp`) |
| Input + Cache Tokens | `3,275,590` | `104,570` (**-96.81%**) | `300,069` (**-90.84%**) |
| Total Inference Expenditure (AWS US Std) | `$4.555426` | **`$0.191997`** (**-95.79%**) | `$0.454536` (**-90.02%**) |
| Cost per Correct Answer | `$0.182217` | **`$0.008727`** (**20.88× improvement**) | `$0.020661` (**8.82× improvement**) |
| Median Latency | `5,684.82 ms` | `2,068.79 ms` | `2,235.35 ms` |

- **Statistical Boundary:** Exact paired two-sided McNemar `p = 0.453125` (discordant `5` vs `2`; asymptotic continuity-corrected `p = 0.507812`) does not establish a statistically significant accuracy difference at `n=30`, nor does it establish statistical equivalence. The defensible empirical conclusion is that canonical GEN0 reduced inference expenditure by **95.79%** (**20.88×** lower cost per correct answer) with a measured penalty of **3 answers (`-10.00 pp`)** on this held-out workload.
- **Empirical Truncation Recovery (`17` Dev Items):** Restoring canonical turn-level `VMN@2.1.2` recovered **`16/17` (`94.12%`)** of Pilot v1's adapter-truncation failures (`17/17 = 100.00%` with Hybrid RRF).
- **GEN1 Production Boundary (`BLK-046` / `STANDARD_INTERNAL_ONLY`):** `us.amazon.ergo-1.0` returned `HTTP 403 STANDARD_INTERNAL_ONLY` on the Portal production GEN1 route. **Production GEN1 performance on Amazon Ergo is NOT CLAIMED.**
