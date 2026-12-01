# ExergyNet Research

Official ExergyNet research publications, computational efficiency evaluations, benchmark results and approved reproducibility materials. Published by EDT INC.

---

## Foundational Research Papers

### CDCP-2026 (2026-12-01): The Computational Demand Control Plane — Computational Necessity, Resource Conservation, and Substrate-Independent Intelligence

*Author: Seven Ezumba ([ORCID: 0009-0008-4212-1739](https://orcid.org/0009-0008-4212-1739)) · ExergyNet Research / EDT INC · License: CC BY 4.0*

Introduces the **Computational Demand Control Plane (CDCP)**, establishing computational demand as an independently governed multidimensional variable $\mathcal{N}_q = (\pi^*, \mathbf{W}^*)$ upstream of placement and hardware execution. Formalizes computational surplus $\Sigma_J(q, \pi) = J(\pi) - J^*(q) \geq 0$ with non-overlapping six-component lifecycle accounting, generalized baseline selection-cost admissibility, policy-conditioned context sufficiency frontiers ($\mathcal{K}_q$), rational metareasoning, and First/Second Law thermodynamic boundaries across Type-I dissipative and prospective Type-II substrates, grounded in published empirical records (`EDT-BENCH-003-GBENCH`, `EDT-BENCH-001`, and `ExergyNet V5`).

- **Preprint, Figures & BibTeX:** [publications/CDCP-2026/README.md](publications/CDCP-2026/README.md) · [PDF](publications/CDCP-2026/CDCP_PUBLIC_PAPER_FINAL.pdf) · [DOI: 10.5281/zenodo.24728558](https://doi.org/10.5281/zenodo.24728558) · [ExergyNet](https://exergynet.org/research-cdcp.html)

---

## Featured Benchmarks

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
| CDCP-2026 | The Computational Demand Control Plane: Computational Necessity, Resource Conservation, and Substrate-Independent Intelligence | Scientific Preprint | 2026-12-01 | [10.5281/zenodo.24728558](https://doi.org/10.5281/zenodo.24728558) | [Preprint](publications/CDCP-2026/README.md) · [PDF](publications/CDCP-2026/CDCP_PUBLIC_PAPER_FINAL.pdf) · [ExergyNet](https://exergynet.org/research-cdcp.html) |
| EDT-BENCH-003 | ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench | Benchmark Report | 2026-11-29 | [10.5281/zenodo.24685204](https://doi.org/10.5281/zenodo.24685204) | [Report](benchmarks/EDT-BENCH-003/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-003.html) · [Hugging Face](https://huggingface.co/datasets/exergynet/ExergyNet-LongMemEval-S-EDT-BENCH-003-gBench) |
| EDT-BENCH-001 | ExergyNet Achieves 76.2% Accuracy on LongMemEval-S | Benchmark Report | 2026-11-25 | [10.5281/zenodo.24544305](https://doi.org/10.5281/zenodo.24544305) | [Report](benchmarks/EDT-BENCH-001/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-001.html) · [Hugging Face](https://huggingface.co/datasets/exergynet/ExergyNet-LongMemEval-S-EDT-BENCH-001) |
| ExergyNet V5 | Memory Grows. Context Does Not Have To. | Research Paper | 2026-11-06 | [10.5281/zenodo.24021817](https://doi.org/10.5281/zenodo.24021817) | [GitHub](https://github.com/ezumba/exergynet-whitepaper) · [ExergyNet](https://exergynet.org/whitepaper.html) |

---

## Repository Structure

```
exergynet-research/
├── README.md                           This file
├── CITATION.cff                        How to cite this repository
├── LICENSE-STATUS.md                   Publication license terms
├── publication-index.json              Machine-readable publication index
├── publications/
│   └── CDCP-2026/                      Computational Demand Control Plane preprint (CC BY 4.0)
└── benchmarks/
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
