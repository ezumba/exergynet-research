# Public Invitation for Independent E4 Reproduction (`EPIES-001-v1.1-RC1`)

**Standard Version:** `EPIES-001-v1.1-RC1`  
**Permanent Zenodo Archive (DOI):** [`10.5281/zenodo.24763046`](https://doi.org/10.5281/zenodo.24763046) (Concept DOI: `10.5281/zenodo.24763045`)  
**Publisher:** EDT INC (`ai@exergynet.org`)  
**Date:** `2026-12-02`  
**Current E4 Reproductions Completed:** **`0`** *(ExergyNet never self-certifies `E4: INDEPENDENTLY_REPRODUCED`.)*

---

## 1. Invitation Scope

EDT INC invites external developers, academic laboratories, independent benchmark maintainers, and competing persistent-memory architecture teams to conduct independent **`E4: INDEPENDENTLY_REPRODUCED`** verification campaigns against `EDT-BENCH-005-PIQ` and/or submit independent competitive evaluations of their own architectures under `EPIES-001-v1.1-RC1`.

Compelling science requires falsifiability: `EPIES-001-v1.1-RC1` uses **five orthogonal axes** (Accuracy, Computational Efficiency, Economic Efficiency, Latency, and Lifecycle/Scaling) with **zero synthetic composite scores**, and is explicitly designed to record competing architectures outperforming ExergyNet on any axis.

---

## 2. What Qualifies as `E4: INDEPENDENTLY_REPRODUCED`

Under `EPIES-001-v1.1-RC1`, the open validator (`epies_verify.py` / `exergynet-epies`) enforces a hard ceiling at `E3: PROTOCOL_QUALIFIED` and **refuses to self-award `E4`**. A submission earns `E4` only when all of the following criteria are met by an **independent third party operating outside EDT INC infrastructure**:

1. **Independent Execution Environment:** Executed on external hardware/cloud infrastructure with independent provider credentials (BYOK or independent ExergyNet Portal developer account).
2. **Exact Upstream Dataset Provenance:** Uses the unmodified upstream LongMemEval-S dataset (`longmemeval_s_cleaned.json`, Wu et al., 2024, MIT License; `SHA-256: d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`) or an explicitly declared, checksummed bounded subset manifest.
3. **Complete 9-Artifact Submission Bundle:**
   - `submission_manifest.json` (valid Draft 2020-12 schema)
   - `dataset_question_ids.json`
   - `retrieval_contexts.jsonl`
   - `generations.jsonl`
   - `judgments.jsonl`
   - `resource_accounting.json` (all 8 separated cost components + metered local CPU/RAM/SSD; hardware energy `ENERGY_NOT_OBSERVABLE` unless RAPL/NVML counters are directly captured)
   - `execution_events.jsonl` (retaining all retries and terminal failures in the denominator)
   - `statistical_analysis.json` (Wilson 95% CI, paired contingency table, exact McNemar `p`, paired bootstrap 95% CI, Holm-Bonferroni adjustment)
   - `SHA256SUMS`
4. **Clean `E3` Validator Pass:** `exergynet-epies verify <bundle_dir> --min-level E3 --json` exits `0` with `"ok": true` and `"certified_level": "E3"`.
5. **Reproducible Public Evidence:** Bundle hosted publicly (Zenodo DOI, Hugging Face dataset, or public GitHub release) with reproducible commands and exact model/library version declarations.

---

## 3. Step-by-Step Independent Reproduction Instructions

### Phase A — Verify Published Artifacts Locally (`< 15 seconds`, `$0.00`)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install exergynet exergynet-gbench==0.2.1

git clone https://github.com/ezumba/exergynet-research.git
cd exergynet-research/standards/EPIES-001

# 1. Verify published E3 positive-control bundle (500Q LongMemEval-S)
exergynet-epies verify ./examples/xlmp_rc_v2_gemini38_n500 --min-level E3 --json

# 2. Confirm adversarial negative-control rejection (must exit non-zero)
exergynet-epies verify ./fixtures/negative_controls/epies_val_001 --min-level E1 --json || echo "Rejected as expected"

# 3. Independently reconstruct metrics, latencies, and separated lifecycle costs
exergynet-epies reconstruct ./examples/xlmp_rc_v2_gemini38_n500 --output reconstructed.json

# 4. Cross-check against the permanent Zenodo archive
# https://doi.org/10.5281/zenodo.24763046
```

### Phase B — Run Your Own Bounded or Full 500-Question Evaluation

- **Bounded Quickstart (`10–45s`, `$0.00` offline or `< $0.05` live):**
  ```bash
  exergynet-epies eval-demo --out /tmp/my_epies_demo --architecture my-arch
  ```
- **Live Portal or BYOK Bounded Run:** Register via self-serve onboarding at `https://portal.exergynet.org/?mode=register` (existing `$2.00` introductory credit policy applies within campaign caps) or supply any OpenAI-compatible BYOK endpoint (`--base-url`):
  ```bash
  export EXERGYNET_API_KEY="<your-api-key>"
  python3 ./runners/run_bounded_epies_eval.py --model vanguard-pro --out /tmp/my_live_bundle
  exergynet-epies verify /tmp/my_live_bundle --min-level E2 --json
  ```
- **Full 500-Question Reproduction (`10–90 minutes`):** Obtain `longmemeval_s_cleaned.json` from `xiaowu0162/LongMemEval`, execute matched answering + blinded judging with symmetrical 8-component cost accounting, and validate at `--min-level E3`.

---

## 4. How to Submit an `E4` Reproduction or Competing Architecture

1. Open a Pull Request or Issue at `https://github.com/ezumba/exergynet-research` titled:
   - `[EPIES-001 E4 Reproduction] <Organization / Researcher> — <Target Campaign>` or
   - `[EPIES-001 Submission] <Architecture Name> (<Dataset>, n=<N>)`
2. Attach:
   - Public URL / DOI and `SHA256SUMS` of your bundle.
   - Output of `exergynet-epies verify <bundle_dir> --min-level E3 --json`.
   - Exact environment manifest (hardware, OS, Python/package versions, answering/judge models, failure/retry counts).
3. Verified submissions — whether confirming, refuting, or outperforming ExergyNet's published numbers — are recorded transparently on the public five-axis leaderboards (`benchmarks/EDT-BENCH-005-PIQ/LEADERBOARD_VIEWS.json`, `exergynet.org/research-edt-bench-005-piq.html`, and the Hugging Face Evidence Explorer).
