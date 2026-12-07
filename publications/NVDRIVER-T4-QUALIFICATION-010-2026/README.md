**Zenodo Concept DOI:** `10.5281/zenodo.24954707` (https://doi.org/10.5281/zenodo.24954707)  
# EDT-BENCH-010: Independent Qualification of `nvdriver` v0.2.0 on Cloud Hyper-V DDA Tesla T4

- **Report:** `REPORT.md`
- **Structured Telemetry & Qualification JSON:** `t4_qualification_summary.json`
- **Standalone Native CUDA Benchmark Source:** `t4_native_bench.cu`
- **Checksums:** `SHA256SUMS`

## Quick Reproduction
```bash
# 1. Native Baseline (CUDA 12.0+, Tesla T4 sm_75)
nvcc -O3 -arch=sm_75 t4_native_bench.cu -o t4_native_bench -lcudart -DUSE_CUBLAS -lcublas
./t4_native_bench

# 2. nvdriver@900e2cf1 Build & Rust Workspace Tests (Rust 1.100.0)
git clone https://github.com/nvdriver/nvdriver.git && cd nvdriver
git checkout 900e2cf1ffb471b3703b696f14b33b730d6fc445
cargo test --workspace --lib
make modules uvm-bridge modeset-bridge
make clean && make modules KERNEL_UNAME=7.0.0-1020-azure
SKIP_VOLTA_FOREVER=1 ./install.sh
```

- **v1.1 Erratum & Precision-Mode Audit:** `ARITHMETIC_AUDIT_ERRATUM.md` + `t4_native_bench_v2.cu` (`CUBLAS_PEDANTIC_MATH` FP32 SIMT separation)
- **Supported Cloud MOK & Stock Restoration SOPs:** `MOK_SIGNING_AND_ENROLLMENT_PROCEDURE.md`, `STOCK_DRIVER_RESTORATION_SOP.md`
