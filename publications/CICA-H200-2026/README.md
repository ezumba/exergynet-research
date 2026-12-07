# Computational Integrity in GPU-Accelerated Cryptography: Lessons from ExergyNet's July 2026 H200 Investigation

**Report ID:** `EDT-CICA-REPORT-2026-07-RETRO`  
**Permanent Zenodo DOI:** [10.5281/zenodo.24945304](https://doi.org/10.5281/zenodo.24945304) (Concept DOI `10.5281/zenodo.24945303` · [Zenodo Record 24945304](https://zenodo.org/records/24945304))  
**ExergyNet Assurance Portal:** [https://exergynet.org/assurance](https://exergynet.org/assurance)  
**Web Report:** [https://exergynet.org/research-h200-computational-integrity-2026.html](https://exergynet.org/research-h200-computational-integrity-2026.html)  
**Hugging Face Dataset:** [exergynet/ExergyNet-CICA-H200-2026](https://huggingface.co/datasets/exergynet/ExergyNet-CICA-H200-2026)  
**Disclosure Policy:** `WHAT-not-HOW` (Independent EDT INC Research; not commissioned or endorsed by NVIDIA)

## Key Verified Measurements
- **CPU Specification Soundness Control (`f(x) = y`):** Completed cleanly in `13m23s` with a byte-exact verified Groth16 receipt (`risc0-zkvm 3.0.5`).
- **Finding A (`risc0-sys 1.5.0` `eltwise_zeroize_fp`/`fpext`):** `compute-sanitizer --tool memcheck` errors reduced from **`47 → 0`** after applying an upstream-aligned bounds guard (`#3341`).
- **Finding B (`sppark 0.1.15` `_GS_NTT<8,true,bb31_t>`):** Localized **`70` `racecheck` errors (`73` hazards)**, **`4,440` `initcheck` errors**, and **`0` `synccheck` errors**, triggering a deterministic host STARK assertion abort (`combos_divide`, `exit 134`, `0` GPU receipts, `0` forged proofs).
- **Hardware & Telemetry Boundary:** Physical HBM/thermal/ECC degradation was contradicted for the observed crashes (`Volatile Uncorr. ECC = 0`, `36–42°C`, native `sm_90` crashed identically), while unobserved OS `Xid` logs and continuous H200 watt-hour logs remain unrecorded (`INSUFFICIENT_EVIDENCE`).
- **Production Remediation (`risc0-zkvm 3.1.0`):** Legacy selector `0x73c457ba` estopped on Base Mainnet (Nov 19, 2026); active CPU/Docker proving (`PROF-04`, `0xe71e6620`) qualified, while GPU CUDA proving (`PROF-03`) remains held pending full 4-tool Compute Sanitizer zero-error + CPU parity qualification.

## Files
- `CICA_PUBLIC_RESEARCH_REPORT.md` — Full retrospective technical report
- `CICA_PUBLIC_CLAIM_REGISTER.json` — Machine-readable claim & epistemic boundary register
- `CITATION.cff` — BibTeX/CFF citation metadata (`DOI: 10.5281/zenodo.24945304`)
- `SHA256SUMS` — Cryptographic file integrity manifest
