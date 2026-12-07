# EDT-BENCH-009-R2: Full-Scale Qualification, Provider-Cache Attribution & SkillLearnBench Expansion

**Campaign:** `EDT-BENCH-009-R2-FULL-SCIENTIFIC-QUALIFICATION-001`  
**Pilot Archive (Immutable):** `10.5281/zenodo.24944380` (Concept `10.5281/zenodo.24944379`)  
**Foundation Model:** `us.amazon.ergo-1.0` (Amazon Bedrock US East `standard` profile: `$1.10` in / `$1.375` cw / `$0.033` cr / `$3.30` out per 1M)  
**Disclosure Doctrine:** `WHAT-NOT-HOW` (Negative Findings, Failed Transfers & Expenditure Boundaries Preserved)

> **Independent Research Notice:** Independent empirical research conducted by EDT INC (`ai@exergynet.org`). Not an official Amazon benchmark publication.

---

## 1. LongMemEval-S Full 500-Question GEN0/GEN1 Execution & Stratified Native Baseline

Because live `A_NATIVE` execution on unsorted `LongMemEval-S` haystacks showed `0%` cross-question Bedrock cache hits (`$0.1517/Q`, `$15.17` for `100Q`), running all `500Q` of uncached `A_NATIVE` (`~$75.84`) would exceed the `$65.00` shared campaign ceiling. Under Order 5 budget discipline, `B_GEN0`, `C1_GEN1_COLD`, and `C2_GEN1_MATURE` were executed across **all `500 / 500` questions** (`1,500` arm-isolated evaluations, `cache_read_tokens = 0`), matched against a **stratified `N = 100` `A_NATIVE` baseline** across all 6 question categories (`50` `single-session-user` + `10` each across the remaining 5 categories):

| Condition | Questions | Correct | Accuracy (Wilson 95% CI) | Input+Cache Tok | Output Tok | AWS US Std USD | $/Correct | Median Latency |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| `A_ERGO_NATIVE` (stratified) | 100 | 64 | **64.00%** `[54.24, 72.73]` | 10,941,187 | 37,585 | $15.168053 | $0.237001 | 5,493.5 ms |
| `B_ERGO_GEN0` (full dataset) | **500** | 148 | **29.60%** `[25.77, 33.74]` | 1,535,969 | 287,811 | **$3.060680** | **$0.020680** | 2,200.8 ms |
| `C1_ERGO_GEN1_COLD` (full dataset) | **500** | 145 | **29.00%** `[25.19, 33.13]` | 1,537,969 | 283,637 | **$3.049660** | **$0.021032** | 2,218.0 ms |
| `C2_ERGO_GEN1_MATURE` (full dataset) | **500** | 143 | **28.60%** `[24.81, 32.71]` | 1,537,969 | 264,002 | **$2.984871** | **$0.020873** | 2,180.7 ms |

### Paired McNemar Tests (`N = 100` Matched Pairs) & Reconciliation of `R1` Interval vs Exact Test
- **`B_GEN0` vs `A_NATIVE` (`n=100`):** discordant pairs `(29, 3)` -> **exact McNemar `p = 2.56e-6`**, **`-26.00 pp`**.
- **`C1_GEN1_COLD` vs `A_NATIVE` (`n=100`):** discordant pairs `(30, 5)` -> **exact McNemar `p = 2.236e-5`**, **`-25.00 pp`**.
- **`C2_GEN1_MATURE` vs `A_NATIVE` (`n=100`):** discordant pairs `(30, 3)` -> **exact McNemar `p = 1.40e-6`**, **`-27.00 pp`**.
- **R1 Reconciliation Note:** In the `n=30` pilot (`discordant=(7,1)`), Newcombe Method 10 used a normal `z=1.96` approximation (matching asymptotic McNemar `chi2 = 4.50`, `p = 0.033895`), whereas exact discrete binomial McNemar gave `p = 0.070312`. At `n=100`, both exact and asymptotic tests confirm the negative narrow-context accuracy trade-off (`p < 3e-5`), while ExergyNet reduces cost per correct answer by **`>11x`** (`$0.0207` vs `$0.2370`) when provider prefix caching is absent (`cr = 0`).

---

## 2. Bedrock Provider-Cache vs ExergyNet Architectural Attribution

A dedicated `N = 30` control (`longmemeval_s_cleaned[20:25]`) measured identical `B_GEN0` prompts across Pass 1 (`0%` provider cache hit -> `cw = 89,454`) and Pass 2 (`100%` Bedrock Mantle 30m prefix cache hit -> `cr = 89,454`):
- **ExergyNet Architectural Token Reduction (`0%` provider cache hit):** **-97.27%** input tokens (`~3.0k` vs `~109.4k` tok/Q), yielding **-95.89%** cost reduction vs uncached Native (`$0.1869` vs `~$4.54`).
- **Additional Bedrock Provider Prefix-Cache Savings:** **-63.36%** (`$0.186943 -> $0.068498`), accounting for the `R1` `B_GEN0` vs `C1`/`C2` price gap. With arm header isolation in `R2`, `B_GEN0`, `C1`, and `C2` show equivalent open-QA costs (`$3.06` vs `$3.05` vs `$2.98` over `500Q`), proving that GEN1's incremental cost elimination occurs strictly on **verified computational state reuse** (`-91.7%` model calls in Track 4; `8/8` behavioral PASS) rather than open-ended inference.

---

## 3. SkillLearnBench Reconciliation & Multi-Domain Qualification

- **Dataset Version Reconciliation:** Official `SkillLearnBench` (`commit 726e1f7`, COLM 2026) contains **20 tasks across 15 sub-domains (100 instances)**. The earlier `25` count referred to `25` prebuilt local Docker images (`5` families x `5` instances).
- **R2 Execution Coverage (`15` of `20` official task families executed; `5` heavy/apt-timeout Dockerfiles explicitly unexecuted):**
  - **10-Turn Matched Sweep (`14` paired families + `temperature-simulation-2`):** `A_NATIVE` (`1/15`), **`B_GEN0` (`2/14`, passing `offer-letter-generator-2` for `$0.0431` where `A` & `C1` scored `0`)**, `C1_COLD` (`1/14`). Across the `13` families where `C1_COLD` scored `reward=0`, **`C2_GEN1_MATURE` (`BLOCKED_BY_VERIFICATION_GATE`) executed `0` wasted calls (`$0.00`)**, blocking unverified skill propagation (`1` `SUCCESSFUL_TRANSFER` on `dbscan-parameter-tuning`, `13` `BLOCKED_TRANSFER`).
  - **16-Turn Depth Sub-Batch (`3` families):** `offer-letter-generator` `C1` passed (`reward=1`, `$0.0507`) and admitted transfer to `C2`, which scored `reward=0` (`FAILED_TRANSFER`, `$0.0257`, `5` calls — preserved honestly alongside `A=1`, `B=0`); `github-repo-analytics` & `earthquake-plate-calculation` `C1=0 -> C2 BLOCKED_TRANSFER` (`$0.00`).

---

## 4. Reconciled Shared Campaign Expenditure & Boundaries

| Ledger Component | Modeled AWS US Std USD |
|---|---:|
| Prior `EDT-BENCH-008` (`ACQ-001..004` + `SLB`) | $28.156788 |
| `EDT-BENCH-009` Pilot (`30Q` + `SLB dbscan` + `SWE` + `Track 4`) | $1.507280 |
| `EDT-BENCH-009-R1` (`Behavioral 8/8` + `TP` + `SWE Batch 2`) | $0.199636 |
| `EDT-BENCH-009-R2` (`LME 500Q` GEN0/C1/C2 + `100Q` Native + `30Q` Cache Control) | $24.601387 |
| `EDT-BENCH-009-R2` (`SLB 15-Task` + `Depth-16` Batch) | $1.960314 |
| **Grand Cumulative Campaign Expenditure** | **$56.425405** |
| **Shared Cash Ceiling / Remaining Balance** | **$65.000000 / $8.574595** |
| AWS Cost Explorer Actual Billed (`2026-12-06..2026-12-07`) | $0.00 (credits/sync lag; never treated as zero resource cost) |

- **Physical Telemetry:** `ENERGY_NOT_OBSERVABLE` on managed Bedrock endpoints (`NO_LOCAL_GPU_PRESENT`).
- **Incremental Authorization Required for Full `500/500` Uncached `A_NATIVE` + `5` Heavy SLB Tasks:** `~$61.90` gross (`+$53.38` above `$8.57` remaining).
