# EDT-INFRASTRUCTURE-001: Composable Infrastructure & Accelerator Productivity Simulation

- **Campaign ID:** `EDT-INFRASTRUCTURE-001`
- **Classification:** Conditional Conceptual Infrastructure Simulation (`CONDITIONAL_SIMULATION_ONLY` — NOT empirically measured on LIQID/AMD hardware)
- **Date:** `2026-12-03`
- **Authority:** EDT INC / ExergyNet (`ai@exergynet.org`)
- **Live Web Pages:**
  - Hub & 10-Company Register: `https://exergynet.org/infrastructure/`
  - LIQID Conceptual Assessment: `https://exergynet.org/infrastructure/liqid`

## 1. Scientific Integrity & Compatibility Guard

- **No Metric Multiplication:** LIQID's manufacturer-published tokens/watt (`1.8x`) and ExergyNet's prompt-token compression (`-88.06%`) are never multiplied directly as an experimental claim.
- **Sequential Conditional Model:** Combined normalized correct-task energy productivity is modeled conditionally as `M_hw / (1 - r_task)` (`1.80 / (1 - 0.25) = 2.40x`, `58.33%` modeled energy reduction per correct task), explicitly flagged as unverified until measured jointly in the 4-arm factorial benchmark (`Arms A, B, C, D`).
- **AMD ROCm Qualification Status:** **NOT DECLARED.** Cross-architecture readiness requires executing the minimum controlled package on MI350P + ROCm vLLM with `amdsmi`/IPMI telemetry.

## 2. Reproducibility Verification

```bash
node test_infra_engine.js
sha256sum -c SHA256SUMS.txt
```
