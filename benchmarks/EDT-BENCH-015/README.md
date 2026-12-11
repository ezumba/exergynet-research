# EDT-BENCH-015: History-Independent Cognitive Scaling and Physical AI Qualification

**Publisher:** EDT INC (Exergy Dynamic Technologies Research)  
**Benchmark Identifier:** `EDT-BENCH-015` · **Zenodo DOI:** [`10.5281/zenodo.25108609`](https://doi.org/10.5281/zenodo.25108609) (Concept DOI: `10.5281/zenodo.25108608`) · **Hugging Face:** [`exergynet/ExergyNet-EDT-BENCH-015`](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-015) · **Website:** [`exergynet.org/research-edt-bench-015.html`](https://exergynet.org/research-edt-bench-015.html)  
**Disposition:** `QUALIFIED WITH LIMITATIONS` · **Disclosure Boundary:** `WHAT-not-HOW`

---

## Overview

Controlled multi-domain empirical evaluation testing whether persistent cognitive infrastructure decouples model-facing token expenditure (`T`) and cognitive decision latency (`L`) from accumulated historical experience (`H`) across `100` to `10,000,000` events and four independent domains—without requiring a physical vehicle platform. Both favorable outcomes and failed acceptance criteria are reported explicitly.

## Principal Measured Outcomes (Separate Envelopes)

- **Phase A — Offline Historical Replay (`H0=100` to `H5=10,000,000`, `R=3` up to `1M`):**
  - Fixed-budget ExergyNet GEN0 (`top_k=1`) sustained `100%` decision accuracy with `137 -> 140` input tokens (`+2.19%`, `H1 -> H4`) and `141` tokens (`+2.92%`, `H1 -> H5=10M`). Unrestricted `top_k=2` grew `137 -> 205` tokens across the `25k` shard boundary (`+49.6%`).
  - Native full-history hit capacity limits (`CAPACITY_FAILURE_CONTEXT_LIMIT`) at `H >= 10,000`; native current-observation-only scored `0.0%` on history-dependent tasks (Wilcoxon / McNemar `p < 1e-7`; passes `-5.0 pp` non-inferiority).
  - **FAILED `AC-02` (`<= 20%` GEN0 relative retrieval latency growth `H1 -> H4`):** Pre-remediation scaled `+2,327%` (`45.20 -> 1,097.15 ms`); post-remediation `R=3` search scaled `1.635 -> 7.934 ms` (`+385.3%`) and fixed `top_k=1` search+recall scaled `5.384 -> 7.938 ms` (`+47.4%`), failing the `20%` percentage ceiling despite `< 10 ms` medians.
  - **Optimized Indexed RAG Control (`ARM_C2`, SQLite FTS5 BM25):** Achieved `0.867 ms` (`1M`) and `1.341 ms` (`10M`) search with `132 -> 137` tokens at `100%` accuracy, but required full model inference (`823.9–1,184.8 ms` total) and lacked cryptographic tamper rejection and authority enforcement.
  - **ExergyNet GEN1 Mature:** Elided `100%` of eligible model calls (`10.40–20.64 ms` median across `100–10M`), with **`N* = 2` encounter economic crossover** (`$0.0010008` GEN0 vs `$0.00000045` GEN1 Mature compute; `$0.00001045` amortized over 100 reuses).
- **Phase B — Closed-Loop Gazebo + ROS 2 Jazzy + Nav2 Simulation (`EDT-NEW-134M-GAZEBO-V1`, `1–50 Hz`):**
  - Simulation-only new `134.0 m` corridor configuration (not DrivingBench reproduction or physical vehicle safety qualification).
  - GEN1 Mature achieved `0.0%` cognitive deadline misses from `1 Hz` through `20 Hz` (`16.23–18.73 ms` median vs `841–1,115 ms` native; `53.0x` speedup at `10 Hz`, `0` collisions), hitting its boundary at `50 Hz` (`20 ms` deadline, `80.0%` misses).
  - Extended full-course lap completed **`134.01 m`** (`757.01 s`, `0` collisions, `0.971 m` min obstacle separation) with `7,153` `10 Hz` checks (`0.14%` miss rate, `23.40 ms` median, `0` model invocations after cold seeding).
- **Phase C — Adversarial Invalidation (`3,233` Critical Cases):**
  - `38 / 38` core/stress + `3,200 / 3,200` independently sampled perturbations passed; **`0 / 3,233` critical false reuse** (`95%` Clopper-Pearson upper bound `<= 0.000926 = 0.093%` over `400` seeded contracts); `100%` unauthorized execution rejection.
- **Phase D & E — Recovery & Cross-Domain Generalization:**
  - `10 / 10` recovery & concurrency checks passed (including runtime session-continuation remediation); `100%` accuracy across Warehouse (`57.2x`, `4/12` calls), Industrial (`263.3x`, `0/12` calls), and Sequential Agent (`2.75 ms`, `0/9` calls) workloads.
- **Independent Verification & Energy Boundary:**
  - Independently reproduced by a separate cross-provider verifier (`gpt-6-astra`) on fresh `1k` and `1M` vaults (`100%` SHA-256 roots, `7/7` exact queries, `1.856 ms` combined median at `1M`), GEN1 reuse & tamper rejection, live cryptographic authority, and artifact consistency (`functional_checks_pass: true`).
  - Physical electrical energy is `ENERGY_NOT_OBSERVABLE` (`energy_joules_measured = null` on virtualized WSL2 host); token reductions are never substituted for Joules. `H6 = 100,000,000` was omitted for single-host storage/time bounds.

## Contents

- `TECHNICAL_REPORT_EDT_BENCH_015.md`
- `BENCHMARK_TABLES_AND_SUMMARY.json`
- `DATASET_MANIFEST_PUBLIC.json`
- `RAW_TELEMETRY_PUBLIC.jsonl`
- `HISTORICAL_SCALING_RESULTS.csv`
- `TEMPORAL_QUALIFICATION.csv`
- `INVALIDATION_RESULTS.csv`
- `INVALIDATION_3200_SWEEP.csv`
- `RECOVERY_RESULTS.csv`
- `ECONOMIC_ACCOUNTING.csv`
- `CITATION.cff`
- `SHA256SUMS`
