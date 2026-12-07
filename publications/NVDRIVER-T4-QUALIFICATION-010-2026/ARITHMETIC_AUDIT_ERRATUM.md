# Independent Audit of Native FP32 & FP16 Arithmetic, Precision Modes, Timing, and FLOP Accounting (Item 8)

- **Audit ID**: `EDT-BENCH-010-NVDRIVER-ACTIVATION-003-ITEM-8`
- **Inspected Artifacts**:
  - `public_bundle/t4_native_bench.cu`
  - `T4_NATIVE_BASELINE.json`

## 1. Tesla T4 (TU104, `sm_75`) Theoretical Physical Peaks
- **IEEE-754 FP32 SIMT Peak**: `40 SMs * 64 FP32 cores * 2 FMA * 1.59 GHz = 8.1408 TFLOPS`
- **FP16 Tensor Core Peak**: `65.1264 TFLOPS` (~65.13 TFLOPS)
- **GDDR6 Memory Bandwidth**: `300–320 GB/s`

## 2. Reclassification of `cublasSgemm` (17.7127 TFLOPS)
- **Observed**: `0.9699 ms/iter` for `2 * 2048^3 = 17,179,869,184 FLOPs` (`17.7127 TFLOPS`, ~2.18x above the 8.1408 TFLOPS IEEE FP32 SIMT physical ceiling).
- **Root Cause**: `public_bundle/t4_native_bench.cu:312` calls `cublasSetMathMode(handle, CUBLAS_TENSOR_OP_MATH)` globally before `cublasSgemm` (`lines 316, 321`). On Turing `sm_75` with cuBLAS 12.0, this permits Tensor Core downcasting for `cublasSgemm`.
- **Classification**: Reclassified as `fp32_cublas_tensor_op_math_mode`.
- **Policy**: Comparative claims against pure IEEE-754 FP32 SIMT are **prohibited** until re-measured with `CUBLAS_PEDANTIC_MATH`.

## 3. Verified Baseline Metrics
- **FP16 `cublasGemmEx` (2048x2048x2048)**: `44.72 TFLOPS` (`0.3842 ms/iter`) using `CUBLAS_COMPUTE_32F` + `CUBLAS_GEMM_DEFAULT_TENSOR_OP` -> `68.67%` (~68.7%) of T4 FP16 Tensor Core peak.
- **Deterministic FP32 GEMM (256x256)**: `max_abs_err = 0.0` (verified).
- **64 MiB Memory Transfers (Decimal GB/s)**: H2D `13.0286 GB/s`, D2H `13.1141 GB/s`, D2D `146.0977 GB/s` (verified).
- **3-Layer FFN (`BATCH=32, D=1024`)**: `201,326,592 FLOPs/iter`, `0.0426 ms/iter` (`4.7260 TFLOPS` effective, verified).

## 4. Remediation
Created `public_bundle/t4_native_bench_v2.cu` separating:
1. Strict `CUBLAS_PEDANTIC_MATH` FP32 SIMT `cublasSgemm`
2. `CUBLAS_TENSOR_OP_MATH` FP32 `cublasSgemm`
3. FP16 Tensor Core `cublasGemmEx` (`CUBLAS_COMPUTE_32F` + `CUBLAS_GEMM_DEFAULT_TENSOR_OP`)
