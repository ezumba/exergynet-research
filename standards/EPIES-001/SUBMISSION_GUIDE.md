# Submitting an Independent Architecture Evaluation to EPIES-001

`EPIES-001-v1.1-RC1` is an open evaluation standard designed to record **any** persistent-memory or retrieval architecture objectively — including architectures that outperform ExergyNet on accuracy, latency, token efficiency, or lifecycle cost.

## 1. Certification Levels (`E0`–`E4`)

- **`E0: SELF_REPORTED`** — Incomplete evidence or schema failures; never listed as qualified.
- **`E1: INTEGRITY_VERIFIED`** — Valid schema + verified SHA-256 manifest, without full per-question evidence.
- **`E2: METRICS_RECONSTRUCTED`** — Full per-question evidence present; all metrics and separated costs independently reconstructed by `epies_verify.py`.
- **`E3: PROTOCOL_QUALIFIED`** — `E2` + paired statistical governance (`Wilson CI`, `McNemar`, `paired bootstrap CI`, `Holm-Bonferroni`) + Track C/D/E compliance.
- **`E4: INDEPENDENTLY_REPRODUCED`** — Requires an independent third-party reproduction campaign outside the originating workspace (cannot be self-awarded by the validator).

## 2. Prepare Your Submission Bundle

1. Run your architecture on `LongMemEval-S` (full `n=500`, or an explicitly declared bounded subset with `dataset_question_ids.json`).
2. Emit all 9 mandatory files (`submission_manifest.json`, `dataset_question_ids.json`, `retrieval_contexts.jsonl`, `generations.jsonl`, `judgments.jsonl`, `resource_accounting.json`, `execution_events.jsonl`, `statistical_analysis.json`, `SHA256SUMS`). You can use `exergynet-epies bundle-init` or `exergynet_gbench.epies.generate_submission_bundle(...)`.
3. Disclose all 8 separated cost categories (including ingestion API spend and metered local compute/RAM/SSD), all retries and terminal failures retained in the denominator, exact model identifiers and observability boundaries, and `ENERGY_NOT_OBSERVABLE` unless hardware RAPL/NVML counters were recorded.

## 3. Local Pre-Submission Verification

```bash
pip install exergynet-gbench==0.2.0
exergynet-epies verify ./my_submission_bundle --min-level E3 --json
```

## 4. Public Submission Procedure

1. Fork `https://github.com/ezumba/exergynet-research` or host your checksummed bundle on Zenodo / Hugging Face.
2. Open a Pull Request or GitHub Issue titled `[EPIES-001 Submission] <Architecture Name> (<Dataset>, n=<N>)` against `ezumba/exergynet-research` attaching:
   - The `exergynet-epies verify --json` output.
   - Public URL and `SHA256SUMS` of your sanitized submission bundle.
   - Reproduction instructions (commands, software versions, model provider).
3. Submissions passing `epies_verify.py` at `E2` or `E3` are added to the public orthogonal leaderboard views (`Accuracy`, `Computational Efficiency`, `Economic Efficiency`, `Latency`, `Lifecycle & Scaling`) with explicit sample-size and verification-level tags. No arbitrary composite score is applied.
