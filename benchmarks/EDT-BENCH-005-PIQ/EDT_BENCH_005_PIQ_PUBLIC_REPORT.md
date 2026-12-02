# ExergyNet Persistent Intelligence: Competitive Memory Architecture Evaluation and EPIES-001 Candidate Standard

**Campaign Identifier:** `EDT-BENCH-005-PIQ` (Qualification Layer: `QUALIFICATION-003`)  
**Evaluation Standard:** `EPIES-001-v1.1-RC1` (Hardened Release Candidate)  
**Published By:** EDT INC (`ai@exergynet.org`)  
**Release Date:** `2026-12-02`  
**Disclosure Doctrine:** `WHAT-not-HOW`  
**Zenodo DOI:** [`10.5281/zenodo.24763046`](https://doi.org/10.5281/zenodo.24763046) (Concept DOI: `10.5281/zenodo.24763045`; historical lineage preserved at `10.5281/zenodo.24544305`, `10.5281/zenodo.24685204`, `10.5281/zenodo.24021817`, `10.5281/zenodo.24728558`)

---

## Executive Summary

This publication reports the controlled, matched-model competitive evaluation of ExergyNet's persistent-context architecture (`xLMP RC v2`) alongside conventional retrieval baselines and open-source persistent memory architectures on LongMemEval-S (`n = 500`, Wu et al., 2024; MIT License) and auxiliary domains (`LoCoMo`, `BEAM 100K`, `LongMemEval-V2`), together with the hardened `EPIES-001-v1.1-RC1` candidate evaluation standard and open validator (`20/20` qualification tests PASS).

Every metric below is independently reconstructed from per-question evidence JSONL artifacts (`BENCHMARK_METRIC_RECONSTRUCTION.json`, `COMPETITOR_PAIRED_STATISTICS.json`, `COMPARATIVE_COST_RECONCILIATION.json`), uses symmetrical lifecycle cost accounting separating initial ingestion API spend from marginal query spend and metered local compute/RAM/SSD, and discloses unfavorable findings and non-inferiority boundaries alongside favorable results.

---

## 1. Full Competitive Accuracy Evaluation (LongMemEval-S, n = 500, Matched Answering Model)

All full-dataset competitive architectures below were evaluated on the identical 500-question `longmemeval_s_cleaned.json` benchmark (`SHA-256: d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`) under the matched answering configuration (`gemini-3.5-flash-lite` via Google AI Studio OpenAI-compatible API `https://generativelanguage.googleapis.com/v1beta/openai`, `temperature=0.0`, `max_tokens=512`, judged by `gemini-3.5-flash-lite` at `temperature=0.0`):

| Architecture | Implementation Class | N | Correct | Accuracy | 95% Wilson CI | Failures | Mean Prompt Tok | Median E2E Latency |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| **ExergyNet xLMP RC v2** (`vmn-rc-v2.2.0-governed`) | Local Release Candidate | 500 | **339** | **67.80%** | [63.59%, 71.74%] | 0 (1 empty row in recon) | **2,673.3** | **678.1 ms** |
| **EverMemOS OSS** (`806ad055`) | Open-Source Self-Hosted | 500 | 306 | 61.20% | [56.87%, 65.36%] | 0 | 3,267.6 | 791.6 ms |
| **Hindsight OSS** (`v1.3.0 + pg0`)<sup>1</sup> | Open-Source Self-Hosted | 500 | 274 | 54.80% | [50.43%, 59.10%] | **18 (3.60%)** | 4,310.4 | 1,828.8 ms |
| *BM25 Okapi Top-5* (Phase 1 matched ref) | Local Reference Baseline | 500 | 334 | 66.80% | [62.57%, 70.78%] | 0 | 14,782.5 | — |
| *Dense RAG BGE-small + FAISS* (Phase 1 ref) | Local Reference Baseline | 500 | 309 | 61.80% | [57.47%, 65.95%] | 0 | 13,468.8 | — |
| *Evidence Oracle* (Diagnostic Upper Bound) | Diagnostic Reference | 500 | 369 | 73.80% | [69.78%, 77.45%] | 0 | 6,041.4 | — |

### Independently Reconstructed Paired Statistical Analysis (`n = 500`, `10,000` Bootstrap Resamples, Seed `20261202`, Holm-Bonferroni)

| Paired Comparison | N | Diff (pp) | Paired Bootstrap 95% CI | Contingency (`both/A/B/neither`) | Exact McNemar `p` | Holm-Adjusted `p` | Non-Inferior at `-3.0 pp`? |
| --- | ---: | ---: | --- | --- | ---: | ---: | --- |
| **ExergyNet xLMP RC v2 vs EverMemOS OSS** | **500** | **+6.60 pp** | **[+2.00, +11.20] pp** | `252 / 87 / 54 / 107` | **0.00683** | **0.04781** | **Yes** |
| **ExergyNet xLMP RC v2 vs Hindsight OSS** | **500** | **+13.00 pp** | **[+7.80, +18.00] pp** | `220 / 119 / 54 / 107` | **0.000001** | **0.000009** | **Yes** |
| ExergyNet xLMP RC v2 vs Dense RAG (BGE) | 500 | +6.00 pp | [+1.20, +10.80] pp | `250 / 89 / 59 / 102` | 0.016841 | 0.084205 | Yes |
| ExergyNet xLMP RC v2 vs BM25 Top-5 (`3.5-flash-lite`) | 500 | +1.00 pp | [-3.20, +5.20] pp | `279 / 60 / 55 / 106` | 0.709323 | 1.000000 | **No** (CI lower bound -3.20 pp) |
| ExergyNet xLMP RC v2 vs Evidence Oracle (`3.5-flash-lite`) | 500 | -6.00 pp | [-10.20, -1.80] pp | `296 / 43 / 73 / 88` | 0.006832 | 0.047810 | **No** (Oracle significantly higher) |

### Explicit Open-Source vs Hosted Commercial Distinction & Failure Disclosures

1. **Open-Source Self-Hosted vs Hosted Commercial SaaS:** All competitor results in this study evaluate **open-source self-hosted library configurations** configured to use Google AI Studio models for matched evaluation. They do **not** represent hosted commercial SaaS offerings (8 hosted commercial platforms were tracked separately as `BLOCKED_ACCESS_CREDENTIAL` because no authorized commercial credentials were provisioned).
2. **<sup>1</sup>Hindsight OSS Failure & Retry Accounting:** During the 500-question Hindsight OSS run (`hindsight-all-slim==1.3.0` + `pg0`, `gemini-3.5-flash-lite` + `google/gemini-embedding-001`), **91 questions** initially failed ingestion/timeout (`HINDSIGHT_ERR: timed out` / transport errors). Following bounded retry recovery, **73** recovered and **18/500 (3.60%) remained terminal failures**. All 18 final failures remain in the 500-question denominator and are scored as incorrect (`274/500 = 54.80%`). Phase 1's earlier 6 OpenAI `429` quota failures on the 20-question smoke test are preserved separately in the historical archive.
3. **Bounded Subset Evaluations (NOT Full 500-Question Runs):** Due to high LLM-driven ingestion costs and latency, three additional open-source libraries were evaluated on bounded subsets using their actual evaluated sample sizes and are reported strictly separately from `n = 500` runs:

| Open-Source Architecture (Bounded Subset) | Actual N | Correct | Accuracy (95% Wilson CI) | Paired ExergyNet (`n=N`) | Paired Diff (95% CI) | Exact McNemar `p` | Holm `p` |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| **MemOS OSS** (`MemoryOS==2.0.33 + Qdrant`) | **100** | 62 | 62.00% [52.30%, 70.81%] | 63/100 (63.00%) | +1.00 pp [-10.0, +11.0] pp | 1.000000 | 1.000000 |
| **Mem0 OSS** (`mem0ai==2.2.1 + Qdrant`) | **100** | 55 | 55.00% [45.33%, 64.30%] | 63/100 (63.00%) | +8.00 pp [-2.0, +18.0] pp | 0.184933 | 0.554799 |
| **Graphiti OSS** (`graphiti-core==0.32.1 + FalkorDB`) | **50** | 17 | 34.00% [22.68%, 47.60%] | 32/50 (64.00%) | +30.00 pp [+14.0, +46.0] pp | 0.001490 | 0.011920 |

---

## 2. Frontier Model Evaluation (LongMemEval-S, n = 500)

ExergyNet `xLMP RC v2` was evaluated across three Google AI Studio answering models via `https://generativelanguage.googleapis.com/v1beta/openai` (`temperature=0.0`, `max_tokens=512`, judged by `gemini-3.5-flash-lite`):

| Configuration | Requested Provider Model ID | N | Correct | Accuracy | 95% Wilson CI | Mean Prompt Tok | Median Latency | Gen Cost | Lifecycle Cost / Correct |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| **ExergyNet xLMP RC v2** | `gemini-4-argon` | 500 | **404** | **80.80%** | [77.12%, 84.01%] | 2,697.4 | 6,351.7 ms | $6.1572 | $0.015369 |
| **ExergyNet xLMP RC v2** | `gemini-3.8-flash` | 500 | **394** | **78.80%** | [75.01%, 82.15%] | 2,673.3 | 4,520.0 ms | $1.0868 | $0.002879 |
| **ExergyNet xLMP RC v2** | `gemini-3.5-flash-lite` | 500 | **339** | **67.80%** | [63.59%, 71.74%] | 2,673.3 | 678.1 ms | $0.4504 | $0.001466 |
| *BM25 Top-5* (matched control) | `gemini-3.8-flash` | 500 | 403 | 80.60% | [76.92%, 83.82%] | 14,782.5 | 4,368.7 ms | $5.6078 | $0.014028 |
| *Evidence Oracle* (diagnostic) | `gemini-3.8-flash` | 500 | 444 | 88.80% | [85.74%, 91.27%] | 6,041.4 | 4,230.9 ms | $2.3324 | $0.005356 |

**Model Identifier & Revision Observability Disclosure:** The identifiers `gemini-4-argon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite`, and `gemini-embedding-001` are the exact literal model strings transmitted to the Google AI Studio OpenAI-compatible API endpoint (`https://generativelanguage.googleapis.com/v1beta/openai`) on 2026-12-01/02. Because that endpoint does not return immutable model-checkpoint digest headers, exact server-side weight revisions are reported as `null` with explicit observability boundaries. Historical ExergyNet Portal model aliases are resolved explicitly wherever referenced (`vanguard-pro` = `Qwen/Qwen2.5-14B-Instruct-AWQ` rev `539535859b13`; `vanguard-ultra` = `Qwen/Qwen2.5-32B-Instruct-AWQ` rev `5c7cb76a268f`).

### Category-Specific Accuracy Breakdown (LongMemEval-S, n = 500)

| Category | N | xLMP (`3.5-flash-lite`) | xLMP (`3.8-flash`) | BM25 (`3.8-flash`) | Oracle (`3.8-flash`) | xLMP (`4-argon`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `single-session-assistant` | 56 | 94.64% (53) | 98.21% (55) | 98.21% (55) | 96.43% (54) | 96.43% (54) |
| `single-session-user` | 70 | 87.14% (61) | 92.86% (65) | 95.71% (67) | 95.71% (67) | 97.14% (68) |
| `knowledge-update` | 78 | 84.62% (66) | 89.74% (70) | 93.59% (73) | 94.87% (74) | 93.59% (73) |
| `temporal-reasoning` | 133 | 66.92% (89) | 80.45% (107) | 81.95% (109) | 92.48% (123) | 78.95% (105) |
| `multi-session` | 133 | 48.12% (64) | 60.15% (80) | 65.41% (87) | 87.97% (117) | 60.90% (81) |
| `single-session-preference` | 30 | 20.00% (6) | 56.67% (17) | 40.00% (12) | 30.00% (9) | 76.67% (23) |

---

## 3. Computational Productivity & Non-Inferiority Disclosure (Matched `gemini-3.8-flash`, n = 500)

Under identical answering model `gemini-3.8-flash` (`$0.75/1M` input, `$3.75/1M` output) across all 500 LongMemEval-S questions:

- **Mean Prompt Tokens:** ExergyNet `2,673.3` vs BM25 Top-5 `14,782.5` (**81.92% prompt token reduction**; `5.53x` compression).
- **Generation Cost per Correct Answer:** ExergyNet `$0.002758` (`$1.086779 / 394`) vs BM25 Top-5 `$0.013915` (`$5.607832 / 403`) (**80.18% reduction**).
- **Correct Answers per Generation Dollar:** ExergyNet `362.54` vs BM25 Top-5 `71.86` (**5.05x higher**).
- **Fully Declared Lifecycle Cost per Correct Answer (incl. Judge + Metered Local CPU/RAM/SSD):** ExergyNet `$0.002879` vs BM25 Top-5 `$0.014028` (**79.48% reduction**, `4.87x` higher).
- **Observed Accuracy Difference & Non-Inferiority Disclosure:** ExergyNet achieved `78.80%` (`394/500`) vs BM25 Top-5 `80.60%` (`403/500`), an observed difference of **−1.80 percentage points** (paired bootstrap 95% CI **`[−5.00, +1.40]` pp**, exact McNemar `p = 0.328432`). Because the lower confidence bound (`−5.00 pp`) crosses the predefined `−3.00 pp` margin, **accuracy non-inferiority at −3.00 pp was NOT statistically established**.

---

## 4. Symmetrical Economic Accounting (All 8 Cost Components Separated)

No generation-only figure is ever compared under the same column heading as an ingestion-inclusive competitor total. Local CPU (`$0.04/vCPU-hr`), RAM (`$0.005/GiB-hr`), and SSD (`$0.10/GB-month`) are explicitly metered for every architecture.

| Architecture & Model | N | Correct | Ingest API ($) | Gen ($) | Judge ($) | Metered Local ($) | Marginal Total ($) | Lifecycle Total ($) | Marginal / Correct ($) | Lifecycle / Correct ($) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ExergyNet xLMP RC v2 (`gemini-3.5-flash-lite`) | 500 | 339 | $0.0000 | $0.4504 | $0.0296 | $0.0171 | $0.4800 | $0.4971 | $0.001416 | $0.001466 |
| ExergyNet xLMP RC v2 (`gemini-3.8-flash`) | 500 | 394 | $0.0000 | $1.0868 | $0.0304 | $0.0171 | $1.1172 | $1.1343 | $0.002835 | $0.002879 |
| Evidence Oracle (`gemini-3.8-flash`) | 500 | 444 | $0.0000 | $2.3324 | $0.0290 | $0.0166 | $2.3614 | $2.3780 | $0.005319 | $0.005356 |
| BM25 Top-5 (`gemini-3.8-flash`) | 500 | 403 | $0.0000 | $5.6078 | $0.0288 | $0.0166 | $5.6367 | $5.6533 | $0.013987 | $0.014028 |
| ExergyNet xLMP RC v2 (`gemini-4-argon`) | 500 | 404 | $0.0000 | $6.1572 | $0.0345 | $0.0171 | $6.1918 | $6.2089 | $0.015326 | $0.015369 |
| EverMemOS OSS (`gemini-3.5-flash-lite`) | 500 | 306 | $43.4720 | $0.5303 | $0.0285 | $0.6193 | $0.5588 | $44.6501 | $0.001826 | $0.145916 |
| Hindsight OSS (`gemini-3.5-flash-lite`)<sup>*</sup> | 500 | 274 | $51.2266 | $0.6833 | $0.0269 | $0.9492 | $0.7102 | $52.8860 | $0.002592 | $0.193015 |
| MemOS OSS (`gemini-3.5-flash-lite`, n=100) | 100 | 62 | $11.6524 | $0.0409 | $0.0057 | $0.0709 | $0.0466 | $11.7700 | $0.000752 | $0.189838 |
| Mem0 OSS (`gemini-3.5-flash-lite`, n=100) | 100 | 55 | $19.0182 | $0.0436 | $0.0059 | $0.2789 | $0.0495 | $19.3466 | $0.000900 | $0.351756 |
| Graphiti OSS (`gemini-3.5-flash-lite`, n=50) | 50 | 17 | $26.2298 | $0.0117 | $0.0027 | $0.0988 | $0.0144 | $26.3431 | $0.000846 | $1.549591 |

<sup>*</sup>Hindsight ingestion API spend is `ESTIMATED_FROM_TOKENS` based on metered input/output character volume and embedding volume; all other OSS arms use `MEASURED_PROVIDER_USAGE`.

---

## 5. Resource-Constrained Performance Curves (Track C: Evidence-Token Budget vs Total Prompt Tokens)

**Critical Measurement Boundary:** Track C budgets (`512`, `1,024`, `2,048`, `4,096`, `8,192`, `16,384` tokens via `cl100k_base`) constrained **evidence-context tokens only**, NOT total provider prompt tokens. Because system instructions and question text add ~85–130 tokens, the `512`-evidence-token configuration averaged **`595.1` total provider prompt tokens** (`max 636`). It is reported strictly as a **512-evidence-token budget result**, never as a hard 512-total-prompt-token limit.

### Matched `n = 60` Local Comparison (Evidence-Token Budgeted)

| Architecture (`n = 60`, matched QIDs) | @512 Evid (Mean Total PT) | @1024 Evid (Total PT) | @2048 Evid (Total PT) | @4096 Evid (Total PT) | @8192 Evid (Total PT) | @16384 Evid (Total PT) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **xLMP RC v2 Rank-Compact** | **48.33%** (595.1 PT) | **53.33%** (1,143.6 PT) | **55.00%** (2,098.4 PT) | **56.67%** (2,419.6 PT) | **60.00%** (2,419.6 PT) | 53.33% (2,419.6 PT) |
| BM25 Okapi Budgeted | 28.33% (639.5 PT) | 36.67% (1,165.7 PT) | 38.33% (2,229.8 PT) | 45.00% (4,359.4 PT) | 50.00% (8,615.0 PT) | **60.00%** (17,105.0 PT) |
| Dense RAG Budgeted | 25.00% (640.3 PT) | 31.67% (1,166.9 PT) | 33.33% (2,227.6 PT) | 40.00% (4,358.5 PT) | 43.33% (8,608.5 PT) | 48.33% (17,090.6 PT) |
| *xLMP Phase 1 Legacy (verbose chronological)* | 13.33% (638.0 PT) | 40.00% (1,164.0 PT) | 53.33% (1,923.6 PT) | 53.33% (2,163.8 PT) | 56.67% (2,243.4 PT) | 53.33% (2,243.4 PT) |

### Matched Bounded OSS Subsets (`n = 20` and `n = 14`, Evidence-Token Budgeted)

| Architecture (Matched Subset) | N | @512 Evid | @1024 Evid | @2048 Evid | @4096 Evid | @8192 Evid | @16384 Evid |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mem0 OSS (`v2.2.1`) | 20 | 70.00% (604 PT) | 75.00% (1,092 PT) | 80.00% (1,102 PT) | 75.00% (1,102 PT) | 75.00% (1,102 PT) | 75.00% (1,102 PT) |
| MemOS OSS (`v2.0.33`) | 20 | 60.00% (556 PT) | 65.00% (1,068 PT) | 65.00% (1,149 PT) | 65.00% (1,149 PT) | 65.00% (1,149 PT) | 65.00% (1,149 PT) |
| EverMemOS OSS (`806ad055`) | 20 | 25.00% (558 PT) | 35.00% (1,100 PT) | 35.00% (2,183 PT) | 60.00% (3,160 PT) | 65.00% (3,160 PT) | 65.00% (3,160 PT) |
| Hindsight OSS (`v1.3.0`, valid subset) | 14 | 64.29% (535 PT) | 64.29% (1,056 PT) | 71.43% (2,096 PT) | 64.29% (4,104 PT) | 78.57% (4,481 PT) | 78.57% (4,481 PT) |

*Note: Only matched question IDs are directly compared; `n = 20` and `n = 14` OSS Track C runs are bounded diagnostic subsets and are not compared directly against `n = 60` totals.*

---

## 6. Persistent Intelligence Scaling & Lifecycle Separation (Track D / Track E)

Four distinct qualification classes are explicitly separated and must never be conflated:

1. **Class 1 — Synthetic Compact-Index Retrieval (`2.62M` → `104.86M` estimated tokens, `bytes // 4`):**
   - `2.62M` est. tokens (`10.49 MB`, `50,796` records): ingest `505.1 ms`, retrieval P50 `0.423 ms` (P95 `0.551 ms`), peak RSS `114.12 MB`, `100/100` synthetic needle recall.
   - `26.21M` est. tokens (`104.86 MB`, `503,344` records): ingest `4,918.3 ms`, retrieval P50 `0.428 ms` (P95 `0.529 ms`), peak RSS `832.41 MB`, `100/100` synthetic needle recall.
   - `104.86M` est. tokens (`419.43 MB`, `2,000,702` records on a `15 GiB` CPU host): ingest `22,715.5 ms`, retrieval P50 `0.476 ms` (P95 `0.610 ms`, P99 `1.082 ms`), peak RSS `3,461.52 MB` (`3.38 GiB`), `100/100` synthetic needle recall, `85.0` mean context tokens.
   - *Boundary:* Synthetic needle retrieval accuracy demonstrates bounded index recall latency and memory footprint; it must **not** be conflated with general reasoning or conversational intelligence accuracy.
2. **Class 2 — Production VMN Conversational Retrieval (`100K` → `10M` actual tokens):** Measured separately using real multi-turn conversational corpora (`100K`–`10M` tokens).
3. **Class 3 — Persistent-Memory Lifecycle Qualification:** Cold restart `1,030.51 ms`, mutation/delete & re-index `16,296.7 ms` (`post_restart_delete_update_ok = true`), retrieval P50 `259.48 ms`, disk `78.25 MB`; model substitution (`gemini-3.5-flash-lite` → `gemini-3.8-flash`) executed without re-ingestion; `1:1` through `1:1000` write-to-query amortization curves are explicitly tagged `MODELED_ESTIMATE`.
4. **Class 4 — Synthetic 100M End-to-End Answer Generation:** Using `gemini-3.5-flash-lite` over the `104.86M`-estimated-token compact index (`3,446.34 MB` peak RSS): `99/100` (`99.0%`, `151.0` mean prompt tokens, `1.245 ms` retrieval P50, `583.8 ms` E2E P50) and `30/30` (`100.0%` across all corpus depths).

---

## 7. Additional Domains & Unfavorable Results Disclosure

Unfavorable and mixed results on secondary multi-turn domains (`gemini-3.5-flash-lite`, bounded evaluation cohorts) are published transparently:

| Domain Cohort | N | ExergyNet xLMP RC v2 | BM25 Okapi Top-5 | Dense RAG (BGE-small) |
| --- | ---: | ---: | ---: | ---: |
| **LoCoMo** (`locomo10.json` cohort) | 60 | 45.00% (27/60; 1,962.7 PT) | **51.67%** (31/60; 4,355.4 PT) | 43.33% (26/60; 4,010.8 PT) |
| **BEAM 100K** (`beam_100k.json` cohort) | 40 | **60.00%** (24/40; 3,211.1 PT) | 37.50% (15/40; 11,059.6 PT) | 40.00% (16/40; 11,110.4 PT) |
| **LongMemEval-V2** (cohort) | 50 | 18.00% (9/50; 3,620.8 PT) | 16.00% (8/50; 11,577.3 PT) | **20.00%** (10/50; 11,499.9 PT) |

Notice that on `LoCoMo` (`n = 60`), BM25 outperformed ExergyNet by `+6.67 pp` (while using `2.22x` more prompt tokens), and on `LongMemEval-V2` (`n = 50`), all three systems scored `16%–20%` with Dense RAG ahead by `+2.00 pp`.

---

## 8. Scientific Integrity & Explicit Non-Claims

This publication strictly limits all claims to directly measured evidence:

- **No unrestricted industry-wide accuracy leadership is claimed.**
- **No universal superiority over hosted commercial memory platforms is claimed** (hosted commercial SaaS platforms were not evaluated).
- **No physical energy savings in joules are claimed** (`ENERGY_NOT_OBSERVABLE` on evaluation hosts without RAPL/NVML counters).
- **No `E4: INDEPENDENTLY_REPRODUCED` certification is claimed** (external third-party reproductions have not yet been executed; the open `EPIES-001-v1.1-RC1` validator and submission workflow are published specifically to enable independent verification and competing architecture submissions).
- **No industry-wide adoption of `EPIES-001-v1.1-RC1` is claimed** prior to external adoption.
- **No proprietary xLMP internals or undisclosed architectural ceilings are disclosed or extrapolated.**

---

## 9. Research Lineage & Independent Verification

- **ExergyNet V5 White Paper:** DOI `10.5281/zenodo.24021817` (preserved independently)
- **EDT-BENCH-001:** DOI `10.5281/zenodo.24544305` (preserved independently)
- **EDT-BENCH-003-GBENCH:** DOI `10.5281/zenodo.24685204` (preserved independently)
- **CDCP-2026 Preprint:** DOI `10.5281/zenodo.24728558` (preserved independently)
- **Open Validator & Standard (`EPIES-001-v1.1-RC1`):** `https://github.com/ezumba/exergynet-research/tree/main/standards/EPIES-001`
- **Installable Developer Distribution:** `pip install exergynet-gbench==0.2.1` (`exergynet-epies verify ...`)
- **Hugging Face Dataset & Explorer:** `https://huggingface.co/datasets/exergynet/ExergyNet-EPIES-001-EDT-BENCH-005-PIQ` and `https://huggingface.co/spaces/exergynet/ExergyNet-Evidence-Explorer`
