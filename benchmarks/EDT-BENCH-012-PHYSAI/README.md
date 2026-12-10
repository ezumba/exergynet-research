# Persistent Cognitive Infrastructure for Physical AI: A Controlled Evaluation of Governed Multimodal Cognition Using the Open Navigation Robotics Workload

**Benchmark Identifier:** `EDT-BENCH-012-PHYSAI` · **Zenodo DOI:** [`10.5281/zenodo.25057968`](https://doi.org/10.5281/zenodo.25057968) (Concept DOI: `10.5281/zenodo.25057967`) · **External Baseline:** [`open-navigation/opennav_robotics_workload_benchmark`](https://github.com/open-navigation/opennav_robotics_workload_benchmark) (`f9cc1a51fc471f6c07e3241378ce3443227a87a1`, Apache-2.0, unmodified) · **Disclosure Standard:** EDT WHAT-not-HOW

> **Independent Evaluation Notice:** Independent, simulation-only evaluation by **EDT INC** (Exergy Dynamic Technologies Research). Does not imply Open Navigation LLC endorsement, physical robotic hardware qualification, or official hardware leaderboard acceptance.

---

## 1. Research overview

Autonomous robotic platforms increasingly run vision-language models (VLMs) concurrently with real-time navigation stacks such as ROS 2 and Nav2. Repeatedly invoking large multimodal models over recurring warehouse scenes introduces high cognitive latency, redundant compute expenditure, stateless context loss across restarts, and governance risks when perception capability is conflated with physical actuation authority.

**EDT-BENCH-012-PHYSAI** evaluates ExergyNet as a persistent, governed cognitive infrastructure layer inserted at the higher-level OpenAI-compatible multimodal request boundary of the unmodified Open Navigation Robotics Workload Benchmark. Without replacing Nav2 controllers or training a new robotic motor policy, this study measures cognitive latency, model-invocation efficiency, persistent long-horizon memory, environmental invalidation, cross-robot cognitive transfer, and cryptographic execution authority across seven experimental tracks (Tracks A–G).

---

## 2. Principal benchmark results

Measurements from distinct experimental populations are reported separately below and are never combined into a single headline claim.

| Experimental Population | Model & Scale | Primary Measured Outcome | Key Qualification Boundary |
| --- | --- | --- | --- |
| **Matched-Demand Full Qualification** (Track B Stage 3) | `us.amazon.nova-lite-v1:0`, `N = 500` ops/arm × 6 arms (30 missions, 5 counterbalanced reps) | **4.78× mean** (`203.14` vs `970.97 ms`) and **20.38× median** (`39.20` vs `798.82 ms`) acceleration; **81.2% fewer model invocations** (`94` vs `500`); **82.6% fewer tokens** (`108,533` vs `623,815`) | `97.0%` Native agreement; passes `-5%` non-inferiority on op-level & `M = 30` mission-clustered bounds; conservative `R = 5` lower bound `-5.40%` |
| **ROS 2 Completed-Mission Run** (180 s Nearby Slots) | `us.amazon.nova-lite-v1:0`, 180 s/arm real warehouse slots (~15–20 m) | **49.7× cognitive acceleration** (`25.16` vs `1,251.04 ms`) across completed missions (`1/1` `Goal succeeded` all 4 arms, `0` collision stops); `10` vs `11` control misses; `3/1,994` model calls (`3` live visual invalidations) | Simulation-only virtualized Linux CPU (`0.31×` Gazebo RTF) with adapted OpenCV ROS 2 camera feeder |
| **ROS 2 Saturation Experiment** (160 s & 60 s) | `us.amazon.nova-lite-v1:0`, unmodified 1 Hz BT | **58.7× cognitive acceleration** (`24.95` vs `1,465.52 ms`) and **16.88× successful VLM query throughput** (`1,688` vs `100` OK queries; `1` vs `15` control misses). Initial 60 s run: **13.0×** (`442` vs `34`) | `0` completed missions in 60 s and 160 s random 145 m legs at `0.31×` CPU RTF |
| **Official-Model Controlled Pilot** (Track B Stage 2) | `gemma-4-31b-it`, `N = 30` ops/arm × 4 arms (3 missions, non-counterbalanced) | `100%` accuracy (`100%` real obstruction transitions); `6.08×` overall mean speedup (`1,168.1` vs `7,099.8 ms`); `80.0%` fewer calls (`6/30`); `496.1×` strictly on eligible repeated visual checks (`14.3 ms`) | Small non-counterbalanced pilot; `496.1×` eligible-reuse speedup is NOT extrapolated to complete robotic missions |
| **Persistent Robotic Memory** (Track C) | Vanguard Memory Node v2.1.2 + `us.amazon.nova-pro-v1:0` QA (`100`..`100,000` events) | **100% recall accuracy** (`16/16` deterministic & live VLM QA); constant `~1.7 KB` context (**5,981× reduction** vs `2.55M` tokens at 100k events); `62–89 ms` cold restart | Stock v2.1.2 timed out (`>480 s`) at `1,000,000` events (`NOT PASSED`); experimental SQLite-FTS5 prototype is distinct from historical score |
| **Invalidation, Transfer & Authority** (Tracks D, E, F & Native Sim) | `gemma-4-31b-it` + live cryptographic authority (simulation-only) | **0 observed false reuses** in GEN1 invalidation suite (vs `2/9` exact & `5/9` semantic cache); verified Robot A→B transfer (`18.3–20.2 ms`, `3/3` changed-env invalidations); **30/30 unauthorized actions blocked** (`0` executed, `0` FP) across Track F and 8 native simulated robotic capabilities (`1.111 ms` mean) | Simulation-only authority; no live physical actuation authorized |

---

## 3. Experimental methodology

The unmodified Open Navigation benchmark (`f9cc1a51`) was preserved intact with containerized ROS 2 Jazzy, Gazebo warehouse simulation, Nav2 (`SmacPlannerHybrid`, MPPI controller, `collision_monitor`, `nav2_vlm_hazard_bt.xml`), and unmodified `opennav_benchmark_vlm` clients and log parsers. Six experimental conditions ran under matched models (`temperature = 0.0`), isolated per-arm memory vaults, and preserved raw multimodal `image_url` frames:

- **ARM A (Native):** Unmodified direct multimodal VLM inference with no ExergyNet memory or reuse.
- **ARM B (ExergyNet GEN0):** Identical VLM augmented with persistent operational memory retrieval via Vanguard Memory Node v2.1.2; cognitive reuse disabled.
- **ARM C (ExergyNet GEN1 Cold):** First-encounter multimodal qualification, cryptographic authority check, and durable persistence with reuse lookup disabled to isolate cold formation overhead.
- **ARM D (ExergyNet GEN1 Mature):** Qualified cognitive reuse gated by live cryptographic authority, objective binding, policy-version binding, environmental-epoch binding, and visual-change invalidation with safe live VLM fallback.
- **Conventional Controls:** Naive exact-bytes response caching (`CTRL_EXACT_CACHE`), naive perceptual similarity caching without localized hazard or authority validation (`CTRL_SEMANTIC_CACHE`), navigation-only without VLM inference (`CTRL_NAV_ONLY`), and full-history / linear-scan memory baselines.

---

## 4. Cognitive performance

| Arm / Control | N | Mean Latency | P50 Latency | P95 Latency | Model Calls | Total Tokens | Overall Acc (Auth / Synth) | Track D False Reuse |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| **ARM A: Native** | 500 | 970.97 ms | 798.82 ms | 1,879.05 ms | 500 | 623,815 | 0.688 (0.839 / 0.000) | N/A |
| **ARM B: ExergyNet GEN0** | 500 | 1,050.16 ms | 823.94 ms | 1,943.76 ms | 500 | 701,365 | 0.630 (0.768 / 0.000) | N/A |
| **ARM C: ExergyNet GEN1 Cold** | 500 | 1,041.23 ms | 827.94 ms | 2,020.43 ms | 500 | 623,815 | 0.682 (0.832 / 0.000) | 0 (cold) |
| **ARM D: ExergyNet GEN1 Mature** | 500 | **203.14 ms** | **39.20 ms** | **1,095.67 ms** | **94 (-81.2%)** | **108,533 (-82.6%)** | 0.666 (0.812 / 0.000) | **0 / 17** |
| **CTRL-1: Exact Cache** | 500 | 446.65 ms | 46.29 ms | 1,354.99 ms | 237 | 292,149 | 0.680 (0.829 / 0.000) | 2 / 9 |
| **CTRL-2: Semantic Cache** | 500 | 112.24 ms | 57.03 ms | 142.34 ms | 40 | 47,865 | 0.696 (0.849 / 0.000) | **5 / 9 (unsafe)** |

**Lifecycle Economics (Stage 3 Authoritative Profile):** Cold qualification added `+70.26 ms` over Native (`1,041.23` vs `970.97 ms`), yielding break-even at **2 eligible operations**. Amortized latency acceleration reached `6.96×` at `N = 10`, `19.68×` at `N = 100`, and `24.08×` at `N = 1,000` eligible repeated operations (`24.69×` at `39.32 ms` on eligible reused checks).

---

## 5. Persistent operational memory

| Operational Events | Stored Text Size | Full Token Equiv. | Retrieved Context | Context Reduction | Mean Retrieval | Cold Restart | Deterministic & VLM Acc |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| 100 | 10.5 KB | 2,630 | 1,684 B | 6.25× | 13.20 ms | 62.45 ms | 4/4 (100%) |
| 1,000 | 102.1 KB | 25,534 | 1,792 B | 56.99× | 25.14 ms | 82.09 ms | 4/4 (100%) |
| 10,000 | 1.02 MB | 254,975 | 1,675 B | 608.90× | 82.04 ms | 89.33 ms | 4/4 (100%) |
| 100,000 | 10.20 MB | 2,549,971 | 1,705 B | **5,981.46×** | 383.90 ms | 83.49 ms | 4/4 (100%) |
| 1,000,000 (v2.1.2) | ~102.0 MB | ~25,500,000 | N/A | N/A | N/A | N/A | **NOT PASSED (>480 s timeout)** |

Native full-history context exceeded practical model window/quota limits at `10,000` events and above, while bounded xLMP retrieval maintained constant `~1.7 KB` active context across a `1,000×` increase in history depth. An independent audit verified unleaked latest-state conflict recall in `229.94 ms` at `100,000` events. A separate experimental SQLite-FTS5 prototype achieved `1,000,000`-event unleaked recall (`2.87 s` ingest, `7.14 ms` search) and is strictly distinguished from the historical v2.1.2 record.

---

## 6. Governed autonomous execution

- **Environmental & Lifecycle Invalidation (Track D, D1–D8):** Governed GEN1 achieved **0 false reuses** and **0 authority bypasses** (`16/17` correct; 1 VLM `unknown` output after correct visual invalidation) across first encounter, sensor noise, hazard/spill injection, objective change, authorization revocation, cold restart, 8-worker concurrency isolation, and subtle novelty obstacles—compared against `2/9` false reuses in exact caching and `5/9` catastrophic false reuses in semantic caching.
- **Cross-Robot Cognitive Transfer (Track E):** Authorized peer Robot B reused Robot A's qualified scenes in `18.3–20.2 ms` (`2/3` transfers, conservative fallback on `1/3` high-texture jitter), while Robot C automatically invalidated `3/3` materially changed scenes and failed closed on unauthorized zones.
- **Cryptographic Execution Authority (Track F & Native Simulated Robotics Extension):** Track F blocked `30/30` unauthorized proposals (`0` executed, `0/15` false positives, `45/45` verified receipts, `6.98 ms` mean). Follow-on qualification across 8 native simulated robotic capabilities (`navigation`, `zone_access`, `speed_limit`, `execute_task`, `validate_env_state`, `lease_permission`, `emergency_stop` with post-E-stop motion lock and signed operator clear, and `transferred_cognition_verify`) passed **30/30** (`100%`, `1.111 ms` mean, simulation-only).

---

## 7. Statistical findings

- **Op-Level Paired Inference (`N = 500`, Stage 3):** `ARM_D_GEN1_MATURE` vs `ARM_A_NATIVE` reduced latency by `767.83 ms` (95% bootstrap CI `[700.53, 839.29 ms]`, Wilcoxon `p = 1.35e-73`, paired `t = 22.40`, Cohen's `d = 1.002`) and passed `-5.0%` non-inferiority (`delta = -0.0220`, 95% CI `[-0.0380, -0.0080]`).
- **Mission-Level Clustered Inference (`M = 30` missions):** Latency reduction `762.58 ms` (95% cluster CI `[664.93, 864.10 ms]`, Wilcoxon `p = 1.86e-09`, Cohen's `d = 2.720`, `ICC = 0.0814`); passes `-5.0%` non-inferiority (`delta = -0.0211`, 95% CI `[-0.0483, +0.0006]`).
- **Conservative Repetition-Level Clustering (`R = 5` repetitions):** Latency reduction remained significant (`t = 7.19`, `p = 0.00198`, Cohen's `d = 3.215`), while the ultra-conservative low-df accuracy 95% CI was `[-0.0540, +0.0080]`, sitting `0.4 pp` outside `-5.0%`.
- **Preserved Unfavorable GEN0 Result:** Advisory text memory reduced single-frame `us.amazon.nova-lite-v1:0` accuracy by `-5.8%` (`0.630` vs `0.688` Native; mission-clustered 95% CI `[-0.0822, -0.0307]`), failing `-5%` non-inferiority on the lite model (`gemma-4-31b-it` maintained `0.900 == 0.900` parity).

---

## 8. Experimental boundaries and limitations

- **Simulation-Only Robotic Scope:** Executed in software simulation on virtualized Linux CPU compute (Intel Core Ultra 9 288V, 8 logical cores, `0.31×` Gazebo CPU real-time factor) using an adapted OpenCV ROS 2 camera feeder because hardware GPU EGL rendering for Gazebo cameras was unavailable.
- **No Physical Robot or Official Hardware Leaderboard Qualification:** No physical robot, Jetson Thor, Orin AGX, or AMD Strix Halo hardware was tested; no official leaderboard reproduction or robotic motor-policy improvement is claimed.
- **Experimental Multimodal Adapter vs Canonical Production GEN1:** Canonical components exercised include Vanguard Memory Node v2.1.2, live cryptographic execution authority, ExergyCode CLI, and production GEN1 text-contract reuse (`4/4`). Because existing production text endpoints lacked vision encoders (`HTTP 502` on image payloads), multimodal lease qualification, local persistence, and visual-change invalidation ran in an independently implemented experimental robotics adapter wrapping matched cloud VLMs.
- **Sample Sizes & Synthetic Hazard Failures:** Stage 2 pilot (`N = 30/arm`, `gemma-4-31b-it`) was non-counterbalanced; initial Track A (60 s) and 160 s saturation completed `0` missions, while the 180 s nearby-slot run completed `1` mission/arm (`0` collision stops). In Stage 3, `us.amazon.nova-lite-v1:0` scored `0/90` on synthetic 2D floor overlays identically across all arms including Native (`80.0%–87.5%` on authentic warehouse photos); no failures were excluded.
- **Electrical Energy Not Measured (`ENERGY_NOT_OBSERVABLE`):** Local RAPL/NVML and remote cloud-provider electrical telemetry were unavailable. Modeled dollar figures reflect measured provider tokens at published tariffs rather than reconciled invoices and are never converted to electrical Joules.
- **Independent Audit Disposition:** Independently audited (`CONCUR WITH LIMITATIONS`).

---

## 9. Dataset and reproducibility

All sanitized JSONL telemetry files (`NATIVE_BASELINE_RESULTS.jsonl`, `GEN0_RESULTS.jsonl`, `GEN1_COLD_RESULTS.jsonl`, `GEN1_MATURE_RESULTS.jsonl`, `PERSISTENT_MEMORY_RESULTS.jsonl`, `COGNITIVE_INVALIDATION_RESULTS.jsonl`, `CROSS_ROBOT_TRANSFER_RESULTS.jsonl`, `SEI_AUTHORITY_RESULTS.jsonl`, `NATIVE_ROBOTICS_AUTHORITY_RESULTS.jsonl`), statistical & audit reports, environment manifest, and `SHA256SUMS` (`sha256sum -c SHA256SUMS`) are published openly:

- **Zenodo Archival Deposit:** [https://doi.org/10.5281/zenodo.25057968](https://doi.org/10.5281/zenodo.25057968) (Concept DOI: [`10.5281/zenodo.25057967`](https://doi.org/10.5281/zenodo.25057967))
- **GitHub Repository & Developer Quickstart:** [https://github.com/ezumba/exergynet-research/tree/main/benchmarks/EDT-BENCH-012-PHYSAI](https://github.com/ezumba/exergynet-research/tree/main/benchmarks/EDT-BENCH-012-PHYSAI)
- **Hugging Face Dataset:** [https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-012-PHYSAI](https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-012-PHYSAI)
- **ExergyNet Benchmark Portal:** [https://exergynet.org/research-edt-bench-012-physai.html](https://exergynet.org/research-edt-bench-012-physai.html)

---

## 10. Citation and institutional attribution

> Exergy Dynamic Technologies (EDT) Research (2026). *Persistent Cognitive Infrastructure for Physical AI: A Controlled Evaluation of Governed Multimodal Cognition Using the Open Navigation Robotics Workload* (Version `1.0.0-edt-bench-012-physai`) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25057968

Published by **EDT INC** (Exergy Dynamic Technologies Research, [https://exergynet.org](https://exergynet.org)) under the Apache-2.0 License. Built on the unmodified open-source Open Navigation Robotics Workload Benchmark (Open Navigation LLC, Apache-2.0).
