# EDT-BENCH-013 Authenticated Production GEN1 Multi-Drone NatureSwarm Requalification & Supersession Notice

**Directive:** `EDT-SCIENTIFIC-INTEGRITY-REQUALIFICATION-004` (Directive #3)  
**Concept DOI:** `10.5281/zenodo.24961176`  
**Execution Target:** Live Production Portal GEN1 (`https://portal.exergynet.org/v1/chat/completions`, `X-ExergyNet-Architecture: gen1`, `vanguard-pro`, `CognitionWAL = DISABLED`, `HTTP .cache = DISABLED`)  
**Canonical Memory & Governance:** `@lnes/vanguard-memory-node@2.1.2` (`c046fbe5...`) + Live `LNES-22` Ed25519 Authority Daemon (`:8931`) + `1,049` Per-Decision `Gen1ObservationReceipt`s  
**Independent Claim-to-Evidence Audit:** `PASS` (`ses_da8301717ffeJ3kpnfeLYplMSm`, `PUB-GATE-01..08` `8/8 PASS`)

---

## 1. Supersession of Historical Local `CognitionWAL` Attribution

Historical `EDT-BENCH-013` R1–R3 `ARM_E`/`ARM_F` figures (`84.7%` and `32.2%` cost elision on open-ended multi-drone RescueEnv prompts) were produced by a benchmark-local `CognitionWAL` behavioral prototype while sending `X-ExergyNet-Architecture: gen0` to Portal. Those historical figures are preserved unmodified as research-prototype observations and permanently designated **`SUPERSEDED_LOCAL_COGNITION_WAL_SIMULATION` (Non-Production)**.

---

## 2. Authenticated Production GEN1 Multi-Drone `RescueEnv` Results (`11` Live Uncached Episodes, `1,257` Drone Decisions, `1,049` Verified GEN1 Receipts)

| Arm & Swarm Scale | Architecture Verified | Episodes (Seeds) | Mean Victim Rescue Score | Live Drone Decisions | Production GEN1 Receipts | Open-Ended Fake Elisions | LNES-22 Checks / Revoked Holds | Live Uncached Spend |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `ARM_B_NATURESWARM_GEN0` (`N=8`, simple) | `gen0` (contemporaneous) | `2` (`s0,s1`) | **0.9444 (94.44%)** | `159` | `0` (`gen0`) | `0` | `87 / 0` | `$0.9114` |
| **`ARM_D_PROD_GEN1_COLD` (`N=8`, simple)** | **`gen1` (`v3.1-stateless-opt`)** | **`3` (`s0,s1,s2`)** | **0.9074 (90.74%)** | **`227`** | **`227`** | **`0` (honest pass-through)** | **`126 / 0`** | **`$1.2924`** |
| **`ARM_D_PROD_GEN1_COLD` (`N=32`, simple)** | **`gen1` (`v3.1-stateless-opt`)** | **`1` (`s0`)** | **0.8056 (80.56%)** | **`271`** | **`271`** | **`0` (honest pass-through)** | **`57 / 0`** | **`$2.4285`** |
| **`ARM_E_PROD_GEN1_MATURE` (`N=8`, simple)** | **`gen1` (`v3.1-stateless-opt`)** | **`3` (`s0,s1,s2`)** | **0.9074 (90.74%)** | **`222`** | **`222`** | **`0` (honest pass-through)** | **`118 / 0`** | **`$1.2591`** |
| **`ARM_E_PROD_GEN1_MATURE` (`N=32`, simple)** | **`gen1` (`v3.1-stateless-opt`)** | **`1` (`s0`)** | **0.8472 (84.72%)** | **`278`** | **`278`** | **`0` (honest pass-through)** | **`64 / 0`** | **`$2.5216`** |
| **`ARM_F_PROD_GEN1_INVALIDATION` (`N=8`, complex + revocation)** | **`gen1` (`v3.1-stateless-opt`)** | **`1` (`s0`)** | **0.4167 (41.67%)** | **`100` (`51` API + `49` revoked)** | **`51`** | **`0`** | **`83 / 49` fail-closed** | **`$0.3123`** |

---

## 3. Preserved Scientific Findings, Production Sidecar Remediation & Open Scale Blocker

1. **Authentic Open-Ended vs Governed Contract Boundary:** On unmodified open-ended multi-drone `RescueEnv` natural-language coordinate selection prompts (without a server-registered declarative transform contract), production Portal GEN1 (`v3.1-stateless-opt` / `v3.2-global-prod`) classifies **100% (`1,049/1,049`)** of open-ended decisions as `UNVERIFIED_INFERENCE_OUTPUT` / `CLASS_1_STATELESS_READ` (`0%` unverified elision), refusing unsafe heuristic reuse while sustaining `90.74%` (`N=8`) and `80.56%–84.72%` (`N=32`) victim rescue. Conversely, on server-registered declarative contracts (`bps_to_pct`, `ExergyCode 009e.12` Step 4), production GEN1 compiles at `N*=3` (`ADMIT_COMPILE`, 2-of-3 AWS/GCP Ed25519 witness quorum) and executes subsequent inputs via **`JIT_REUSE` (`model_invoked=false`, `0` tokens, `$0.00` debit, `210 ms` latency — 55× faster)**, and live `/v1/gen1/mutate-dependency` shifts `dep_root` (`018c9fecfa83d3aae6806149`) fail-closed.
2. **Production Concurrency Defect Discovered & Remediated (`DEF-GEN1-SIDECAR-013-003`):** Concurrent `N=32` Tick-0 swarm traffic exposed a real production `gen1_prod_sidecar.py` single-flight serialization and `NoneType` zombie-flight defect on unregistered `UNVERIFIABLE` namespaces; remediated and verified across `N=32` (`549` live 32-drone decisions with `0` timeouts).
3. **Preserved Unresolved Scale Blocker (`BLK-046`):** `N=512` and `N=1024` swarm scaling remains bounded by the single `g6e.2xlarge` vLLM `131,072`-token KV-cache ceiling (`101,376` prompt tokens at `N=512` -> `HTTP 503`).
