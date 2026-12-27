# Computational Productivity Beyond Model Scaling: An Empirical Evaluation of Persistent Computational Reuse, Lifecycle Amortization and Physical Energy Reduction in ExergyNet GEN1

**Authors:** EDT Research Group (ExergyNet)  
**Date:** December 2026  
**License:** CC BY 4.0 (Authorized Public Research Materials Only; Proprietary Software Excluded)  
**Companion Data DOIs:** `10.5281/zenodo.24901526` (CORE R2), `10.5281/zenodo.24901528` (Competitive Baselines), `10.5281/zenodo.24901532` (ACQ-004 Energy), `10.5281/zenodo.24901534` (Energy Telemetry), `10.5281/zenodo.24685204` (LongMemEval-S)

## Abstract
Large language model deployments invoke full neural inference repeatedly on recurring structured obligations, causing inference expenditure and GPU energy consumption to scale linearly with request volume. This study evaluates **ExergyNet GEN1** as **computational infrastructure**—distinct from an inference model—that governs execution demand, validates reusable deterministic computation, and falls back to neural inference or explicit escalation for open-ended and ambiguous workloads. We report two primary bounded findings: (1) on the `720`-item unseen confirmatory `CORE R2` benchmark, GEN1 achieved **`99.861%`** aggregate correctness (`719/720`, `619/620` productive outcomes) and **`7,332.1251`** productive outcomes per attributed lifecycle dollar ($C_{\text{life}} = \$0.084423$), yielding **`20.2940×`** Conventional productivity (`361.2952` outcomes/USD) and **`9.9723×`** GEN0 productivity (`735.2509` outcomes/USD) while cutting inference debit by **`88.978%`** and model invocations by **`73.871%`** vs GEN0; and (2) across `192` unseen evaluations on AWS Bedrock `GPT-OSS 20B`, GEN1 achieved **`100.0%`** correctness (`192/192` vs `163/192` Conventional) with a directly observed economic crossover at **`N = 2`** executions. Across eight strictly separated evidence classes—including five-model portability (`56/60` correctness, `-56.67%` calls, `-45.73%` canonical-tariff cost from `$0.043571` to `$0.023644`), `Nova 2 Lite` amortization (`192/192` vs `37/192`, favorable at `N = 4–7`), a `36`-task pure-prose pilot (`10/10` compilable families synthesized, `-91.67%` mature calls, `-92.10%` mature inference cost), `W11` organizational composition, `W16` `40`-episode simulation, `LongMemEval-S` retrieval (`14/24` vs `10/24`, non-significant McNemar `p = 0.2188`), and `ACQ-004 V2` Tesla T4 NVML physical energy (`62.1946 J/item` lifecycle-inclusive vs `182.0364 J/item` Conventional, `-65.83%`; `64.8987` vs `234.0468 J/correct`, `-72.27%`)—GEN1 demonstrates reproducible infrastructure gains within explicitly qualified boundaries.

## 1. Foundational Scientific Framework
Conventional LLM execution pipelines treat every task as a fresh autoregressive generation request. Prior ExergyNet publications decoupled persistent memory growth from active prompt tokens (`10.5281/zenodo.24685204`) and established pre-execution demand governance (`10.5281/zenodo.24901526`, `24901528`, `24901532`). ExergyNet GEN1 extends these layers by qualifying persistent computational reuse and composition while holding underlying model weights, inputs, and deterministic grading constant across comparison arms. Unlike exact-response memoization—which matches verbatim inputs without parameterized generalization and was not tested against an external optimized memoizer here—GEN1 reuses validated parameterized computations across unseen inputs.

## 2. Mathematical Definitions and Accounting Formalism
Monetary expenditure is denoted **$C$** (USD) and physical energy is denoted **$E$** (Joules):
- **Verified Productive Outcomes ($C_+$):** Correct items across productive task strata (excluding adversarial/isolation probes).
- **Aggregate vs Productive Correctness:** Aggregate correctness spans all `720` items in `CORE R2`; productive correctness spans `620` productive items; `100` adversarial/isolation outcomes verify policy refusal and isolation.
- **Single-Counted Expenditure Components ($C_{\text{life}} = C_{\text{infer}} + C_{\text{construct}} + C_{\text{infra}}$):** Attributed inference expenditure ($C_{\text{infer}}$), modeled local execution/verification/storage overhead ($C_{\text{infra}}$), operator construction expenditure ($C_{\text{construct}}$), upfront warming expenditure ($C_{\text{warm}}, E_{\text{warm}}$), and marginal execution expenditure ($C_{\text{marg}}, E_{\text{marg}}$), counted exactly once without double counting.
- **Computational Productivity & Energy Efficiency:** $\Pi = C_+ / C_{\text{life}}$ and $E_{\text{correct}} = E_{\text{GPU}} / C_{\text{correct}}$ at the GPU-board boundary.

## 3. Eight Separated Evidence Classes & Uniqueness Boundaries
1. **Class 1 (`CORE R2` Unseen Confirmatory, `n=720`/arm, `vanguard-pro`):** `720/720` unique item IDs across `132` distinct clusters and `7` strata (`W1..W7`); disjoint parameter/domain instances from `R1` (`2,880` items).
2. **Class 2 (Five-Model Portability, `n=12`/model, `60` paired evals):** Canonical tariffs applied (`$0.043571` Conv vs `$0.023644` GEN1, `-45.73%`).
3. **Class 3 (Bedrock `192`-Depth Amortization & Adjacent Crossover `N=1..7`):** `192` distinct unseen temperature values on `GPT-OSS 20B` & `Nova 2 Lite`.
4. **Class 4 (Formula-Guided Industrial Synthesis, `n=24`):** Explicit formula/dictionary cues in specs; strictly separated from pure-prose synthesis.
5. **Class 5 (Pure-Prose Heterogeneous Pilot, `n=36`, `12` families):** `36/36` unique natural-language prompts across `12` independent families (`3`/family; `84` frozen tasks unexecuted).
6. **Class 6 (`W11` Organizational Composition & `W16` Simulated Utility):** Bounded functional `W11` DAG qualification and `40`-episode `W16` simulation (financial execution disabled).
7. **Class 7 (`LongMemEval-S`, `n=24` stratified):** Discloses Part 1 (`256` max tokens) vs Part 2 (`512` max tokens) asymmetry.
8. **Class 8 (`ACQ-004 V2` Physical GPU Energy):** NVIDIA Tesla T4 (`15,360 MiB`, `Qwen2.5-14B-Instruct 4-bit NF4`, `10 Hz` NVML GPU-board boundary, `n=72`/arm × `2` runs; warming `13.939 s` at `67.7 W` mean / `81.05 W` peak and `14.021 s` at `67.27 W` mean / `73.69 W` peak, `945.112 J` mean warming).

## 4. `CORE R2` Unseen Confirmatory Results & Infrastructure Sensitivity
- **Conventional:** `632/720` (`87.778%`), `532` productive (`85.806%`), `100/100` `W5`, `620` calls, $C_{\text{infer}}=\$1.472336$, $C_{\text{infra}}=\$0.000144$, $C_{\text{life}}=\$1.472480$, $\Pi=361.2952$.
- **GEN0 (`xLMP+VMN`):** `626/720` (`86.944%`), `526` productive (`84.839%`), `100/100` `W5`, `620` calls, $C_{\text{infer}}=\$0.715080$, $C_{\text{infra}}=\$0.000322$, $C_{\text{life}}=\$0.715402$, $\Pi=735.2509$.
- **GEN1 Cold:** `719/720` (`99.861%`), `619` productive (`99.839%`), `100/100` `W5`, `162` calls (`-73.871%`), $C_{\text{infer}}=\$0.078816$ (`-88.978%` vs GEN0), $C_{\text{infra}}=\$0.005607$, $C_{\text{life}}=\$0.084423$, $\Pi=7,332.1251$ (`20.2940×` Conv, `9.9723×` GEN0).
- **GEN1 Mature:** `719/720` (`99.861%`), `619` productive, `151` eval + `11` warm calls, $C_{\text{infer}}=\$0.078816$ (`$0.071576` eval + `$0.007240` warm), $C_{\text{infra}}=\$0.005722$, $C_{\text{life}}=\$0.084538$, $\Pi=7,322.1510$.
- **Aggregate Correctness Uplift:** **`+12.917 pp`** vs GEN0 (`95% CI [+4.560, +21.429] pp`) and **`+12.083 pp`** vs Conventional (`95% CI [+3.226, +21.102] pp`), cluster-bootstrap (`2,000` reps, `132` clusters). Campaign ledger scope: `4,723,484 uUSDC` (`$4.723484`) across all campaign runs (`0 uUSDC` discrepancy).
- **Analytical Infrastructure Sensitivity Scenarios (Not Measured Experiments):** Holding `619` productive outcomes and Conventional `$1.472480` constant, varying GEN1 Cold modeled $C_{\text{infra}}$ from `$0.005607` (`1×`) to `$0.056070` (`10×`) and `$0.560700` (`100×`) yields **`20.2940×`** (`1×`), **`12.7017×`** (`10×`), and **`2.6790×`** (`100×`) productivity advantage vs Conventional.

## 5. Portability, Amortization, Pure-Prose, Energy & Retrieval Summary
- **5-Model Portability (`n=60`):** `56/60` both arms, `26` vs `60` calls (`-56.67%`), `$0.023644` vs `$0.043571` (`-45.73%`). `Nova 2 Lite` multi-op `N=12` net negative (`$0.000936` vs `$0.000668`) preserved.
- **Bedrock `192` & Crossover:** `GPT-OSS 20B` `192/192` vs `163/192`, direct crossover **`N=2`** (`N=1` false, `N=2` true); `Nova 2 Lite` `192/192` vs `37/192`, favorable across **`N=4–7`** (`N<4` unprobed).
- **Pure-Prose Pilot (`n=36`, `12` families):** `36/36` all arms; GEN1 Cold `20` calls (`$0.003223`, `+3.5%` cold premium vs Conv `$0.003114`, `10/10` compiled); GEN1 Mature `3` calls (`-91.67%`), `$0.000246` (`-92.10%`). Analytical projection: $C_{\text{conv}}(N) = N \times 0.003114$ vs $C_{\text{gen1}}(N) = 0.003223 + (N - 1) \times 0.000246$.
- **`ACQ-004 V2` (T4 NVML, `n=72`):** Conv `182.0364 J/item` (`234.0468 J/correct`), GEN0 `96.3876` (`110.1573`), GEN1 Cold `55.4779` (`57.8900`), GEN1 Mature Gross `62.1946` (`64.8987`, `-65.83%` per item / `-72.27%` per correct), GEN1 Mature Marginal `49.0680` (`51.2014`).
- **`LongMemEval-S` (`n=24`):** VMN `14/24` (`58.33%`, `-89.08%` tokens) vs BM25 `10/24` (`41.67%`) and Oracle `10/24`, McNemar `p = 0.2188` (statistical superiority **not established**).
- **Campaign Expenditure & Independent Audit:** Total attributed spend `$0.935421` (`$0.271562` promo + `$0.663859` canonical BYOK, `$0.00` cash). Raw empirical records underwent a separated independent EDT evidence audit (distinct from external experimental replication).

## References
1. ExergyNet Research (2026). *CORE R2 Confirmatory Cognitive Productivity Evidence*. Zenodo. `10.5281/zenodo.24901526`.
2. ExergyNet Research (2026). *Competitive Baseline Qualification Dataset*. Zenodo. `10.5281/zenodo.24901528`.
3. ExergyNet Research (2026). *ACQ-004 Physical GPU Energy Qualification on Tesla T4*. Zenodo. `10.5281/zenodo.24901532`.
4. ExergyNet Research (2026). *EPIES Track F Energy Instrumentation Specification*. Zenodo. `10.5281/zenodo.24901534`.
5. ExergyNet Research (2026). *EDT-BENCH-003 LongMemEval-S Persistent Memory Evaluation*. Zenodo. `10.5281/zenodo.24685204`.
