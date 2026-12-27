# ExergyNet Research

Official ExergyNet research publications, computational efficiency evaluations, benchmark results and approved reproducibility materials. Published by EDT INC.

---

## Canonical Scientific Integrity Requalification & Supersession Register (2026-12-08)

All four affected benchmark campaigns completed live corrective execution, cross-model blinded rubric scoring, independent claim-to-evidence verification (`ses_da8301717ffeJ3kpnfeLYplMSm`), and fail-closed `PUB-GATE-01..08` qualification (`exergynet-epies pub-gate`, `8/8 PASS`). Historical records remain preserved unmodified in git/Zenodo history and are explicitly designated `SUPERSEDED`:

| Campaign | Canonical Requalified Result | Canonical Zenodo DOI | Superseded Historical Record(s) | Report |
|---|---|---|---|---|
| **EDT-BENCH-009-R3 (Amazon Ergo, GEN0)** | Disjoint Held-Out `30Q`: Native `83.33% ($4.5554)` vs Canonical `VMN@2.1.2` `73.33% ($0.1920)`, **-96.81%** tokens, **-95.79%** spend, **20.88x** $/correct (`p=0.4531` exact / `0.5078` asymp.; **GEN0, not GEN1**) | [10.5281/zenodo.24988960](https://doi.org/10.5281/zenodo.24988960) | `24944380` (Pilot v1 900c slice), R2 100Q | [Closure Report](publications/ERGO-COMPARATIVE-009-2026/requalification_004/EDT_BENCH_009_CONSOLIDATED_SUPERSESSION_AND_CLOSURE.md) |
| **EDT-BENCH-005-PIQ (Canonical VMN@2.1.2, 500Q)** | `gemini-3.8-flash`: Canonical `VMN@2.1.2` `79.00% ($1.5121)` vs Matched BM25 `83.40% ($5.6854)` (`-74.81%` tok, `3.56x` $/ok, `p=0.0214`); `3.5-flash-lite`: `73.20%` vs `72.20%` (`+1.00 pp` parity, `3.76x` $/ok) | [10.5281/zenodo.24988963](https://doi.org/10.5281/zenodo.24988963) | `24763046` (`xLMP RC v2` candidate adapter) | [Requal Report](standards/EPIES-001/requalification_004/EDT_BENCH_005_CANONICAL_VMN_REQUALIFICATION_REPORT.md) |
| **EDT-BENCH-007 (Matched Turn-Level & Blinded Rescore)** | MIT `IND_03 (N=105)`: Canonical `VMN@2.1.2` `60.00%` vs Matched Turn-BM25 `61.90%` (`p=0.8238` NS, `-50.23%` tok); SemCache unstr. `20/20 -> 4/20 (20.0%)`; `IND_04` LoCoMo (`32.0%` vs `32.0%`) segregated `CC BY-NC 4.0` | [10.5281/zenodo.24988970](https://doi.org/10.5281/zenodo.24988970) | `24901528` (vacuous `len>=12` & 900c BM25) | [Requal Report](publications/GEN1-COMPETITIVE-2026/requalification_004/EDT_BENCH_007_CANONICAL_REQUALIFICATION_REPORT.md) |
| **EDT-BENCH-013 (Authenticated Production GEN1)** | `11` live uncached multi-drone `RescueEnv` episodes (`1,257` decisions, `1,049` `Gen1ObservationReceipt`s): `90.74%` (`N=8`), `80.56%/84.72%` (`N=32`), `0%` fake open-ended elision, `49` fail-closed `LNES-22` revocations | [10.5281/zenodo.24988978](https://doi.org/10.5281/zenodo.24988978) | `24961177`, `24976448`, `24979957` (local `CognitionWAL`) | [Requal Report](publications/NATURESWARM-SCALING-QUALIFICATION-013-R3-2026/requalification_004/EDT_BENCH_013_PRODUCTION_GEN1_REQUALIFICATION_REPORT.md) |

---

## Historical & Foundational Research Papers
### GEN1 Industrial Computational Productivity & Physical Energy (2026-12-27)

- **EDT-BENCH-007-PCQ-GEN1 (`10.5281/zenodo.25673317`):** Computational Productivity Beyond Model Scaling: An Empirical Evaluation of Persistent Computational Reuse, Lifecycle Amortization and Physical Energy Reduction in ExergyNet GEN1 -- `99.861%` CORE R2 (`7,332.13` outcomes/USD, `20.2940x` Conv), `N=2` Bedrock crossover (`GPT-OSS 20B`), `-92.10%` pure-prose mature cost, `-65.83%` T4 GPU-board energy (`62.1946 J/item` lifecycle). [PDF](publications/GEN1-INDUSTRIAL-PRODUCTIVITY-2026/GEN1_INDUSTRIAL_COMPUTATIONAL_PRODUCTIVITY.pdf) · [Package](publications/GEN1-INDUSTRIAL-PRODUCTIVITY-2026/README.md) · [Web](https://exergynet.org/benchmarks/edt-bench-007-pcq-gen1/) · [HF](https://huggingface.co/datasets/exergynet/ExergyNet-GEN1-Industrial-Productivity)


### BILI Billion-Token Cross-Architecture Study (2026-12-23)

- **EDT-BILI-EXTERNAL-002 (`10.5281/zenodo.25440872`):** The Law of Cognitive Exergy: Bounded-Context Intelligence Across a Billion-Token Information Domain and Five Accelerator Configurations -- `1.073B` BPE domain, `1.024x` `K_staged`, `996/1,000` (`0.9960`) A10G holdout (`925.21` PT), `60/60` matched holdout across NVIDIA T4/A10G/L40S (`Q8_0`) & Google Cloud TPU v5e/v6e (`BF16_XLA`, `39.51 ms` on v6e). [PDF](publications/BILI-1B-2026/EDT_BILI_EXTERNAL_POSITION_PAPER_V2.pdf) · [Brief](publications/BILI-1B-2026/EDT_BILI_RESEARCH_BRIEF_V2.pdf) · [Web](https://exergynet.org/research/bili/) · [HF](https://huggingface.co/datasets/exergynet/ExergyNet-BILI-1B-Cross-Architecture)

---

### GEN1 Scientific Research Portfolio & EPIES-001 Track F (2026-12-06)

Four pre-registered GEN1 manuscripts and sanitized supporting bundles published under strict `WHAT-not-HOW` boundaries (USPTO Prov. 64/213,152), preserving all negative gates (`PCQ R1` and `ACQ-003 3B`) and physical telemetry boundaries (`ENERGY_NOT_OBSERVABLE` in PCQ; `ACQ-L1` GPU-board NVML only in ACQ; `ACQ-L2` CPU RAPL/BMC/PDU `UNAVAILABLE_CLOUD_VM`):

| Package | Scope | Key Result & Preserved Boundary | Permanent DOI | Links |
|---|---|---|---|---|
| **EDT-BENCH-009 (Amazon Ergo 1.0)** | LongMemEval-S (30Q) + SkillLearnBench + SWE + Lifecycle (12Q) | **-97.17%** LME tok (`3.16x` $/correct, `-20.0 pp` acc preserved); **-71.9%** SLB T2 tok; **230.5x** lifecycle speedup (`-91.7%` calls) | [10.5281/zenodo.24944380](https://doi.org/10.5281/zenodo.24944380) | [Report](publications/ERGO-COMPARATIVE-009-2026/README.md) · [HF](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-009-ERGO) · [ExergyNet](https://exergynet.org/research-edt-bench-009-ergo.html) |
| **EDT-BENCH-007-PCQ** | R1 (2,880) + R2 (5,760), 14B-AWQ | **99.86%** Unseen (`+12.92 pp`, CI `[+4.56, +21.43]`), `4,306/4,306` Ed25519; R1 failure `[-2.78, +9.96] pp` preserved | [10.5281/zenodo.24901526](https://doi.org/10.5281/zenodo.24901526) | [PDF](publications/GEN1-PCQ-2026/PCQ_PUBLIC_MANUSCRIPT.pdf) · [Report](benchmarks/EDT-BENCH-007-PCQ/README.md) · [HF](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-007-PCQ) |
| **PCQ COMPETITIVE & INDUSTRY** | 2,400 Comp + 3,360 Comm-Cleared Ind. | **100.0%** Comp vs **29.17%** SemCache (`tau=0.92`) & **93.33%** EDT Ref Exec Skill; `ORIG` parity `23.70%` | [10.5281/zenodo.24901528](https://doi.org/10.5281/zenodo.24901528) | [PDF](publications/GEN1-COMPETITIVE-2026/COMPETITIVE_PUBLIC_MANUSCRIPT.pdf) · [Report](benchmarks/EDT-BENCH-007-PCQ-COMPETITIVE/README.md) · [HF](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-007-PCQ-COMPETITIVE) |
| **EDT-BENCH-008-ACQ (ACQ-L1)** | 3B (2,520) + 14B (1,008) T4 NVML | **95.83%** (`3,994 J`, `4.04x ok/GPU-J`) & **94.67%** solo secondary cap.; 3B `74.44%` NI failure preserved | [10.5281/zenodo.24901532](https://doi.org/10.5281/zenodo.24901532) | [PDF](publications/GEN1-ACQ-2026/ACQ_PUBLIC_MANUSCRIPT.pdf) · [Report](benchmarks/EDT-BENCH-008-ACQ/README.md) · [HF](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-008-ACQ-L1) |
| **EPIES-001 Track F** | Proposed extension over `v1.1-RC1` | 3-Layer Separation + `CACR` + `FRVR=0` + `ENERGY_NOT_OBSERVABLE` (proposed extension, 0 ext. E4) | [10.5281/zenodo.24901534](https://doi.org/10.5281/zenodo.24901534) | [PDF](standards/EPIES-001/EPIES_TRACK_F_PUBLIC_SPECIFICATION.pdf) · [Spec](standards/EPIES-001/TRACK_F_SPECIFICATION.md) |

---


## Featured Benchmarks & Evaluation Standards

### EDT-BENCH-005-PIQ & EPIES-001-v1.1-RC1 (2026-12-02): Competitive Memory Architecture Evaluation and Open Candidate Standard

Controlled matched-model evaluation across all **500 questions** of LongMemEval-S comparing ExergyNet `xLMP RC v2` against conventional baselines and open-source self-hosted persistent memory libraries, paired with the hardened **`EPIES-001-v1.1-RC1`** candidate evaluation standard, Draft 2020-12 JSON Schema, and independent evidence validator (`20/20` qualification tests PASS):

| Architecture (LongMemEval-S, Full n=500) | Model | Correct / 500 | Accuracy | Mean Prompt Tok | Ingest API ($) | Lifecycle / Correct ($) |
|---|---|---:|---:|---:|---:|---:|
| **ExergyNet xLMP RC v2** | `gemini-4-argon` | **404/500** | **80.80%** | 2,697.4 | $0.0000 | $0.015369 |
| BM25 Top-5 Baseline | `gemini-3.8-flash` | 403/500 | 80.60% | 14,782.5 | $0.0000 | $0.014028 |
| **ExergyNet xLMP RC v2** | `gemini-3.8-flash` | **394/500** | **78.80%** | **2,673.3 (-81.9%)** | $0.0000 | **$0.002879 (-79.5%)** |
| **ExergyNet xLMP RC v2** | `gemini-3.5-flash-lite` | **339/500** | **67.80%** | **2,673.3** | $0.0000 | **$0.001466** |
| EverMemOS OSS (`806ad055`) | `gemini-3.5-flash-lite` | 306/500 | 61.20% | 3,267.6 | $43.4720 | $0.145916 |
| Hindsight OSS (`v1.3.0`, 18/500 failures) | `gemini-3.5-flash-lite` | 274/500 | 54.80% | 4,310.4 | $51.2266 | $0.193015 |

- **Statistical & Integrity Disclosures:** ExergyNet vs EverMemOS OSS (`n=500`, matched `gemini-3.5-flash-lite`): `+6.60 pp` (paired bootstrap 95% CI `[+2.00, +11.20] pp`, exact McNemar `p = 0.00683`, Holm-adjusted `p = 0.04781`). Matched `gemini-3.8-flash` vs BM25 Top-5: `-81.92%` prompt tokens, `-80.18%` generation cost per correct answer (`5.05x` correct answers/dollar), observed accuracy delta `-1.80 pp` (`95% CI [-5.0, +1.4] pp`, McNemar `p = 0.3284`; non-inferiority at `-3.00 pp` NOT statistically established). Bounded OSS subsets reported separately: MemOS OSS `62/100 (62.00%)`, Mem0 OSS `55/100 (55.00%)`, Graphiti OSS `17/50 (34.00%)`. Open-source self-hosted configurations are strictly distinguished from hosted commercial SaaS platforms.
- **Standard, Validator & Report:** [standards/EPIES-001/README.md](standards/EPIES-001/README.md) · [benchmarks/EDT-BENCH-005-PIQ/README.md](benchmarks/EDT-BENCH-005-PIQ/README.md) · [ExergyNet Report](https://exergynet.org/research-edt-bench-005-piq.html) · [Developer Onboarding](https://exergynet.org/epies-001-onboarding.html) · [Hugging Face Dataset](https://huggingface.co/datasets/exergynet/ExergyNet-EPIES-001-EDT-BENCH-005-PIQ) · [Evidence Explorer](https://huggingface.co/spaces/exergynet/ExergyNet-Evidence-Explorer) · [DOI: 10.5281/zenodo.24763046](https://doi.org/10.5281/zenodo.24763046) · PyPI `pip install exergynet-gbench==0.2.1` (`exergynet-epies`) · [E4 Reproduction Invitation](standards/EPIES-001/E4_INDEPENDENT_REPRODUCTION_INVITATION.md)

---

### EDT-BENCH-003 (2026-11-29): Controlled Evaluation of Model-Independent Context Delivery Through gBench

Across all **500 questions** of LongMemEval-S executed through Google DeepMind's `gbench==0.5.0.post1` framework using published PyPI packages (`exergynet==0.1.0`, `exergynet-gbench==0.1.0`) on matched model `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`, `temperature=0.0`, cyclically interleaved arms, blinded `vanguard-ultra` judge). The governed experimental arm uses ExergyNet's published persistent-context integration to prepare question-specific context, followed by inference through the same Vanguard Pro serving interface used by the conventional comparison arm:

| Evaluation Condition | Accuracy (n=500) | Mean Prompt Tokens | Median E2E Latency | Attributed Cost / Correct |
|---|---:|---:|---:|---:|
| Conventional BM25 (Top-5, User+Assistant) | 57.80% (289/500) | 14,372.5 | 16,854 ms | $0.10067 |
| **ExergyNet xLMP** | **59.80% (299/500)** | **1,716.2 (-88.1%)** | **4,673 ms (-72.3%)** | **$0.01246 (-87.6%)** |
| Evidence-Only Oracle (Reference) | 69.20% (346/500) | 5,892.3 | 9,478 ms | $0.03501 |

- **Statistical qualification:** xLMP vs Conventional BM25 paired delta = `+2.00 pp` (95% CI `[-1.99, +5.99] pp`, exact two-tailed McNemar `p = 0.377584`, not statistically significant for accuracy superiority; meets exploratory `-3.0 pp` non-inferiority margin). xLMP vs Oracle = `-9.40 pp` (exact McNemar `p = 0.000032`).
- **Full Report & Standalone Verifier:** [benchmarks/EDT-BENCH-003/README.md](benchmarks/EDT-BENCH-003/README.md) · [DOI: 10.5281/zenodo.24685204](https://doi.org/10.5281/zenodo.24685204) · [ExergyNet](https://exergynet.org/research-edt-bench-003.html) · [Hugging Face Dataset](https://huggingface.co/datasets/exergynet/ExergyNet-LongMemEval-S-EDT-BENCH-003-gBench) · [Evidence Explorer](https://huggingface.co/spaces/exergynet/ExergyNet-Evidence-Explorer)

---

### EDT-BENCH-001 (Historical Separate Campaign, 2026-11-25)

#### ExergyNet Achieves 76.2% Accuracy on LongMemEval-S with 91.6% Lower Context Consumption

Across 500 standardized conversational memory questions, ExergyNet's xLMP Semantic Router delivered 381 correct answers while consuming 91.6% fewer provider-reported prompt tokens than the evaluated session-level BM25 baseline.

| Evaluation Condition | Accuracy | Mean Prompt Tokens |
|---|---:|---:|
| Session-level BM25 (B3) | 56.4% | 29,382 |
| Evidence-only Oracle (B1)† | 74.4% | ~5,600 est. |
| **ExergyNet xLMP (VERIFY-006)** | **76.2%** | **2,456** |

†Oracle token count estimated via local tokenizer (not provider-reported). B3 and xLMP token counts are provider-reported from the Gemini API.

### Principal Measured Results

- **500** benchmark questions evaluated (LongMemEval-S, full set)
- **381** correct answers delivered by ExergyNet xLMP
- **+19.8 percentage points** accuracy improvement over session-level BM25
- **35.1% more correct answers** (381 vs. 282)
- **91.6% lower** provider-reported prompt token consumption
- Mean context per query: **2,456 tokens** (vs. 29,382 for session-level BM25)

### Statistical Interpretation

The observed 1.8 percentage-point difference between xLMP (76.2%) and the Oracle (74.4%) was **not statistically significant** (McNemar test, exact two-tailed p = 0.474, n = 500 paired questions). This result does not establish statistical superiority, non-inferiority, or equivalence between the two systems. The 95% confidence interval for the accuracy difference is [−2.6 pp, +6.2 pp] (normal approximation).

### Research Limitations

**Granularity attribution:** xLMP retrieves at turn level while B3 retrieves at session level. Without an independent turn-level BM25 control (B4), the full +19.8 pp accuracy improvement cannot be attributed solely to xLMP's semantic routing versus the inherent advantage of turn-level retrieval granularity.

**Single-run evaluation:** Results reflect a single benchmark run at temperature=0.

**Same-model evaluation:** Generation and evaluation both used `gemini-3.8-flash`. Results have not been independently verified with a third-party evaluation model.

**SSA forensic:** Single-Session Assistant accuracy was 80.4%, compared to 83.9% for BM25 and 100.0% for the Oracle. Internal forensic analysis identified retrieval misses in two of the eleven incorrect responses and long-response truncation in the remaining nine.

---

## Publications

| ID | Title | Type | Date | DOI | Links |
|---|---|---|---|---|---|
| EDT-BENCH-008-SGE | Synthetic GPU Capacity: Empirical Qualification of Effective Accelerator Capacity Through Verified Computational Productivity | Report | 2026-12-17 | [10.5281/zenodo.25339289](https://doi.org/10.5281/zenodo.25339289) | [Pkg](publications/SGE-CAPACITY-008-2026/README.md) · [Site](https://exergynet.org/benchmarks/edt-bench-008-sge/) · [HF](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-008-SGE) |
| CICA-H200-2026 | Computational Integrity in GPU-Accelerated Cryptography: Lessons from ExergyNet's July 2026 H200 Investigation | Retrospective Report | 2026-12-07 | [10.5281/zenodo.24945304](https://doi.org/10.5281/zenodo.24945304) | [Report](publications/CICA-H200-2026/CICA_PUBLIC_RESEARCH_REPORT.md) · [Assurance Portal](https://exergynet.org/assurance) · [Web Report](https://exergynet.org/research-h200-computational-integrity-2026.html) · [Hugging Face](https://huggingface.co/datasets/exergynet/ExergyNet-CICA-H200-2026) |
| EDT-BENCH-009 | Independent Comparative Evaluation of Amazon Ergo 1.0 with ExergyNet GEN0 and GEN1 Persistent Cognition | Benchmark Report | 2026-12-07 | [10.5281/zenodo.24944380](https://doi.org/10.5281/zenodo.24944380) | [Report](publications/ERGO-COMPARATIVE-009-2026/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-009-ergo.html) · [Hugging Face](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-009-ERGO) |
| EDT-BENCH-005-PIQ / EPIES-001-v1.1-RC1 | ExergyNet Persistent Intelligence: Competitive Memory Architecture Evaluation and EPIES-001 Candidate Standard | Benchmark & Standard | 2026-12-02 | [10.5281/zenodo.24763046](https://doi.org/10.5281/zenodo.24763046) | [Standard & Validator](standards/EPIES-001/README.md) · [Report](benchmarks/EDT-BENCH-005-PIQ/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-005-piq.html) · [Hugging Face](https://huggingface.co/datasets/exergynet/ExergyNet-EPIES-001-EDT-BENCH-005-PIQ) |
| EDT-BENCH-003 | ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench | Benchmark Report | 2026-11-29 | [10.5281/zenodo.24685204](https://doi.org/10.5281/zenodo.24685204) | [Report](benchmarks/EDT-BENCH-003/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-003.html) · [Hugging Face](https://huggingface.co/datasets/exergynet/ExergyNet-LongMemEval-S-EDT-BENCH-003-gBench) |
| EDT-BENCH-001 | ExergyNet Achieves 76.2% Accuracy on LongMemEval-S | Benchmark Report | 2026-11-25 | [10.5281/zenodo.24544305](https://doi.org/10.5281/zenodo.24544305) | [Report](benchmarks/EDT-BENCH-001/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-001.html) · [Hugging Face](https://huggingface.co/datasets/exergynet/ExergyNet-LongMemEval-S-EDT-BENCH-001) |
| EDT-BENCH-002 | Governed Multi-Agent Coordination & Single-Host LNES-22.R Qualification | Sanitized Overview | 2026-12-03 | Internal (no DOI) | [ExergyNet Overview](https://exergynet.org/research-edt-bench-002.html) |
| EDT-BENCH-004 | Computational Energetics Accounting Framework & Evaluation Readiness | Analytical Overview | 2026-12-03 | Physical Pending | [ExergyNet Overview](https://exergynet.org/research-edt-bench-004.html) |
| EDT-NEOCLOUD-001 | Neocloud Infrastructure Productivity Simulation & Source Register | Commercial Simulation (Non-Empirical) | 2026-12-03 | Anchored to [10.5281/zenodo.24685204](https://doi.org/10.5281/zenodo.24685204) | [Spec & Engine](simulations/EDT-NEOCLOUD-001/README.md) · [Interactive Simulator](https://exergynet.org/neocloud/) |
| EDT-INFRASTRUCTURE-001 | Composable Infrastructure & Accelerator Productivity Simulation (LIQID / AMD ROCm) | Conditional Simulation (Non-Empirical) | 2026-12-03 | Anchored to [10.5281/zenodo.24685204](https://doi.org/10.5281/zenodo.24685204) | [Spec & Engine](simulations/EDT-INFRASTRUCTURE-001/README.md) · [LIQID Assessment](https://exergynet.org/infrastructure/liqid) |
| EDT-BENCH-006-AEQ | Autonomous Execution Accountability & Evidence Qualification (12 Suites) | Empirical Benchmark | 2026-12-04 | [10.5281/zenodo.24812641](https://doi.org/10.5281/zenodo.24812641) | [Zenodo Record](https://zenodo.org/records/24812641) · [HF Dataset](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-006-AEQ) · [ExergyNet Overview](https://exergynet.org/research-edt-bench-006-aeq.html) |
| EDT-DEMAND-001 | Enterprise Demand-Side Readiness, Agent Economics & Regulatory Matrix | Commercial Simulation & Governance | 2026-12-04 | Anchored to `BENCH-003` & `BENCH-006-AEQ` | [Engine & Matrix](simulations/EDT-DEMAND-001/demand-engine.js) · [Enterprise Solutions](https://exergynet.org/solutions/) |
| ExergyNet V5 | Memory Grows. Context Does Not Have To. | Research Paper | 2026-11-06 | [10.5281/zenodo.24021817](https://doi.org/10.5281/zenodo.24021817) | [Zenodo Record](https://zenodo.org/records/24021817) · [ExergyNet](https://exergynet.org/whitepaper.html) |

---

## Repository Structure

```
exergynet-research/
├── README.md                           This file
├── CITATION.cff                        How to cite this repository
├── LICENSE-STATUS.md                   Publication license terms
├── publication-index.json              Machine-readable publication index
├── publications/
├── standards/
│   └── EPIES-001/                      EPIES-001-v1.1-RC1 standard, schema, validator, examples & runners
├── simulations/
│   └── EDT-NEOCLOUD-001/               Neocloud Compute Impact Simulator engine, register & formula spec
└── benchmarks/
    ├── EDT-BENCH-005-PIQ/              Competitive memory evaluation, paired stats & symmetrical costs
    ├── EDT-BENCH-003/                  Controlled LongMemEval-S gBench evaluation
    └── EDT-BENCH-001/                  Historical LongMemEval-S benchmark
```

---

## Benchmark Dataset

This benchmark evaluates ExergyNet against [LongMemEval](https://github.com/xiaowu0162/LongMemEval) (Wu et al., 2024), a standardized benchmark for assessing conversational memory in AI systems.

Wu, D., Wang, H., Yu, W., Zhang, Y., Chang, K.-W., & Yu, D. (2024). LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. *arXiv:2410.10813*. ICLR 2025.

---

## Contact

**EDT INC** | ExergyNet Research  
[ai@exergynet.org](mailto:ai@exergynet.org)  
[https://exergynet.org](https://exergynet.org)

---

*Research publications by EDT INC. ExergyNet technology and architecture are proprietary. Publication of benchmark results does not constitute an open-source license for ExergyNet components.*


<!-- EXERGYNET_BUILD_AND_EVALUATE -->
## Build & Evaluate with ExergyNet

1. **Verified Developer Account (`$2.00` Automatic Introductory Credit):** [portal.exergynet.org/?mode=register](https://portal.exergynet.org/?mode=register&src=github&repo=exergynet-research) (`SIGNUP_PROMO_2026_11`, no manual approval; Stripe Checkout `$5.00` min replenishment).
2. **Install ExergyCode CLI/TUI (`1.0.0-exergycode.4-007e.1`, SHA-256 verified):**
   - Linux / WSL2: `curl -fsSL https://portal.exergynet.org/downloads/exergycode/install.sh | bash`
   - Windows PowerShell: `irm https://portal.exergynet.org/downloads/exergycode/install.ps1 | iex`
3. **Commercial Inference (`/v1`) & Persistent Memory (`/api/xlmp/ingest`):**
   - Python SDK: `pip install exergynet==0.1.1` (`https://portal.exergynet.org/v1`)
   - Local MCP memory (`2.1.1` on npm): `npx -y @lnes/vanguard-memory-node`
4. **Independent EPIES-001 Evaluation (`0` external E4 submissions to date):**
   - `pip install exergynet-gbench==0.2.1` · [EPIES-001 Standard](https://exergynet.org/epies.html) · [Evaluator Console](https://eval.exergynet.org/evaluator?src=github&repo=exergynet-research)
5. **Enterprise Engagement (EDT INC):** [exergynet.org/enterprise.html](https://exergynet.org/enterprise.html) · `ai@exergynet.org`


### CDC-2026 (2026-12-10 — Revised Empirical Edition)
- **Title:** *Computational Demand Control: Empirical Evidence for Resource-Efficient Intelligence Infrastructure*
- **Zenodo DOI:** [`10.5281/zenodo.25052234`](https://doi.org/10.5281/zenodo.25052234) (Concept DOI: `10.5281/zenodo.25052233`)
- **Directory:** [`publications/COMPUTATIONAL-DEMAND-CONTROL-2026/`](publications/COMPUTATIONAL-DEMAND-CONTROL-2026/)
- **Notice:** The publication has been revised to align with EDT's intellectual property disclosure standards. The revised edition preserves the empirical conclusions and applicable experimental boundaries while limiting proprietary implementation disclosure.
