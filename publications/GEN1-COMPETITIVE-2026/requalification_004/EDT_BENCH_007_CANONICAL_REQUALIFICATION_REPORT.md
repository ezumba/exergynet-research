# EDT-BENCH-007 Canonical Attribution Correction, Unstructured Rescoring & Matched Workload Requalification

**Directive:** `EDT-SCIENTIFIC-INTEGRITY-REQUALIFICATION-004` (Directive #2)  
**Concept DOI:** `10.5281/zenodo.24901527`  
**Canonical GEN0 Implementation:** `@lnes/vanguard-memory-node@2.1.2` (`dist/core.js` `SHA-256: c046fbe523054fd2bea09ac24712af55e6425bc684fdb6beeb52022eb05d22ac`), turn-level chronological `top_k=10`  
**Foundation Model:** `vanguard-pro` (blinded cross-vendor judge `gemini-3.5-flash-lite`)  
**Independent Claim-to-Evidence Audit:** `PASS` (`ses_da8301717ffeJ3kpnfeLYplMSm`, `PUB-GATE-01..08` `8/8 PASS`)

---

## 1. Historical Defects Designated `SUPERSEDED` (Historical Observations Preserved)

1. **Unstructured Auto-Pass Defect (`20` Competitive + `40` Industry `IND_05` items):** Historical `len(ans) >= 12` vacuous auto-pass is designated `SUPERSEDED_INVALID_SCORER`. Under blinded LLM technical rubric rescoring, `ARM_3_SEMANTIC_CACHING` dropped from `20/20 (100%)` to **`4/20 (20.00%)`** (`88.75%` combined 240-item Competitive accuracy), while `ARM_7_EXERGYNET_GEN1_COLD` (`16/20 = 80.00%`, `96.25%` combined) and `ARM_8_EXERGYNET_GEN1_MATURE` (`15/20 = 75.00%`, `95.83%` combined) passed the `100% UNVERIFIED_INFERENCE_OUTPUT` honesty control (`0` false elisions).
2. **Silent BM25 Substitution & Baseline Truncation (`IND_03` & `IND_04`):** Historical `IND_03` and `IND_04` runs substituted `_bm25_select_sessions(top_k=1, max_chars=900)` for VMN on `ARM_6/7/8` and truncated `ARM_1_CONVENTIONAL` to `max_chars=2400`. Both historical truncated QA figures are designated `SUPERSEDED_BM25_SUBSTITUTION_AND_TRUNCATION`.

---

## 2. Canonical Matched Turn-Level Requalification (`vanguard-pro`, Blinded `gemini-3.5-flash-lite` Rubric Judge)

### Commercial-Eligible Track: `IND_03_LONGMEMEVAL_S` (`N=105` Conversational QA Items, MIT License)

| Arm | Attribution Status | Correct | Accuracy (95% Wilson CI) | Mean Prompt Tok | Inference Cost | Paired McNemar vs Matched Turn-BM25 |
|---|---|---:|---:|---:|---:|---|
| `ARM_1_TURN_BM25_TOP10_MATCHED` | Qualified Matched Baseline | `65/105` | **61.90%** `[52.35, 70.62]` | `3,406.2` | `$1.447084` | Baseline |
| **`ARM_6_CANONICAL_VMN212_TOP10_MATCHED`** | **Qualified Canonical GEN0 (`VMN@2.1.2`)** | **`63/105`** | **60.00%** `[50.44, 68.86]` | **`1,695.4` (-50.23%)** | **`$0.730760` (-49.50%)** | **`-1.90 pp`, `p = 0.823803` (NS parity)** |
| `ARM_1_HIST_BM25_2400C_TRUNCATED` | `SUPERSEDED` (2,400-char truncated) | `13/105` | `12.38%` | — | — | Historical preserved |
| `ARM_6_HIST_BM25_900C_MISATTRIBUTED` | `SUPERSEDED` (900-char BM25, NOT VMN) | `7/105` | `6.67%` | — | — | `+53.33 pp` recovery (`p = 0.0`) |

### Non-Commercial Segregated Research Track: `IND_04_LOCOMO_NC` (`N=100`, `CC BY-NC 4.0` — Excluded from Commercial Claims)

| Arm (`CC BY-NC 4.0` Non-Commercial Only) | Attribution Status | Correct | Accuracy (95% Wilson CI) | Mean Prompt Tok | Inference Cost | Paired McNemar vs Matched Turn-BM25 |
|---|---|---:|---:|---:|---:|---|
| `ARM_1_TURN_BM25_TOP10_MATCHED` | Qualified Matched Baseline | `32/100` | **32.00%** `[23.67, 41.66]` | `1,126.2` | `$0.467716` | Baseline |
| **`ARM_6_CANONICAL_VMN212_TOP10_MATCHED`** | **Qualified Canonical GEN0 (`VMN@2.1.2`)** | **`32/100`** | **32.00%** `[23.67, 41.66]` | **`1,054.3` (-6.38%)** | **`$0.439556` (-6.02%)** | **`0.00 pp`, `p = 1.000000` (exact parity)** |
| `ARM_6_HIST_BM25_900C_MISATTRIBUTED` | `SUPERSEDED` (900-char BM25, NOT VMN) | `3/100` | `3.00%` | — | — | `+29.00 pp` recovery (`p = 0.0`) |

- **Live Production GEN1 Honesty Control (`IND_05_UNSTRUCTURED`, `15` Live Receipts):** `15/15 = 100%` classified as `UNVERIFIED_INFERENCE_OUTPUT` (`model_invoked = true`, `0` false elisions).
