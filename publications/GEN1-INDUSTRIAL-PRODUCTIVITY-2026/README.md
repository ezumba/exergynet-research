# EDT-BENCH-007-PCQ-GEN1: Computational Productivity Beyond Model Scaling: An Empirical Evaluation of Persistent Computational Reuse, Lifecycle Amortization and Physical Energy Reduction in ExergyNet GEN1

- **Zenodo DOI:** [10.5281/zenodo.25673317](https://doi.org/10.5281/zenodo.25673317) (Concept DOI: 10.5281/zenodo.25673316)
- **Hugging Face Dataset:** https://huggingface.co/datasets/exergynet/ExergyNet-GEN1-Industrial-Productivity
- **ExergyNet Benchmark Page:** https://exergynet.org/benchmarks/edt-bench-007-pcq-gen1/
- **ExergyNet Research Center:** https://exergynet.org/research.html
- **License:** CC BY 4.0

## Verified Results & Preserved Boundaries
- **CORE R2 Unseen (`n=720`/arm, `vanguard-pro`):** `99.861%` aggregate (`719/720`, `619/620` productive), `7,332.1251` productive outcomes/USD (`20.2940x` Conventional, `9.9723x` GEN0), `-88.978%` inference debit vs GEN0, `-73.871%` invocations. `720/720` unique `item_id`s (`536` unique exact prompts) denote evaluation entries across `132` clusters and `7` strata and are not proof of zero duplicate inputs or distinct prompt templates across clusters.
- **Analytical Infrastructure Sensitivity (Not Measured):** `1x` (`$0.005607`) = `20.2940x`, `10x` (`$0.056070`) = `12.7017x`, `100x` (`$0.560700`) = `2.6790x`.
- **Five-Model Portability (`n=60` paired):** `56/60` both arms, `26` vs `60` calls (`-56.67%`), `$0.023644` vs `$0.043571` canonical-tariff cost (`-45.73%`). `Nova 2 Lite` `N=12` multi-op net negative (`$0.000936` vs `$0.000668`) preserved.
- **Bedrock `192`-Depth Amortization:** `GPT-OSS 20B` `192/192` (`$0.000097`) vs `163/192` (`$0.012459`), direct crossover `N=2`; `Nova 2 Lite` `192/192` (`$0.000096`) vs `37/192` (`$0.003110`), favorable `N=4-7`.
- **Pure-Prose Pilot (`n=36`, `12` families):** `36/36` all arms; Cold `20` calls (`$0.003223`, `+3.5%` cold premium); Mature `3` calls (`-91.67%`), `$0.000246` (`-92.10%`); remaining `84` tasks unexecuted.
- **Physical GPU Energy (`ACQ-004 V2`, Tesla T4 NVML, `n=72`):** `62.1946 J/item` lifecycle-inclusive (`-65.83%` vs `182.0364 J/item`), `64.8987 J/correct` (`-72.27%` vs `234.0468 J/correct`); `49.0680 J/item` marginal.
- **LongMemEval-S (`n=24`):** VMN `14/24` (`58.33%`, `-89.08%` tokens) vs BM25 `10/24` (`41.67%`), McNemar `p = 0.2188` (non-significant).
