# EPIES-001-v1.1-RC1: ExergyNet Persistent Intelligence Evaluation Standard (Hardened Release Candidate)

**Standard Identifier:** `EPIES-001-v1.1-RC1`  
**Supersedes:** `EPIES-001-v1.0` (preserved unmodified in `piq002/epies_001/` for historical auditability)  
**Triggering Audit Finding:** `EPIES-VAL-001` (v1.0 validator false-acceptance of unsupported 100% submission with empty artifact checksums and missing evidence)  
**Disclosure Doctrine:** `WHAT-not-HOW`  
**Publication Status:** `PUBLICATION_AUTHORIZED` (Candidate Standard `EPIES-001-v1.1-RC1`, Released 2026-12-02 by EDT INC)

---

## 1. Backward Compatibility & Version Governance

1. `EPIES-001-v1.0` artifacts and sealed PIQ-001 / PIQ-002 evidence remain untouched and immutable.
2. Legacy `EPIES-001-v1.0` bundles validated under `EPIES-001-v1.1-RC1` cannot be awarded `E2: METRICS_RECONSTRUCTED` or `E3: PROTOCOL_QUALIFIED` unless full underlying evidence artifacts (`dataset_question_ids.json`, `retrieval_contexts.jsonl`, `generations.jsonl`, `judgments.jsonl`, `resource_accounting.json`, `execution_events.jsonl`, `statistical_analysis.json`, `SHA256SUMS`) are present and verified. Without full evidence reconstruction, a valid v1.0 manifest with verified artifact hashes caps at `E1: INTEGRITY_VERIFIED` (or `E0: SELF_REPORTED` if evidence/checksums are incomplete).
3. New submissions targeting `E2` or `E3` MUST conform to `epies_001_schema_v1.1_rc1.json`.

---

## 2. Candidate Certification Levels (`E0`–`E4`)

| Level | Label | Normative Requirements |
| --- | --- | --- |
| **`E0`** | `SELF_REPORTED` | Schema/evidence incomplete or unverified; recorded strictly as self-reported claim, never qualified. |
| **`E1`** | `INTEGRITY_VERIFIED` | Full Draft 2020-12 schema + format + security checks + `artifacts_sha256` + `SHA256SUMS` verified, but raw evidence artifacts incomplete for full metric reconstruction. |
| **`E2`** | `METRICS_RECONSTRUCTED` | All mandatory evidence files present; validator independently reconstructs `n`, `correct`, `failed_count`, `accuracy_pct`, `failure_rate_pct`, category accuracy, prompt/completion tokens, latencies, and cost components within documented tolerances. |
| **`E3`** | `PROTOCOL_QUALIFIED` | `E2` + statistical governance reconstruction (`Wilson CI`, `McNemar`, `paired bootstrap CI`, `Holm-Bonferroni`, non-inferiority margin) + track-specific rules (`Track C` total-vs-evidence budget honesty, `Track D` scaling class & token basis, `Track E` lifecycle class). Requires human/external review for blinded judge audit & Trustee publication sign-off. |
| **`E4`** | `INDEPENDENTLY_REPRODUCED` | **Cannot be self-awarded by the validator.** Requires an externally attested, independent reproduction campaign artifact outside the originating workspace. |

---

## 3. Mandatory Evidence Artifact Inventory

For `E2` and `E3`, a submission directory MUST contain safe relative paths (no symlinks escaping root, no `..`, no absolute paths):
1. `submission_manifest.json` (no duplicate keys, no `NaN`/`Infinity`)
2. `dataset_question_ids.json` (exact ordered/set manifest of evaluated `question_id`s + `dataset_sha256`)
3. `retrieval_contexts.jsonl` (1 record per `question_id`, no duplicates)
4. `generations.jsonl` (1 record per `question_id`, provider token counts, latency, cost, retry/error state)
5. `judgments.jsonl` (1 record per `question_id`, deterministic binary `correct` & `failed` flags)
6. `resource_accounting.json` (itemized costs across all 8 required lifecycle/operating categories + local CPU/RAM/storage metering + provider tariffs vs actual debits)
7. `execution_events.jsonl` (retries, failures, timeouts, rate-limit events)
8. `statistical_analysis.json` (Wilson CIs, paired contingency counts `n11/n10/n01/n00`, exact two-tailed McNemar `p`, bootstrap 95% CI, Holm-Bonferroni adjusted `p`, non-inferiority decision)
9. `SHA256SUMS` (covering all artifacts)

---

## 4. Symmetrical Economic Accounting, Resource Budgets & Scaling Separation

1. **Economic Accounting:** Submissions MUST separate `initial_ingestion_usd`, `incremental_writes_usd`, `memory_maintenance_usd`, `retrieval_usd`, `answer_generation_usd`, `independent_judging_usd`, `retries_and_failures_usd`, and `local_compute_ram_storage_usd`. Generation-only expenditure MUST NEVER be compared under an identical column heading against ingestion-inclusive competitor expenditure. Zero autonomous on-chain/cash settlement MUST NEVER be represented as zero external provider expenditure.
2. **Resource-Constrained Budgets (Track C):** `evidence_token_budget` (context-only ceiling) MUST be explicitly separated from `total_prompt_budget_enforced` (system + instructions + headers + evidence + question measured by provider-reported prompt tokens and reference tokenizer). For example, an experiment targeting a `512`-token evidence ceiling that averages `595.1` total prompt tokens MUST NOT be claimed as complying with a hard `512`-total-token ceiling.
3. **Scaling & Lifecycle Separation (Track D / E):** Synthetic compact-index retrieval, production VMN retrieval, full persistent-memory lifecycle, and end-to-end answer-generation evaluations are distinct qualification classes and cannot be conflated. Estimated corpus tokens (`bytes/4`) MUST be tagged `ESTIMATED` and separated from `ACTUAL_TOKENIZER` counts. Lifecycle amortization curves MUST be tagged `MODELED_ESTIMATE` unless directly executed at each write:query ratio.
4. **Energy Honesty:** Physical joules may only be claimed when directly measured by hardware telemetry (`NVML_DCGM` or `HOST_RAPL`); otherwise `ENERGY_NOT_OBSERVABLE` is mandatory.
