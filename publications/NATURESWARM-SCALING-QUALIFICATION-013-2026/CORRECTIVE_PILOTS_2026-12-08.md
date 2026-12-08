# Corrective Qualification Pilots & Offline Rescore Addendum (2026-12-08)

Executed under `EDT-SCIENTIFIC-INTEGRITY-PRODUCTION-AND-REQUALIFICATION-002` (aggregate corrective trial spend well within `$75.15` cap; gated by `EDT-BAAS-001-v2.0`).

1. **`EDT-BENCH-005-PIQ` (`n=50` Stratified LongMemEval-S Matched-Prompt Pilot on `gemini-3.5-flash-lite`, `$0.098996`, `EDT-BAAS-001-v2.0 PASS`):**
   - `bm25_okapi_top5_matched_prompt`: `32/50 = 64.00%` (`14,514.8` mean PT, `$0.074577`)
   - `xlmp_vmn_v212_matched_prompt` (canonical `@lnes/vanguard-memory-node@2.1.2`): `30/50 = 60.00%` (`1,719.5` mean PT, `-88.15%` PT, `$0.010320`)
   - `xlmp_rc_v2_matched_prompt` (`vmn_rc` under identical `SYSTEM_PROMPT`): `33/50 = 66.00%` (`2,469.2` mean PT, `-82.99%` PT, `$0.014099`)

2. **`EDT-BENCH-007-COMPETITIVE & INDUSTRY`:**
   - **Offline Verifiable Rescore (`220` verifiable Competitive items excluding `20` `unstructured` `len>10` auto-pass):** `CTRL_DET_MATCHED` `220/220 (100.0%)`, `ARM_7` `220/220 (100.0%, $0.058880)`, `ARM_8` `220/220 (100.0%, $0.050376)`, `ARM_1` `200/220 (90.91%)`, `ARM_3` semantic cache `46/220 (20.91%)`.
   - **Corrective `12Q` `IND_03_LONGMEMEVAL_S` Pilot (`vanguard-pro` + blinded cross-family `gemini-3.5-flash-lite` judge, `$0.409157`, `EDT-BAAS-001-v2.0 PASS`):** `ARM_6_GEN0_VMN_CANONICAL` (`VMN@2.1.2` per-turn) recovered `7/12 = 58.33%` (`1,642.8` mean PT, `$0.089384`) vs `28K`-char capped `ARM_5_BM25` `2/12 = 16.67%` (`6,223.3` mean PT, `$0.319773`).

3. **`EDT-BENCH-013-NATURESWARM` (`n=8, seed=0` Live Uncached Pilot, `CognitionWAL` Disabled, `$0.958940`):**
   - `ARM_B_GEN0_LIVE_UNCACHED` (`gen0`): `score = 1.000`, `89` live uncached calls (`0` cache hits, `0` WAL), `$0.505740`.
   - `ARM_F_GEN1_LIVE_UNCACHED_NO_WAL` (`gen1`): `score = 0.9444`, `80` live uncached calls (`0` cache hits, `0` WAL/GEN1 elisions), `$0.453200`.
   - Confirms that on open-ended RescueEnv prompts without pre-registered declarative contracts or `CognitionWAL`, live Portal `GEN1` performs `0` cognitive elisions.
