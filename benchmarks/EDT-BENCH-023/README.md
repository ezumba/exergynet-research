# EDT-BENCH-023: Bounded External Memory and Deterministic Routing vs. Full-KV and Fixed-Memory Streaming on RULER (4K to 4M)
**Authors:** Seven Ezumba (ORCID 0009-0008-4212-1739), EDT INC | **Affiliation:** ExergyNet Research, Indianapolis, IN, USA | **Date:** 2026-12-20 | **License:** CC-BY-4.0
## 1. Envelope
Fresh 715-sample NVIDIA/RULER evaluation (4K-4M, 13 tasks, Gemma 4 E2B Q8_0, llama.cpp b12751 greedy) comparing ExergyNet DEL+xLMP (VMN 2.3.0-del.rc4) vs xLMP GEN0, T4 Full-KV, and SGF (arXiv:2612.17084).
## 2. Confirmatory Results
| Arm | Scope | Macro | 8-NIAH | cwe | fwe | vt | qa_1 | qa_2 | Prompt Tokens | GPU Energy/Cost |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Native DEL+xLMP | 715/715 (4K-4M) | 93.71% [92.31,95.10] | 100.00% | 100.00% (0 calls) | 100.00% (0 calls) | 100.00% (0 calls) | 70.91% | 47.27% | 2,231,464 | 41,129.22 J (61.387 J/ok) / USD 0.0922 |
| Historical GEN0 | 715/715 (4K-4M) | 80.14% | 100.00% | 5.27% | 95.15% | 25.09% | 67.27% | 49.09% | 514,366 | 40,016.07 J / USD 0.0912 |
| Full KV (T4) | 348/390 (4K-128K) | 78.57% | - | - | - | - | - | - | 9,634,923 | 559,623.5 J / USD 2.1889 |
| SGF Ref (RTX 5070 Ti) | 715/715 (4K-4M) | 85.34% | 99.26% | 64.18% | 75.15% | 41.45% | 81.82% | 52.73% | 542,967,570 | 699,555.5 s wall |
- 243.3x fewer prompt tokens vs SGF (2,231,464 vs 542,967,570); 165/165 CPU DEL (0 calls) + 550/550 GPU.
- Matched cohorts: 259/715 byte-exact 82.63% vs SGF 78.30% (+4.33 pp, 260.09x tokens); 397/715 ref-exact 88.66% vs SGF 80.39%.
- Within-T4 (337 runs 4K-128K): 94.96% vs Full KV 85.23% at 20.01x lower GPU energy (18,692.39 J vs 374,009.2 J).
- Separate GEN1 (35 snapshots, unblended): Cold 93.71% (2018.09 ms, USD 0.122676) vs Mature 93.71% (14.56 ms, 0 calls, 100.0% invalidation). Open-ended RULER uses MODEL_ONLY_BYPASS on production sidecar.
## 3. Limitations
1. 259/715 byte-exact parity (397/715 ref parity). 2. QA trailed SGF (qa_1 70.91% vs 81.82%; qa_2 47.27% vs 52.73%). 3. SGF ran on RTX 5070 Ti vs T4; Full KV halted at 348/390. 4. 165 CPU samples account CPU time + 5.984 GiB peak temp disk; no universal claim.
