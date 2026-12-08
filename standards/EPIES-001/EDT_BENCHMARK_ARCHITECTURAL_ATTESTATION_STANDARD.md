# EDT Benchmark Architectural Attestation Standard (`EDT-BAAS-001-v1.0`)

**Status:** Enforced Fail-Closed Standard  
**Reference Implementation:** `exergynet_gbench.epies.attestation.evaluate_architectural_attestation`  
**Schema:** `edt_baas_001.schema.json` (JSON Schema Draft 2020-12)

---

## 1. Purpose
No ExergyNet or comparative benchmark claim shall be published on `exergynet.org`, Zenodo, GitHub (`exergynet-research`), Hugging Face, or EPIES leaderboards without passing `EDT-BAAS-001-v1.0`. A filename, imported module, HTTP `200` status, or behavioral mock does not establish architectural fidelity.

## 2. Mandatory Fail-Closed Attestation Rules

1. **`GEN0_CANONICAL` Provenance & Execution Gate:**
   - Must execute a qualified released package (`@lnes/vanguard-memory-node@2.1.2`) with verified `dist/core.js` SHA-256.
   - Must record `vmn_calls_observed > 0`, `ingestion_granularity == "turn"` for multi-turn evaluations, and `evidence_window_on_multi_turn_session == False`.
   - Must NOT inject benchmark-specific query-routing regexes (`uses_benchmark_specific_routing_heuristics == False`). Unreleased candidates (`vmn_rc`) or dense+lexical RRF (`BM25Okapi + BGE`) MUST be classified `GEN0_CANDIDATE_RC` or `HYBRID_RRF_BASELINE` (`production_equivalence_claimed = False`).

2. **`GEN1_PRODUCTION` Runtime Receipt Gate:**
   - Must record `gen1_receipt_count > 0` from a qualified production sidecar (`v3`, `v3.1-stateless-opt`, `v3.2-global-prod`, `v3.2-tools-sse`) with `x_exergynet_gen1.architecture_used == "gen1"` and `authority_engine == "REAL_LNES22_SERVER"`.
   - Prohibits benchmark-local policy tables or behavioral stubs (`uses_local_behavioral_cognition_wal == False`) and prohibits cached response replays (`cached_replay_only == False`, `uncached_model_calls > 0` for non-elided items).
   - Must explicitly disclose when pre-registered declarative contracts (`/v1/gen1/admin/*`) are used.

3. **Matched Experimental Configuration Parity:**
   - Compared arms must share identical `system_prompt_sha256`, `dataset_question_ids_sha256`, and `sample_count`.
   - Competing open-source memory architectures (`COMPETITOR_OSS`) must share identical `extractor_model_id` and `embedder_model_id` unless separate ablation tracks are explicitly labeled non-matched.

4. **Independent Official Scoring Gate:**
   - Prohibits `lexical_f1_045`, `token_f1_045`, `unstructured_len_gt_10`, `substring_match`, and `agent_self_reported` scorers.
   - Requires `official_llm_rubric_judge`, `docker_pytest_native`, `exact_numerical_oracle`, `formal_lnes22_gate`, or `native_domain_simulator`.

5. **Reproducible Accounting & Metric Gate:**
   - Claimed accuracy must match offline deterministic reconstruction within `±0.05 pp` and claimed cost within `±$0.0001`.
   - Promotional/shadow credits must be separated from cash-paid inference and hardware NVML telemetry.
