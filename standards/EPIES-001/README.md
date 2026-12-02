# EPIES-001-v1.1-RC1: ExergyNet Persistent Intelligence Evaluation Standard

**Status:** `PUBLICATION_AUTHORIZED` (Hardened Candidate Standard `EPIES-001-v1.1-RC1`, released 2026-12-02 by EDT INC)  
**Companion Benchmark Report:** [EDT-BENCH-005-PIQ](../../benchmarks/EDT-BENCH-005-PIQ/README.md) · [Web Report & Leaderboards](https://exergynet.org/research-edt-bench-005-piq.html) · [Developer Onboarding](https://exergynet.org/epies-001-onboarding.html)  
**PyPI Distribution:** `pip install exergynet-gbench==0.2.1` (`exergynet-epies`)  
**Hugging Face Dataset & Explorer:** [exergynet/ExergyNet-EPIES-001-EDT-BENCH-005-PIQ](https://huggingface.co/datasets/exergynet/ExergyNet-EPIES-001-EDT-BENCH-005-PIQ) · [ExergyNet Evidence Explorer](https://huggingface.co/spaces/exergynet/ExergyNet-Evidence-Explorer)  
**Historical Research Lineage:** `EDT-BENCH-001` (`10.5281/zenodo.24544305`), `EDT-BENCH-003` (`10.5281/zenodo.24685204`), `ExergyNet V5` (`10.5281/zenodo.24021817`), `CDCP-2026` (`10.5281/zenodo.24728558`). **Permanent Zenodo Archive (DOI):** [10.5281/zenodo.24763046](https://doi.org/10.5281/zenodo.24763046) (Concept DOI `10.5281/zenodo.24763045`) · [E4 Independent Reproduction Invitation](E4_INDEPENDENT_REPRODUCTION_INVITATION.md)

## Executable 7-Step Developer Workflow

```bash
# 1. Clone this public repository
git clone https://github.com/ezumba/exergynet-research.git
cd exergynet-research/standards/EPIES-001

# 2. Install pinned dependencies and published developer tools
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-validator.txt
pip install exergynet exergynet-gbench==0.2.1

# 3. Verify the included E3 positive-control bundle (500Q LongMemEval-S)
python3 epies_verify.py ./examples/xlmp_rc_v2_gemini38_n500 --min-level E3 --json

# 4. Confirm adversarial negative-control rejection (EPIES-VAL-001)
python3 epies_verify.py ./fixtures/negative_controls/epies_val_001 --min-level E1 --json || echo 'Rejected as expected'

# 5. Independently reconstruct all metrics, latencies, and separated lifecycle costs
python3 reconstruct_metrics.py ./examples/xlmp_rc_v2_gemini38_n500

# 6. Run a bounded evaluation (< 15s offline demo, or live with EXERGYNET_API_KEY)
python3 runners/run_bounded_epies_eval.py --offline-demo --out /tmp/my_epies_bundle
python3 epies_verify.py /tmp/my_epies_bundle --min-level E2 --json

# 7. Submit your independent architecture evaluation
# See SUBMISSION_GUIDE.md for the open PR/Issue submission protocol.
```

## Certification Levels (`E0`–`E4`)

- `E0`: `SELF_REPORTED` (incomplete evidence or validation failures)
- `E1`: `INTEGRITY_VERIFIED` (valid schema + SHA-256 manifest, incomplete per-question evidence)
- `E2`: `METRICS_RECONSTRUCTED` (full per-question evidence independently reconstructed)
- `E3`: `PROTOCOL_QUALIFIED` (`E2` + paired statistical governance + Track C/D/E rules)
- `E4`: `INDEPENDENTLY_REPRODUCED` (cannot be self-awarded; requires external third-party reproduction campaign — **0 E4 reproductions exist yet**)
