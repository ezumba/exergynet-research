# EPIES-001-v1.1-RC1 Reproducibility & Verification Guide

This guide distinguishes three operational scopes with explicit runtimes:

| Workflow | Expected Runtime | External API Spend |
| --- | --- | --- |
| **1. Evidence Verification & Metric Reconstruction** (validator + positive/negative controls) | `< 15 seconds` | `$0.00` |
| **2. Bounded Local Developer Evaluation** (`exergynet-epies eval-demo` or `gbench` 6-task plugin) | `10–45 seconds` | `$0.00` (offline) or `< $0.05` (live API) |
| **3. Complete 500-Question LongMemEval-S Reproduction** | `10–90 minutes` | Provider BYOK or Portal tariff |

## Step-by-Step Executable Commands

```bash
# 1. Clone the public ExergyNet research repository
git clone https://github.com/ezumba/exergynet-research.git
cd exergynet-research/standards/EPIES-001

# 2. Create an isolated Python environment and install pinned dependencies
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-validator.txt
pip install exergynet exergynet-gbench==0.2.0

# 3. Verify the included E3 positive-control submission bundle (500Q LongMemEval-S)
python3 epies_verify.py ./examples/xlmp_rc_v2_gemini38_n500 --min-level E3 --json

# Or using the installed PyPI CLI directly:
exergynet-epies verify ./examples/xlmp_rc_v2_gemini38_n500 --min-level E3 --json

# 4. Confirm negative-control rejection (EPIES-VAL-001 adversarial fixture; must exit non-zero)
exergynet-epies verify ./fixtures/negative_controls/epies_val_001 --min-level E1 --json || echo "Rejected as expected"

# 5. Independently reconstruct all metrics, latencies, costs, and Wilson CIs
python3 reconstruct_metrics.py ./examples/xlmp_rc_v2_gemini38_n500
exergynet-epies reconstruct ./examples/xlmp_rc_v2_gemini38_n500

# 6. Run the full 20-test validator qualification suite
pytest -v tests/test_epies_validator.py

# 7. Run a bounded local evaluation and emit a verifiable EPIES-001-v1.1-RC1 bundle
exergynet-epies eval-demo --out /tmp/my_epies_demo --architecture my-memory-arch
exergynet-epies verify /tmp/my_epies_demo --min-level E2 --json
```

## Optional: Full 500-Question LongMemEval-S Reproduction

LongMemEval-S (`longmemeval_s_cleaned.json`, Wu et al., 2024; MIT License) is obtained directly from upstream `xiaowu0162/LongMemEval` (commit `9e0b455f4ef0e2ab8f2e582289761153549043fc`, expected SHA-256 `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`). Use `runners/run_bounded_epies_eval.py` for bounded or full dataset runs against any OpenAI-compatible provider (including `https://portal.exergynet.org/v1` with an authorized ExergyNet API key or Google AI Studio BYOK).
