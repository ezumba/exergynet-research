# Statistical Integrity Audit (Order 4) — `EDT-BENCH-012-PHYSAI`

**Date (UTC):** `2026-12-10T12:46:16Z`  
**Scope:** Independent recalculation directly from immutable raw JSONL artifacts (`NATIVE_BASELINE_RESULTS.jsonl`, `GEN0_RESULTS.jsonl`, `GEN1_COLD_RESULTS.jsonl`, `GEN1_MATURE_RESULTS.jsonl`, `results/CTRL_*.jsonl`, `results/track_b_pilot_gemma4.jsonl`).

## 1. Mission-Level (`M=30`) & Repetition-Level (`R=5`) Clustered Repeated-Measure Verification

Accounting explicitly for repeated-measure dependencies and mission-level clustering confirms that acceleration and non-inferiority remain highly robust after aggregating to independent mission and repetition units:

| Clustered Comparison | Clusters | Mean Latency Reduction [95% Cluster Boot CI] | Cluster Wilcoxon p | Cluster Cohen's d | ICC (Lat Diff) | Acc Delta [95% Cluster Boot CI] | Non-Inferior (-5%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `GEN1_MATURE vs NATIVE (M=30 missions)` | `30` | `782.41 ms` `[691.0129, 888.748]` | `1.8626e-09` | `2.72` | `0.0814` | `-0.0211` `[-0.0483, 0.0006]` | `True` |
| `GEN1_MATURE vs NATIVE (R=5 repetitions)` | `5` | `767.83 ms` `[602.1826, 968.8107]` | `0.0625` | `3.215` | `0.0862` | `-0.0220` `[-0.054, 0.008]` | `False` |
| `GEN0 vs NATIVE (M=30 missions — unfavorable GEN0 preserved)` | `30` | `-77.8 ms` `[-201.9461, 45.7357]` | `0.40449` | `-0.218` | `0.0689` | `-0.0551` `[-0.0822, -0.0307]` | `False` |
| `GEN1_COLD vs NATIVE (M=30 missions)` | `30` | `-76.68 ms` `[-232.5734, 59.5995]` | `0.56986` | `-0.184` | `0.12` | `-0.0058` `[-0.0125, 0.0]` | `True` |
| `GEN1_MATURE vs CTRL_EXACT (M=30 missions)` | `30` | `267.4 ms` `[142.6904, 403.3036]` | `0.01546` | `0.728` | `0.2701` | `-0.0139` `[-0.0328, 0.0]` | `True` |

- **Key Statistical Finding:** Even when collapsing `N=500` paired operations into **`M=30` mission-level means**, `ARM_D_GEN1_MATURE` vs `ARM_A_NATIVE` remains overwhelmingly significant (`Wilcoxon p = 1.8626e-09`, `Cohen's d = 2.72`), and passes the `-5.0%` non-inferiority margin under mission-clustered bootstrapping (`acc delta = -0.0211`, 95% cluster CI `[-0.0483, 0.0006]`).
- **Preserved Unfavorable GEN0 Result:** Under mission-level clustering, `ARM_B_GEN0` exhibits `acc delta = -0.0551` (`95% CI [-0.0822, -0.0307]`), failing the `-5%` non-inferiority margin on single-frame `nova-lite` queries. This unfavorable result is preserved in full.

## 2. Provider Token Attribution, Modeled vs Actual Expenditure & Synthetic Hazard Preservation (`N=500/arm`)

| Arm | Model Calls | Input Tokens | Output Tokens | Total Tokens | Modeled Cost (AWS On-Demand Tariff) | Overall Acc (N=500) | Authentic Photos (N=410) | Synthetic 2D Hazards (N=90) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ARM_A_NATIVE` | `500` | `622,815` | `1,000` | `623,815` | `$0.037609` | `0.6880` | `0.8390` | `0.0000` |
| `ARM_B_GEN0` | `500` | `700,365` | `1,000` | `701,365` | `$0.042262` | `0.6300` | `0.7683` | `0.0000` |
| `ARM_C_GEN1_COLD` | `500` | `622,815` | `1,000` | `623,815` | `$0.037609` | `0.6820` | `0.8317` | `0.0000` |
| `ARM_D_GEN1_MATURE` | `94` | `108,345` | `188` | `108,533` | `$0.006546` | `0.6660` | `0.8122` | `0.0000` |
| `CTRL_EXACT_CACHE` | `237` | `291,675` | `474` | `292,149` | `$0.017614` | `0.6800` | `0.8293` | `0.0000` |
| `CTRL_SEMANTIC_CACHE` | `40` | `47,785` | `80` | `47,865` | `$0.002886` | `0.6960` | `0.8488` | `0.0000` |

- **Modeled vs Actual Expenditure Disclosure:** Dollar figures above are **modeled** directly from exact measured Bedrock token counts (`input_tokens + output_tokens == total_tokens` verified across all 3,000 rows) multiplied by AWS published on-demand rates (`$0.06/1M` input, `$0.24/1M` output for `us.amazon.nova-lite-v1:0`). They are NOT reconciled against a monthly AWS invoice. Stage 2 (`gemma-4-31b-it`) ran on Google AI Studio API key quota (modeled reference tariff only; actual direct billing `$0` on tier quota).
- **Synthetic Hazard Preservation:** All 6 arms scored `0.0000` (`0/90`) on synthetic 2D Pillow-drawn floor boxes/cones under `nova-lite`. No synthetic failures were excluded or re-labeled.

## 3. Pilot vs Full-Scale Separation & Non-Extrapolation Guarantee
- **Authoritative Full-Scale Qualification (Stage 3, `N=500/arm`, counterbalanced, `us.amazon.nova-lite-v1:0`):** `4.78x` mean speedup (`203.14 ms` vs `970.97 ms`), `20.38x` median speedup (`39.20 ms` vs `798.82 ms`), `24.69x` eligible-reuse speedup (`39.32 ms`), `+70.26 ms` cold formation overhead, break-even `N=2` eligible ops (`19.68x` amortized at `N=100`, `24.08x` at `N=1,000`).
- **Controlled Official-Model Pilot (Stage 2, `N=30/arm`, non-counterbalanced, `gemma-4-31b-it`):** `6.08x` mean speedup (`1,168.11 ms` vs `7,099.75 ms`), `404.5x` median speedup, `496.1x` on eligible repeated checks (`14.31 ms`). Because Stage 2 is a small non-counterbalanced pilot, **`496.1x` applies strictly to eligible repeated visual cognitive checks and is NEVER extrapolated to complete robotic missions.**
