# Reproducibility Guide — EDT-BENCH-011-C2C

## Environment & Versions
- **ExergyCode Runtime**: `1.0.0-exergycode.4-009e.15` (`<exergycode-releases>/1.0.0-exergycode.4-009e.15/exergycode.cjs`, SHA-256 `f89562b0a06a4e9edae558ea7a398fb5116392c26b179a2571615562d2d6ed3c`)
- **Official C2C Repository**: `https://github.com/thu-nics/C2C` at commit `5eac72b90faf7b3dc2638e874fe7cba1e74c8bcf` (Apache-2.0)
- **Pretrained C2C Projector**: `nics-efc/C2C_Fuser` snapshot `f01fc3258b305e280e04c7238f4f2cf31b7dc70d`, subpath `qwen3_0.6b+qwen2.5_0.5b_Fuser/final`
- **Python Environment**: `./.venv_c2c` (`torch==2.6.0+cu124`, `transformers==4.52.4`)
- **CPU Thread Affinity**: `torch.set_num_threads(4)` (Lunar Lake 4 P-cores, `bfloat16`)

## Reproduction Steps
1. Verify sealed protocol digest:
   `sha256sum -c SHA256SUMS`
2. Freeze deterministic matched datasets:
   `./.venv_c2c/bin/python ./prepare_datasets.py`
3. Execute native C2C and baseline arms (A0, A1, B, C):
   `./.venv_c2c/bin/python ./run_c2c_native_suite.py --suite all --resume --out ./c2c_native_results.json --jsonl ./EDT_BENCH_011_RAW_EXECUTION_RECORDS.jsonl`
4. Execute ExergyNet GEN0, GEN1 Cold/Mature, and combined C2C+GEN0/GEN1 arms through ExergyCode:
   `./.venv_c2c/bin/python ./run_exergycode_arms.py --phase all --ns-suffix kh01`
5. Execute Tracks III, IV, and V:
   `./.venv_c2c/bin/python ./run_tracks_3_4_5.py`
6. Reconstruct statistics and lifecycle economics:
   `./.venv_c2c/bin/python ./analyze_and_package.py`
