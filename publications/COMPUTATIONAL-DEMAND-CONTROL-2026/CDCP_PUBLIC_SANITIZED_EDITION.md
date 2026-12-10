# Computational Demand Control: Empirical Evidence for Resource-Efficient Intelligence Infrastructure

**Author:** Seven Ezumba ([ORCID: `0009-0008-4212-1739`](https://orcid.org/0009-0008-4212-1739))  
**Organization:** ExergyNet Research · EDT INC (`ai@exergynet.org`)  
**Date:** December 10, 2026 (Revised Edition) · **Document Class:** Public Empirical Report (`WHAT-not-HOW`)  
**Rights & License:** © 2026 EDT INC. All rights reserved. *(Prospective license for this revised edition; does not retroactively alter or revoke licenses applicable to separate prior publications. Underlying third-party evaluation datasets and open harnesses remain subject to their respective MIT and Apache-2.0 licenses.)*  
**Related Public Empirical Records:** `EDT-BENCH-003-GBENCH` ([`doi:10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204)), `EDT-BENCH-001` ([`doi:10.5281/zenodo.24544305`](https://doi.org/10.5281/zenodo.24544305)), `EDT-BENCH-005-PIQ` ([`doi:10.5281/zenodo.24763046`](https://doi.org/10.5281/zenodo.24763046)), `ExergyNet V5` ([`doi:10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817))

> **Revision Notice:** The publication has been revised to align with EDT's intellectual property disclosure standards. The revised edition preserves the empirical conclusions and applicable experimental boundaries while limiting proprietary implementation disclosure.

---

## Abstract

Contemporary artificial intelligence infrastructure predominantly scales execution capacity—accelerators, memory bandwidth, kernel fusion, key-value (KV) cache management, and disaggregated serving—while treating the context and workload supplied to inference as an unexamined external input. Yet in persistent, multi-session, and institutional intelligence workflows, a substantial share of inference token volume, latency, and tariff expenditure stems from repeatedly re-admitting accumulated history rather than governing computational demand prior to model invocation.

This report synthesizes EDT INC's public empirical evidence for **computational demand control**: an independently governed demand layer positioned upstream of inference scheduling and hardware execution. Within documented experimental envelopes on the 500-question `LongMemEval-S` benchmark executed through Google DeepMind's open-source `gbench` harness (`v0.5.0.post1`, `EDT-BENCH-003-GBENCH`, `doi:10.5281/zenodo.24685204`), holding the answering model (`vanguard-pro`), prompt instructions, execution order, and blinded judge constant, ExergyNet's governed context-delivery arm achieved **59.80%** (`299/500`) overall accuracy versus **57.80%** (`289/500`) for conventional session-level BM25 Top-5 (`+2.00 pp`, exact two-tailed McNemar `p = 0.377584`, meeting an exploratory `-3.0 pp` non-inferiority margin without claiming confirmatory equivalence or superiority) and **69.20%** (`346/500`) for an evidence-only Oracle reference (`p = 0.000032`). Simultaneously, ExergyNet reduced provider-reported mean prompt tokens by **88.06%** (`1,716.2` vs. `14,372.5`), median end-to-end query latency by **72.27%** (`4,673.0 ms` vs. `16,854.2 ms`, excluding a separate `36,468.3 ms` mean one-time local ingestion stage), and attributed inference tariff cost per correct answer by **87.63%** (`$0.01245771` vs. `$0.10066956`).

We report both the demonstrated resource conservation and all material limitations—including a statistically significant category deficit on `single-session-assistant` (`-26.79 pp`, Holm-adjusted `p = 0.000366`), absence of direct hardware joule instrumentation, shared model-family generator/judge bias, adversarial corpus-scaling floors, and pending third-party reproduction—together with controlled evaluation access pathways through EDT INC.

---

## 1. The Scientific and Industrial Problem

Modern inference stacks answer an execution-layer question: *Given an assembled prompt and workload, how fast and economically can accelerators execute it?* Kernel-level attention optimization, paged KV-cache memory management, speculative decoding, and prefill/decode disaggregation materially improve hardware utilization. However, they optimize downstream of prompt assembly. When stateless orchestration repeatedly supplies broad multi-session histories to language models, hardware capacity is consumed re-processing redundant or irrelevant context.

Across enterprise, engineering, and scientific deployments, this creates three structural problems:

1. **Unbounded Context Inflation:** As accumulated session logs, documents, and operational records grow over weeks or months, naive retrieval or full-history prompting increases prompt token counts linearly or superlinearly relative to stable task requirements.
2. **Latency and Tariff Waste:** Larger admitted prompts increase time-to-first-token, end-to-end query latency, and per-query inference cost even when the underlying decision depends on a small, verifiable subset of evidence.
3. **Non-Monotonic Quality Risk:** Admitting larger volumes of loosely related context does not guarantee higher accuracy; irrelevant or conflicting passages can distract reasoning and degrade answer fidelity alongside rising cost.

Infrastructure efficiency therefore requires governing *what computational demand enters active execution*, not only *how fast supplied demand is executed*.

---

## 2. An Independently Governed Computational Demand Layer

To address upstream demand inflation without modifying underlying model weights or serving hardware, ExergyNet introduces an **independently governed computational demand layer** operating prior to inference placement and execution:

- **Upstream Demand Governance:** Context admission and workload sizing are decided before model invocation rather than leaving inference engines to absorb raw accumulated history.
- **Model and Substrate Separation:** Demand governance operates externally to the answering language model and remains compatible with standard inference serving endpoints and hardware accelerators.
- **Boundary Resource Accountability:** One-time state structuring/ingestion overhead, recurring selection latency, and downstream model inference expenditure are tracked as separate, non-overlapping stages so savings reported at inference time are interpreted honestly against full lifecycle effort.
- **Policy and Authority Alignment:** Context admission is constrained by explicit quality and authorization boundaries rather than treating all stored records as universally admissible.

Consistent with EDT INC's public disclosure standards, this report documents the *capabilities, measured outcomes, and experimental envelopes* of this layer; internal selection procedures, state representations, indexing structures, compilation mechanisms, and enforcement internals remain proprietary and are withheld.

---

## 3. Demonstrated Empirical Outcomes and Experimental Envelope

### 3.1 Primary Controlled Study: `EDT-BENCH-003-GBENCH`

The primary controlled empirical evidence comes from `EDT-BENCH-003-GBENCH` ([`doi:10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204)), evaluated across all `n = 500` questions of `LongMemEval-S` (Wu et al., 2025) using Google DeepMind's open-source `gbench` harness (`v0.5.0.post1`; Google DeepMind neither performed nor endorsed the evaluation).

**Experimental Controls Held Constant Across All Three Arms:**
- **Answering Model:** `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`, `temperature = 0.0`)
- **Blinded Judge:** `vanguard-ultra` (`Qwen/Qwen2.5-32B-Instruct-AWQ`)
- **Execution Protocol:** Identical prompt instructions, cyclic interleaving, `concurrency = 2`
- **Comparison Arms:**
  1. *Conventional Baseline:* Session-level BM25 Top-5 retrieval.
  2. *Governed Arm:* ExergyNet context delivery (`xLMP`).
  3. *Oracle Reference:* Ground-truth evidence-only subset provided by the benchmark.

| Metric (`n = 500` Matched Questions) | Conventional BM25 (Top-5) | ExergyNet Governed Arm | Oracle Reference | Governed vs. Conventional |
| --- | ---: | ---: | ---: | --- |
| **Overall Accuracy (95% Wilson CI)** | 57.80% (53.4–62.1%) | 59.80% (55.4–64.0%) | 69.20% (65.0–73.1%) | `+2.00 pp` (`p = 0.377584`, NS) |
| **Mean Prompt Tokens (provider-reported)** | 14,372.5 | **1,716.2** | 5,892.3 | **-88.06%** (`8.37×`, `p = 1.265e-83`) |
| **Median / P95 Prompt Tokens** | 14,514.0 / 17,847.8 | 1,716.0 / 2,009.2 | 5,918.5 / 12,163.9 | **-88.18% / -88.74%** |
| **Total Prompt Tokens (500 Queries)** | 7,186,268 | 858,094 | 2,946,165 | **-6,328,174 tokens** |
| **Prompt Tokens per Correct Answer** | 24,866.0 | 2,869.9 | 8,514.9 | **-88.46%** |
| **Median E2E Query Latency** | 16,854.2 ms | **4,673.0 ms** | 9,477.8 ms | **-72.27%** (`p = 2.761e-79`) |
| **P95 E2E Query Latency** | 29,536.2 ms | 16,773.9 ms | 23,677.8 ms | **-43.21%** |
| **Mean Recurring Retrieval Latency** | 0.28 ms | 122.44 ms | 0.00 ms | `+122.16 ms` |
| **Mean One-Time Local Ingestion** | 21.8 ms | 36,468.3 ms | 0.0 ms | Reported separately (`M = 1`) |
| **Attributed Inference Tariff Cost** | $29.093504 | $3.724856 | $12.114868 | **-87.20%** |
| **Attributed Cost per Correct Answer** | $0.10066956 | **$0.01245771** | $0.03501407 | **-87.63%** (`8.08×` correct/$) |

### 3.2 Category-Level Diagnostics (`EDT-BENCH-003-GBENCH`)

Multiple-testing analysis across the six `LongMemEval-S` question categories (Holm-Bonferroni adjusted) identifies both strengths and failure boundaries:

- **`single-session-assistant` (Material Deficit):** `69.64%` (ExergyNet) vs. `96.43%` (Conventional BM25), `-26.79 pp` (raw `p = 0.000061`, Holm-adjusted `p = 0.000366`). Bounded-window truncation omitted multi-paragraph assistant context required for this category.
- **`temporal-reasoning` & `knowledge-update` (Exploratory Only):** Nominal gains of `+10.53 pp` (raw `p = 0.024307`, `p_adj = 0.121533`) and `+8.97 pp` (raw `p = 0.039062`, `p_adj = 0.156250`) do not survive Holm-Bonferroni correction and are not claimed as confirmed superiority.

### 3.3 Separate Historical & Scaling Records

To avoid cross-model or cross-corpus conflation, separately executed evaluations are reported strictly within their own experimental envelopes:

- **`EDT-BENCH-001` (`doi:10.5281/zenodo.24544305`, `gemini-3.8-flash`, `LongMemEval-S`, `n = 500`):** ExergyNet achieved `76.20%` (`381/500`) accuracy at `2,455.90` mean prompt tokens/query (`91.6%` / `11.96×` reduction vs. session-BM25 at `29,382` tokens/query and `56.40%` accuracy), compared against `74.40%` (`372/500`) for Oracle (exact McNemar `p = 0.474422`, not statistically significant).
- **`EDT-BENCH-005-PIQ` (`doi:10.5281/zenodo.24763046`, LongMemEval-S, `n = 500` & bounded OSS subsets):** Evaluated under the `EPIES-001` symmetrical 8-component lifecycle cost framework (`gemini-4-argon` `80.80%` `404/500`; `gemini-3.8-flash` `78.80%` `394/500` with `-81.92%` prompt tokens vs. BM25, `-80.18%` generation cost/correct, `5.05×` correct/$, `-1.80 pp` vs. BM25 where non-inferiority at `-3.0 pp` was not established; `EverMemOS` OSS `61.20%`, `Hindsight` OSS `54.80%`).
- **Corpus-Scaling Lineage (`ExergyNet V5`, `doi:10.5281/zenodo.24021817`; `LNES-82C`):** Synthetic scaling up to `100M` nominal tokens and an independent `10M`-token holdout (`LNES-82C`) showed bounded active context near `~800–900` tokens on localized retrieval tasks, while adversarial `10M`-token stress testing reached a pre-specified accuracy floor (`Q_BEND` at `39.5%`), confirming that token reduction alone does not guarantee task sufficiency under high adversarial density.

---

## 4. Scientific and Commercial Implications

1. **Upstream Leverage Over Inference Economics:** In `EDT-BENCH-003`, reducing mean prompt context by `88.06%` (`14,372.5` to `1,716.2` tokens) translated into an `87.63%` reduction in attributed inference tariff cost per correct answer (`$0.10067` to `$0.01246`) and a `72.27%` reduction in median query latency (`16.85 s` to `4.67 s`) on identical serving hardware and model weights.
2. **Amortization Dependency:** Because ExergyNet incurred a `36,468.3 ms` mean one-time local ingestion stage (`vs. 21.8 ms` for BM25) plus `122.44 ms` recurring retrieval latency, demand governance is economically advantageous primarily when accumulated persistent state is queried repeatedly across multi-turn or multi-session lifecycles rather than single-use (`M = 1`) ephemeral prompts.
3. **Demand-Conditioned Capacity Planning:** Downstream serving infrastructure (GPU prefill capacity, KV-cache memory, and interconnect bandwidth) remains essential, but required execution capacity scales with the governed admitted workload rather than raw accumulated history.

---

## 5. Material Limitations and Honest Interpretation Boundaries

The empirical evidence in this report must be interpreted strictly within the following documented boundaries:

1. **Exploratory Non-Inferiority Only (`EDT-BENCH-003`):** Exact McNemar testing (`b = 57`, `c = 47`, `p = 0.377584`, `95% CI [-1.99, +5.99] pp`) meets an exploratory `-3.0 pp` non-inferiority margin and does not establish confirmatory equivalence or accuracy superiority over BM25; the evidence-only Oracle outperformed ExergyNet by `+9.40 pp` (`p = 0.000032`).
2. **Baseline Granularity:** In `EDT-BENCH-003`, the conventional baseline retrieved whole Top-5 sessions (`14,372.5` mean prompt tokens), whereas the governed arm delivered finer-grained bounded context. Head-to-head controlled comparisons against turn-level BM25, dense neural rerankers, prompt-compression baselines, and prefix-cached serving under matched budgets remain essential future controls.
3. **Truncation & Adversarial-Density Failures:** Bounded-context delivery degraded accuracy significantly on `single-session-assistant` (`-26.79 pp`, `p_adj = 0.000366`) and exhibited floor degradation (`39.5%`) under adversarial `10M`-token density (`Q_BEND`).
4. **Absence of Direct Electrical Joule Instrumentation:** Token reductions (`-88.06%`), latency reductions (`-72.27%`), and attributed tariff reductions (`-87.63%`) are measured directly; direct wall-plug CPU+GPU electrical energy (joules) across the complete ingest-select-execute boundary was not instrumented in `EDT-BENCH-003` and is not claimed as measured joule savings.
5. **Shared Generator/Judge Family:** Both the answering model (`vanguard-pro`, Qwen2.5-14B) and blinded judge (`vanguard-ultra`, Qwen2.5-32B) belong to the Qwen2.5 family; cross-family and human evaluation audits remain warranted.
6. **Pending External Reproduction (`E4`):** All reported runs were executed and programmatically verified by EDT INC; independent third-party reproduction (`EPIES-001` `E4` tier) remains open.

---

## 6. Controlled Evaluation Access

Independent researchers, enterprise engineering teams, and standards evaluators can inspect published benchmark evidence and request controlled evaluation without proprietary source-code disclosure:

- **Open Evaluation Standard & Validator (`EPIES-001`):** Installable validator CLI (`pip install exergynet-gbench==0.2.1`, `exergynet-epies`) and Draft 2020-12 schema at `https://github.com/ezumba/exergynet-research/tree/main/standards/EPIES-001` and [`doi:10.5281/zenodo.24763046`](https://doi.org/10.5281/zenodo.24763046).
- **Published Benchmark Datasets:** `EDT-BENCH-003-GBENCH` (`doi:10.5281/zenodo.24685204`), `EDT-BENCH-001` (`doi:10.5281/zenodo.24544305`), and `EDT-BENCH-005-PIQ` (`doi:10.5281/zenodo.24763046`).
- **Controlled Evaluation Console & Inquiries:** `https://eval.exergynet.org/evaluator` and `ai@exergynet.org` (EDT INC).

---

## References

1. Dao, T., Fu, D. Y., Ermon, S., Rudra, A., & Ré, C. (2022). FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness. *NeurIPS*. [`https://doi.org/10.48550/arXiv.2205.14135`](https://doi.org/10.48550/arXiv.2205.14135)
2. Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., Gonzalez, J., Zhang, H., & Stoica, I. (2023). Efficient Memory Management for Large Language Model Serving with PagedAttention. *SOSP*. [`https://doi.org/10.48550/arXiv.2309.06180`](https://doi.org/10.48550/arXiv.2309.06180)
3. Zhong, Y., Liu, S., Chen, J., Hu, J., Zhu, Y., Liu, X., Jin, X., & Zhang, H. (2024). DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving. *OSDI*. [`https://doi.org/10.48550/arXiv.2401.09670`](https://doi.org/10.48550/arXiv.2401.09670)
4. Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2025). LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. *ICLR 2025*. [`https://doi.org/10.48550/arXiv.2410.10813`](https://doi.org/10.48550/arXiv.2410.10813)
5. Ezumba, S., & Bontu, V. (2026). *Memory Grows. Context Does Not Have To. (ExergyNet: Persistent Machine Infrastructure for the 100M-Token Horizon)*. Zenodo v5.0. [`https://doi.org/10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817)
6. Ezumba, S. (2026). *ExergyNet Achieves 76.2% Accuracy on LongMemEval-S with 91.6% Lower Context Consumption (`EDT-BENCH-001`)*. Zenodo. [`https://doi.org/10.5281/zenodo.24544305`](https://doi.org/10.5281/zenodo.24544305)
7. EDT INC (2026). *ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench (`EDT-BENCH-003-GBENCH`)*. Zenodo. [`https://doi.org/10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204)
8. EDT INC (2026). *ExergyNet Persistent Intelligence: Competitive Memory Architecture Evaluation and EPIES-001 Candidate Standard (`EDT-BENCH-005-PIQ`)*. Zenodo. [`https://doi.org/10.5281/zenodo.24763046`](https://doi.org/10.5281/zenodo.24763046)
