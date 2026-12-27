# Computational Productivity Beyond Model Scaling: An Empirical Evaluation of Persistent Computational Reuse, Lifecycle Amortization and Physical Energy Reduction in ExergyNet GEN1 — Scientific Claims & Boundaries (CC BY 4.0)

## Canonical Qualified Findings
- CORE R2 Unseen (n=720/arm): 99.861% aggregate (719/720), 99.839% productive (619/620), 7,332.1251 outcomes/USD (20.2940x Conv, 9.9723x GEN0), -88.978% inference debit vs GEN0, -73.871% invocations (458 avoided calls), +12.917 pp vs GEN0, +12.083 pp vs Conv.
- Analytical Infrastructure Sensitivity (Not Measured): 1x ($0.005607) = 20.2940x; 10x ($0.056070) = 12.7017x; 100x ($0.560700) = 2.6790x.
- Five-Model Portability (n=12/model, 60 paired): 56/60 both arms, 26 vs 60 calls (-56.67%), $0.023644 vs $0.043571 canonical (-45.73%).
- Bedrock Amortization (N=12..192): GPT-OSS 20B 192/192 ($0.000097) vs 163/192 ($0.012459), direct crossover N=2; Nova 2 Lite 192/192 ($0.000096) vs 37/192 ($0.003110), favorable at N=4-7.
- Pure-Prose Pilot (n=36, 12 families): 36/36 all arms; GEN1 Cold 20 calls ($0.003223, 10/10 compiled); GEN1 Mature 3 calls (-91.67%), $0.000246 (-92.10%, 12.66x). Remaining 84 tasks unexecuted.
- Physical GPU Energy (ACQ-004 V2, Tesla T4 NVML, n=72): Conv 182.0364 J/item (234.0468 J/correct); GEN0 96.3876 (110.1573); GEN1 Cold 55.4779 (57.8900); GEN1 Mature Gross 62.1946 (64.8987, -65.83% / -72.27%); GEN1 Mature Marginal 49.0680 (51.2014).
- LongMemEval-S (n=24): VMN v2.1.2 14/24 (58.33%, -89.08% tokens) vs BM25 10/24 (41.67%) and Oracle 10/24; McNemar p=0.2188 (non-significant).

## Preserved Negative Results & Explicit Limitations
1. Nova 2 Lite N=12 multi-operation suite was net negative ($0.000936 vs $0.000668).
2. Cold construction exceeded single-pass Conventional on Prose-36 (+3.5%) and formula-guided A10 (+20.5%) before reuse amortization.
3. W16 utility qualification is simulation-based (uncalibrated w_risk=1.5 showed +12.98%/+30.8% excess; calibrated w_risk=0.25 resolved to 81.5706 vs 149.3600 Always Model).
4. LongMemEval-S Part 1 (256 max tokens) vs Part 2 (512 max tokens) asymmetry and non-significance (p=0.2188) are disclosed; initial 32-token judge 0/12 preserved.
5. Local lifecycle overhead (~$0.0000125/exec) is modeled; GPU energy is measured strictly at the GPU-board NVML boundary.
6. Independent verification was performed as a separated EDT raw-record evidence audit (not experimental replication).
7. CORE R2's 720/720 unique item_ids (536 unique exact prompts) denote evaluation entries across 132 clusters and 7 strata and are not presented as proof of zero duplicate inputs or unique prompt templates.
