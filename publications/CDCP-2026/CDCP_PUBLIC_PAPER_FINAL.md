# The Computational Demand Control Plane

## Computational Necessity, Resource Conservation, and Substrate-Independent Intelligence

**Author:** Seven Ezumba ([ORCID: `0009-0008-4212-1739`](https://orcid.org/0009-0008-4212-1739))  
**Affiliation:** ExergyNet Research · EDT INC (`ai@exergynet.org`)  
**Date:** December 2026 · **Type:** Scientific Preprint · **License:** Creative Commons Attribution 4.0 International (`CC BY 4.0`)  
**Related Public Records:** ExergyNet V5 ([`doi:10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817)), `EDT-BENCH-003-GBENCH` ([`doi:10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204)), `EDT-BENCH-001` ([`doi:10.5281/zenodo.24544305`](https://doi.org/10.5281/zenodo.24544305))

> *Computational capacity determines what a system can execute. Computational necessity determines what it should execute.*

---

## Abstract

Contemporary computational infrastructure predominantly optimizes the execution of supplied workloads through accelerator specialization, kernel-level parallelism, key-value (KV) cache management, inference scheduling, and hardware disaggregation. These techniques operate downstream of a prior architectural decision: determining which feasible execution policy and multidimensional workload must enter active computation to produce an authorized, quality-sufficient outcome.

This paper introduces the **Computational Demand Control Plane (CDCP)**, a substrate-independent infrastructure framework that establishes **computational demand** as an independently governed variable in the physical production of useful intelligence. Rather than treating context admission as a static property of stored data, we operationalize **conditional computational necessity** $\mathcal{N}_q = (\pi^*, \mathbf{W}^*)$ through an optimal feasible execution policy $\pi^* \in \arg\min_{\pi \in \mathcal{F}(q)} J(\pi)$—or an $\varepsilon$-optimal policy when the finite constrained infimum $J^*(q) = \inf_{\pi \in \mathcal{F}(q)} J(\pi) \in \mathbb{R}$ is unattained—and its induced multidimensional workload vector $\mathbf{W}^* = \mathbf{W}(\pi^*) = (K(\pi^*), O(\pi^*), D_{\mathrm{IO}}(\pi^*), \dots)$, conditioned on the objective, available domain, persistent state, execution substrate, sufficiency floor, and authority constraints. Relative to $J^*(q)$, we define **computational surplus** $\Sigma_J(q, \pi) = J(\pi) - J^*(q) \geq 0$ and decompose actual policy expenditure separately across initialization, persistence, selection, transport, execution, and verification. This formulation avoids double-counting selection overhead and enables pairwise measurement of observed surplus reduction $\Delta\Sigma_J = J(\pi_B) - J(\pi_D)$ without assuming knowledge of the global infimum.

Integrating Shannon source coding, Blackwell sufficiency, the Information Bottleneck, Howard's value of information, Russell and Wefald's rational metareasoning, and the First and Second Laws of Thermodynamics yields a causal architecture separating bits, tokens, operations, bytes, joules, exergy destruction, attributed currency cost, and verified outcomes. Nature constrains physical possibility; CDCP governs operational commitment under those laws. Within documented experimental envelopes, ExergyNet's published `EDT-BENCH-003-GBENCH` dataset ([`doi:10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204)) provides empirical evidence on a matched-model, 500-question `LongMemEval-S` workload executed through Google DeepMind's open-source `gbench` framework (`v0.5.0.post1`). Holding the answering model (`vanguard-pro`), prompt instructions, execution order, and blinded judge constant, ExergyNet's governed arm achieved **59.80%** (`299/500`) overall accuracy versus **57.80%** (`289/500`) for conventional session-level BM25 Top-5 (`+2.00 pp`, exact two-tailed McNemar `p = 0.377584`, exploratory `-3.0 pp` non-inferiority margin met, confirmatory equivalence not claimed) and **69.20%** (`346/500`) for an evidence-only Oracle reference (`p = 0.000032`), while reducing provider-reported mean prompt tokens by **88.06%** (`1,716.2` vs. `14,372.5`), median end-to-end query latency by **72.27%** (`4,673.0 ms` vs. `16,854.2 ms`, excluding separate `36,468.3 ms` mean one-time local ingestion), and attributed inference tariff cost per correct answer by **87.63%** (`$0.01245771` vs. `$0.10066956`). Category-level multiple-testing diagnostics (`single-session-assistant`: `-26.79 pp`, Holm-adjusted `p = 0.000366`) and published scaling records ([`doi:10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817); `exergynet.org/lnes82c.html`) demonstrate that outcome quality can degrade non-monotonically under truncation or adversarial density, confirming that the control-plane objective is **computational sufficiency at minimum justified commitment**, never unconstrained compression.

---

## 1. Introduction: Computational Demand as a Governed Variable

Modern artificial intelligence infrastructure is predominantly designed around **execution capacity**. Hardware accelerators expand arithmetic throughput and high-bandwidth memory (HBM) bandwidth; kernel innovations such as FlashAttention reduce memory-access overhead (Dao et al., 2022); serving engines such as vLLM eliminate KV-cache fragmentation via PagedAttention (Kwon et al., 2023); and disaggregated serving systems such as DistServe separate prefill and decode across specialized clusters to satisfy latency targets (Zhong et al., 2024).

Each of these advances solves a downstream problem: *Given a supplied workload $\mathbf{W}$, how fast, densely, and economically can a substrate $h$ execute $\mathbf{W}$?* That framing treats $\mathbf{W}$ as an exogenous constant. Yet in persistent intelligence systems—multi-session assistants, institutional knowledge stores, engineering workflows, and cyber-physical control loops—most tokens admitted into inference exist because stateless prompt assembly repeatedly reconstructs accumulated history. **Hardware optimization against unmanaged demand is an incomplete infrastructure optimization problem.**

![Four-Layer Computational Infrastructure Architecture](figures/fig1_cdcp_architecture.svg)

As shown in **Figure 1**, we partition computational infrastructure into four ordered layers:

1. **Layer 01 · Computational Demand Control Plane (CDCP):** Determines *which* feasible policy $\pi^*$ and multidimensional workload $\mathbf{W}^* = \mathbf{W}(\pi^*)$ justify physical resource commitment.
2. **Layer 02 · Computational Placement and Orchestration:** Determines *where* and under which scheduling, prefix-caching, or disaggregation policy $\mathbf{W}^*$ should execute.
3. **Layer 03 · Computational Execution:** Executes $\mathbf{W}^*$ on physical substrates—conventional Type-I dissipative silicon or prospective Type-II exergonic architectures—governed by net utility maximization $\max_{\pi \in \mathcal{F}(q)} U_{\mathrm{net}}(\pi)$.
4. **Layer 04 · Outcome Verification and Resource Reconciliation:** Verifies quality sufficiency ($Q \geq Q_{\min}$) and authority ($\mathcal{A} = \mathrm{valid}$), decomposes realized boundary expenditure $J(\pi)$, quantifies observed surplus reduction $\Delta\Sigma_J$, and feeds verified state updates back to Layer 01.

Execution layers (02–03) remain indispensable; their required capacity becomes conditional on the admitted workload $\mathbf{W}^*$. This paper stands independently of ExergyNet's V5 system paper ([`doi:10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817)) and benchmark deposits, establishing the theoretical and physical accounting framework within which those empirical records are interpreted.

---

## 2. Operationalizing Conditional Computational Necessity

### 2.1 Why Necessity Is Conditional—and What It Outputs

A foundational error in long-context design is equating information existence or semantic relevance with computational necessity:

| Quantity | Formal Expression | Operational Meaning |
| --- | --- | --- |
| **Information existence** | $\mathcal{D}$ | All records stored, indexed, or reachable within the persistent domain |
| **Information relevance** | $\mathcal{R}_q \subseteq \mathcal{D}$ | Records statistically or semantically correlated with objective $q$ |
| **Feasible policy set** | $\mathcal{F}(q)$ | Authorized policies $\pi$ achieving $Q(\pi) \geq Q_{\min}$, $L(\pi) \leq L_{\max}$, and $\mathcal{A}(\pi) = \mathrm{valid}$ given $(q, \mathcal{D}, \mathcal{M}, h)$ |
| **Conditional computational necessity** | $\mathcal{N}_q = (\pi^*, \mathbf{W}^*)$ | Optimal feasible policy $\pi^* \in \arg\min_{\pi \in \mathcal{F}(q)} J(\pi)$ and its induced workload vector $\mathbf{W}^* = \mathbf{W}(\pi^*)$ |

The same underlying datum may be necessary for one objective, redundant for a second, already internalized in persistent state $\mathcal{M}$ for a third, insufficient without corroborating evidence for a fourth, or prohibited by authority policy $\mathcal{A}$ despite high semantic similarity. To make necessity mathematically operational rather than an undefined scalar, assume a non-empty feasible set $\mathcal{F}(q) \neq \emptyset$ and a finite constrained infimum under boundary cost functional $J(\pi)$ (bounded below on $\mathcal{F}(q)$):

$$J^*(q) = \inf_{\pi \in \mathcal{F}(q)} J(\pi) \in \mathbb{R}$$

When the infimum is attained on $\mathcal{F}(q)$, an optimal policy satisfies:

$$\pi^* \in \arg\min_{\pi \in \mathcal{F}(q)} J(\pi), \qquad \mathbf{W}^* = \mathbf{W}(\pi^*) = \big(K(\pi^*),\, O(\pi^*),\, D_{\mathrm{IO}}(\pi^*),\, \dots\big)$$

where $K(\pi)$ denotes admitted context tokens, $O(\pi)$ denotes arithmetic and logical operations, and $D_{\mathrm{IO}}(\pi)$ denotes memory and interconnect data movement. Because $J^*(q)$ is finite and bounded below, whenever $\mathcal{F}(q)$ is open or the infimum is unattained, there exists for every $\varepsilon > 0$ an $\varepsilon$-optimal feasible policy $\pi_\varepsilon \in \mathcal{F}(q)$ satisfying $J(\pi_\varepsilon) \leq J^*(q) + \varepsilon$ with induced workload $\mathbf{W}(\pi_\varepsilon)$. Thus, **CDCP governs a multidimensional workload vector**, not merely prompt token count.

> **Proposed Principle I (Conditional Computational Necessity).** *Information and operations shall enter active computation according to the conditional multidimensional workload commitment $\mathbf{W}(\pi^*)$ required to achieve an authorized state transition at specified fidelity, not merely because information exists within the accessible domain.*

Biological systems illustrate this separation structurally—neuronal firing is selective relative to stored connectivity, and cellular transcription expresses subsets of the genome under regulatory state—confirming as a structural analogy that **persistent availability need not imply universal activation**.

### 2.2 Separating Physical Quantities and Causal Stages

| Domain | Measurable Quantity | Standard Units | Universal Conversion? |
| --- | --- | --- | --- |
| **Information theory** | Information content / entropy | Bits | No fixed bits-to-tokens or bits-to-joules constant |
| **Model representation** | Admitted active context $K(\pi)$ | Tokens | Tokenizer- and representation-dependent |
| **Computational execution** | Arithmetic & logical ops $O(\pi)$ | Operations / FLOPs | Architecture- and sparsity-dependent |
| **Information transport** | Data movement $D_{\mathrm{IO}}(\pi)$ | Bytes | Hierarchy-, cache-, and batch-dependent |
| **Physical execution** | Boundary energy transfer | Joules ($\text{J}$) | Hardware-, voltage-, and utilization-dependent |
| **Thermodynamic availability** | Exergy destruction $B_{\mathrm{destroyed}}$ | Joules ($\text{J}$) | Governed by Second Law ($T_0 S_{\mathrm{gen}}$) |
| **Economic expenditure** | Attributed execution & staging cost | Currency (`USD`, etc.) | Tariff- and pricing-model dependent |
| **Useful intelligence** | Accepted verified outcomes | Task-dependent units | Grounded in quality $Q \geq Q_{\min}$ |

![Physical-to-Economic Causal Chain](figures/fig2_causal_chain.svg)

As shown in **Figure 2**, no universal conversion factor links bits, tokens, FLOPs, bytes, joules, or currency. Each stage must be measured in its own physical units within the defined boundary.

---

## 3. Formal Theory: Computational Surplus and Metareasoning

### 3.1 Computational Surplus and Non-Overlapping Expenditure Decomposition

Given a non-empty feasible set $\mathcal{F}(q) \neq \emptyset$ and finite constrained optimum $J^*(q) = \inf_{\pi \in \mathcal{F}(q)} J(\pi) \in \mathbb{R}$, **computational surplus** of any feasible policy $\pi \in \mathcal{F}(q)$ is defined as:

$$\boxed{\Sigma_J(q, \pi) = J(\pi) - J^*(q) \geq 0}$$

To avoid double-counting selection overhead inside $J^*(q)$, actual expenditure of any concrete policy $\pi$ is decomposed separately across the complete operational boundary:

$$J(\pi) = J_{\mathrm{init}}(\pi) + J_{\mathrm{persist}}(\pi) + J_{\mathrm{select}}(\pi) + J_{\mathrm{transport}}(\pi) + J_{\mathrm{execute}}(\pi) + J_{\mathrm{verify}}(\pi)$$

where $J_{\mathrm{init}}$ covers one-time ingestion and structuring (amortized or explicitly reported per reuse count $M$), $J_{\mathrm{persist}}$ covers storage maintenance, $J_{\mathrm{select}}$ covers the metareasoning cost of determining admitted demand, $J_{\mathrm{transport}}$ covers data movement, $J_{\mathrm{execute}}$ covers model prefill/decode or kernel computation, and $J_{\mathrm{verify}}$ covers outcome and authority checks.

Crucially, comparing a baseline policy $\pi_B \in \mathcal{F}(q)$ against a CDCP policy $\pi_D \in \mathcal{F}(q)$ yields **observed surplus reduction**:

$$\boxed{\Delta \Sigma_J = J(\pi_B) - J(\pi_D)}$$

Because $J^*(q)$ cancels in $J(\pi_B) - J(\pi_D) = \Sigma_J(q, \pi_B) - \Sigma_J(q, \pi_D)$, **ExergyNet can demonstrate a net reduction in computational surplus without claiming to have discovered the absolute theoretical minimum cost of intelligence.**

### 3.2 Rational Metareasoning and Generalized Demand Precedence

CDCP builds directly on Howard's Information Value Theory (1966) and Russell and Wefald's *Principles of Metareasoning* (1991), together with resource-bounded reasoning and anytime control (Horvitz, 1989; Zilberstein, 1996). For an admission or refinement action $a$ in state $s$, the net value of computation is:

$$V(a \mid s) = \mathbb{E}\left[\Delta U(a \mid s)\right] - C(a \mid s)$$

While classical metareasoning governs internal search deliberation within an agent, CDCP elevates this decision boundary to the **infrastructure control plane**: evaluating whether net selection and lifecycle costs are outweighed by downstream transport and execution savings.

Joint optimization across feasible demand-and-substrate pairs satisfies:

$$\boxed{(\pi^*, h^*) = \arg\min_{\pi \in \mathcal{F}(q,h),\, h} J(\pi, h) \quad \text{subject to} \quad Q(\pi, h) \geq Q_{\min}, \; L(\pi, h) \leq L_{\max}, \; \mathcal{A}(\pi) = \mathrm{valid}}$$

**Proposition (Computational Demand Precedence — Generalized Boundary Admissibility).** *Holding substrate $h$ fixed across any two feasible policies $\pi_B, \pi_D \in \mathcal{F}(q)$—including retrieval or compression baselines such as BM25 that already incur non-zero selection expenditure $J_{\mathrm{select}}(\pi_B) \geq 0$—define $J_{\mathrm{other}}(\pi) = J(\pi) - J_{\mathrm{select}}(\pi)$. Policy $\pi_D$ achieves strictly positive surplus reduction ($\Delta\Sigma_J > 0$) if and only if incremental selection overhead is strictly smaller than the net reduction across all other lifecycle costs:*

$$\boxed{J_{\mathrm{select}}(\pi_D) - J_{\mathrm{select}}(\pi_B) < J_{\mathrm{other}}(\pi_B) - J_{\mathrm{other}}(\pi_D)}$$

This algebraic identity defines the exact falsifiable threshold where demand governance outperforms an alternative feasible baseline without assuming $J_{\mathrm{select}}(\pi_B) = 0$.

### 3.3 Six Governing Engineering Principles

| Principle | Governing Statement (Proposed Engineering Invariants) |
| --- | --- |
| **I. Computational Necessity** | Workload admission is conditioned on objective, persistent state, substrate, fidelity, and authority. |
| **II. State-Execution Separation** | Persistent information volume $N(t)$ need not equal active workload $\mathbf{W}(\pi)$. |
| **III. Demand Precedence** | Workload admission logically precedes placement and hardware execution. |
| **IV. Resource Conservation** | Avoided downstream expenditure must be reconciled across the full lifecycle cost $J(\pi)$. |
| **V. Outcome Sufficiency** | Demand minimization is admissible only within $\mathcal{F}(q)$, preserving $Q(\pi) \geq Q_{\min}$. |
| **VI. Substrate Independence** | Demand governance remains separable from specific model weights and execution hardware. |

---

## 4. Thermodynamic Foundations and Physical Accounting

### 4.1 Nature Constrains Possibility; CDCP Governs Commitment

| Physical / Theoretical Law | Governing Question |
| --- | --- |
| **First Law of Thermodynamics** | How is energy conserved across boundary transfers, mass flows, and internal energy storage? |
| **Second Law of Thermodynamics** | What limits the conversion of energy into useful work relative to reference $T_0$? |
| **Landauer's Principle** | What minimum dissipation accompanies specified irreversible bit erasure? |
| **Information Theory** | What representation or statistic is sufficient under fidelity constraints? |
| **CDCP (Engineering Layer)** | Which feasible information operations justify physical resource commitment? |

CDCP is an engineering control architecture operating *under* physical laws, not a new conservation law:

1. **First Law Precision (Closed vs. Open vs. Isolated Systems):** An **isolated system** exchanges neither energy nor matter with its surroundings. A **closed system** exchanges energy (heat $Q_{\mathrm{in}}$ and work $W_{\mathrm{out}}$) across its boundary with zero mass transfer, obeying $\Delta E_{\mathrm{sys}} = Q_{\mathrm{in}} - W_{\mathrm{out}}$ when all boundary transfers and changes in stored internal energy are accounted for. Practical compute facilities—such as air- or liquid-cooled server racks and mass-flow-coupled architectures—operate as **open systems**, whose First Law balance must additionally include matter-energy inflow and outflow terms ($\sum \dot{m}_{\mathrm{in}} e_{\mathrm{in}} - \sum \dot{m}_{\mathrm{out}} e_{\mathrm{out}}$, including enthalpy) across the control volume.
2. **Second Law & Gouy-Stodola Exergy Destruction:** Relative to a specified reference environment at temperature $T_0$, useful available work (exergy $B$) is destroyed in proportion to entropy generation within those reference assumptions:
   $$B_{\mathrm{destroyed}} = T_0 S_{\mathrm{generated}}$$
   Landauer (1961) derived the equilibrium lower bound $E_{\min} = k_B T \ln 2$ ($\approx 2.87 \times 10^{-21}\text{ J}$ at $300\text{ K}$) for erasing one initially equiprobable bit—experimentally verified in colloidal traps by Bérut et al. (2012)—while Bennett (2003) formalized logically reversible computation. Practical CMOS execution dissipates orders of magnitude more energy due to capacitance switching, leakage, and memory movement; no universal per-token thermodynamic energy floor is implied.
3. **Engineering Resource Conservation:** Within $\mathcal{F}(q)$, CDCP seeks policies reducing unnecessary exergy destruction and lifecycle expenditure across the complete physical boundary $E_{\mathrm{total}} = E_{\mathrm{ingest}} + E_{\mathrm{persist}} + E_{\mathrm{select}} + E_{\mathrm{transport}} + E_{\mathrm{exec}} + E_{\mathrm{verify}}$.

### 4.2 Persistent-State Amortization

When initialization expenditure $J_{\mathrm{init}}$ is reused across $M$ subsequent queries with recurring cost $J_{\mathrm{rec}}$, amortized per-query expenditure is $\bar{J}(M) = J_{\mathrm{init}}/M + J_{\mathrm{rec}}$. In an *illustrative normalized model* ($J_{\mathrm{init}} = 100$ units, stateless baseline $= 10$ units/query, $J_{\mathrm{rec}} = 2$ units/query), break-even occurs at $M > 12.5$ (**13 events**), yielding $300$ vs. $1,000$ total units at $M = 100$. Reporting $J_{\mathrm{init}}$ separately from $J_{\mathrm{rec}}$ is therefore mandatory in $M = 1$ benchmarks.

---

## 5. Policy-Conditioned Context Sufficiency Frontier

Outcome quality $Q(\pi)$ and operational authority $\mathcal{A}(\pi)$ depend on **admitted context content and selection policy $\pi$**, not context length $K$ alone: two prompts of identical token length $K$ can exhibit completely different accuracy or authority compliance depending on which evidence they admit. Moreover, when $Q(\pi)$ is non-monotonic—for example, when distractor accumulation degrades reasoning at large context lengths—partitioning space strictly by $K < K^*$ versus $K > K^*$ is invalid because contexts larger than $K^*$ can fall back below $Q_{\min}$.

![Policy-Conditioned Context Sufficiency Frontier](figures/fig3_context_sufficiency_frontier.svg)

Accordingly, we define the **induced feasible context-length set** over authorized, quality-sufficient policies $\mathcal{F}(q)$:

$$\mathcal{K}_q = \big\{ K(\pi) : \pi \in \mathcal{F}(q) \big\} = \big\{ K(\pi) : Q(\pi) \geq Q_{\min},\; L(\pi) \leq L_{\max},\; \mathcal{A}(\pi) = \mathrm{valid} \big\}$$

which accommodates content- and policy-dependent feasibility, distractor-induced drops below $Q_{\min}$, and multiple disconnected feasible intervals (**Figure 3**, shown for a parameterized policy family $\pi(K)$). When $\mathcal{K}_q \neq \emptyset$, the length-minimizing boundary is:

$$K^* = \inf \mathcal{K}_q$$

Critically, **the length-minimizing solution $K^*$ is not necessarily the minimum-total-cost solution $J^*(q)$**, because extreme context reduction can incur disproportionate selection overhead $J_{\mathrm{select}}$ or brittle truncation risk, whereas a slightly larger feasible context $K(\pi^*) \geq K^*$ can minimize total lifecycle expenditure $J(\pi)$. This distinction separates CDCP from pure prompt compression.

---

## 6. Prior-Work Differentiation

CDCP integrates established lineages rather than claiming priority over component principles (see `CDCP_PUBLIC_REFERENCES.bib`):
- **Information & Statistical Sufficiency:** Shannon (1948, 1959), Blackwell (1953), Tishby et al. (1999) Information Bottleneck, and Gündüz et al. (2023) task-oriented communications.
- **Metareasoning & Resource-Bounded Computation:** Howard (1966), Horvitz (1989), Russell and Wefald (1991), and Zilberstein (1996), alongside intra-model adaptive computation (Graves, 2016; Leviathan et al., 2023).
- **RAG, Persistent Memory, Compression, & Serving Execution:** Lewis et al. (2020), Packer et al. (2023) (`MemGPT`), Jiang et al. (2023) (`LLMLingua`), Dao et al. (2022) (`FlashAttention`), Kwon et al. (2023) (`PagedAttention`), and Zhong et al. (2024) (`DistServe`).

On `2026-12-01`, exact phrase queries on `arXiv.org` for *"Computational Demand Control Plane"* and *"computational necessity" "control plane"* returned zero matches. This limited academic check does not establish worldwide architectural uniqueness, patentability, or freedom to operate; CDCP is introduced as a proposed architectural category synthesizing persistent state, conditional demand governance, authority constraints, and full-boundary accounting.

---

## 7. Empirical Evidence and Verified Failure Boundaries

### 7.1 `EDT-BENCH-003-GBENCH`: Matched-Model Controlled Evaluation

ExergyNet's published `EDT-BENCH-003-GBENCH` dataset ([`doi:10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204)) evaluated all `n = 500` questions of `LongMemEval-S` (Wu et al., 2025) using Google DeepMind's open-source `gbench` harness (`v0.5.0.post1`; Google DeepMind neither performed nor endorsed the evaluation). All three arms held constant the answering model (`vanguard-pro`, `Qwen/Qwen2.5-14B-Instruct-AWQ`, temperature `0.0`), prompt instructions, cyclic interleaving (`concurrency = 2`), and blinded judge (`vanguard-ultra`, `Qwen/Qwen2.5-32B-Instruct-AWQ`).

| Metric (`n = 500` Matched Questions) | Conventional BM25 (Top-5) | ExergyNet xLMP | Oracle Reference | xLMP vs. Conv |
| --- | ---: | ---: | ---: | --- |
| **Accuracy (95% Wilson CI)** | 57.80% (53.4–62.1%) | 59.80% (55.4–64.0%) | 69.20% (65.0–73.1%) | `+2.00 pp` (`p = 0.377584`, NS) |
| **Mean Prompt Tokens (provider-reported)** | 14,372.5 | **1,716.2** | 5,892.3 | **-88.06%** (`8.37×`, `p = 1.265e-83`) |
| **Median / P95 Prompt Tokens** | 14,514.0 / 17,847.8 | 1,716.0 / 2,009.2 | 5,918.5 / 12,163.9 | **-88.18% / -88.74%** |
| **Total Prompt Tokens** | 7,186,268 | 858,094 | 2,946,165 | **-6,328,174 tokens** |
| **Prompt Tokens / Correct Answer** | 24,866.0 | 2,869.9 | 8,514.9 | **-88.46%** |
| **Median E2E Query Latency** | 16,854.2 ms | **4,673.0 ms** | 9,477.8 ms | **-72.27%** (`p = 2.761e-79`) |
| **P95 E2E Query Latency** | 29,536.2 ms | 16,773.9 ms | 23,677.8 ms | **-43.21%** |
| **Mean Recurring Retrieval Latency** | 0.28 ms | 122.44 ms | 0.00 ms | `+122.16 ms` |
| **Mean One-Time Local Ingestion** | 21.8 ms | 36,468.3 ms | 0.0 ms | Separate (`M = 1` unamortized) |
| **Attributed Inference Tariff Cost** | $29.093504 | $3.724856 | $12.114868 | **-87.20%** |
| **Attributed Cost / Correct Answer** | $0.10066956 | **$0.01245771** | $0.03501407 | **-87.63%** (`8.08×` correct/$) |

![Verified Empirical Profile — EDT-BENCH-003-GBENCH](figures/fig4_edt_bench_003_empirical.svg)

**Methodological and statistical boundaries:**
1. **Exploratory Non-Inferiority Only:** Exact two-tailed McNemar comparison (`b = 57`, `c = 47`, `p = 0.377584`, `95% CI [-1.99, +5.99] pp`) meets the `-3.0 pp` exploratory non-inferiority margin, not confirmatory equivalence or superiority; Oracle outperformed xLMP by `+9.40 pp` (`p = 0.000032`).
2. **Multiple-Testing Category Profile (`Holm-Bonferroni`):** Across the six categories (**Figure 4B**), `single-session-assistant` exhibited a statistically significant deficit (`69.64%` vs. `96.43%`, `-26.79 pp`, raw `p = 0.000061`, `p_adj = 0.000366`) due to bounded-window truncation of verbose multi-paragraph assistant responses. Nominal differences in `temporal-reasoning` (`+10.53 pp`, raw `p = 0.024307`, `p_adj = 0.121533`) and `knowledge-update` (`+8.97 pp`, raw `p = 0.039062`, `p_adj = 0.156250`) do not survive Holm correction and remain exploratory.
3. **Granularity, Ingestion, and Illustration Limits:** Arm A retrieved whole Top-5 sessions while Arm B delivered finer-grained bounded context. Dividing mean local ingestion delta (`36,446.6 ms`) by median query saving (`12,181.2 ms`) yields an *illustrative* mixed-statistic break-even of `~3–4` queries (`2.99`). Idealized quadratic attention scaling ($r^2 \approx 0.0143$ from $r = 0.1194$) is strictly a mathematical illustration, not measured GPU compute or energy. Internal programmatic verification is distinct from external reproduction.

### 7.2 Separate Published Records (`EDT-BENCH-001` & `ExergyNet V5`)

Kept strictly separated from `EDT-BENCH-003` due to different models, corpora, and hardware:
- **Historical `EDT-BENCH-001` ([`doi:10.5281/zenodo.24544305`](https://doi.org/10.5281/zenodo.24544305), `gemini-3.8-flash`):** Across `500` `LongMemEval-S` questions, ExergyNet xLMP achieved `76.20%` (`381/500`) at `2,455.90` mean prompt tokens/query (`11.96×` reduction vs. BM25 `29,382` tokens/query at `56.40%`) versus `74.40%` (`372/500`) for Oracle (exact McNemar `p = 0.474422`, not significant).
- **Published Corpus-Scaling Lineage (`ExergyNet V5`, [`doi:10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817); `exergynet.org/lnes82c.html`):** Across synthetic scaling studies up to `100M` nominal tokens (`V5`) and an independent `10M` holdout evaluation (`LNES-82C`), bounded active context remained near `~800–900` tokens on localized retrieval tasks, while adversarial `10M` testing triggered a pre-specified accuracy floor (`Q_BEND` at `39.5%`), empirically confirming that bounded $K$ without sufficient selection precision violates $\mathcal{F}(q)$.

---

## 8. Type-I Dissipative vs. Prospective Type-II Substrates

Conventional silicon accelerators constitute **Type-I (dissipative) substrates**, where computation strictly consumes electrical energy and rejects heat. Prospective **Type-II (exergonic) computational substrates** investigate physical implementations in which authorized computational state transitions couple to productive energy-conversion or electricity-generating processes. In a Type-II regime, a computation that appears superfluous from a purely informational standpoint could participate in an authorized energy-conversion objective.

Accordingly, CDCP formulates its governing objective generally across feasible authorized policies $\mathcal{F}(q)$ as **net utility maximization**, rather than blind gross-energy minimization $\min E_{\mathrm{gross}}$:

$$\boxed{\max_{\pi \in \mathcal{F}(q)} U_{\mathrm{net}}(\pi)}$$

subject to physical, informational, authority, and boundary resource constraints. On Type-I substrates, maximizing net utility aligns with reducing avoidable surplus $\Sigma_J$; on prospective Type-II substrates, it accommodates separately instrumented electrical output without architectural revision. **No claim is made that any existing Type-I benchmark demonstrates physical Type-II electrical generation or measured joule savings.**

---

## 9. Infrastructure Capacity Implications and Proposed Falsification Program

If upstream demand governance reduces a reducible workload component representing `60%` of capacity demand by `88.06%`, an *illustrative linear sensitivity model* gives remaining demand $100 \times (1 - 0.8806 \times 0.60) = 47.16$ units (`52.84%` gross reduction), excluding selection overhead, fixed serving floors, and nonlinear effects. Capacity planning should therefore be conditioned on governed demand $\mathbf{W}^*$, not unmanaged surplus.

To test CDCP predictions empirically, **eight proposed falsification tracks (`F1–F8`)** define future controlled experiments (no formal timestamped pre-registration or new paid execution is claimed or executed here): (F1) Context sufficiency sweeps mapping policy-conditioned feasible sets $\mathcal{K}_q$; (F2) Matched-granularity strong modern baselines (turn-level BM25, dense reranking, `LLMLingua`, prefix caching); (F3) Multi-query amortization break-even $M^*$; (F4) Localized vs. global corpus scaling under explicit quality gates; (F5) Cross-accelerator and cross-model invariance; (F6) Synchronized full-boundary physical power and exergy instrumentation across $E_{\mathrm{total}}$; (F7) Authority-gate resistance; and (F8) Incompressible negative controls.

---

## 10. Limitations, Disclosure Scope, and Conclusion

**Key limitations:** (1) absence of direct CPU+GPU electrical joule instrumentation across $E_{\mathrm{total}}$; (2) session-level baseline granularity in `EDT-BENCH-003` pending matched turn-level and modern compression baselines; (3) category-specific truncation (`SSA`) and adversarial-density degradation (`Q_BEND`); (4) shared Qwen2.5 generator/judge family in `EDT-BENCH-003`; and (5) pending independent third-party reproduction.

**Disclosure and licensing scope:** This preprint is distributed under the **Creative Commons Attribution 4.0 International (`CC BY 4.0`)** license and adheres to EDT INC's `WHAT-not-HOW` public disclosure standard, presenting mathematical formalisms, verified empirical results, and material negative findings without disclosing proprietary retrieval heuristics, private infrastructure topology, or unpublished patent specifications. Pending patent applications do not establish granted patent rights.

**Conclusion:** Operationalizing conditional computational necessity $\mathcal{N}_q = (\pi^*, \mathbf{W}^*)$ under finite constrained feasibility, reconciling computational surplus $\Sigma_J(q, \pi) = J(\pi) - J^*(q) \geq 0$ with non-overlapping lifecycle expenditure decomposition and generalized selection-cost admissibility, and defining policy-conditioned context sufficiency ($\mathcal{K}_q$) establishes a rigorous foundation for the **Computational Demand Control Plane**. **Computational capacity determines what a system can execute. Computational necessity determines what it should execute.**

---

## References

1. Shannon, C. E. (1948). A Mathematical Theory of Communication. *Bell System Technical Journal*, 27(3), 379–423. [`https://doi.org/10.1002/j.1538-7305.1948.tb01338.x`](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x)
2. Blackwell, D. (1953). Equivalent Comparisons of Experiments. *The Annals of Mathematical Statistics*, 24(2), 265–272. [`https://doi.org/10.1214/aoms/1177729032`](https://doi.org/10.1214/aoms/1177729032)
3. Shannon, C. E. (1959). Coding Theorems for a Discrete Source with a Fidelity Criterion. *IRE International Convention Record*, 4, 142–163.
4. Landauer, R. (1961). Irreversibility and Heat Generation in the Computing Process. *IBM Journal of Research and Development*, 5(3), 183–191. [`https://doi.org/10.1147/rd.53.0183`](https://doi.org/10.1147/rd.53.0183)
5. Howard, R. A. (1966). Information Value Theory. *IEEE Transactions on Systems Science and Cybernetics*, 2(1), 22–26. [`https://doi.org/10.1109/TSSC.1966.300074`](https://doi.org/10.1109/TSSC.1966.300074)
6. Horvitz, E. J. (1989). Reasoning About Beliefs and Actions Under Computational Resource Constraints. *Uncertainty in Artificial Intelligence*, 3, 301–324.
7. Russell, S., & Wefald, E. (1991). Principles of metareasoning. *Artificial Intelligence*, 49(1–3), 361–395. [`https://doi.org/10.1016/0004-3702(91)90015-c`](https://doi.org/10.1016/0004-3702(91)90015-c)
8. Russell, S., & Wefald, E. H. (1991). *Do the Right Thing: Studies in Limited Rationality*. MIT Press. [`https://doi.org/10.7551/mitpress/2474.001.0001`](https://doi.org/10.7551/mitpress/2474.001.0001)
9. Zilberstein, S. (1996). Using Anytime Algorithms in Intelligent Systems. *AI Magazine*, 17(3), 73–83.
10. Tishby, N., Pereira, F. C., & Bialek, W. (1999). The Information Bottleneck Method. *Allerton Conference*, 368–377. [`https://doi.org/10.48550/arXiv.physics/0004057`](https://doi.org/10.48550/arXiv.physics/0004057)
11. Bennett, C. H. (2003). Notes on Landauer's principle, Reversible Computation and Maxwell's Demon. *Studies in History and Philosophy of Modern Physics*, 34(3), 501–510. [`https://doi.org/10.48550/arXiv.physics/0210005`](https://doi.org/10.48550/arXiv.physics/0210005)
12. Bérut, A., et al. (2012). Experimental verification of Landauer's principle linking information and thermodynamics. *Nature*, 483(7388), 187–189. [`https://doi.org/10.1038/nature10872`](https://doi.org/10.1038/nature10872)
13. Graves, A. (2016). Adaptive Computation Time for Recurrent Neural Networks. [`https://doi.org/10.48550/arXiv.1603.08983`](https://doi.org/10.48550/arXiv.1603.08983)
14. Vaswani, A., et al. (2017). Attention Is All You Need. *NeurIPS*. [`https://doi.org/10.48550/arXiv.1706.03762`](https://doi.org/10.48550/arXiv.1706.03762)
15. Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS*. [`https://doi.org/10.48550/arXiv.2005.11401`](https://doi.org/10.48550/arXiv.2005.11401)
16. Dao, T., et al. (2022). FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness. *NeurIPS*. [`https://doi.org/10.48550/arXiv.2205.14135`](https://doi.org/10.48550/arXiv.2205.14135)
17. Leviathan, Y., Kalman, M., & Matias, Y. (2023). Fast Inference from Transformers via Speculative Decoding. *ICML*. [`https://doi.org/10.48550/arXiv.2211.17192`](https://doi.org/10.48550/arXiv.2211.17192)
18. Gündüz, D., et al. (2023). Beyond Transmitting Bits: Context, Semantics, and Task-Oriented Communications. *IEEE JSAC*, 41(1), 5–41. [`https://doi.org/10.1109/jsac.2022.3223408`](https://doi.org/10.1109/jsac.2022.3223408)
19. Kwon, W., et al. (2023). Efficient Memory Management for Large Language Model Serving with PagedAttention. *SOSP*. [`https://doi.org/10.48550/arXiv.2309.06180`](https://doi.org/10.48550/arXiv.2309.06180)
20. Jiang, H., et al. (2023). LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models. *EMNLP*. [`https://doi.org/10.48550/arXiv.2310.05736`](https://doi.org/10.48550/arXiv.2310.05736)
21. Packer, C., et al. (2023). MemGPT: Towards LLMs as Operating Systems. [`https://doi.org/10.48550/arXiv.2310.08560`](https://doi.org/10.48550/arXiv.2310.08560)
22. Zhong, Y., et al. (2024). DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving. *OSDI*. [`https://doi.org/10.48550/arXiv.2401.09670`](https://doi.org/10.48550/arXiv.2401.09670)
23. Wu, D., et al. (2025). LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. *ICLR 2025*. [`https://doi.org/10.48550/arXiv.2410.10813`](https://doi.org/10.48550/arXiv.2410.10813)
24. Ezumba, S., & Bontu, V. (2026). *Memory Grows. Context Does Not Have To. (ExergyNet: Persistent Machine Infrastructure for the 100M-Token Horizon)*. Zenodo v5.0. [`https://doi.org/10.5281/zenodo.24021817`](https://doi.org/10.5281/zenodo.24021817)
25. Ezumba, S. (2026). *ExergyNet Achieves 76.2% Accuracy on LongMemEval-S with 91.6% Lower Context Consumption* (`EDT-BENCH-001`). Zenodo. [`https://doi.org/10.5281/zenodo.24544305`](https://doi.org/10.5281/zenodo.24544305)
26. EDT INC (2026). *ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench (`EDT-BENCH-003-GBENCH`)*. Zenodo. [`https://doi.org/10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204)
