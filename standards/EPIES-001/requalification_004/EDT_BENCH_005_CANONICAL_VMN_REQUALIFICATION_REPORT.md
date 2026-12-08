# EDT-BENCH-005-PIQ Canonical VMN@2.1.2 Matched 500-Question Requalification & Supersession Notice

**Directive:** `EDT-SCIENTIFIC-INTEGRITY-REQUALIFICATION-004` (Directive #1)  
**Concept DOI:** `10.5281/zenodo.24763045`  
**Dataset:** Full LongMemEval-S `N=500` (`SHA-256: d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`, MIT)  
**Canonical GEN0 Implementation:** Unmodified `@lnes/vanguard-memory-node@2.1.2` (`dist/core.js` `SHA-256: c046fbe523054fd2bea09ac24712af55e6425bc684fdb6beeb52022eb05d22ac`), turn-level chronological `top_k=20`, `500` `Gen0RequestReceipt`s per model  
**Independent Claim-to-Evidence Audit:** `PASS` (`ses_da8301717ffeJ3kpnfeLYplMSm`, `PUB-GATE-01..08` `8/8 PASS` on both tracks)

---

## 1. Supersession of Historical `vmn_rc` Candidate Adapter

In `PIQ-001` / `PIQ-002` (`10.5281/zenodo.24763046`), the arm labeled xLMP/VMN executed a research-candidate retrieval script (`vmn_rc` / `xlmp_rc_v2` with benchmark-specific regex query classification) rather than unmodified `@lnes/vanguard-memory-node@2.1.2`, and `PIQ-002` Frontier 500 applied `GOVERNED_SYSTEM_PROMPT` to `xlmp_rc_v2` while giving `bm25_okapi_top5` a plain 3-line prompt. Historical files remain preserved unmodified and are designated **`SUPERSEDED_CANDIDATE_RC_ADAPTER_AND_PROMPT_ASYMMETRY`**.

---

## 2. Canonical Matched `N=500` Results (Identical `GOVERNED_SYSTEM_PROMPT` & Cross-Model Blinded Official Judge)

### Track 1 — Frontier 500 (`gemini-3.8-flash`, Blinded Cross-Model Judge `gemini-3.5-flash-lite`)

| Matched Arm (`N=500`) | Architecture Class | Correct | Accuracy (95% Wilson CI) | Mean Prompt Tok | Gen Cost | $/Correct | Paired McNemar vs Matched BM25 |
|---|---|---:|---:|---:|---:|---:|---|
| `bm25_okapi_top5_matched` | `HYBRID_RRF_BASELINE` | `417/500` | **83.40%** `[79.89, 86.40]` | `14,885.5` | `$5.6854` | `$0.013634` | Baseline |
| **`canonical_vmn212_top20_matched`** | **`GEN0_CANONICAL` (`VMN@2.1.2`)** | **`395/500`** | **79.00%** `[75.22, 82.34]` | **`3,750.0` (-74.81%)** | **`$1.5121` (-73.40%)** | **`$0.003828` (3.56×)** | `-4.40 pp`, `p = 0.021383` (sig.) |
| `xlmp_rc_v2_matched` | `GEN0_CANDIDATE_RC` (Non-Prod) | `394/500` | `78.80%` `[75.00, 82.16]` | `2,673.3` | `$1.0868` | `$0.002758` | `-4.60 pp`, `p = 0.017014`; vs `VMN@2.1.2`: `p = 1.0` |

### Track 2 — Track A 500 (`gemini-3.5-flash-lite`, Blinded Cross-Model Judge `gemini-3.5-flash`)

| Matched Arm (`N=500`) | Architecture Class | Correct | Accuracy (95% Wilson CI) | Mean Prompt Tok | Gen Cost | $/Correct | Paired McNemar vs Matched BM25 |
|---|---|---:|---:|---:|---:|---:|---|
| `bm25_okapi_top5_matched` | `HYBRID_RRF_BASELINE` | `361/500` | **72.20%** `[68.12, 75.95]` | `14,885.5` | `$2.2843` | `$0.006328` | Baseline |
| **`canonical_vmn212_top20_matched`** | **`GEN0_CANONICAL` (`VMN@2.1.2`)** | **`366/500`** | **73.20%** `[69.15, 76.89]` | **`3,750.0` (-74.81%)** | **`$0.6151` (-73.07%)** | **`$0.001681` (3.76×)** | **`+1.00 pp`, `p = 0.690826` (NS parity)** |
| `xlmp_rc_v2_matched` | `GEN0_CANDIDATE_RC` (Non-Prod) | `351/500` | `70.20%` `[66.05, 74.04]` | `2,673.3` | `$0.4504` | `$0.001283` | `-2.00 pp`, `p = 0.389771`; vs `VMN@2.1.2`: `-3.00 pp` (`p = 0.1006`) |

- **Preserved Negative / Implementation Finding:** Unmodified `@lnes/vanguard-memory-node@2.1.2` outperformed the regex `vmn_rc` candidate on both models (`79.00%` vs `78.80%` on `gemini-3.8-flash`; `73.20%` vs `70.20%` on `gemini-3.5-flash-lite`), exhibited `21` `Object.prototype` turn-key collisions across ~24,000 haystack turns (documented for `v2.1.3` hardening), matched `BM25 Top-5` accuracy on `gemini-3.5-flash-lite` (`+1.00 pp`, `3.76×` lower $/correct), and traded `-4.40 pp` (`p = 0.0214`) for `-74.81%` prompt tokens (`3.56×` lower $/correct) against frontier `gemini-3.8-flash` matched `BM25 Top-5` (`83.40%`).
