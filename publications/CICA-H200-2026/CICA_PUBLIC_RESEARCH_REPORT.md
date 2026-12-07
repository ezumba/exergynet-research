# Computational Integrity in GPU-Accelerated Cryptography: Lessons from ExergyNet's July 2026 H200 Investigation

**Author:** ExergyNet Research / EDT INC (Ezumba Dynasty Trust)  
**Report ID:** `EDT-CICA-REPORT-2026-07-RETRO`  
**Zenodo DOI:** [10.5281/zenodo.24945304](https://doi.org/10.5281/zenodo.24945304) (Concept DOI `10.5281/zenodo.24945303` · [Zenodo Record 24945304](https://zenodo.org/records/24945304))  
**Date:** December 7, 2026 (Retrospective Technical Report on July–September 2026 Investigation)  
**Classification:** Public Technical Report (`WHAT-not-HOW` Controlled Disclosure)  
**Contact:** [ai@exergynet.org](mailto:ai@exergynet.org) · [https://exergynet.org/assurance](https://exergynet.org/assurance)

---

## Abstract

Modern accelerated computing systems—spanning AI inference clusters, zero-knowledge (ZK) provers, and post-quantum primitives—rely on complex GPU kernels, pinned dependency trees, and multi-tenant runtimes. When an accelerated workload fails, saturates, or produces inconsistent outputs, engineering and infrastructure teams face a critical operational question: did the underlying mathematics fail, did the physical silicon fail, or did the software implementation and runtime environment diverge from their specification?

This report documents ExergyNet's July 2026 engineering investigation on NVIDIA H200 (`sm_90`) infrastructure running a SHA-256 state-integrity zero-knowledge workload (`risc0-zkvm 3.0.5`), together with the subsequent September 8, 2026 minimized security advisory and December 2026 forensic reconciliation. Using a single-guest cross-architecture control (CPU reference proving vs. CUDA GPU proving), environmental isolation, and NVIDIA Compute Sanitizer instrumentation (`memcheck`, `racecheck`, `initcheck`, `synccheck`), we established that:

1. **Mathematical security and CPU specification integrity held uncompromised** ($f(x) = y$): the exact same guest binary completed cleanly on CPU in `13m23s`, producing a byte-exact verified Groth16 receipt.
2. **Accelerated GPU execution integrity failed deterministically** ($\hat{f}(x) \neq f(x)$) due to **two distinct third-party CUDA software defects**: (a) an unpropagated bounds-check omission in `risc0-sys 1.5.0` (`eltwise_zeroize_fp` / `fpext`) causing **47 memory-safety errors** under `memcheck` (reduced to **0 errors** via a validated bounds-guard patch matching upstream `risc0#3341`), and (b) an unresolved intra-kernel shared-memory synchronization hazard in Supranational `sppark 0.1.15` (`_GS_NTT<8,true,bb31_t>`) exhibiting **70 `racecheck` errors (73 hazards)**, **4,440 `initcheck` errors**, and **0 `synccheck` errors**, triggering a deterministic host STARK polynomial consistency abort (`combos_divide`, `exit 134`, `0` GPU receipts).
3. **Documented risk-containment termination & operational resilience:** ExergyNet intentionally terminated the July 2026 GPU proving campaign and withheld ad-hoc `_GS_NTT` barrier patches as a deliberate risk-containment measure—preventing unverified kernel modifications from risking silent corruption—and kept GPU proving held in favor of deterministic CPU/Docker execution (`risc0-zkvm 3.1.0`).
4. **Physical Hopper silicon failure was contradicted for the observed crashes** (`Volatile Uncorr. ECC = 0`, cool `36°C–42°C` operation, native `sm_90` compilation crashing identically). ExergyNet does **not** claim permanent hardware damage, universal accelerator susceptibility, or global zero-day status; unobserved kernel/power telemetry boundaries are preserved as unrecorded (`INSUFFICIENT_EVIDENCE`), and unpublished physical assessments remain in the restricted Vault.
5. **Zero forged proofs were emitted or accepted**: internal STARK consistency checks and fail-closed execution boundaries prevented any invalid receipt from reaching downstream settlement or verification.

These findings demonstrate a foundational infrastructure engineering principle: **mathematical security does not eliminate computational execution failures**. Accelerated computing infrastructure integrity, operational resilience, computational correctness, and independent infrastructure qualification are operational necessities for mission-critical compute.

---

## 1. Authenticated Discovery Chronology

ExergyNet distinguishes three distinct historical phases in this investigation so that original engineering discoveries, minimized vulnerability disclosure, and subsequent production remediation are never conflated:

| Date (2026) | Milestone / Event | Scope & Verification Basis |
|---|---|---|
| **July 11, 2026** | **Original H200 Investigation & Localization** | Evaluated RISC Zero `3.0.5` SHA-256 integrity proving (`xlmp_integrity`) on NVIDIA H200 (`143,771 MiB`, `sm_90`, CUDA `12.6.85`, driver `580.159.04`). Resolved CUDA `13.0`/`12.6` `update-alternatives` priority conflict and co-resident inference VRAM contention. Established clean CPU proving baseline (`13m23s`, byte-exact Groth16 receipt). Isolated Finding A (`eltwise_zeroize_fp` OOB read, **47 `memcheck` errors**), validated bounds-check patch (**0 `memcheck` errors**), falsified `sm_90` PTX JIT hypothesis via native `sm_90` build, and localized Finding B (`sppark` `_GS_NTT` race -> `combos_divide` abort). |
| **July 12–14, 2026** | **Risk-Containment Termination & Vault Preservation** | Deliberately terminated the July GPU proving investigation without applying unverified `_GS_NTT` barrier patches (`test_sequence.md §20`), containing the risk of silent arithmetic corruption. Sealed full internal engineering archives (`v1.1` on July 12; `v1.2` on July 13; `VAULT_ONLY` preservation bundle on July 14) separately from sanitized performance outreach (`FINAL_TO_SEND` / July 14). |
| **September 8, 2026** | **Standalone Minimized Security Advisory (PSIRT)** | Assembled and sealed a standalone, redacted third-party proving security advisory (`28/28` SHA-256 manifest verified, archive digest `ea37ff90c3ff1d549c6c424347a7d959cd585cd8814102232c3d404c044e9f99`) scoped strictly to Finding A and Finding B, excluding unrelated performance benchmarks, proprietary guest/host source code, and internal infrastructure identifiers. |
| **November 19–24, 2026** | **Production Stack Remediation (`risc0-zkvm 3.1.0`)** | Base Mainnet emergency-stopped (`estop()`) legacy `3.0.x` Groth16 verifier selector `0x73c457ba` (`GHSA-mm6c-35cm-g4x2` / `GHSA-g6qg-9j8p-7j87`) on November 19. ExergyNet migrated its deterministic production prover (`PROF-04`) to `risc0-zkvm 3.1.0` CPU + Docker Groth16 (`0xe71e6620`, `risc0-sys 1.5.1` containing the bounds guard), while keeping CUDA GPU proving disabled and held pending full sanitizer qualification (`PROF-03`). |
| **December 7, 2026** | **Forensic Reconciliation & Public Positioning** | Completed independent 5-layer forensic reconciliation (`EDT-CRYPTO-FORENSICS-001` / `002`), preserving every epistemic boundary and establishing ExergyNet's Computational Integrity & Cryptographic Assurance (CICA) commercial service vertical. |

> **Independence Notice:** NVIDIA was an original recipient of ExergyNet's July performance outreach and September minimized security advisory. NVIDIA did not commission, fund, certify, or endorse this report or ExergyNet's commercial assurance services, and no affiliation is implied.

---

## 2. Experimental Methodology (Approved Disclosure Level)

To separate mathematical soundness from implementation and hardware execution integrity, ExergyNet applied a four-part diagnostic methodology:

1. **Cross-Architecture Parity Control ($f(x)$ vs. $\hat{f}(x)$):**
   Execute the exact same compiled RISC Zero guest commitment workload (`xlmp_integrity`, verifying SHA-256 content-commitment integrity over BabyBear `bb31_t` STARK and BN254 Groth16 SNARK stages) on both a deterministic CPU reference prover (`RISC0_PROVER=local`) and the target NVIDIA H200 CUDA prover.
2. **Environmental Isolation:**
   Eliminate co-resident memory pressure (halting co-located inference services that occupied `132.9 / 143.8 GiB` VRAM) and resolve toolchain ambiguity (pinning `cuda-12.6` via `update-alternatives` after observing a priority-130 CUDA `13.0` override).
3. **Multi-Tool Compute Sanitizer Instrumentation:**
   Execute the failing GPU proving workload under four independent NVIDIA Compute Sanitizer checkers with `CUDA_LAUNCH_BLOCKING=1`:
   - `memcheck` (out-of-bounds and misaligned global/local memory accesses),
   - `racecheck` (shared-memory RAW/WAW/WAR data hazards),
   - `initcheck` (uninitialized device-memory reads),
   - `synccheck` (divergent or invalid barrier usage).
4. **Hypothesis Falsification & Telemetry Correlation:**
   Test whether compiling native `sm_90` cubins (eliminating `sm_80` PTX forward-JIT) resolves the crash, and cross-check GPU health snapshots (`nvidia-smi` / NVML ECC counters, temperature, and idle power draw) against deterministic PC-level sanitizer traces.

---

## 3. Verified Diagnostic Measurements

### 3.1 Reference Baseline vs. GPU Execution Outcomes

| Execution Configuration | Outcome | Diagnostic Signal | Consequence |
|---|---|---|---|
| **CPU Reference (`RISC0_PROVER=local`, `3.0.5`)** | **PASS** | `13m23s`, byte-exact verified Groth16 receipt | Mathematical specification $f(x)=y$ verified sound |
| **Unpatched GPU (`risc0-sys 1.5.0`, `sppark 0.1.15`, `sm_80` or native `sm_90`)** | **FAIL (Exit `134`)** | `cudaStreamSynchronize` illegal memory access; **`memcheck`: 47 errors** | Loud abort; `0` GPU receipts emitted |
| **Bounds-Patched GPU (`eltwise_zeroize` guard applied)** | **FAIL Downstream (Exit `134`)** | **`memcheck`: 0 errors**; host STARK assertion `res == combos_divide[i]` failed | Loud abort; `0` GPU receipts emitted |
| **Sanitizer Multi-Tool Sweep (`_GS_NTT<8,true,bb31_t>`)** | **HAZARDS LOCALIZED** | `racecheck`: **70 errors (73 hazards)**; `initcheck`: **4,440 errors**; `synccheck`: **0 errors** | Missing intra-kernel barrier identified; unpatched by design |

### 3.2 Finding A: Out-of-Bounds Memory Read (`47 → 0` Errors)

- **Root Cause:** In `risc0-sys 1.5.0` (`kernels/zkp/cuda/eltwise.cu`), `eltwise_zeroize_fp` and `eltwise_zeroize_fpext` omitted the `if (idx < count)` grid-stride bounds guard present in sibling kernels. Because CUDA thread blocks launch in multiples of 256 threads, any buffer whose length is not a multiple of 256 (such as a 90-element / 360-byte Poseidon2 buffer) causes trailing threads (`threadIdx.x >= 90`) to read and zeroize out-of-bounds device memory.
- **Measured Impact:** `compute-sanitizer --tool memcheck` recorded `Invalid __global__ read of size 4 bytes` at `eltwise_zeroize_fp(Fp*)+0x80` (25 bytes past the 360-byte allocation) and reported **`ERROR SUMMARY: 47 errors`**.
- **Validated Corrective Intervention:** Adding the missing `count` bounds guard (`if (idx < count)`) matching upstream `risc0/risc0#3341` (merged August 23, 2025, yet absent from stable `risc0-sys 1.5.0` resolved in July 2026) reduced `memcheck` errors from **`47 → 0`**.
- **Patch Propagation Lesson:** Upstream had fixed the bug nearly 11 months earlier, yet stable crate dependency resolution (`risc0-zkvm 3.0.5` -> `risc0-sys 1.5.0`) left production consumers exposed until `risc0-sys 1.5.1` (`risc0-zkvm 3.1.0`).

### 3.3 Finding B: `_GS_NTT` Synchronization Race & Downstream Arithmetic Divergence

- **Root Cause:** With memory-safety errors eliminated (`0` `memcheck` errors), the GPU prover advanced to STARK polynomial evaluation and failed a host-side algebraic consistency assertion (`res == combos_divide[i]`, `exit 134`).
- **Measured Sanitizer Signals:**
  - `racecheck`: **70 errors / 73 hazards** (shared-memory RAW/WAW hazards across `32` PC offsets inside `void _GS_NTT<(int)8, (bool)1, bb31_t>`).
  - `initcheck`: **4,440 uninitialized `__global__` device-memory read errors**.
  - `synccheck`: **0 errors** — indicating an *omitted* synchronization barrier between radix-8 butterfly stages rather than a misused barrier.
- **Documented Risk-Containment Termination:** ExergyNet intentionally terminated the July 2026 GPU investigation and refrained from deploying an ad-hoc patch to `_GS_NTT` (`test_sequence.md §20`). An unverified synchronization edit inside a protocol-critical Number Theoretic Transform risks deadlock or—far worse—**silent arithmetic corruption** that bypasses internal checks. Terminating the run, isolating co-resident VRAM contention (`132.9 / 143.8 GiB` NIM footprint), preserving deterministic CPU fallback (`13m23s`), and holding GPU proving (`PROF-03`) until full 4-tool sanitizer parity established a repeatable operational-resilience pattern.

### 3.4 Falsified Hypotheses & Explicit Evidence Boundaries

- **Native `sm_90` Compilation (`CONTRADICTED`):** Rebuilding `sppark` with explicit `-gencode arch=compute_90,code=sm_90` (verified via `cuobjdump` to contain native Hopper cubins with zero PTX fallback) crashed identically.
- **Sustained Silicon/Thermal/ECC Failure (`CONTRADICTED` as primary cause of observed crashes):** GPU telemetry recorded `Volatile Uncorr. ECC = 0`, cool `36°C–42°C` temperatures, and `122–126 W` idle draw (700 W limit), while independent inference and `72,000` storage-locality reads ran without error on the same device.
- **No Unverified Hardware Damage or Universal-Vulnerability Claims:** ExergyNet does **not** claim permanent physical hardware damage, universal accelerator susceptibility, or global zero-day status. Unpublished physical consequence assessments and restricted forensic artifacts remain sealed in the restricted Vault.
- **Unobserved Telemetry Boundary (`INSUFFICIENT_EVIDENCE`):** OS kernel `dmesg`/`NVIDIA Xid` logs and continuous board-watt NVML time-series logs were not archived during the July 2026 campaign. Accordingly, ExergyNet does **not** claim universal hardware exoneration for unobserved transient faults, and separately treats earlier equal-power H200 energy-savings estimates as `DERIVED` rather than metered watt-hours.

---

## 4. Computational Integrity Consequence Boundaries

Evaluating the investigation against ExergyNet's six-tier Cryptographic Consequence Hierarchy establishes strict epistemic precision:

| Tier | Failure Category | Demonstrated in July 2026? | Basis |
|---|---|---|---|
| **1** | Memory-safety failure | **YES** | `eltwise_zeroize_fp` OOB read (`47` `memcheck` errors -> `0` post-patch) |
| **2** | Computational nondeterminism | **YES** | `_GS_NTT` shared-memory race (`70` racecheck, `4,440` initcheck) |
| **3** | Arithmetic inconsistency ($\hat{f}(x) \neq f(x)$) | **YES (Highest Internal Consequence)** | Host STARK `combos_divide[i]` assertion failure |
| **4** | Proof-generation failure (availability) | **YES (Loud Abort)** | `exit 134`, `0` GPU Groth16 receipts produced |
| **5** | Proof-verification failure (forged proof accepted) | **NO** | Zero invalid receipts emitted or accepted by any verifier |
| **6** | Mathematical security-assumption failure | **NO** | BabyBear STARK & BN254 Groth16 intact; CPU proving passed (`13m23s`) |

**Key Boundary Statements:**
- ExergyNet **did not break cryptography**. Neither STARK soundness nor Groth16 zero-knowledge assumptions were compromised.
- ExergyNet **does not attribute** third-party CUDA kernel defects to physical NVIDIA GPU silicon without causal hardware evidence.
- However, external upstream reports (such as `risc0#3773` on a separate Poseidon2 kernel) illustrate that implementation defects in GPU provers *can* cause silent CPU/GPU seal divergence when internal assertions do not catch an arithmetic overflow.

---

## 5. Mathematical Security vs. Execution Integrity

Classical cryptographic audits ask: *"Are the protocol equations, field sizes, and security proofs sound?"*

Operational reality requires a second question: *"Does the compiled software, dependency graph, and accelerator runtime faithfully execute $\hat{f}(x) = f(x)$ under real concurrency, toolchain drift, and memory layouts—and does the system fail closed if it diverges?"*

Three structural lessons emerge for modern infrastructure:

1. **Supply-Chain Patch Lag:** Critical memory-safety fixes in upstream repositories (`#3341`) can remain absent from pinned release dependency graphs (`3.0.5` -> `1.5.0`) for nearly a year.
2. **Loud Failures vs. Silent Corruption:** `combos_divide` caught `_GS_NTT` divergence loudly in July 2026, yet any arithmetic path lacking redundant cross-checks or CPU parity gates can turn a race condition or integer overflow into silent integrity failure.
3. **Runtime Governance & Consequence Separation:** Proving and reasoning engines must be decoupled from settlement and physical/financial actuation through deterministic, fail-closed **Consequence Boundaries** (`LNES-22`, pinned `IMAGE_ID`s, active verifier selectors, and CPU reference gates).

---

## 6. Relevance to Modern Cryptographic & AI Infrastructure

- **Zero-Knowledge Proving & Rollup Operators:** Must treat GPU prover upgrades (`PROF-03`) as unverified until passing zero-error sweeps across all four Compute Sanitizer tools plus deterministic bit-for-bit parity against a CPU reference (`PROF-04`) and on-chain verifier checks (`PROF-05`).
- **AI Inference & Neocloud Operators:** Experience analogous execution-integrity risks—silent precision drift, concurrency timeout cliffs, and context/retrieval failures—requiring bounded, reproducible measurement rather than vendor self-reporting.
- **Post-Quantum Migration Teams:** Must separate **hash integrity**, **origin authenticity**, **transport confidentiality** (harvest-now-decrypt-later exposure), and **execution authority** rather than treating a single PQC signature drop-in as system-wide quantum resistance.

---

## 7. Commercial Implications: Accelerated Infrastructure Integrity, Operational Resilience & CICA

The engineering discipline forged across ExergyNet's July 2026 H200 investigation, documented risk-containment termination, September advisory, `risc0-zkvm 3.1.0` CPU verification pipeline, `LNES-22` Consequence Boundary (`EDT-BENCH-006-AEQ`: `0/20` unauthorized side effects under live persuasion), `EPIES-001-v1.1-RC1` benchmarking standard, and FIPS 205 `SLH-DSA` cryptographic agility program powers **ExergyNet Computational Integrity & Cryptographic Assurance (CICA)**—operated commercially by **EDT INC**.

CICA extends beyond cryptographic assurance alone to address four interdependent requirements of modern accelerated compute:
1. **Accelerated Computing Infrastructure Integrity:** Multi-tool memory-safety and synchronization audits, toolchain/driver conflict detection, and multi-tenant GPU contention isolation.
2. **Operational Resilience & Risk Containment:** Fail-closed execution stops, deterministic fallback verification, and concurrency-saturation profiling before production rollout.
3. **Computational Correctness:** Cross-architecture $\hat{f}(x) = f(x)$ parity verification, silent-corruption prevention, and bounded-context execution governance.
4. **Independent Infrastructure Qualification:** Pre-registered `EPIES-001` multi-axis accuracy, latency, token, cost, and GPU-board NVML (`ACQ-L1`) qualification.

Organizations operating GPU clusters, neocloud infrastructure, AI labs, ZK proving networks, or regulated financial systems can engage EDT INC for:
- **Computational Integrity Audits** & **GPU Workload Assurance**
- **Cryptographic Infrastructure Qualification**
- **Post-Quantum Implementation Readiness**
- **Independent Benchmarking (`EPIES-001`)**
- **Governed Computational Execution (`LNES-22` / ExergyNet Vault / xLMP)**
- **Confidential Enterprise Research Services**

**Engage EDT INC:** [https://exergynet.org/assurance](https://exergynet.org/assurance) · [ai@exergynet.org](mailto:ai@exergynet.org) · [https://eval.exergynet.org/evaluator](https://eval.exergynet.org/evaluator)
