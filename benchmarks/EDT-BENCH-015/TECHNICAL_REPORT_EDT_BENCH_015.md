# EDT-BENCH-015: History-Independent Cognitive Scaling and Physical AI Qualification

**Publisher:** EDT INC  
**Benchmark Identifier:** `EDT-BENCH-015`  
**Date:** `2026-12-11`  
**Disposition:** `QUALIFIED WITH LIMITATIONS`  

> **Evaluation Boundary Notice:** Independent simulation-only and offline-replay evaluation by **EDT INC** (Exergy Dynamic Technologies Research). Physical electrical energy (`ENERGY_NOT_OBSERVABLE`, `null` on virtualized host) was not measured, `100,000,000` events was not executed on single-host storage, and closed-loop simulation (`EDT-NEW-134M-GAZEBO-V1`) is a new Gazebo warehouse corridor configuration rather than an exact DrivingBench reproduction or physical vehicle safety qualification.

---

## Abstract

We evaluate whether persistent cognitive infrastructure can decouple model-facing token expenditure (`T`) and cognitive decision latency (`L`) from accumulated historical experience (`H`) across `100` to `10,000,000` operational events and four independent domains—without requiring a physical vehicle platform. Across eight experimental configurations—including native full-history prompting, current-observation-only baselines, linear-scan BM25 RAG, optimized indexed SQLite FTS5 RAG, provider prompt caching, ExergyNet GEN0 (`xLMP` bounded historical access), and ExergyNet GEN1 (verified cognitive reuse with cryptographic authority enforcement)—we report all measured outcomes, including failed acceptance criteria and boundaries.

Under fixed-budget bounded retrieval (`top_k=1`), ExergyNet GEN0 sustained `100%` decision accuracy from `H = 1,000` (`137` tokens) to `H = 1,000,000` (`140` tokens, `+2.19%`) and `H = 10,000,000` (`141` tokens, `+2.92%`), whereas native full-history hit context capacity limits at `H >= 10,000` and current-observation-only scored `0.0%` on history-dependent tasks (McNemar `p < 1e-7`, passing `-5.0 pp` non-inferiority). However, **preregistered acceptance criterion `AC-02` (`<= 20%` GEN0 relative retrieval latency growth from `H1` to `H4`) FAILED**: while absolute median retrieval stayed sub-`10 ms` (`1.635 ms` -> `7.934 ms` `R=3` search; `5.384 ms` -> `7.938 ms` fixed-budget search+recall, `+47.4%` relative), logarithmic growth (`~4.06 ms/decade`) exceeded the `20%` percentage cap. Optimized indexed RAG (`ARM_C2`) matched sub-millisecond search (`0.867 ms` at `1M`) and bounded tokens (`132 -> 137`), but required full model inference (`823.9–1,184.8 ms` total) and lacked cryptographic tamper rejection and authority gating. ExergyNet GEN1 Mature elided `100%` of model invocations on eligible reuse (`10.40–20.64 ms` median, `0` critical false reuse across `3,233` adversarial invalidation cases; exact `95%` Clopper-Pearson upper bound `<= 0.000926 = 0.093%`). In unpaused closed-loop Gazebo simulation (`1–50 Hz`), GEN1 Mature achieved `0.0%` deadline misses from `1 Hz` through `20 Hz` (`16.23–18.73 ms` median vs `841–1,115 ms` native; `53.0x` speedup at `10 Hz` on equivalent workloads, `0` collisions), encountering its boundary at `50 Hz` (`20 ms` deadline, `80.0%` misses).

---

## 1. Core Architectural Separation

ExergyNet separates physical AI decision-making into three independent layers:
1. **Bounded Historical Access (GEN0 / xLMP):** Accesses relevant historical intelligence without expanding model-facing context proportionally to `H`.
2. **Verified Cognitive Reuse (GEN1):** Reuses previously verified cognitive outcomes only when validity conditions (scene state, route objective, policy, environmental epoch, TTL, integrity) hold, invalidating immediately upon change.
3. **Independent Actuator Authority & Safety Control:** Capability and cognitive verification remain separated from execution authorization and deterministic low-level safety controllers.

---

## 2. Phase A: Offline Historical Scaling (`H = 100` to `10,000,000`)

Evaluated across `H0 = 100`, `H1 = 1,000`, `H1.5 = 4,000`, `H2 = 10,000`, `H3 = 100,000`, `H4 = 1,000,000` (`R = 3` corpus seeds), and extended `H5 = 10,000,000` (`R = 1` seed; `1.059 GB` raw text) across matched `vanguard-pro`, `claude-sonnet-4-6` (including native prompt caching), and `gpt-6-astra`. Both the original unrestricted `top_k=2` retrieval run (`137 -> 205` tokens across the 1-shard to multi-shard boundary) and the subsequent fixed-budget `top_k=1` run (`137 -> 141` tokens) are preserved.

| Architecture | `H = 100` | `H = 1,000` | `H = 10,000` | `H = 100,000` | `H = 1,000,000` | `H = 10,000,000` |
|---|---|---|---|---|---|---|
| **Native Full History (`ARM_A`)** | `100%` (`6,200` tok, `1,050 ms`) | `100%` (`59,460` tok, `2,223 ms`) | `CAPACITY_FAILURE` | `CAPACITY_FAILURE` | `CAPACITY_FAILURE` | `CAPACITY_FAILURE` |
| **Native Current-Obs Only (`ARM_B`)** | `0%` (`111` tok, `570 ms`) | `0%` (`111` tok, `646 ms`) | `0%` (`111` tok, `525 ms`) | `0%` (`111` tok, `570 ms`) | `0%` (`111` tok, `555 ms`) | — |
| **Linear BM25 RAG (`ARM_C`)** | `100%` (`0.025 ms` search) | `100%` (`0.516 ms` search) | `100%` (`5.246 ms` search) | `100%` (`52.38 ms` search) | `100%` (`371.6 ms` ret) | `INFEASIBLE` |
| **Indexed FTS5 RAG (`ARM_C2`)** | `100%` (`0.044 ms` ret, `1,002 ms` tot) | `100%` (`0.068 ms` ret, `989 ms` tot) | `100%` (`0.392 ms` ret, `824 ms` tot) | `100%` (`0.562 ms` ret, `837 ms` tot) | `100%` (`0.867 ms` ret, `946 ms` tot) | `100%` (`1.341 ms` ret, `1,185 ms` tot) |
| **ExergyNet GEN0 `top_k=1` (`ARM_E`)** | `100%` (`136` tok, `2.79 ms` ret) | `100%` (`137` tok, `5.38 ms` ret) | `100%` (`137` tok, `2.14 ms` search) | `100%` (`138` tok, `4.15 ms` search) | `100%` (`140` tok, `7.94 ms` ret) | `100%` (`141` tok, `17.59 ms` ret) |
| **ExergyNet GEN1 Mature (`ARM_G`)** | `100%` (`21.0 ms`, `0` reuse calls) | `100%` (`13.8 ms`, `0` reuse calls) | `100%` (`12.0 ms`, `0` reuse calls) | `100%` (`23.8 ms`, `0` reuse calls) | `100%` (`20.2 ms`, `0` reuse calls) | `100%` (`20.9 ms`, `0` reuse calls) |

- **Native Provider Prompt Caching (`ARM_D`, `claude-sonnet-4-6`):** `100%` at `H=100` (`815.5 ms`) and `H=1,000` (`1,748 ms`, `59,460` cached tokens), hitting `CAPACITY_FAILURE_CONTEXT_LIMIT` at `H >= 10,000`.
- **Cross-Provider GEN0 Verification (`claude-sonnet-4-6` & `gpt-6-astra`):** `100%` accuracy at both `H=1,000` and `H=1,000,000`.
- **Failed Acceptance Criterion (`AC-02`):** Pre-remediation GEN0 retrieval scaled `+2,327%` (`45.20 -> 1,097.15 ms`); post-remediation search scaled `1.635 -> 7.934 ms` (`+385.3%`) and `top_k=1` retrieval scaled `5.384 -> 7.938 ms` (`+47.4%`), failing the `<= 20%` relative target despite sub-`10 ms` medians. Cold-cache max retrieval spikes (`544.7–960.6 ms` at `1M`, `4,588.6 ms` at `10M`) are preserved.

---

## 3. Phase B: Closed-Loop Unpaused Gazebo Simulation (`1 Hz` to `50 Hz`)

Conducted in a new reproducible `134.0 m` warehouse corridor course (`EDT-NEW-134M-GAZEBO-V1`, simulation-only, not claimed as DrivingBench reproduction) using unpaused ROS 2 Jazzy + Gazebo + Nav2 with an independent deterministic safety controller (`0` collisions across all runs). In the extended full-course GEN1 Mature run, the AMR completed the full **`134.01 m`** route (`course_completed_134m: true`, `757.01 s`, `0` collisions, `0.971 m` min obstacle separation) while executing `7,153` live `10 Hz` cognitive checks (`0.14%` miss rate, `23.40 ms` median, `0` model invocations after cold seeding).

| Frequency (Deadline) | Native (`ARM_A`) Misses / Med | GEN0 (`ARM_E`) Misses / Med | GEN1 Cold (`ARM_F`) Misses / Med | GEN1 Mature (`ARM_G`) Misses / Med |
|---|---|---|---|---|
| `1 Hz` (`1000 ms`) | `50.0%` / `1115.4 ms` | `75.0%` / `1074.0 ms` | `25.0%` / `889.5 ms` | **`0.0%` / `18.73 ms`** |
| `5 Hz` (`200 ms`) | `100.0%` / `889.0 ms` | `100.0%` / `910.4 ms` | `100.0%` / `881.5 ms` | **`0.0%` / `18.15 ms`** |
| `10 Hz` (`100 ms`) | `100.0%` / `859.8 ms` | `100.0%` / `842.4 ms` | `100.0%` / `857.5 ms` | **`0.0%` / `16.23 ms` (`53.0x`)`** |
| `20 Hz` (`50 ms`) | `100.0%` / `871.4 ms` | `100.0%` / `974.2 ms` | `100.0%` / `852.0 ms` | **`0.0%` / `18.00 ms`** |
| `50 Hz` (`20 ms`) | `100.0%` / `841.4 ms` | `100.0%` / `1266.8 ms` | `100.0%` / `952.7 ms` | **`80.0%` / `24.33 ms` (boundary)** |

At `10 Hz` (`27.5 m/s` highway reference speed), cognitive waiting exposure drops from `23.64 m` (Native, `859.8 ms`) to `0.45 m` (GEN1 Mature, `16.23 ms`), distinct from safety-controller stopping distance.

---

## 4. Phase C, D & E: Invalidation (`3,233` Cases), Recovery & Cross-Domain Generalization

- **Adversarial Invalidation (Phase C):** `38 / 38` core/stress + `3,200 / 3,200` independently sampled critical perturbation cases passed; **`0 / 3,233` critical false reuse** (`95%` Clopper-Pearson upper bound `<= 0.000926 = 0.093%` over `400` seeded base contracts); `100%` unauthorized instruction & revoked authorization denial.
- **Persistence, Concurrency & Recovery (Phase D):** `10 / 10` recovery & concurrency classes passed (`0` duplicate executions, `0` stale exposures), including runtime session-continuation remediation and E2E regression qualification.
- **Cross-Domain Generalization (Phase E — Equivalent Matched Workloads, Non-Blended):**
  - *Warehouse Robotics Multimodal (`12` ops/arm):* `100%` accuracy; GEN1 Mature `12.96 ms` med (`4/12` calls) vs matched Native `741.78 ms` (`12/12` calls) = **`57.2x`**.
  - *Industrial Process Decisions (`12` ops/arm):* `100%` accuracy; GEN1 Mature `2.79 ms` med (`0/12` calls) vs matched Native `734.49 ms` (`12/12` calls) = **`263.3x`**.
  - *Sequential Agent Execution (`9` ops):* `100%` accuracy; GEN1 Mature `2.75 ms` med (`0/9` model calls).

---

## 5. Lifecycle Economics, Independent Verification & Limitations

- **Marginal vs Amortized Economics (`H = 1,000,000`):** Ingestion & FTS5 build (`32.8 s`) `$0.000729` + storage (`424.7 MB`) `$0.000057/hr` (amortized `$7.86e-7/query` at `1,000` queries); `GEN0` marginal `$0.0010008/decision`; `GEN1 Cold` `$0.00100084`; `GEN1 Mature` marginal `$0.00000045` (`$0.00001045` amortized over `100` reuses); **economic crossover `N* = 2` encounters**.
- **Independent Reproduction Verification:** Independently reproduced by a separate cross-provider verifier (`gpt-6-astra`) on fresh `1,000` and `1,000,000`-event vaults (`100%` SHA-256 roots, `7/7` exact queries, `1.589 ms` search / `1.856 ms` combined at 1M), GEN1 reuse & tamper rejection, live cryptographic authority (`ALLOW`/`DENY` Ed25519), and full artifact consistency audit (`functional_checks_pass: true`). Remote persistence is tracked separately from independent verification.
- **Explicit Limitations:** `ENERGY_NOT_OBSERVABLE` (`energy_joules_measured = null` on WSL2); `AC-02` failed relative `<= 20%` growth; `AC-03` `H1->H4` jitter-sensitive (`13.81->20.18 ms`, `+46.1%`, while `H0->H5` is `-0.4%`); `H6 = 100,000,000` omitted due to single-host resource bounds; `50 Hz` (`20 ms`) exceeded single-thread HTTP+authority budget (`80%` misses); finite scaling does not prove asymptotic `O(1)`.
