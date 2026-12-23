# EDT-BILI-EXTERNAL-002: The Law of Cognitive Exergy: Bounded-Context Intelligence Across a Billion-Token Information Domain and Five Accelerator Configurations

- **Zenodo DOI:** [10.5281/zenodo.25440872](https://doi.org/10.5281/zenodo.25440872) (Concept DOI: [10.5281/zenodo.25440871](https://doi.org/10.5281/zenodo.25440871))
- **ExergyNet Research Page:** https://exergynet.org/research/bili/
- **ExergyNet Benchmark Page:** https://exergynet.org/benchmarks/edt-bili-external-002/
- **Hugging Face Dataset:** https://huggingface.co/datasets/exergynet/ExergyNet-BILI-1B-Cross-Architecture
- **Authors:** Seven Ezumba (ORCID `0009-0008-4212-1739`), EDT INC (`ExergyNet Research`)
- **Disclosure Policy:** Strict `WHAT-not-HOW` (proprietary indexing, windowing, authority internals, and 10B experimental design withheld).

## Key Verified Results & Preserved Boundaries
- **5-Point Scaling Ladder (10M to 1.073B `cl100k_base` BPE):** `129.36x` domain expansion vs `1.024x` mean `K_staged` expansion (`749.78` to `767.77`, OLS `alpha_K = 0.0048`, 95% CI `[-0.0078, 0.0175]`), warm `p50` `7.23-12.03 ms`, `p95` `11.40-28.91 ms`.
- **Complete A10G 1,490-Prompt Run (`Gemma-4-E2B-it-Q8_0`):** `996/1,000` (`0.9960`, 95% CI `[0.9898, 0.9984]`) positive 1B holdout at `925.21` mean actual prompt tokens (`1,159,484.2x` reduction vs full domain), `177/190` dev, `100/100` raw `Q5_ABSENT`, `200/200` governed `v3` abstention.
- **Matched 150-Prompt Cross-Architecture Parity (`n=60` 1B holdout):** **60/60 (1.0000)** across **NVIDIA T4 (`256.75 ms`, `777.838 J`)**, **A10G (`119.44 ms`, `907.717 J`)**, **L40S (`83.54 ms`, `524.478 J`)** (`Q8_0` GGUF), **Google Cloud TPU v5e (`73.32 ms`)**, and **TPU v6e Trillium (`39.51 ms`, `6.50x` vs T4)** (`BF16_XLA` via `vllm_tpu`).
- **Preserved Boundaries:** Frozen `v2` scored `0/100` empty-context retrieval gates on `Q5_ABSENT` (`0` entity leaks; remediated in `v3`); TPU board energy is `UNAVAILABLE_ON_TPU_GUEST_VM`; TPU v7 Ironwood is `NOT_LISTED_BLOCKED`; asymptotic `N -> inf` is unproved; external replication is pending.
