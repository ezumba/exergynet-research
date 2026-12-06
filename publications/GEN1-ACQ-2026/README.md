# Accelerator Capacity and Physical Productivity Qualification (EDT-BENCH-008-ACQ)

- **DOI:** https://doi.org/10.5281/zenodo.24901532
- **Manuscript:** `ACQ_PUBLIC_MANUSCRIPT.pdf`
- **Measurement Boundary:** Bounded `ACQ-L1` (NVML GPU-board Joules, active GPU s, multi-process CUDA co-location). Whole-system `ACQ-L2` (CPU RAPL & BMC/PDU) is `UNAVAILABLE_CLOUD_VM`.
- **Preserved Negative Finding:** `ACQ-003` (3B, no fallback) failed noninferiority vs Prefix/KV (`74.44%` vs `90.56%`) due to `45` verifier rejections (`HTTP 422`).
