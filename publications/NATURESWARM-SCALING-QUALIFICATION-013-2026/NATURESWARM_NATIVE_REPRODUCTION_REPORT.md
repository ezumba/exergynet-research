# NatureSwarm Native Reproduction Report (Stage 0)

**Campaign:** `EDT-BENCH-013-NATURESWARM`  
**Generated (UTC):** 2026-12-07T22:50:57.470031+00:00  
**Upstream Repository:** `https://github.com/NatureSwarm/NatureSwarm`  
**Pinned Commit:** `3aea43558a233f270e8bd2481f7401334dca0895`  
**License:** `MIT`  
**Paper Reference:** `https://arxiv.org/abs/2612.06455` (*NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems*, Kunlun Zhu et al., 2026-12-03)  
**Runtime Environment:** Python `3.12.3` (compensated float `sum()`, exact paper reproducibility tier), `natureswarm 2.1.0` in isolated virtualenv.

---

## 1. Stage 0 Qualification Summary

1. **Offline Test Suite (`python -m pytest -q`):**
   - **Result:** `2,090 passed, 1,273 deselected (slow marker), 0 failed` in `460.26s`.
   - Includes golden determinism checks (`test_golden.py`), `SpanConfig` geometry checks (`test_span.py`), `PandemicEnv` replay checks, and `natureswarm.core` contract checks.

2. **All 11 Packaged Experiments (`--smoke`, model-free rule/random baseline):**
   - `a` (`natureenv-grid`): 32 episodes, 0 failed.
   - `b` (`rescue-scaling`): 10 episodes, 0 failed (`simple-8` & `simple-16`: `coordinator*` 44.4% / 36.1%, `natureswarm` 88.9% / 86.1%, `response-threshold` 100.0% / 94.4%, `greedy-planner` 94.4% / 94.4%).
   - `c` (`hub-failures`): 16 episodes, 0 failed.
   - `d` (`realtime`): 8 episodes, 0 failed.
   - `e` (`adaptive`): 15 episodes, 0 failed.
   - `f` (`span-law`): 16 episodes + analytical span-law fit (`12 of 14` larger-team points inside 95% interval, exact match to `REPRODUCE.md`).
   - `g` (`padding-planner`): 17 episodes, 0 failed.
   - `h` (`coupled-districts`): 12 episodes, 0 failed.
   - `i` (`text-task`): 20 episodes, 0 failed.
   - `j` (`team-evolution`): 23 episodes, 0 failed.
   - `k` (`natureenv-hard`): 28 episodes, 0 failed.

3. **Core CLI & Example Determinism:**
   - `examples/quickstart.py` (`rescue-basefail`, seed 3): `coordinator` 94.4%, `response-threshold` 77.8%, `natureswarm` 72.2%.
   - `natureswarm compare grid-rescue --seeds 0-9`: `NatureSwarm` `0.977 [0.947, 1.007]` vs `central coordinator` `0.889 [0.787, 0.991]`, `message board` `0.785 [0.691, 0.878]`, `solitary` `0.157 [0.080, 0.234]`.
   - `natureswarm run pandemic --design detect --counties 16 --seed 400`: `variant infections: 61,475`, `all infections: 182,239`, `tests: 63,400`.

## 2. Telemetry & Architecture Audit Findings

- **LLM Backends:** Upstream `natureswarm/llm.py` supports Google Gemini native, OpenRouter (`or/`), and OpenAI-compatible servers (`vllm/` via `VLLM_BASE_URL` + `VLLM_API_KEY`). Every call is SHA-256 cached by request payload.
- **Model-free Smoke Caveat:** Per `REPRODUCE.md`, `--smoke` uses model-free rule policies and random fallback where no rule exists (`*` marked designs like district `coordinator`). Smoke scores verify simulator determinism and resource accounting plumbing, NOT language-model capability.
- **Stage 0 Disposition:** `NATURESWARM_NATIVE_REPRODUCTION_QUALIFIED`.
