# EDT-NEOCLOUD-001: Neocloud Infrastructure Productivity Simulation & Source Register

- **Campaign ID:** `EDT-NEOCLOUD-001`
- **Classification:** Commercial Infrastructure Simulation (`SIMULATED` — NOT an empirical benchmark)
- **Date:** `2026-12-03`
- **Authority:** EDT INC / ExergyNet
- **Disclosure Policy:** `WHAT, not HOW` (sanitized inputs, deterministic formulas, and published benchmark bounds only)
- **Live Web Assessments:**
  - Hub & 16-Operator Register: `https://exergynet.org/neocloud/`
  - CoreWeave: `https://exergynet.org/neocloud/coreweave`
  - Nebius: `https://exergynet.org/neocloud/nebius`
  - Crusoe: `https://exergynet.org/neocloud/crusoe`
  - Lambda: `https://exergynet.org/neocloud/lambda`
  - Fluidstack: `https://exergynet.org/neocloud/fluidstack`
- **Independent Technical Evaluation Portal:** `https://eval.exergynet.org/evaluator`

---

## 1. Scientific Integrity & Evidence Separation

1. **No Conflation of Simulated Outcomes with Empirical Benchmarks:**
   All GPU-equivalent capacity releases, annual GPU-hours released, Option A rental values, Option B energy avoidances, and deferred CapEx values are deterministic scenario projections (`SIMULATED`), NOT measured neocloud operator outcomes.
2. **Published Experimental Anchors (`MEASURED`):**
   - **EDT-BENCH-003-GBENCH** ([DOI: 10.5281/zenodo.24685204](https://doi.org/10.5281/zenodo.24685204)): `n=500` LongMemEval-S matched `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`):
     - Prompt tokens: `14,372.5 -> 1,716.2` (`-88.06%`, `8.37×` compression)
     - Median E2E query latency: `16,854.2 ms -> 4,673.0 ms` (`-72.27%`)
     - Attributed cost/correct: `$0.10066956 -> $0.01245771` (`-87.63%`)
     - Accuracy: `59.80%` (`299/500`) vs `57.80%` (`289/500`) (`+2.00 pp`, exact McNemar `p = 0.377584`, not statistically significant for accuracy superiority)
   - **EDT-BENCH-005-PIQ** ([DOI: 10.5281/zenodo.24763046](https://doi.org/10.5281/zenodo.24763046)): `EPIES-001-v1.1-RC1` full `n=500` matched comparisons (`gemini-3.8-flash`, `gemini-3.5-flash-lite`, `gemini-4-argon`).
   - **H200-EVD-001**: `~11.3×` correct-task throughput vs full-context replay on single NVIDIA H200 (8K–285K corpus, active `K=659–822`).
   - **LNES-82C.10M**: `895.96` mean active context tokens across `10,116,589` corpus tokens (`11,291:1` state-to-context ratio; `39.5%` holdout accuracy).
3. **Physical Telemetry Boundary (`EDT-BENCH-004`):**
   Physical GPU electrical energy runs under `EDT-BENCH-004` remain unexecuted (`energy_measured = false`). Token compression (`-88.06%`) and latency reduction (`-72.27%`) are never substituted for metered NVML/DCGM GPU power telemetry; Option B energy avoidance uses explicit operator-adjustable kW/GPU assumptions.

---

## 2. Included Artifacts

- `FORMULA_SPECIFICATION.md` — Deterministic equations, clamping guards, mutual exclusivity rules, and boundary behaviors.
- `neocloud_register_2026-12-03.json` — Dated, source-linked 16-operator infrastructure register (`REPORTED`, `ESTIMATED`, `ASSUMED`, `UNKNOWN`).
- `sim-engine.js` — Zero-dependency deterministic simulation engine shared with `exergynet.org/neocloud/`.
- `test_neocloud_engine.js` — Automated unit & boundary test suite (zero adoption, zero eligibility, zero utilization, max adoption, invalid inputs, and reference checks).
- `SHA256SUMS.txt` — Integrity manifest for all files in this directory.

## 3. Local Reproducibility Verification

```bash
node test_neocloud_engine.js
sha256sum -c SHA256SUMS.txt
```
