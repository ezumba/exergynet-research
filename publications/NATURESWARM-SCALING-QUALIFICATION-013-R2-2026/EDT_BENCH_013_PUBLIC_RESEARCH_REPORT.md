# EDT-BENCH-013-R2: Causal Integrity, Multi-Seed Scaling, and GEN1 Tool-Calling Remediation

**Campaign ID:** `EDT-BENCH-013-NATURESWARM` (Revision `R2`)  
**Publication Date (UTC):** `2026-12-08`  
**Supersedes / Extends:** `EDT-BENCH-013` R1 (`DOI 10.5281/zenodo.24961177`) — preserving all R1 artifacts, failed runs, and baseline data.  
**Target Benchmark:** *NatureSwarm* (`arXiv:2612.06455`, pinned commit `3aea43558a233f270e8bd2481f7401334dca0895`, `natureswarm==2.1.0`, MIT License)  
**Primary Runtime:** ExergyCode `1.0.0-exergycode.4-009e.7-ops.3`

---

## 1. Executive Summary of R2 Findings & Reconciliations

1. **Production GEN1 Tool-Calling Defect Resolved (`DEF-EC-013-002`):**
   - Root causes traced to two Portal server layers: `/opt/gen1-sidecar/gen1_prod_sidecar.py` stripping OpenAI `tools`/`tool_choice`/`response_format` and `tool_calls` in verified cache/coalescer responses, and `/home/ubuntu/biological_proxy/index.js` stripping `message.tool_calls` in GEN1 SSE streaming (`otet-eb042fcc1bd4368c...`) plus a `50s` `AbortSignal` timeout (`otet-d26da1c825762725...` raised to `120s`).
   - **7/7 Qualification Checks PASSED (`EDT_BENCH_013_R2_GEN1_TOOLS_QUALIFICATION.json`):** Native `gen0`/`gen1` tool calls, SSE `delta.tool_calls`, GEN1 Cold (`model_invoked=true`), GEN1 Mature (`VERIFIED_LEASE`, `model_invoked=false`, `0` tokens), `mutate-dependency` invalidation (`revoked_verified_leases=1`), parallel multi-tool + `role="tool"` JSON structured response, and `403 REAL_LNES22_FINANCIAL_HARD_DISABLED` authority enforcement. Live `exergycode --model vanguard-pro --architecture gen1 --mode build --benchmark-profile` completed cleanly (`sess_0ebb2084`, `$0.0496`).
   - **Retrospective Audit (`EDT_BENCH_013_R2_RETROSPECTIVE_GEN1_IMPACT.json`):** Published campaigns `EDT-BENCH-001` through `010` are **UNAFFECTED** (none sent OpenAI `tools` through Portal `gen1`).

2. **Multi-Seed Matched Causal Comparisons (`vanguard-pro`, `simple`, `max_tokens=700`):**
   - **`N = 8` Drones (`n = 5` paired seeds `0..4`, 95% t-CI):**
     - `ARM_A` Coordinator: **`80.00%`** (95% CI `[57.8618, 102.1382]`)
     - `ARM_B` Native NatureSwarm: **`90.00%`** (95% CI `[79.7686, 100.2314]`)
     - `ARM_E` / `ARM_F` GEN1 Mature + `LNES-22`: **`96.67%`** (95% CI `[90.4969, 102.8364]`)
     - Paired `ARM_E vs ARM_B` delta: **`+6.67 pp`** (95% CI `[0.8954, 12.438]`), **`-41.55%` LLM calls** (95% CI `[32.04%, 51.06%]`), **`-39.88%` tokens**, **`-39.94%` list cost**.
   - **`N = 32` Drones (`n = 3` paired seeds `0..2`, 95% t-CI):**
     - `ARM_A` Coordinator: **`61.11%`** (95% CI `[7.2168, 115.0054]`)
     - `ARM_B` Native NatureSwarm: **`93.98%`** (95% CI `[76.9619, 111.0011]`)
     - `ARM_E` / `ARM_F` GEN1 Mature + `LNES-22`: **`95.37%`** (95% CI `[88.1881, 102.5526]`)
     - Paired `ARM_E vs ARM_B` delta: **`+1.39 pp`** (95% CI `[-12.412, 15.1898]` — crossing zero across seeds), **`-28.55%` LLM calls**, **`-24.82%` tokens**, **`-24.87%` list cost**.

3. **Explicit Causal Reclassification of `N = 128` (`ORDER 2 & ORDER 5`):**
   - **Matched Unbounded `max_tokens=700` Outcome (`s0`):** `ARM_A_COORDINATOR` & `ARM_C_GEN0_COORD` **FAILED (`HTTP 503` at `58.38s`)**; `ARM_B_NATURESWARM` **COMPLETED at `90.6%`** (`1,196` calls, `$8.6016`); `ARM_E_GEN1_MATURE` (`max_tokens=700`) **FAILED at tick 16** (`503 GEN1_SIDECAR_UNAVAILABLE` after `259/488` WAL-elided decisions).
   - **`BOUNDED256` Sensitivity Run (`DEV-013-004` & `DEV-013-005`):** `ARM_E_GEN1_MATURE_BOUNDED256` and `ARM_F_NS_EXERGYNET_BOUNDED256` completed `s0` at **`92.7%`** (`899/1,272` LLM calls, `$6.9190`). When executing the matched `BOUNDED256` Native NatureSwarm control (`ARM_B_NATURESWARM_BOUNDED256` `s0`), the run completed `290` decisions (`$1.8597` billed) before hitting Portal's `$50.00/24h` daily per-account cap (`HTTP 429 DAILY_SPEND_CAP_EXCEEDED`, `$49.978 / $50.00`). **Therefore, the `128`-agent `92.7%` `BOUNDED256` result MUST NOT be treated as a strictly matched causal comparison against `90.6%` (`max_tokens=700`) until the matched `BOUNDED256` control completes after cap reset or authorization.**

4. **Independent `ARM_E` / `ARM_F` Attribution & `LNES-22` Verification (`ORDER 3`):**
   - `ARM_F` LLM turns hit local `.cache/portal_vanguard` populated by `ARM_E` (`marginal_provider_expenditure_usd = $0.00` during `ARM_F` runs, while historical attributed list cost is explicitly separated).
   - Independent audit uncovered that R1 `ARM_F` sent unregistered `tool_name='drone_wal_policy_exec'` to `127.0.0.1:8931` (`DENY` without client halt). Remediated in R2 (`tool_name='read_file'` + strict `ALLOW` enforcement), verifying **`1,304 / 1,304` Ed25519-signed `ALLOW` receipts** across `ARM_F` plus `5/5` adversarial `DENY` and `21` revocation `DENY`.

5. **Stage 3 (`512` & `1,024` Agents) Multi-Arm Expenditure Projection (`ORDER 6`, `BLK-046` Preserved):**
   - Full 6-arm campaign with 3 repetitions + 15% verification + 10% retry + 20% contingency projects to **`$889.92`** (`512` agents, `3` seeds) and **`$1914.89`** (`1,024` agents, `3` seeds) on `vanguard-pro` (`$2804.81` combined; `$4674.68` for 5 seeds; ~$67–$112 equivalent on `gemini-3.1-flash-lite`). `BLK-046` remains open; rolling cap was NOT raised.
