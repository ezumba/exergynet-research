**Zenodo Concept DOI:** `10.5281/zenodo.24954707` (https://doi.org/10.5281/zenodo.24954707)  
**Zenodo v1.0.0 DOI:** `10.5281/zenodo.24954708`  
# EDT-BENCH-010: Independent Qualification of `nvdriver` v0.2.0 on Cloud Hyper-V DDA Tesla T4 and Native Baseline Telemetry

**Date:** 2026-12-07  
**Author:** Seven Ezumba / EDT INC (`ai@exergynet.org`)  
**Pinned `nvdriver` Commit:** `900e2cf1ffb471b3703b696f14b33b730d6fc445` (`v0.2.0`)  
**Pinned `nvdriver-windows` Commit:** `66bd7cb42b8b9791afc45e975f2e1ebd2d9a9993` (Early Architecture & Planning)  
**Qualification Status:** Partial Qualification — Native Baseline (`595.84`), Stage 1a (`6.17.0-1022-azure`), Stage 1b (`7.0.0-1020-azure`), and Rust Unit Tests (`1942 passed; 0 failed; 154 ignored`) **PASSED**; Stage 2 live kernel load blocked by TrustedLaunch Secure Boot (`-EKEYREJECTED`).

---

## 1. Executive Summary

This report documents an independent hardware and kernel-build qualification of `nvdriver` (`900e2cf1ffb471b3703b696f14b33b730d6fc445`) on a cloud x86_64 virtual machine equipped with an NVIDIA Tesla T4 GPU (`TU104GL [10de:1eb8] rev a1`) passed through via Microsoft Hyper-V Discrete Device Assignment (DDA) running Ubuntu 24.04.4 LTS.

**Verified Outcomes:**
1. **Native Baseline Sealed (Stock NVIDIA `595.84-open`, CUDA `13.2` Driver / `12.0` Runtime, `6.17.0-1022-azure`):** Captured deterministic CUDA correctness (`max_abs_err = 0`), pinned H2D/D2H/D2D memory bandwidth (`13.03` / `13.11` / `146.10 GB/s`), `cuBLAS` FP32/FP16 GEMM (`17.71` / `44.72 TFLOPS`), bounded 3-layer FP16 MLP inference (`0.0426 ms/iter`), and NVML idle/load power (`26.45 W` -> `69.53-70.50 W` at `70.0 W` TDP).
2. **Stage 1a Build (`6.17.0-1022-azure`) — PASSED:** `make modules uvm-bridge modeset-bridge` built all 6 `.ko` modules (`nvidia_rs.ko`, `nvidia_rs_modeset.ko`, `nvidia_rs_drm.ko`, `nvidia_rs_uvm_bridge.ko`, `nvidia_rs_peermem.ko`, `nvidia_rs_modeset_bridge.ko`) and passed `check_kernel_module.py` (`19/19` checks) and `check_modeset_symbol_conformance.py`.
3. **Stage 1b Build (`7.0.0-1020-azure`) — PASSED:** `make modules KERNEL_UNAME=7.0.0-1020-azure` compiled cleanly against Azure's `7.0.0-1020-azure` kernel headers (`exit 0`) and passed `check_kernel_module.py`.
4. **Rust Workspace Unit Tests — PASSED:** `cargo test --workspace --lib` passed **1942 tests** (`0 failed`, `154 ignored`) in `56.51s` under Rust `1.100.0`.
5. **Stage 2 Live Kernel Load — REPRODUCIBLE PLATFORM SECURITY GATE (`-EKEYREJECTED`):** `mokutil --sb-state` reported `SecureBoot enabled` with Linux kernel lockdown active (`Kernel is locked down from EFI Secure Boot mode`) and no custom MOK private key enrolled. `SKIP_VOLTA_FOREVER=1 ./install.sh` cleanly aborted (`exit 1`) before touching the stock driver, and `insmod kernel-open/nvidia_rs.ko` returned `Key was rejected by service` (`dmesg`: `Loading of unsigned module is rejected`). Per protocol, platform firmware security controls were not bypassed.
6. **Additional Ubuntu 24.04 `595.84-open` Observation:** `tools/check_modeset_symbol_conformance.py` reported `stock nvidia.ko is 595.84 (reference is 580.178.04); skipping exact stock symbol/CRC gate (measured 0/1 CRC matches)` with `nvidia_get_rm_ops` CRC `0x076341e1` (stock `595.84`) vs `0x3f7d91db` (bridge).

---

## 2. Sanitized Hardware & Software Environment

| Component | Verified Value |
| :--- | :--- |
| **GPU** | NVIDIA Tesla T4 (`TU104GL`, Turing `sm_75`, `40` SMs) |
| **VRAM / ECC** | `15930.56 MiB` (`16704405504` bytes), `ecc_enabled = false` |
| **PCIe Link** | `LnkCap: Speed 8GT/s, Width x16`, `LnkSta: Speed 8GT/s, Width x16` |
| **Virtualization** | `microsoft` (Hyper-V Discrete Device Assignment / DDA) |
| **OS / Kernels** | Ubuntu `24.04.4 LTS`; running `6.17.0-1022-azure`, headers `6.17.0-1022-azure` & `7.0.0-1020-azure` |
| **Secure Boot** | `SecureBoot enabled` (`TrustedLaunch`; Canonical Master CA in `MokListRT`) |
| **Native Driver / CUDA** | NVIDIA `595.84` (`nvidia-driver-595-open`), CUDA Driver `13.2`, CUDA Runtime `12.0` (`nvcc V12.0.140`), `cuBLAS` |
| **Build Toolchain** | Rust `1.100.0`, `gcc 13.3.0`, GNU Make `4.3` |

---

## 3. Native Baseline Telemetry (`595.84-open` / CUDA `13.2` Driver / `12.0` Runtime)

Executed using standalone `t4_native_bench.cu` compiled with `nvcc -O3 -arch=sm_75 -lcudart -DUSE_CUBLAS -lcublas`:

| Benchmark / Telemetry Metric | Measured Result | Details |
| :--- | :--- | :--- |
| **Deterministic FP32 GEMM (`256x256`)** | `max_abs_err = 0` (`PASSED`) | Output SHA-256: `7b0c66c2c491a704cbc6c36dd5b4916c2e81e61597abb24ccdacac6320c6a439` |
| **Pinned H2D Bandwidth (`64 MiB`)** | `13.0286 GB/s` (`5.1509 ms`) | `20` iterations |
| **Pinned D2H Bandwidth (`64 MiB`)** | `13.1141 GB/s` (`5.1173 ms`) | `20` iterations |
| **D2D Bandwidth (`64 MiB`)** | `146.0977 GB/s` (`0.4593 ms`) | `20` iterations |
| **FP32 `cuBLAS` GEMM (`2048x2048`)** | `17.7127 TFLOPS` (`0.9699 ms`) | `20` iterations |
| **FP16 `cuBLAS` GEMM (`2048x2048`)** | `44.72 TFLOPS` (`0.3842 ms`) | `20` iterations |
| **Bounded 3-Layer FP16 MLP/FFN (`batch=32, d=1024`)** | `0.0426 ms/iter` (`100` iters) | Output SHA-256: `458e897acc9fadaa3ddd4e50d6c6e74352fa2d230430f5834b88bc436cd200b7` |
| **NVML Idle Power / Temp / Clocks** | `26.45 W` / `44.0 C` / `585.0 MHz` | `P0`, `0%` util, `70.0 W` limit |
| **NVML Under-Load Power / Temp / Clocks** | `69.53 - 70.5 W` / `46.0 - 47.0 C` / `1350.0 - 1365.0 MHz` | `P0`, `100%` GPU util, `54-55%` Mem util |

---

## 4. `nvdriver` v0.2.0 (`900e2cf1`) Qualification Details & Reproduction

### 4.1 Stage 1a (`6.17.0-1022-azure`) & Stage 1b (`7.0.0-1020-azure`) Build
- Built artifacts (`6.17.0-1022-azure`): `nvidia_rs.ko` (`15M`), `nvidia_rs_modeset.ko` (`1.9M`), `nvidia_rs_drm.ko` (`1.1M`), `nvidia_rs_uvm_bridge.ko` (`814K`), `nvidia_rs_peermem.ko` (`349K`), `nvidia_rs_modeset_bridge.ko` (`330K`).
- `modinfo nvidia_rs.ko`: `version: 0.2.0`, `license: Dual MIT/GPL`, `vermagic: 6.17.0-1022-azure SMP mod_unload modversions`.
- Stage 1b (`make clean && make modules KERNEL_UNAME=7.0.0-1020-azure`): built `nvidia_rs.ko`, `nvidia_rs_modeset.ko`, `nvidia_rs_peermem.ko`, `nvidia_rs_drm.ko` against `/usr/src/linux-headers-7.0.0-1020-azure` (`exit 0`, `check_kernel_module.py` `passed: true`).
- Rust workspace tests (`cargo test --workspace --lib`): `1942 passed; 0 failed; 154 ignored` (`56.51s`).

### 4.2 Stage 2 (`module_load`) Diagnostics
```text
$ mokutil --sb-state
SecureBoot enabled

$ SKIP_VOLTA_FOREVER=1 ./install.sh
== Secure Boot is enabled: signing ==
ABORT: Secure Boot is on and no MOK private key at /var/lib/shim-signed/mok/MOK.priv.
       Unsigned modules will not load; the box would come up GPU-less.

$ insmod kernel-open/nvidia_rs.ko
insmod: ERROR: could not insert module kernel-open/nvidia_rs.ko: Key was rejected by service
# dmesg: Loading of unsigned module is rejected
```

**Scope Boundary:** Stages 3-9 (`PCIe bind`, `GSP initialization`, `CUDA enumeration`, `memory allocation`, `kernel execution`, `matched inference`) did not run because platform Secure Boot controls were respected and not bypassed. Live `nvdriver` T4 CUDA execution and ExergyNet comparative execution remain pending a non-Secure-Boot or MOK-enrolled isolated T4 host.

---

## 5. Independent Arithmetic & Precision-Mode Erratum (v1.1 Audit)

An independent audit of `t4_native_bench.cu` identified that line `312` called `cublasSetMathMode(handle, CUBLAS_TENSOR_OP_MATH)` globally before `cublasSgemm`:

- **Why `17.7127 TFLOPS` exceeded T4 IEEE FP32 SIMT peak (`8.1408 TFLOPS`):** With `CUBLAS_TENSOR_OP_MATH` active on Turing (`sm_75`), cuBLAS 12.0 routes `cublasSgemm` through Tensor Core downcasting rather than pure IEEE-754 FP32 SIMT cores.
- **Reclassification:** `17.7127 TFLOPS` (`0.9699 ms`) is strictly reclassified as **`fp32_cublas_tensor_op_math_mode`** and is **not** valid for IEEE-754 FP32 SIMT comparative claims until re-measured using `t4_native_bench_v2.cu` (`CUBLAS_PEDANTIC_MATH`).
- **Verified Metrics:** `44.72 TFLOPS` FP16 Tensor Core (`0.3842 ms`, `68.67%` of `65.1264 TFLOPS` peak), `det_gemm_f32_256x256` (`max_abs_err = 0.0`), decimal `64 MiB` bandwidth (`13.0286` / `13.1141` / `146.0977 GB/s`), and 3-layer FFN (`BATCH=32, D=1024`, `201,326,592` FLOPs/iter, `0.0426 ms/iter`, `4.7260` effective TFLOPS) are mathematically verified.
- **Added Operational Procedures:** `MOK_SIGNING_AND_ENROLLMENT_PROCEDURE.md` (supported Secure Boot MOK signing without weakening platform security controls) and `STOCK_DRIVER_RESTORATION_SOP.md` (verified against `nvdriver/uninstall.sh` and `14/14` passing `test_uninstall_unbind_order.py` tests).
