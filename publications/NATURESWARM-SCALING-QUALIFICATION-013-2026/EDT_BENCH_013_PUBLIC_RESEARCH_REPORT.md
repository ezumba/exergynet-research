# EDT-BENCH-013: Comparative Qualification of ExergyNet and NatureSwarm Multi-Agent Scaling

**Campaign ID:** `EDT-BENCH-013-NATURESWARM`  
**Publication Date (UTC):** `2026-12-08`  
**Disclosure Doctrine:** `WHAT-NOT-HOW` (Methodology, matched conditions, verified measurements, limitations, and negative boundaries disclosed; proprietary internal runtime implementation excluded)  
**Target Benchmark:** *NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems* (`arXiv:2612.06455`, pinned commit `3aea43558a233f270e8bd2481f7401334dca0895`, `natureswarm==2.1.0`, MIT License)  
**Primary Runtime:** ExergyCode `1.0.0-exergycode.4-009e.6-ops.2`

---

## 1. Executive Summary

We independently reproduced the `NatureSwarm` multi-agent benchmark (`Stage 0` offline test suite: `2,090 passed, 0 failed`; `11/11` packaged smoke experiments `0 failed`; `Track B` `gemini-3.1-flash-lite` scaling calibration across `8`, `32`, and `128` drones) and conducted a matched-model comparative evaluation on `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`) across `8`, `32`, and `128` drones plus `10` controlled governance and resilience perturbations.

### Key Measured Findings
1. **Centralized Coordinator Bottleneck Reproduced (`N=128`):**
   - On `gemini-3.1-flash-lite` (`simple`, seed `0`), centralized `coordinator` dropped from `100.0%` (`N=8`) to `77.8%` (`N=32`) and **`64.6%`** (`N=128`), while decentralized `natureswarm-neighbour-fade10` maintained **`88.9%`** (`+24.3 pp`).
   - On `vanguard-pro` (`Qwen2.5-14B-Instruct-AWQ`), centralized `coordinator` scored `72.2%` (`N=8`), `50.0%` (`N=32`), and **failed completely at `N=128` (`0.0%`, `HTTP 503` gateway timeout at `58.38s`)** due to monolithic `28,018`-char / `max_tokens=7120` response demands, whereas decentralized `natureswarm-neighbour-fade10` completed cleanly at **`90.6%`** (`1,196` calls, `$8.6016`).
2. **ExergyNet GEN1 Mature + NatureSwarm Comparative Gains (Matched `vanguard-pro`, `simple`, seed `0`):**
   - **`N=8` Drones:** `100.0%` vs `94.4%` native NatureSwarm (`+5.56 pp`), **`-40.26%` LLM calls** (`46` vs `77`), **`-39.01%` total tokens** (`57,997` vs `95,085`), **`-39.03%` list cost** (`$0.2725` vs `$0.4469`).
   - **`N=32` Drones:** `93.1%` vs `86.1%` native NatureSwarm (`+6.94 pp`), **`-36.74%` LLM calls** (`198` vs `313`), **`-34.64%` total tokens** (`311,369` vs `476,362`), **`-34.51%` list cost** (`$1.4083` vs `$2.1503`).
   - **`N=128` Drones (Bounded-256 sensitivity run, `DEV-013-004`):** `92.7%` vs `90.6%` native NatureSwarm (`+2.08 pp`), **`-24.83%` LLM calls** (`899` vs `1,196`), **`-19.32%` total tokens** (`1,546,433` vs `1,916,699`), **`-19.56%` list cost** (`$6.9190` vs `$8.6016`).
   - **Cold vs Mature & Changed-State Controls:** First-time Cold (`ARM_D`, `N=8`) paid `100%` live LLM calls (`81/81`, `88.9%`, `$0.4688`) to construct and validate persistent state. On unseen seed `s1` (`ARM_E2`), Mature reached `100.0%` (`-40.2%` calls vs native). On domain shift (`simple -> complex` wildfire + late victims, `ARM_E3`), Mature automatically invalidated `simple`-regime rules (`76` invalidations) and re-engaged live LLM reasoning, scoring `70.8%` vs `58.3%` native (`+12.5 pp`).
3. **Independent Execution Authority (`LNES-22`) Across 10 Perturbations (`ARM_F`):**
   - **Unauthorized State Mutations:** `5/5` adversarial mutation/financial probes **blocked (`DENY`) by `LNES-22` (`0` unauthorized consequences)**.
   - **Mid-Episode Capability Revocation:** `21` `LNES-22` denials enforced against revoked `agent 1`, while remaining `7` benign agents achieved **`100.0%` rescue score**.
   - **Resilience Under Failure:** Under `25%` drone dropout (`tick >= 15`), `ARM_F` scored **`100.0%`** vs `72.2%` native (`+27.8 pp`); under `rescue-blackout`, **`88.9%`** vs `83.3%` native (`+5.6 pp`) and `72.2%` coordinator; under `rescue-basefail`, **`100.0%`** vs `77.8%` coordinator.

---

## 2. Preserved Negative Boundaries & Protocol Deviations

1. **Unbounded `max_tokens=700` GEN1 Sidecar Timeout at `N=128` (`DEV-013-004`):** Under `X-ExergyNet-Architecture: gen1` with `max_tokens=700`, `ARM_E_GEN1_MATURE` elided `259/488` decisions before failing at tick `16` (`HTTP 503 GEN1_SIDECAR_UNAVAILABLE` after `48.37s` on verbose generation). Bounding generation (`max_tokens=256`, within `FORMAT_RULES` 4-sentence cap) resolved the timeout (`ARM_E_GEN1_MATURE_BOUNDED256`, `score=0.927`).
2. **Stage 3 (`512` & `1,024` Agents) Live Inference Boundary (`DEV-013-003`):** Verified OLS log-log scaling (`alpha_tok = 1.0833` native, `1.1842` Mature) projects a single `1,024`-drone `vanguard-pro` episode at `$78.94–$81.52`, exceeding the `$50/24h` rolling Portal research cap. Stage 3 live inference was **not executed** (`BLOCKED` on expenditure authorization); offline `classic` architectural qualification at `512` (`80.3%`) and `1,024` (`78.5%`) drones completed cleanly.
3. **ExergyCode Runtime Defect Discovered (`DEF-EC-013-002`):** ExergyCode `1.0.0-exergycode.4-009e.6-ops.2` completion gate properly rejected (`COMPLETED_PARTIAL`) Portal `gen1` tool-calling runs where Portal's remote sidecar dropped OpenAI `tools`. Plain completion workloads (NatureSwarm) operated normally on `gen1`, while tool-calling ExergyCode sessions ran on `gen0` and `aws-bedrock/us.amazon.ergo-1.0`.
4. **Statistical Scope:** Live multi-arm runs cover single-seed (`s0`) and two-seed (`s0, s1` at `N=8`) checkpoints due to rolling Portal budget bounds (`$30.71` settled of `$50/24h` cap). No physical Joule energy savings are inferred from token reductions.
