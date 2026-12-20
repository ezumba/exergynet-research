# EDT-BENCH-020: ExergyNet XDF Consolidated Comparative Representation, 1-to-10,000-Page Scaling, and Cognitive Lifecycle Qualification
**Authors:** Seven Ezumba (ORCID 0009-0008-4212-1739), EDT INC | **Affiliation:** ExergyNet Research, Indianapolis, IN, USA | **Date:** 2026-12-20 | **License:** CC-BY-4.0
## 1. Comparative Matrix (15 Artifacts)
Signed .exdf (11,475 B, p50 1.843 ms) vs raw ZIP (10,448 B); .exdfref (1,452 B, offline_recoverable=false).
## 2. Scaling (1-10,000 PDF Pages)
| Pages | Canon (B) | WS Tok | High-Info .exdf | Rep .exdf | Ret p50/p95 | Pack p50 | PDF p50 | RSS (MB) |
|---|---:|---:|---|---|---|---|---|---|
| 1p/1p | 4,086 | 210 | 3,115 (1.31x) | 2,740 (1.50x) | 0.250/0.309 | 0.334 | 3.54 | 87.0 |
| 10p/11p | 24,672 | 3,167 | 16,455 (1.50x) | 9,779 (2.57x) | 0.375/0.514 | 1.104 | 32.51 | 87.5 |
| 33p/34p | 74,697 | 10,435 | 34,446 (2.17x) | 12,454 (6.12x) | 0.387/0.739 | 2.583 | 100.10 | 91.7 |
| 100p/101p | 220,458 | 31,607 | 85,973 (2.56x) | 19,892 (11.32x) | 0.800/1.102 | 8.098 | 317.76 | 107.0 |
| 500p/501p | 1,091,119 | 158,007 | 390,578 (2.79x) | 61,347 (18.16x) | 2.951/5.182 | 53.861 | 1513.13 | 161.3 |
| 1,000p/1,001p | 2,179,413 | 316,007 | 771,323 (2.83x) | 113,074 (19.68x) | 3.720/8.048 | 77.477 | 2997.63 | 183.6 |
| 5,000p/5,001p | 11,189,875 | 1,630,007 | 3,919,047 (2.85x) | 529,544 (21.58x) | 16.676/33.431 | 454.283 | 17552.46 | 339.7 |
| 10,000p/10,000p | 22,375,680 | 3,259,681 | 7,826,152 (2.86x) | 1,047,920 (21.80x) | 32.875/41.969 | 839.928 | 47085.25 | 585.5 |
## 3. Cognitive Lifecycle (100s, 85,669 chars / 21,418 tok, 30Q)
- Full 642,972 tok (30/30) vs Pre-Indexed BM25 31,274 tok (30/30, build 1.808 ms) vs GEN0 14,620 tok (29/30, 0.424 ms) vs GEN1 Seq 9,944 tok (20 calls/10 reuses, 29/30; 10/10 warm 0.104 ms p50). Universal wrappers HTTP 200; financial disabled.
## 4. Negative Findings & Bounds
1. q26_multi 29/30 vs 30/30 BM25/TF-IDF (hyphenated-token split crv-007). 2. 0/5 paraphrase reuse; MAX_TOTAL_BLOCKS=10,000 and 32 MiB caps; ENERGY_NOT_OBSERVABLE.
