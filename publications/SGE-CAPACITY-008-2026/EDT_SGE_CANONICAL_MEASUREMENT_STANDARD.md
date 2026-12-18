# ExergyNet Synthetic GPU Capacity Canonical Measurement Standard

**Directive:** `EDT-BENCH-008-SGE`  
**Benchmark Series:** `EDT-BENCH-008` (Zero new benchmark ID allocated)  
**Measurement Unit:** **Synthetic GPU Equivalent (`SGE`)**  
**Effective Date:** `2026-12-17` (`UTC`)

---

## 1. Canonical Mathematical Definition

For a fixed physical accelerator cluster of $N$ identical GPUs operating under matched hardware, correctness oracle, and service-quality boundaries:

$$\text{SGE} = N \times \left(\frac{Q_{\text{ExergyNet}}}{Q_{\text{Baseline}}} - 1\right)$$

where:
- $Q_{\text{ExergyNet}}$ is the verified, constituent-complete, fully correct productive workload throughput achieved with ExergyNet's persistence and elision stack active (including cognitive warming and orchestration overhead);
- $Q_{\text{Baseline}}$ is the verified, constituent-complete, fully correct productive workload throughput achieved on the exact same $N$ physical GPUs by the matched conventional baseline;
- Total effective capacity inside that exact bounded envelope is $N + \text{SGE}$.

## 2. Mandatory Classification Separation

Every SGE figure published or cited internally by ExergyNet **SHALL** carry exactly one of these classifications:

1. **`MEASURED_SGE`**: Derived directly from physical hardware telemetry (`NVML` / equivalent) using constituent-verified fully correct bundles (`SGE-002` Tesla T4: `3.2691x` -> `+2.2691` SGE).
2. **`MODELED_SGE`**: Illustrative mathematical extrapolation over user-selected fleet size or economics (`illustrative modeling tools`). Must never be labeled `MEASURED`.
3. **`HARDWARE_SPECIFIC_SGE`**: Strictly scoped to the tested GPU SKU, memory capacity, driver, and quantization (`Standard_NC8as_T4_v3`, Tesla T4 `15,360 MiB`, 4-bit NF4 + FP16).
4. **`WORKLOAD_SPECIFIC_SGE`**: Strictly scoped to the tested mixed-workload composition (`1 W_DEL + 1 W_GEN1 + 1 W_OPEN` + `4` `bge-small` FP16 batches).
5. **`FLEET_GENERALIZED_SGE`**: **`NOT_YET_ESTABLISHED`**. Generalized claims for L4, A100, H100, H200, B200, or arbitrary multi-GPU fleets remain prohibited until qualified.

## 3. Non-Physical-Silicon Invariant

SGE **never** represents additional physical silicon, VRAM capacity, memory bandwidth, or peak hardware FLOPS. It quantifies **recovered effective workload throughput** achieved by eliminating redundant inference calls within a bounded workload mix while respecting fixed hardware limits (`0` OOM, `<=` tail-latency SLAs).
