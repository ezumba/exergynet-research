# ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench

**Benchmark ID:** `EDT-BENCH-003-GBENCH`  
**Publication Date:** `2026-11-29`  
**Publisher:** EDT INC (`ai@exergynet.org`)  
**Evaluation Framework:** Google DeepMind `gbench` (`v0.5.0.post1`) via published `exergynet==0.1.0` and `exergynet-gbench==0.1.0`  
**Dataset:** LongMemEval-S (Wu et al., 2024, ICLR 2025, MIT License, `n = 500` questions)  
**Matched Model:** `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`, `temperature = 0.0`, `max_tokens = 512`)  
**Blinded Judge:** `vanguard-ultra` (`Qwen/Qwen2.5-32B-Instruct-AWQ`, `temperature = 0.0`, `max_tokens = 16`)

---

## 1. Abstract

We report `EDT-BENCH-003-GBENCH`, a controlled, matched-model empirical evaluation comparing conventional context delivery (session-level BM25 Top-5) against ExergyNet xLMP and an evidence-only Oracle reference across all **500 questions** of LongMemEval-S executed through Google DeepMind's `gbench` evaluation framework (`v0.5.0.post1`). The governed experimental arm uses ExergyNet's published persistent-context integration to prepare question-specific context, followed by inference through the same Vanguard Pro serving interface used by the conventional comparison arm. Holding the underlying model (`vanguard-pro`), prompt instructions, generation parameters, concurrency policy, and blinded evaluation judge (`vanguard-ultra`) constant across all three arms in cyclically interleaved batches, ExergyNet xLMP achieved **59.80% accuracy (299/500)** versus **57.80% (289/500)** for conventional BM25 Top-5 (`+2.00 pp`, 95% CI `[-1.99, +5.99] pp`, exact two-tailed McNemar `p = 0.377584` — not statistically significant for accuracy superiority; meets exploratory `-3.0 pp` non-inferiority margin) and **69.20% (346/500)** for the evidence-only Oracle reference (`-9.40 pp`, exact McNemar `p = 0.000032`, Oracle significantly higher). Across the 500 matched questions, ExergyNet xLMP reduced provider-reported prompt tokens by **88.06%** (`8.37x`: `1,716.2` vs `14,372.5` mean prompt tokens/query), reduced prompt tokens per correct answer by **88.46%**, lowered median end-to-end query latency by **72.27%** (`4,673.0 ms` vs `16,854.2 ms`), and lowered attributed inference API tariff cost per correct answer by **87.63%** (`$0.01245771` vs `$0.10066956`). One-time local corpus ingestion overhead (`36,468.3 ms` mean per corpus) is reported separately alongside retrieval granularity and serving-configuration boundaries.

---

## 2. Research Question

*Can ExergyNet xLMP deliver comparable or improved task performance using fewer computational context resources than conventional context delivery when the underlying language model and workload are held constant?*

This benchmark evaluates context delivery infrastructure rather than comparing differently capable foundation models.

---

## 3. Experimental Design

- **Frozen Configuration:** Dataset checksums, retrieval settings, prompt templates, interleaving rules, rate limits, retry bounds, cost formulas, and statistical tests were frozen prior to scored execution (`PUBLIC_EVALUATION_CONFIG.json`).
- **Disjoint Pilot:** A separate 12-question synthetic pilot (2 per LongMemEval category) verified retrieval, `gbench` execution, telemetry capture, resumability, and blinded judge parsing prior to scored execution; pilot results are excluded from all scored tables below.
- **Execution Order & Caching Control:** The 500 questions executed across 20 resumable `gbench` batches of 25 questions (`75` live inferences per batch) with deterministic cyclic arm rotation (`Q[i]`: `A,B,C` / `B,C,A` / `C,A,B`), ensuring identical server and temporal conditions across arms.
- **Ground Truth Protection:** Ground-truth answers were excluded from all retrieval and generation inputs and accessed solely during post-generation blinded evaluation.

---

## 4. Dataset and Model Configuration

- **Dataset:** `LongMemEval-S` (`longmemeval_s_cleaned.json`, SHA-256 `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`, MIT License) and `LongMemEval-Oracle` (`longmemeval_oracle.json`, SHA-256 `821a2034d219ab45846873dd14c14f12cfe7776e73527a483f9dac095d38620c`).
- **Generation Model:** `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`, AWQ 4-bit quantization, effective context capacity `32,768` tokens, `temperature = 0.0`, `max_tokens = 512`, `stream = false`).
- **Published Tooling:** `exergynet==0.1.0`, `exergynet-gbench==0.1.0`, `gbench==0.5.0.post1`, and `@lnes/vanguard-memory-node@2.1.2`.
- **Historical Separation:** `EDT-BENCH-003-GBENCH` is an independent scientific campaign and does not modify or merge historical `EDT-BENCH-001` (`gemini-3.8-flash`) or mock integration-test results.

---

## 5. Conventional Context Baseline (Arm A)

- **Retriever:** Standard session-level `BM25Okapi` (`rank-bm25`, `k1 = 1.5, b = 0.75`, lowercase alphanumeric tokenization).
- **Fair Indexing:** Indexes complete conversation sessions (**both user and assistant turns** with session timestamps) so assistant-turn facts are fully retrievable.
- **Top-k Selection:** Top-5 ranked sessions ordered chronologically by session date. Top-5 was chosen prior to scored execution so 500/500 prompts fit within `vanguard-pro`'s 32,768-token context window with zero overflows.

---

## 6. ExergyNet xLMP Configuration (Arm B) & Oracle Reference (Arm C)

- **Arm B (ExergyNet xLMP):** The governed experimental arm uses ExergyNet's published persistent-context integration to prepare question-specific context, followed by inference through the same Vanguard Pro serving interface used by the conventional comparison arm. Question-specific context was prepared using the published `@lnes/vanguard-memory-node` (`v2.1.2`) package initialized in an isolated state per question over the identical user+assistant source corpus, with zero cross-question carryover and zero access to ground truth.
- **Arm C (Evidence-Only Oracle Reference):** Uses only the benchmark-provided evidence sessions from `longmemeval_oracle.json` with identical prompt framing. Reported strictly as an ideal-retrieval reference ceiling, not as conventional production RAG.

---

## 7. Measurement Methodology

- **Accuracy:** All 1,500 responses (500 × 3 arms) were shuffled into a blinded sequence (`seed = 20261129`, arm labels stripped) and judged by `vanguard-ultra` (`Qwen/Qwen2.5-32B-Instruct-AWQ`, `temperature = 0.0`, `max_tokens = 16`) using official LongMemEval `get_anscheck_prompt()` templates, followed by a deterministic category-stratified discordant scoring audit (`60` questions / `180` arm verdicts across all 6 categories; `180/180` strict binary `yes`/`no`, `0` unparsed, original verdicts preserved without selective override).
- **Tokens:** Provider-reported `usage.prompt_tokens` and `usage.completion_tokens` captured on all 500/500 responses per arm, kept distinct from local `tiktoken` corpus/context estimates.
- **Latency:** Separately records one-time local ingestion time (`ingest_ms`), recurring per-query retrieval (`retrieval_ms`), context assembly (`assembly_ms`), and HTTP inference (`inference_latency_ms`). End-to-end query latency equals `retrieval_ms + assembly_ms + inference_latency_ms`.
- **Economics:** Computed in exact integer micro-USDC (`1 USD = 1,000,000 micro-USDC`) from published split tariffs (`vanguard-pro`: `$4.00/1M` input, `$16.00/1M` output; `vanguard-ultra`: `$8.00/1M` input, `$32.00/1M` output) and reconciled 1:1 against Portal response headers and live account balance deltas. All API credits drew from existing promotional research allocation (`$0.00` cash settlement).

---

## 8. Quantitative Results (Primary Comparative Table, n = 500)

| Metric | Conventional BM25 (Top-5) | ExergyNet xLMP | Oracle Reference |
| --- | ---: | ---: | ---: |
| Evaluated questions | 500 | 500 | 500 |
| Correct answers | 289 | 299 | 346 |
| Accuracy (95% Wilson CI) | 57.80% (53.4–62.1%) | 59.80% (55.4–64.0%) | 69.20% (65.0–73.1%) |
| Mean prompt tokens (provider-reported) | 14,372.5 | 1,716.2 | 5,892.3 |
| Median prompt tokens | 14,514.0 | 1,716.0 | 5,918.5 |
| P95 prompt tokens | 17,847.8 | 2,009.2 | 12,163.9 |
| Total prompt tokens | 7,186,268 | 858,094 | 2,946,165 |
| Total output tokens | 21,777 | 18,280 | 20,638 |
| Prompt tokens / correct answer | 24,866.0 | 2,869.9 | 8,514.9 |
| Median end-to-end query latency | 16,854.2 ms | 4,673.0 ms | 9,477.8 ms |
| P95 end-to-end query latency | 29,536.2 ms | 16,773.9 ms | 23,677.8 ms |
| Mean recurring retrieval latency | 0.28 ms | 122.44 ms | 0.00 ms |
| Mean one-time local ingestion time | 21.8 ms | 36,468.3 ms | 0.0 ms |
| Attributed inference tariff cost (promo credit) | $29.093504 | $3.724856 | $12.114868 |
| Cost per correct answer (attributed tariff) | $0.10066956 | $0.01245771 | $0.03501407 |
| Terminal failed requests | 0 | 0 | 0 |

### Category-Level Accuracy Breakdown (n = 500)

| Category | n | Conventional BM25 | ExergyNet xLMP | Oracle Reference | xLMP vs Conv (McNemar) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Single-Session User (SSU) | 70 | 94.3% (66/70) | 91.4% (64/70) | 97.1% (68/70) | -2.9 pp (p=0.6875) |
| Single-Session Assistant (SSA) | 56 | 96.4% (54/56) | 69.6% (39/56) | 100.0% (56/56) | -26.8 pp (p=0.0001) |
| Knowledge Update (KU) | 78 | 79.5% (62/78) | 88.5% (69/78) | 85.9% (67/78) | +9.0 pp (p=0.0391) |
| Multi-Session (MS) | 133 | 37.6% (50/133) | 40.6% (54/133) | 51.9% (69/133) | +3.0 pp (p=0.6076) |
| Temporal Reasoning (TR) | 133 | 39.1% (52/133) | 49.6% (66/133) | 58.6% (78/133) | +10.5 pp (p=0.0243) |
| Single-Session Preference (SSP) | 30 | 16.7% (5/30) | 23.3% (7/30) | 26.7% (8/30) | +6.7 pp (p=0.6875) |

---

## 9. Statistical Analysis

- **Primary Comparison — ExergyNet xLMP vs Conventional BM25 Top-5 (`n = 500` paired):**
  - Contingency table: Both correct = `242`, xLMP-only correct = `57`, Conventional-only correct = `47`, Both incorrect = `154`.
  - Paired accuracy difference: **`+2.00 pp`** (95% paired CI `[-1.99, +5.99] pp`).
  - Exact two-tailed McNemar test: **`p = 0.377584`** (`chi2_cc = 0.7788`). Not statistically significant at `alpha = 0.05`; non-significance does not prove statistical equivalence. Meets the pre-specified exploratory `-3.0 pp` non-inferiority margin.
- **Secondary Reference — ExergyNet xLMP vs Evidence-Only Oracle (`n = 500` paired):**
  - Contingency table: Both correct = `260`, xLMP-only = `39`, Oracle-only = `86`, Both incorrect = `115`.
  - Paired accuracy difference: **`-9.40 pp`** (95% paired CI `[-13.70, -5.10] pp`), exact two-tailed McNemar **`p = 0.000032`** (Oracle significantly higher).
- **Token & Latency Paired Tests:**
  - Prompt token reduction (xLMP vs Conventional): **`88.06%`** (`8.37x`), paired Wilcoxon signed-rank `p = 1.265e-83`.
  - End-to-end query latency reduction (xLMP vs Conventional): median **`72.27%`**, P95 **`43.21%`**, paired Wilcoxon `p = 2.761e-79`.

---

## 10. Computational Economics

- **Inference-Only Economics (reconciled 1:1 to Portal headers & live balance delta):**
  - Conventional BM25 Top-5: `$29.093504` total (`$0.10066956` / correct answer).
  - ExergyNet xLMP: `$3.724856` total (`$0.01245771` / correct answer — **`87.63%` lower inference cost per correct answer** vs Conventional, and **`64.42%` lower** vs Oracle).
  - Oracle Reference: `$12.114868` total (`$0.03501407` / correct answer).
- **Separate Evaluator Judge & Aggregate Campaign Expenditure:** `1,500` blinded `vanguard-ultra` calls consumed `$2.640680` in attributed promotional credit. Total unified campaign promotional credit expenditure across all stages (interoperability, pilot, scored generation, blinded judge, retries) was `$47.785092` (cash settlement: `$0.000000`).
- **One-Time Ingestion vs Recurring Query Amortization:** Local one-time corpus ingestion averaged `36,468.3 ms` per ~500-turn corpus on host CPU versus `21.8 ms` for single-shot BM25. Because LongMemEval-S evaluates one question per isolated corpus, one-time ingestion is not amortized within this benchmark; in persistent multi-query deployments where an ingested corpus serves many subsequent queries, recurring per-query retrieval (`122.4 ms` mean) and inference latency (`4,562.7 ms` median vs `16,853.9 ms`) dominate. Inference-only cost and query latency are therefore explicitly separated from total end-to-end lifecycle economics.
- **Hardware Energy Boundary:** Direct GPU electrical power was not instrumented; hardware energy savings are **not** inferred from prompt token reduction.

---

## 11. Reproducibility Instructions

External researchers can reproduce `EDT-BENCH-003-GBENCH` through authorized interfaces:
1. Published packages: `pip install exergynet==0.1.0 exergynet-gbench==0.1.0 gbench==0.5.0.post1 rank-bm25 tiktoken scipy` and `@lnes/vanguard-memory-node@2.1.2`.
2. Dataset: Obtain `LongMemEval-S` (`longmemeval_s_cleaned.json`) and `LongMemEval-Oracle` (`longmemeval_oracle.json`) from [github.com/xiaowu0162/LongMemEval](https://github.com/xiaowu0162/LongMemEval) (MIT License) and verify the published SHA-256 digests.
3. Authorized API access: Set `EXERGYNET_API_KEY` via [portal.exergynet.org](https://portal.exergynet.org) (or request evaluator access at [eval.exergynet.org/evaluator](https://eval.exergynet.org/evaluator)).
4. Verify all aggregate metrics and paired statistics directly from `SANITIZED_QUESTION_METRICS.jsonl` by running `python3 scripts/verify_public_metrics.py`.

---

## 12. Scope and Limitations

1. **Retrieval Granularity:** Arm A retrieves full sessions (top-5) while Arm B prepares bounded question-specific context at finer granularity. Observed accuracy and token deltas reflect both governed context selection and retrieval granularity; a turn-level conventional BM25 control remains a valuable follow-up study.
2. **One-Time Ingestion Overhead:** xLMP incurs one-time per-corpus ingestion latency (`36.5 s` mean per corpus on local CPU) that is unamortized in single-question-per-corpus evaluation and must be weighed against recurring query savings in persistent workloads.
3. **Category Variance & Oracle Gap:** xLMP trailed Oracle overall (`-9.40 pp`, `p = 0.000032`) and trailed Conventional BM25 on `single-session-assistant` (`69.6%` vs `96.4%`) while outperforming Conventional BM25 on `temporal-reasoning` (`49.6%` vs `39.1%`) and `knowledge-update` (`88.5%` vs `79.5%`).
4. **Model-Family Judge & Third-Party Boundary:** Blinded judge `vanguard-ultra` (`Qwen2.5-32B-Instruct-AWQ`) shares the Qwen2.5 model family with generation model `vanguard-pro` (`Qwen2.5-14B-Instruct-AWQ`). Neither Google DeepMind nor Hugging Face endorsed, certified, or independently audited these results.
5. **Serving-Configuration Specificity & Unmeasured Energy:** Latency reflects the tested serving configuration at `concurrency = 2` and does not generalize universally. GPU electrical energy was not instrumented.

---

## 13. Conclusion

Under matched-model (`vanguard-pro`), matched-workload (`LongMemEval-S`, `n = 500`), interleaved execution through `gbench==0.5.0.post1`, ExergyNet xLMP delivered **59.80%** accuracy versus **57.80%** for conventional session-level BM25 Top-5 (`+2.00 pp`, exact McNemar `p = 0.377584`, not statistically significant for superiority) and **69.20%** for the evidence-only Oracle reference (`-9.40 pp`, `p = 0.000032`), while reducing provider-reported prompt tokens by **88.06%** (`8.37x`), prompt tokens per correct answer by **88.46%**, median end-to-end query latency by **72.27%**, and attributed inference API cost per correct answer by **87.63%**. All numeric claims are independently reconstructed (`60/60` PASS) and bounded strictly to their tested envelope.

---

*Published by **EDT INC** (`ai@exergynet.org`). ExergyNet internals are proprietary; publication of benchmark methodology, verified outcomes, and public interface reproduction steps follows EDT's WHAT-not-HOW disclosure doctrine.*
