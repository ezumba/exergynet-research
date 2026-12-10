# Governed Cognition Reuse Across Heterogeneous Model Communication: An ExergyNet GEN1 and Cache-to-Cache Integration Pilot

**Benchmark Identifier:** `EDT-BENCH-011-C2C` (`QUALIFIED_PILOT`)  
**Institution:** Ezumba Dynasty Trust / ExergyNet  
**Date:** December 9, 2026  
**ExergyCode Runtime:** `1.0.0-exergycode.4-009e.18` (upgraded across `009e.12 -> 009e.14 -> 009e.15 -> 009e.18`)  
**Competitor Baseline:** Official `thu-nics/C2C` (`5eac72b90faf7b3dc2638e874fe7cba1e74c8bcf`, Apache-2.0) + `nics-efc/C2C_Fuser` (`qwen3_0.6b+qwen2.5_0.5b_Fuser/final`)

---

## Abstract

This pilot (`EDT-BENCH-011-C2C`) empirically separates **cross-model semantic communication efficiency** (native Cache-to-Cache, C2C) from **governed post-verification computation avoidance** (ExergyNet GEN1) and evaluates their integration under the governed `ExergyCode` engineering runtime. Across matched `n=20` pilot suites, native C2C (`Qwen/Qwen3-0.6B` + `Qwen/Qwen2.5-0.5B-Instruct`) reduced total tokens by **57.4%** on open-ended NLP (`MMLU-Redux + GSM8K`) and **56.1%** on parametric deterministic tasks (`c_to_f`) relative to two-stage Text-to-Text collaboration, while raising `c_to_f` accuracy from `0/20` (`0%`) to `12/20` (`60%`, McNemar `p=0.000488`), though still executing full dual-model forward passes and `10.84–33.51 MB` of KV-cache projection per suite. Conversely, on verified deterministic contracts (`c_to_f`, `c_to_k`), ExergyNet GEN1 Mature eliminated **100%** of downstream model invocations (`17/17` on `c_to_f`, `3/3` unseen `c_to_k`, `0` inference tokens, `$0.00` marginal inference cost) — including unseen numerical inputs where exact-match caching achieves `0%` hits — while failing closed (`0/6` false reuse) on unregistered open-ended NLP and unregistered deterministic families (`km_to_mi`, `relational_threshold_policy`, `hr_to_sec`). In authentic C2C-to-GEN1 output-level integration (`ARM_H`), GEN1 independently verified and corrected erroneous upstream C2C outputs (`-68.0 -> -40.0`, `111.6 -> 107.6`) prior to zero-model-call reuse.

---

## 1. Measurement Boundary Specification & Persistent Execution

Prior draft metrics comparing GEN1 sidecar retrieval (`216.26 ms`) against standalone CLI wall latency (`23,384.65 ms`) were withdrawn and reconstructed strictly on identical boundaries:

| Execution Mode & Boundary | GEN0 (`vanguard-pro`) | GEN1 Mature (`vanguard-pro`) | Matched Delta |
|---|---:|---:|---|
| **Standalone `-p` Backend Request** (`model.request.completed - started`, Suite 2) | `1,941.50 ms` | `1,183.00 ms` | **39.07% reduction** |
| **Standalone `-p` Full CLI Wall** (includes ~15s MCP OAuth connect wait) | `23,384.65 ms` | `22,862.20 ms` | **2.23% reduction** |
| **Sidecar Retrieval Only** (`sidecar_latency_ms`) | N/A | `216.26 ms` | GEN1 internal retrieval |
| **Persistent `app-server` Warm Turns (Turns 2–3, `0 ms` process/MCP/auth)** | `2,619.35 ms` (`7,875` tok) | `2,670.74 ms` (`0` tok, `$0.00`) | **~9x E2E faster** vs standalone `-p`; `100%` token/cost elimination |

Causal profiling established that ~15.0s of standalone `exergycode -p` latency originated from a single HTTP MCP OAuth timeout (`15,028 ms`) on every cold process start; warm multi-turn sessions on persistent `exergycode app-server` eliminate per-turn process, MCP, and authentication initialization (`0.0 ms`).

---

## 2. Same-Family vs Heterogeneous Experimental Controls

Model-family differences (`0.6B+0.5B` locally vs `vanguard-pro` on Portal) are strictly separated from architecture comparisons.

### 2.1 Same-Family C2C Evaluation (`Qwen/Qwen3-0.6B` + `Qwen/Qwen2.5-0.5B-Instruct`, CPU `bfloat16`)
- **Suite 1 (`edinburgh-dawg/mmlu-redux-2.0` n=10 + `openai/gsm8k` n=10):**
  - `ARM_A0_NATIVE_RECEIVER` (`0.6B`): `35.0%` (`7/20`), `7,251.8 ms` median, `4,087` tokens
  - `ARM_A1_NATIVE_SHARER` (`0.5B`): `20.0%` (`4/20`), `8,104.1 ms` median, `4,854` tokens
  - `ARM_B_TEXT_TO_TEXT`: `35.0%` (`7/20`), `14,216.5 ms` median, `9,975` tokens (`8,110 B` text)
  - `ARM_C_NATIVE_C2C`: `20.0%` (`4/20`, McNemar `p=0.375` non-significant), `10,712.1 ms` (**24.7% faster** vs Text-to-Text, Wilcoxon `p < 0.01`), `4,253` tokens (**57.4% reduction** vs Text-to-Text), `33.51 MB` KV transfer
- **Suite 2 (`c_to_f`, n=20):**
  - `ARM_A0_NATIVE_RECEIVER`: `0.0%` (`0/20`), `5,653.2 ms` median, `1,862` tokens
  - `ARM_B_TEXT_TO_TEXT`: `70.0%` (`14/20`), `3,171.3 ms` median, `3,067` tokens
  - `ARM_C_NATIVE_C2C`: `60.0%` (`12/20`, **+60 pp** over Receiver, McNemar `p=0.000488`), `3,451.1 ms` median, `1,345` tokens (**56.1% reduction** vs Text-to-Text), `10.84 MB` KV transfer

### 2.2 Same-Model ExergyNet Evaluation (`vanguard-pro`)
- **Matched `n=10` Baseline (`5` Suite 1 + `5` Suite 2):** Two-Stage `vanguard-pro` (`80.0%`, `20` calls, `87,984` tok, `$0.3593`) vs `GEN0` (`90.0%`, `10` calls, `34,026` tok, `$0.1442`) vs `GEN1 Mature` Suite 2 subset (`100.0%`, `5/5`, `1` cold + `4` elided calls, `4,484` tok, `$0.0180`).
- **Full Suite 1 (`n=20`):** `GEN0` `85.0%` (`17/20`), `GEN1 Cold` `90.0%` (`18/20`), `GEN1 Repeated` (`n=6`) `100.0%` with **0/6 false reuse** (refuses unverified open-ended NLP reuse).
- **Full Suite 2 (`n=20`):** `GEN0` `90.0%` (`18/20`), `GEN1 Mature` (`items 4..20`, `n=17`) **`100.0%` (`17/17`), `0` model invocations, `0` tokens, `$0.0000` marginal inference cost**.

---

## 3. Authentic Output-Level C2C + GEN1 Integration (`ARM_H`)

- **Distinction:** `ARM_H` performs **output-level candidate integration** (C2C runs upstream and supplies candidate answers + KV-byte provenance to ExergyNet GEN1), **not** internal KV-cache tensor sharing across Portal GEN1.
- **Result (`c_to_f`, n=7):** Following 3 cold admissions, GEN1 achieved `4/4` (`100%`) verified zero-model-call reuse and rejected/corrected erroneous C2C arithmetic candidates (`-68.0 -> -40.0` on `c2f:07`; `111.6 -> 107.6` on `c2f:09`).
- **Open-ended NLP (`n=2`):** GEN1 refused admission (`0/2` false reuse), classifying unregistered open-ended C2C->GEN1 reuse as unsupported.

---

## 4. Deterministic Capability Boundaries & Controls

- **Live Admitted Contracts:** `c_to_f` (`17/17` Mature) and `c_to_k` (`3/3` unseen inputs: `12.5 C -> 285.65 K`, `-40.0 C -> 233.15 K`, `36.6 C -> 309.75 K`, `0` model calls), with safe fallback on policy switch (`gen0`), namespace invalidation, and non-numeric input (`INVALID_INPUT`).
- **Unregistered Families (`km_to_mi`, `relational_threshold_policy`, `hr_to_sec`, `n=3` each):** Live Portal GEN1 failed closed (`0%` false reuse). General-purpose cognition compilation is **not** claimed from registered deterministic contracts.
- **Matched Controls:** Exact-match response caching achieved `0%` hits on unseen parameter values; conventional static Python functions executed in `<0.002 ms` (`0` LLM calls, `100%` accuracy) whenever the rule is already hard-coded.

---

## 5. Governance, Resource Accounting & ExergyCode Remediation

- **ExergyCode Remediation (`009e.12 -> 009e.14 -> 009e.15 -> 009e.18`):** Restored governed mid-turn `10/10` model allowance continuation (`TaskResourceExtension`), remediated Authority/Resource UI focus/scroll/resize/expiry handling (`EC030` 4/4, `EC029` 4/4, live PTY `24x80->18x64`), fixed Linux uppercase path preservation in `cond:source_inspection`, added fail-closed `--max-spend-usd` / `--spend-ledger` enforcement (`EC031` 2/2 + live block), and enabled per-session `GEN0`/`GEN1` routing on persistent `app-server`.
- **Separated Promotional Spend:** Initial `bench011_kilo_hydrogen` pilot `$1.346296` (`<= $2.00` ceiling); Closure-002 verification `+$0.681932` (`$2.028228` combined benchmark promo spend); Engineering sessions `$0.645824`; Local C2C CPU `$0.00`; Cloud GPU `$0.00`; Raw-key cash execution `HARD_DISABLED` (`$0.00`).
- **Independent Verification:** Sentinel Guild `evd_4c2a958259024269` verified (`EVIDENCE_EXISTENCE_VERIFIED`, `EVIDENCE_INTEGRITY_VERIFIED`) by `sentinel-core` (`2026-12-09T20:38:06.442Z`); independent audit subagents (`ses_da39ca634ffey2IJLTy4GGN6RZ`, `ses_da378f9acffeZlSx0KqPiB4rER`) verified quantitative integrity.

---

## 6. Unresolved Limitations & Future Work

1. Pilot scale (`n=20` per suite) on local CPU (`0.6B+0.5B` C2C pair) — larger GPU-hosted pairs (`4B+8B`) and full-corpus runs remain future work.
2. Portal GEN1 sidecar fronts `vanguard-pro`/`vanguard-ultra` only, preventing direct `Qwen3-0.6B` execution through Portal GEN1.
3. Registered GEN1 contracts in this environment cover `c_to_f` and `c_to_k`; broader verifiable domain adapters require authorized server-side policy registration.
