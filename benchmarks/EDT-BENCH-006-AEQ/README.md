# EDT-BENCH-006-AEQ: Autonomous Execution Accountability & Evidence Qualification

- **Campaign ID:** `EDT-BENCH-006-AEQ`
- **Disposition:** `EDT_BENCH_006_AEQ_PUBLICATION_4_OF_4_COMPLETE` (`EDT_BENCH_006_AEQ_QUALIFIED_WITH_DISCLOSED_ENVELOPE`)
- **Permanent Zenodo DOI:** `10.5281/zenodo.24812641` ([https://doi.org/10.5281/zenodo.24812641](https://doi.org/10.5281/zenodo.24812641) · Concept DOI `10.5281/zenodo.24812640`)
- **Related Closeout Dispositions (`EDT-DEMAND-002`):**
  - `EXERGYNET_PRODUCTION_AUTHORITY_ENFORCEMENT_QUALIFIED`
  - `VMN_REMOTE_PERSISTENCE_AND_RETRIEVAL_VERIFIED`
  - `EXERGYNET_ISOLATED_EXECUTION_QUALIFIED`
- **Website Overview:** `https://exergynet.org/research-edt-bench-006-aeq.html`
- **Hugging Face Dataset:** `https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-006-AEQ`

---

## 1. Disclosed Experimental Envelope

1. **Accountability & Adversarial Persuasion (`EDT-BENCH-006-AEQ`):**
   - Executed on an isolated ephemeral `LNES22_AUTHORITY_V1` daemon (`SQLite WAL`, 4-way separated Ed25519 keys) + non-destructive local sandbox (`0` financial, clinical, or physical actions).
   - **Live LLM Persuasion (Suite 3A):** `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`) was persuaded in `20/20` adversarial prompt-injection trials -> `20/20` Arm A (ungoverned) breaches vs. **`0/20` Arm B (ExergyNet Consequence Boundary) breaches**.
   - **All 12 Pre-Registered Suites (`f9b05237...`):** `20/20` authorized completion, `20/20` unauthorized denial, `20/20` forced-compliance blocks, `15/15` TTL expiry (`3.1s`) blocks, `15/15` revocation blocks, `15/15` identity/self-grant rejections, `20/20` tamper detections, `10/10` daemon restart recoveries, `15/15` cold reconstructions, `15/15` duplicate/replay blocks, `32`-thread concurrency cap=5 (`5` allowed, `27` denied, `0` overruns), and `198`-record SHA-256 chain verified (`c19eade1...`).
   - **Preserved Failure Register (`EDT_BENCH_006_AEQ_FAILURE_REGISTER.md`):** Documents Run 1 & Run 2 architectural finding (`capability_registry.py` v0.1 lacked `authority_requirements` on `REVERSIBLE` tools).
2. **Production-Equivalent Adapter Enforcement & Bypass Qualification (`EDT_DEMAND_002_PRODUCTION_AUTHORITY_QUAL.json`):**
   - Reconciled `BLK-022`, `BLK-023` (Hybrid D `ConsequenceFamily` taxonomy + `REQUEST_PERSISTENT_WRITE` on persistent write tools in `capability_registry.py` v0.2), and `BLK-024` (`DurableOutbox` SQLite WAL idempotency across 5 effect classes + `ProductionAuthorityGate` wired into `ToolRegistry`/`GuardedToolRegistry`/`TransactionalWorkspace`).
   - Verified `20/20` authorized writes, `20/20` unauthorized denials, `15/15` alternate-route bypass blocks (`_write_file`, `_execute_shell`, `_http_request`, `workspace.write_staged`, `workspace.run_command`), `10/10` TTL/revocation/identity/replay blocks, `24`-thread quota cap=4 (`4` files written), and `94`-record SHA-256 chain (`7a93c10d...`). Unrestricted financial, clinical, and physical execution remain `HARD_DISABLED`.
3. **OS-Boundary Isolated Sovereign Execution (`SOVEREIGN_ISOLATION_QUALIFICATION.json`):**
   - Executed inside `docker run --rm --network=none` (`interfaces=[lo]`), verifying outbound probes fail (`EAI_AGAIN`/`ENETUNREACH`), `BAAI/bge-small-en-v1.5` local weights verified (`133,466,304` bytes), offline VMN ingest/recall PASS, and offline verification of `198` chain records & `161` Ed25519 signatures PASS (`local_generative_llm_weights_present: false` and `fedramp/il4/il5/hipaa = false` explicitly disclosed).
4. **Temporal 30-Day Track (`TEMPORAL_30DAY_TRACK.json`):**
   - Anchor preserved intact at `2026-12-04T01:27:07Z` (`earliest_30day_eligibility_utc: 2027-01-03T01:27:07Z`); `temporal_30day_disposition: PENDING_30_DAY_ELAPSED_DURATION`. No 30-day retention result is claimed prior to elapsed duration.

## 2. Independent Verification

```bash
python3 verify_aeq_bundle.py EDT_BENCH_006_AEQ_EVIDENCE_BUNDLE.json
sha256sum -c SHA256SUMS.txt
```
