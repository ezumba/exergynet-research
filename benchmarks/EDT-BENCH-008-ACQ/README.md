# EDT-BENCH-008-ACQ: Accelerator Capacity & Physical Productivity Qualification (Bounded ACQ-L1)

- **Zenodo Archive (DOI):** [10.5281/zenodo.24901532](https://doi.org/10.5281/zenodo.24901532)
- **Manuscript:** [ACQ_PUBLIC_MANUSCRIPT.pdf](../../publications/GEN1-ACQ-2026/ACQ_PUBLIC_MANUSCRIPT.pdf)
- **Hugging Face Dataset:** https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-008-ACQ-L1
- **Web Page:** https://exergynet.org/research-edt-bench-008-acq.html

## Summary & Explicit Physical Boundaries
- **ACQ-003 (3B FP16, Tesla T4, 2,520 evals, `allow_fallback=False`):** GEN1 `74.44%` (`3,717.57 J`) vs GEN0 `56.11%` (`7,518.67 J`), **FAILED** `-2.0 pp` NI vs Prefix/KV (`90.56%`) due to `45` HTTP 422 verifier rejections.
- **ACQ-004 (14B NF4, Tesla T4, 1,008 evals, real governed fallback `4/4`):** GEN1 `95.83%` (`3,994.41 J` Cold / `4,478.01 J` Mature incl. `945.11 J` warming) vs Conv `77.78%` (`13,106.62 J`, `4.04x`/`3.60x ok/GPU-J`), `11,667/11,667` Ed25519 receipts verified.
- **Multi-Process CUDA Co-Scheduling:** Solo secondary `bge-small` `5,111.52 docs/s` -> `48.06%` w/ Conv (`2,456.42 docs/s`) vs `94.67%` w/ steady-state warmed GEN1 (`4,838.97 docs/s`, `367.2x` warmed primary).
- **Unresolved Boundary:** `ACQ-L2` host CPU RAPL and BMC/PDU wall power remain `UNAVAILABLE_CLOUD_VM`.
