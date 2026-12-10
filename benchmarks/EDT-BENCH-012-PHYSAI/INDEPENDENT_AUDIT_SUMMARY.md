# Independent Scientific Audit Summary — `EDT-BENCH-012-PHYSAI`

**Date (UTC):** `2026-12-10T14:44:35Z`  
**Audit Verdict:** **`CONCUR WITH LIMITATIONS`**

## Verified Audit Findings
1. **Upstream Integrity:** Confirmed `open-navigation/opennav_robotics_workload_benchmark` pinned at `f9cc1a51fc471f6c07e3241378ce3443227a87a1` with zero modifications.
2. **Independent Numerical Recomputation:** Independently recomputed all Stage 3 (`N=500/arm`), Stage 2 (`N=30/arm`), Track A, Track C, Track D, Track E, Track F, and Order 4/5/6/7 metrics directly from raw JSONL/JSON logs with `100%` agreement (`4.78×` mean / `20.38×` median / `-81.2%` calls / `-82.6%` tokens / `49.7×` completed-mission / `58.7×` saturation / `16.88×` throughput).
3. **Live Representative Reproduction:** Independently reproduced multimodal visual environmental invalidation, fail-closed unsupported-model `HTTP 422` handling, cryptographic authority `ALLOW`/`DENY` verification (including E-stop latch), and persistent memory unleaked recall & cold restart recovery.
4. **Preserved Audit Caveats:**
   - Experimental multimodal robotics adapter is distinct from canonical production text-only GEN1 endpoints.
   - `us.amazon.nova-lite-v1:0` scored `0/90` on synthetic 2D overlays identically across all arms including Native; Stage 3 forensic check confirmed `0/90` true stale clean-aisle false reuses.
   - `ARM_B_GEN0` advisory text degraded `nova-lite` single-frame accuracy by `-5.8%` (preserved without omission).
   - Ultra-conservative `R=5` repetition-clustered 95% accuracy CI (`[-0.0540, +0.0080]`) sits `0.4 pp` outside `-5.0%` (op-level and `M=30` mission-clustered bounds pass).
   - Stage 2 (`gemma-4-31b-it`, `N=30/arm`) was sequential rather than counterbalanced; `496.1×` eligible-reuse speedup is not extrapolated to missions.
   - Initial Track A (60s) completed `0` missions; longer-duration 180s nearby-slot runs completed `1` mission/arm (`0` collision stops) using an adapted camera feeder due to lack of virtualized GPU EGL.
   - Historical VMN v2.1.2 `1,000,000`-event test timed out (`>480s`, `NOT PASSED`); SQLite-FTS5 `1M` result is an experimental prototype.
   - Electrical energy is `ENERGY_NOT_OBSERVABLE`.
