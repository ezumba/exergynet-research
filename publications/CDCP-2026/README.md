# The Computational Demand Control Plane

## Computational Necessity, Resource Conservation, and Substrate-Independent Intelligence

**Author:** Seven Ezumba ([ORCID: `0009-0008-4212-1739`](https://orcid.org/0009-0008-4212-1739))  
**Affiliation:** ExergyNet Research · EDT INC (`ai@exergynet.org`)  
**Published:** `2026-12-01` · **Type:** Scientific Preprint · **License:** `CC BY 4.0`  
**Permanent DOI (v1.0.0):** [`10.5281/zenodo.24728558`](https://doi.org/10.5281/zenodo.24728558) · **Concept DOI:** [`10.5281/zenodo.24728557`](https://doi.org/10.5281/zenodo.24728557)  
**Zenodo Record:** [`https://zenodo.org/records/24728558`](https://zenodo.org/records/24728558) · **Web Page:** [`https://exergynet.org/research-cdcp.html`](https://exergynet.org/research-cdcp.html)

> *Computational capacity determines what a system can execute. Computational necessity determines what it should execute.*

---

## Overview

Contemporary AI infrastructure predominantly optimizes the execution of supplied workloads through accelerator specialization, kernel-level parallelism, KV-cache management, scheduling, and hardware disaggregation. This foundational research paper introduces the **Computational Demand Control Plane (CDCP)**, establishing computational demand as an independently governed multidimensional variable upstream of placement and physical execution.

- **Conditional Computational Necessity:** Operationalizes $\mathcal{N}_q = (\pi^*, \mathbf{W}^*)$ over a non-empty feasible policy set $\mathcal{F}(q)$ with finite constrained infimum $J^*(q) \in \mathbb{R}$, inducing multidimensional workload $\mathbf{W}(\pi^*) = (K(\pi^*), O(\pi^*), D_{\mathrm{IO}}(\pi^*), \dots)$.
- **Computational Surplus & Lifecycle Accounting:** Defines $\Sigma_J(q, \pi) = J(\pi) - J^*(q) \geq 0$, decomposes concrete policy expenditure across initialization, persistence, selection, transport, execution, and verification without double-counting, and generalizes baseline selection-cost admissibility: $J_{\mathrm{select}}(\pi_D) - J_{\mathrm{select}}(\pi_B) < J_{\mathrm{other}}(\pi_B) - J_{\mathrm{other}}(\pi_D)$.
- **Policy-Conditioned Context Sufficiency:** Defines $\mathcal{K}_q = \{K(\pi) : \pi \in \mathcal{F}(q)\}$, accommodating non-monotonic distractor interference, disconnected feasible intervals, and separation between minimum length $K^*$ and minimum total cost $J^*(q)$.
- **Thermodynamic & Substrate Boundaries:** Integrates Shannon source coding, Blackwell sufficiency, the Information Bottleneck, Howard's value of information, Russell and Wefald's rational metareasoning, and First/Second Law accounting (distinguishing closed, open, and isolated systems) while preserving Type-I dissipative and prospective Type-II exergonic compatibility via $\max_{\pi \in \mathcal{F}(q)} U_{\mathrm{net}}(\pi)$.

---

## Approved Artifacts in This Package

| File | Description |
| --- | --- |
| [`CDCP_PUBLIC_PAPER_FINAL.pdf`](CDCP_PUBLIC_PAPER_FINAL.pdf) | 13-page typeset scientific preprint (CC BY 4.0) |
| [`CDCP_PUBLIC_PAPER_FINAL.md`](CDCP_PUBLIC_PAPER_FINAL.md) | Full Markdown manuscript source |
| [`CDCP_PUBLIC_REFERENCES.bib`](CDCP_PUBLIC_REFERENCES.bib) | Verified BibTeX bibliography (26 primary & ExergyNet records) |
| [`figures/fig1_cdcp_architecture.svg`](figures/fig1_cdcp_architecture.svg) | Four-layer computational infrastructure architecture & feedback loop |
| [`figures/fig2_causal_chain.svg`](figures/fig2_causal_chain.svg) | Causal chain separating bits, tokens, FLOPs, bytes, joules, and value |
| [`figures/fig3_context_sufficiency_frontier.svg`](figures/fig3_context_sufficiency_frontier.svg) | Policy-conditioned context sufficiency frontier (conceptual) |
| [`figures/fig4_edt_bench_003_empirical.svg`](figures/fig4_edt_bench_003_empirical.svg) | Verified empirical profile from `EDT-BENCH-003-GBENCH` |
| [`CITATION.cff`](CITATION.cff) | Machine-readable citation metadata |
| [`SHA256SUMS.txt`](SHA256SUMS.txt) | Cryptographic SHA-256 verification manifest |

---

## Related ExergyNet Research Lineage

- **`EDT-BENCH-003-GBENCH` (`2026-11-29`):** *ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench* — [`doi:10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204) · [Repository](../../benchmarks/EDT-BENCH-003/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-003.html)
- **`EDT-BENCH-001` (`2026-11-25`):** *ExergyNet Achieves 76.2% Accuracy on LongMemEval-S with 91.6% Lower Context Consumption* — [`doi:10.5281/zenodo.24544305`](https://doi.org/10.5281/zenodo.24544305) · [Repository](../../benchmarks/EDT-BENCH-001/README.md) · [ExergyNet](https://exergynet.org/research-edt-bench-001.html)
- **`ExergyNet V5` (`2026-11-06`):** *Memory Grows. Context Does Not Have To.* — [`doi:10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817) · [ExergyNet](https://exergynet.org/whitepaper.html)
