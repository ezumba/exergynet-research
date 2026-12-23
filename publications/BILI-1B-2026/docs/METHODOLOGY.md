# Methodology (`WHAT-not-HOW`)

1. Domain verified via `tiktoken:cl100k_base` BPE (8.29M to 1.073B tokens; 2,315,054 chunks).
2. Reports `K_staged` and `K_actual` separately.
3. `Gemma-4-E2B-it` deterministic (`temp=0.0`): `Q8_0` GGUF on T4/A10G/L40S; `BF16_XLA` via `vllm_tpu 0.35.0` on TPU v5e/v6e.
4. Exact Wilson 95% CIs, OLS log-log Student-t CIs (`df=3`), 50 ms NVML query-window GPU board energy.
5. Proprietary internals withheld under Order M.
