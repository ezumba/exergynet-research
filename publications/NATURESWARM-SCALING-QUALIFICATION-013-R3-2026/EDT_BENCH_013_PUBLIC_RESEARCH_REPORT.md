# EDT-BENCH-013-R3: Final Causal Qualification, Attribution Separation, and Semantic LNES-22 Binding

**Campaign ID:** `EDT-BENCH-013-NATURESWARM` (Revision `R3`)  
**Date (UTC):** `2026-12-08`  
**Version History Preserved:** R1 (`DOI 10.5281/zenodo.24961177`), R2 (`DOI 10.5281/zenodo.24976448`)  
**Target:** *NatureSwarm* (`arXiv:2612.06455`, pinned commit `3aea43558a233f270e8bd2481f7401334dca0895`, `natureswarm==2.1.0`, Python `3.12.3`)  
**Runtime:** ExergyCode `1.0.0-exergycode.4-009e.9`

---

## 1. Key R3 Reconciliations & Verifications

1. **128-Agent `BOUNDED256` Portal Cap Status (`Item 1`):**
   - Portal database inspection (`rho_obligations`) verified `6,871` inference obligations totaling **`$49.975528` of `$50.000000`** in the trailing 24-hour window (oldest obligation `2026-12-07T22:44:28.69Z`).
   - Only `$0.024472` remains until `2026-12-08T22:44:29Z`; `ARM_B_NATURESWARM_BOUNDED256_simple_n128_s0` (`290` decisions completed, `HTTP 429 DAILY_SPEND_CAP_EXCEEDED`) cannot finish its remaining `~$6.75` within existing authorization. Accordingly, `N=128 BOUNDED256` (`92.71%`) remains strictly classified as an **unmatched sensitivity run**, NOT a matched causal comparison.

2. **LNES-22 Semantic Binding & Consequence Enforcement (`Item 2`):**
   - Verified `9/9` semantic binding tests (`EDT_BENCH_013_R3_LNES22_SEMANTIC_BINDING.json`, `100%` Ed25519 signature verification via authority key `b7caf414...`): `3/3` semantically bound operations (`TOOL.COORDINATOR_MESSAGE`/`SubmitResult`, `TOOL.READ_FILE`/`VmnRecall`, `TOOL.SEARCH_FILES`/`VmnSearch`) allowed with `arguments_digest` parity; `6/6` negative tests (capability misrepresentation, cross-tool mismatch, ungranted `TOOL.WRITE_FILE`/`VmnIngest` leaving `0` bytes on disk, post-auth argument tampering, nonce replay, and disabled `TRANSFER_FUNDS`) blocked with zero side effects.
   - Re-verified **`2,261 / 2,261`** live Ed25519-signed, `arguments_digest`-bound `LNES-22` `ALLOW` receipts across `ARM_F` episodes (`0` benign denials).

3. **Strict 4-Layer Inference Attribution Separation (`Item 3`, `EDT_BENCH_013_R3_INFERENCE_ATTRIBUTION_MATRIX.json`):**
   - **Native Portal `GEN1` sidecar elision:** `0` elisions on uncached varying RescueEnv prompts (`order6_bench013_pilot.py`: `ARM_B gen0` `1.000`, `89` calls vs `ARM_F gen1 NO_WAL` `0.9444`, `80` uncached calls, `$0.95894`), versus `100%` elision (`VERIFIED_LEASE`, `0` tokens) on server-verified `tool_call_contract` (`EDT_BENCH_013_R2_GEN1_TOOLS_QUALIFICATION.json`).
   - **Benchmark-local `CognitionWAL` deterministic rule elision (`ARM_E`):** `-41.55%` LLM calls at `N=8` (`5` seeds), `-28.55%` at `N=32` (`3` seeds), `-24.83%` at `N=128` (`BOUNDED256`).
   - **Local `.cache/portal_vanguard` HTTP replay (`ARM_F` on matched seeds):** `0` marginal API calls (`$0.00` marginal Portal cost while executing live `LNES-22` and `VMN`).
   - **Cold / Mature / Lifecycle separation:** Cold formation (`$0.4688`) vs Mature `N=8` mean (`$0.2647`) vs amortized lifecycle (`$0.3668` at 1 reuse -> `$0.2667` at 100 reuses vs `$0.4408` native).

4. **Small-Sample Paired Sensitivity Analysis (`Item 4`):**
   - **`N=8` (`n=5` seeds):** Parametric 95% t-CI for score delta was `[0.8954, 12.438]` pp (`mean +6.67 pp`), whereas exact nonparametric paired sensitivity yields **Wilcoxon / permutation / sign `p = 0.125`** (`Hodges-Lehmann +5.56 pp`, bootstrap 95% CI `[3.3333, 10.0]`). For LLM call reduction (`-41.55%`), all `5/5` seeds improved (`p = 0.0625`, the minimum achievable exact two-sided `p` at `n=5`).
   - **`N=32` (`n=3` seeds):** Score delta `mean +1.39 pp`, t-CI `[-12.412, 15.1898]`, **Wilcoxon / permutation `p = 0.75`** (`sign p = 1.0`).
   - **Explicit Boundary:** With `n=3–5` seeds (`min p = 0.25` / `0.0625`), generalized statistical superiority is **NOT** claimed.

5. **Extended Retrospective Audit (`Item 5`), Remote VMN Verification (`Item 6`), CAS Guard (`Item 7`), Lower-Cost `512/1024` Protocol (`Item 8`):**
   - `EDT-BENCH-001`..`010`, `CICA`, and `SINK` were unaffected by `DEF-EC-013-002`; post-fix `PRODUCTION-002` and `R2`/`R3` passed cleanly (`EDT_BENCH_013_R3_EXTENDED_RETROSPECTIVE_AUDIT.json`).
   - Remote LNES-17 `mainnet` VMN sync + retrieval integrity verified (`remote_ingest_acknowledged=true`, `remote_identity_confirmed=true`, `authenticated_retrieval_completed=true`, `retrieved_content_integrity_verified=true`).
   - Lower-cost `gemini-3.1-flash-lite` `512 + 1,024` protocol sealed (`EDT_BENCH_013_R3_LOWER_COST_SCALE_PROTOCOL.json`): `$23.69` lean 1-seed `B vs F` / `$129.36` full 6-arm 2-seed (`21.7x` lower than `$2,804.81` on `vanguard-pro`), zero unauthorized spend initiated (`BLK-046` preserved).
