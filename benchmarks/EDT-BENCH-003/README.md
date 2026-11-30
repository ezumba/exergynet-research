# EDT-BENCH-003-GBENCH

**ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench**

- **Date:** `2026-11-29` (Zenodo archival deposit `2026-11-30`)
- **Permanent DOI:** [`10.5281/zenodo.24685204`](https://doi.org/10.5281/zenodo.24685204) (Concept DOI: `10.5281/zenodo.24685203`)
- **Publisher:** EDT INC (`ai@exergynet.org`)
- **Evaluation Framework:** Google DeepMind `gbench==0.5.0.post1` via published `exergynet==0.1.0` & `exergynet-gbench==0.1.0`
- **Dataset:** LongMemEval-S (`n = 500`, MIT License)
- **Matched Model:** `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`, `temperature = 0.0`, `max_tokens = 512`)
- **Blinded Judge:** `vanguard-ultra` (`Qwen/Qwen2.5-32B-Instruct-AWQ`, `temperature = 0.0`)

> **Arm B Attribution:** The governed experimental arm uses ExergyNet's published persistent-context integration to prepare question-specific context, followed by inference through the same Vanguard Pro serving interface used by the conventional comparison arm.

## Summary Results (n = 500 Paired Questions)

| Metric | Conventional BM25 (Top-5) | ExergyNet xLMP | Oracle Reference |
| --- | ---: | ---: | ---: |
| Accuracy | 57.80% (289/500) | **59.80% (299/500)** | 69.20% (346/500) |
| Mean Prompt Tokens | 14,372.5 | **1,716.2** (`-88.06%`) | 5,892.3 |
| Prompt Tokens / Correct | 24,866.0 | **2,869.9** (`-88.46%`) | 8,514.9 |
| Median End-to-End Latency | 16,854.2 ms | **4,673.0 ms** (`-72.27%`) | 9,477.8 ms |
| P95 End-to-End Latency | 29,536.2 ms | **16,773.9 ms** (`-43.21%`) | 23,677.8 ms |
| Attributed Inference Cost / Correct | $0.10066956 | **$0.01245771** (`-87.63%`) | $0.03501407 |

- **Paired Accuracy Statistics:** xLMP vs Conventional BM25 = `+2.00 pp` (95% CI `[-1.99, +5.99] pp`, exact two-tailed McNemar `p = 0.377584`, not statistically significant for superiority). xLMP vs Oracle = `-9.40 pp` (exact McNemar `p = 0.000032`, Oracle higher).
- **Overhead & Energy Disclosure:** One-time local ingestion (`36,468.3 ms` mean) is reported separately from recurring query latency. Attributed tariff reflects existing promotional research credit (`$0.00` cash); GPU energy was not instrumented.
- **Standalone Verification:** Run `python3 scripts/verify_public_metrics.py` directly on `SANITIZED_QUESTION_METRICS.jsonl`.

## Public Links

- Permanent Zenodo Archival Deposit: https://doi.org/10.5281/zenodo.24685204
- Full Report: [EDT_BENCH_003_PUBLIC_REPORT.md](EDT_BENCH_003_PUBLIC_REPORT.md)
- Public Methodology: [METHODOLOGY.md](METHODOLOGY.md)
- ExergyNet Research Portal: https://exergynet.org/research-edt-bench-003.html
- Hugging Face Dataset: https://huggingface.co/datasets/exergynet/ExergyNet-LongMemEval-S-EDT-BENCH-003-gBench
- Hugging Face Evidence Explorer: https://huggingface.co/spaces/exergynet/ExergyNet-Evidence-Explorer
- Python SDK: https://pypi.org/project/exergynet/ · https://github.com/ezumba/exergynet-python
- gBench Adapter: https://pypi.org/project/exergynet-gbench/ · https://github.com/ezumba/exergynet-gbench
- Evaluator Access: https://eval.exergynet.org/evaluator

*Published by EDT INC (`ai@exergynet.org`). ExergyNet internals are proprietary; this package follows EDT's WHAT-not-HOW disclosure doctrine.*
