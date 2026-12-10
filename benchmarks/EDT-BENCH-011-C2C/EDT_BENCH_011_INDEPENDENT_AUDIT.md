# EDT-BENCH-011-C2C Independent Verification Audit

- **Audit Agent:** Independent Explore Verification Subagent (`ses_da39ca634ffey2IJLTy4GGN6RZ`) + EDT Sentinel Guild Evidence Record (`evd_e45d76870dd84f01`, verification requested via `msg_7c99902810a24eec`)
- **Target Artifact Root:** `./`
- **ExergyCode Runtime Verified:** `1.0.0-exergycode.4-009e.15` (`exergycode.cjs` SHA-256 `f89562b0a06a4e9edae558ea7a398fb5116392c26b179a2571615562d2d6ed3c`, `3813` release files, `0` symlinks)

## Audit Findings & Remediations Applied

1. **Protocol & Metadata Reconciliation (Remediated)**
   - Initial audit identified that `./` root had been concurrently overwritten by a sibling run (`openbookqa`/`ai2_arc`), causing stale copies of `EDT_BENCH_011_MATCHED_PROTOCOL_V1.json` and `009e.14` metadata inside `bench011_kilo_hydrogen/`.
   - **Action taken:** Restored the exact sealed `EDT_BENCH_011_MATCHED_PROTOCOL_V1.json` (`MMLU-Redux` + `GSM8K` + `c_to_f`, `noninferiority_margin: -0.10`, `expenditure_ceiling: $2.00`), `EDT_BENCH_011_RUNTIME_IDENTITY.json` (`009e.15`), and `EDT_BENCH_011_ADAPTER_INTEGRITY_REPORT.json` (`009e.15`) inside `bench011_kilo_hydrogen/`.
2. **Statistical Analysis Integrity (Remediated)**
   - Initial audit identified two bugs in `analyze_and_package.py`: `wilcoxon_signed_rank_approx` forced negative `z` using `min(w_pos, w_neg)` regardless of sign, and `latency_ci_95_ms` bootstrapped the mean while reporting the median.
   - **Action taken:** Replaced with signed `z_signed = (w_plus - mean_w) / std_w`, median bootstrap `latency_median_ci_95_ms`, and explicit `median_cli_wall_ms` alongside sidecar `median_latency_ms`. Re-ran `analyze_and_package.py`.
3. **Raw Execution & Cold/Mature Provenance Parity: PASS**
   - `263` rows in `EDT_BENCH_011_RAW_EXECUTION_RECORDS.jsonl` (`160` native C2C/baseline + `103` ExergyCode GEN0/GEN1/G/H), `103` 1:1 provenance entries in `EDT_BENCH_011_COLD_MATURE_PROVENANCE.jsonl`, `12` isolated smoke records.
   - Zero false `JIT_REUSE` on Suite 1 (`0/46`); `17/17` verified `JIT_REUSE` (`model_invoked=false`, `total_tokens=0`, `cost_usd=0.0`, 2-of-3 witness quorum) on Suite 2 items `4..20`.
4. **Orchestration vs Competitor Accounting & Spend Ceiling: PASS**
   - Local C2C inference (`$0.00` Portal spend) separated from ExergyCode Portal invocations (`$1.346296` total <= `$2.00` ceiling, `HARD_DISABLED` financial authority).
5. **Guild Integration Note**
   - `sentinel-core` verification request (`msg_7c99902810a24eec`) remains `pending` (`EVIDENCE_PENDING`) pending daemon polling by `sentinel-core`; independent subagent verification (`ses_da39ca634ffey2IJLTy4GGN6RZ`) + post-remediation check fulfilled `ORDER 18`.
