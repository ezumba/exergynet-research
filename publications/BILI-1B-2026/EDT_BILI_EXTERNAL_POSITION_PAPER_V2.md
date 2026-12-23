# The Law of Cognitive Exergy: Bounded-Context Intelligence Across a Billion-Token Information Domain and Five Accelerator Configurations

**Identifier:** `EDT-BILI-EXTERNAL-002` | **Date:** 2026-12-23 | **Author:** Seven Ezumba (ExergyNet Research / EDT INC)
**Classification:** Public Release Candidate (`WHAT-not-HOW`; HELD pending Sentinel & Trustee authorization)

---

## 1. Introduction & The Context-Domain Coupling Assumption

Modern language-model deployments frequently treat external knowledge scale and active inference context as coupled quantities: expanding the accessible information domain N is assumed to require proportionally expanding the prompt window K, KV-cache footprint, and accelerator memory. Over a 1.073-billion-token domain, naive in-context delivery exceeds Gemma-4-E2B's configured 16,384-token window by 65,476.5x and its 128,000-token architectural ceiling by 8,381.0x. Bounded Information-Load Intelligence (BILI) investigates an architectural separation between external storage scale N and active per-query context K.

## 2. Formal Problem Statement: BILI, EPIES, and AIB

We define five empirical state variables: B = (N, K, A, E, L), where N denotes verified cl100k_base BPE tokens in external storage, K denotes active inference tokens (strictly distinguishing pre-inference K_staged from model-consumed K_actual), A denotes task correctness with exact Wilson 95% confidence intervals, E denotes physical board energy (separating accelerator board energy E_accel from unmeasured system energy E_sys), and L denotes end-to-end latency (L_ret + L_inf). Within ExergyNet's measurement triad, BILI measures bounded-context resolution capacity, EPIES measures physical expenditure, and AIB measures longitudinal operational competence.

## 3. The Law of Cognitive Exergy (Theoretical Design Objective)

The architectural objective of BILI is lim_{N -> inf} K(N) <= K_max subject to A(N) >= A_min. Finite-domain observations from N = 8.29M to N = 1.073B BPE tokens empirically support near-constant context scaling over the tested regime (alpha_K = 0.0048, 95% CI [-0.0078, 0.0175]), but do not prove that the limit holds as N -> inf. Characterizing where bounded-context scaling degrades or fails is the explicit objective of future 10B-scale break-point testing.

## 4. Staged Context vs. Actual Model-Consumed Context

A common source of ambiguity in retrieval-augmented systems is reporting tokenizer-estimated chunk sizes while omitting chat-template framing, system prompts, and model-native BPE expansion. Here we separate K_staged (cl100k_base tokens assembled prior to inference: 749.78-781.64 mean across the 5-point ladder; 773.49 on the 1,000-query positive holdout, max 852 <= 1,024) from K_actual (provider-reported prompt tokens actually consumed by Gemma-4-E2B-it: 925.21 mean, max 1,016 <= 1,280 on A10G 1,000-query holdout; 924.25 mean on the matched 60-query cross-architecture holdout).

## 5. Adversarial Corpus, Holdout Design & Negative Controls

The primary 1.073B corpus comprises 1,072,766,383 verified cl100k_base BPE tokens (4.11 GB UTF-8 across 58 shards; 2,315,054 chunks) containing structured clinical, engineering, contract, and authority records embedded in high-density distractors. Evaluation separates a 190-query development cohort (dev_190), a frozen 1,000-query positive holdout (Q1..Q4), a 100-query absent-information negative control (Q5_ABSENT), and a 200-query isolated abstention holdout (v3_absent200).

## 6. Five-Point Scaling Ladder (10M to 1.073B BPE Tokens)

Across 10M (8.29M BPE), 100M (84.67M), 250M (214.69M), 500M (431.37M), and 1.073B (1,072.77M) scales on an 8-core, 16.54 GB host ($0.00 cloud spend), external domain size expanded 129.36x (+12,836%) while mean K_staged expanded 1.024x (+2.4%, 749.78 to 767.77 tokens). Warm retrieval p50 remained 7.23-12.03 ms (slope -0.0099) and p95 remained 11.40-28.91 ms (slope -0.0315), while index build scaled linearly (alpha_B = 0.9919, R^2 = 0.96872, 1.20 s to 199.69 s).

## 7. Sealed 1.073B Retrieval Recall vs. End-to-End Inference Correctness

On the frozen 1,000-query positive holdout (Q1..Q4), retrieval-only recall reached 999/1,000 (0.9990, 95% CI [0.9944, 0.9998]; warm p50 17.59 ms, p95 28.36 ms). Complete end-to-end model-consumed inference on NVIDIA A10G (Gemma-4-E2B-it-Q8_0) achieved 996/1,000 (0.9960, 95% CI [0.9898, 0.9984]) at 925.21 mean actual prompt tokens, representing a 1,159,484.2x context reduction vs. the full 1.073B domain.

## 8. Disclosed Negative Control Failure & Isolated Output-Authority Remediation

Frozen v2 passed 0/100 empty-context retrieval gates on Q5_ABSENT (overall 1,100-query retrieval score 999/1,100 = 0.9082), because generic predicate terms matched background records while producing 0/100 target-entity contamination leaks. Despite non-empty retrieved context, A10G raw inference still abstained 100/100 (1.0000). Isolated v3 remediation achieved 189/190 (0.9947) dev retrieval, 999/1,000 (0.9990) positive holdout retrieval, and 200/200 (1.0000, 95% CI [0.9812, 1.0000]) governed abstention on A10G at 72.59 mean prompt tokens.

## 9. Internal Multi-Seed Replication & Matched 100M Baselines

An independent 1.072B-token corpus (seed=777, 1,072,056,356 BPE tokens across 60 shards) replicated dev_190 retrieval recall at 188/190 (0.9895, p50 18.41 ms, p95 32.50 ms). Three independent 100M-scale seeds (42, 777, 2026) replicated at 0.9842, 0.9842, and 0.9895. On matched 100M seed=42, xLMP v2 (0.9842) outperformed Hybrid RRF BM25+Cosine (0.8158, +16.84 pp) and TF-IDF Vector Cosine (0.6474, +33.68 pp). All multi-seed replications are internal; external third-party replication remains pending.

## 10. Cross-Architecture Evaluation: NVIDIA GPUs & Google Cloud TPUs

We evaluated a matched 150-prompt cohort across five distinct silicon architectures at fixed 924.25 mean holdout prompt tokens: NVIDIA T4 (16 GB), A10G (24 GB), and L40S (48 GB) running Gemma-4-E2B-it-Q8_0 (GGUF), plus Google Cloud TPU v5e (v5litepod-1) and TPU v6e Trillium (v6e-1) running google/gemma-4-E2B-it (BF16_XLA via vllm_tpu 0.35.0). Every accelerator achieved 60/60 (1.0000, 95% CI [0.9398, 1.0000]) on the matched 1B holdout (50 positive + 10 absent). Aggregate 150-prompt accuracy was 141/150 (0.9400) on T4/L40S and 142/150 (0.9467) on A10G, TPU v5e, and TPU v6e.

## 11. Cold Initialization vs. Warm Steady-State Latency Separation

TPU cold initialization is separated strictly from steady-state query execution: TPU v5e required 194.247 s model load and 0.145 s XLA compile warmup before executing all 150 warm queries in 9.981 s (73.32 ms holdout mean infer); TPU v6e required 158.010 s load and 0.129 s warmup before executing all 150 warm queries in 5.374 s (39.51 ms holdout mean infer, 6.50x faster than T4's 256.75 ms and 2.11x faster than L40S's 83.54 ms). Both TPUs also scored 10/10 on an independent pre-check smoke cohort.

## 12. Physical Energy & Financial Accounting Boundaries

Over the matched 60-query holdout, 50 ms trapezoidal NVML GPU board energy measured 777.838 J on T4 (66.81 W), 907.717 J on A10G (153.24 W), and 524.478 J on L40S (142.46 W), and 15,255.022 J across A10G's 1,000-query holdout. Host CPU, RAM, NVMe, PSU losses, and idle overhead are excluded, and TPU guest VMs report UNAVAILABLE_ON_TPU_GUEST_VM with zero estimated energy. Inference-only GPU compute totaled $0.057534 ($1.51 total GPU runtime est.), while TPU compute totaled $0.068124 (v5e) and $0.134898 (v6e) ($1.0748 total TPU session est.).

## 13. Legacy Hardware Reclamation & Infrastructure Capacity Thesis

Accelerator VRAM constraints are physical boundaries, not software artifacts. By keeping K_actual bounded near ~925 tokens while N scales to 1.073B tokens, a 2018-era NVIDIA Tesla T4 (16 GB, 8,874.19 MiB peak VRAM) achieved 60/60 holdout accuracy. This establishes an architectural route to increase the accessible information capacity of existing infrastructure without proportionally upgrading accelerator memory, subject to workload complexity, concurrency, and latency SLOs.

## 14. Theoretical Break-Points & BILI-10B Design Envelope

Finite-domain observations up to 1.073B tokens establish bounded active context across the tested regime, but do not prove asymptotic invariance as N -> inf. Characterizing potential storage, memory-hierarchy, and recall break-points at the 10B-token horizon remains unexecuted future work (DESIGN_COMPLETE_EXECUTION_NOT_INITIATED), with the complete BILI-10B experimental design preserved strictly within the restricted institutional research registry.

## 15. Falsification Criteria & Governance Separation

BILI scaling over any horizon is falsified if K_actual exceeds K_max (<= 1,280), positive accuracy falls below A_min (0.95 end-to-end / 0.98 retrieval), warm p95 retrieval exceeds 50 ms on target RAM-resident hardware, uncontained hallucination violates abstention bounds, or multi-seed replication fails beyond Wilson 95% bounds. All artifacts enforce IMPLEMENTED != QUALIFIED != DEPLOYED != ACTIVATED != AUTHORIZED.

## 16. Conclusion, Limitations & Disclosure Compliance

Across 1.073B verified BPE tokens and five GPU/TPU architectures, bounded-context retrieval decouples accessible information capacity from per-query accelerator memory. Key limitations remain explicit: asymptotic scaling as N -> inf is unproved, external replication is pending, TPU guest-VM energy is unavailable, TPU v7 Ironwood is NOT_LISTED_BLOCKED, and L4/A100/H100/B200/Rubin remain unexecuted. Proprietary indexing, windowing, and authority internals are withheld under WHAT-not-HOW and Order M.
