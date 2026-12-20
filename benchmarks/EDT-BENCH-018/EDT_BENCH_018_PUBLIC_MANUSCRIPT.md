# EDT-BENCH-018: ExergyNet XDF Extended Multi-Document Qualification (500-Page Corpus, Heterogeneous Classes, and Latency Distributions)
**Authors:** Seven Ezumba (ORCID 0009-0008-4212-1739), EDT INC | **Affiliation:** ExergyNet Research, Indianapolis, IN, USA | **Date:** 2026-12-20 | **License:** CC-BY-4.0
## 1. 500p Corpus & Special Classes
- 500p manual (1,913,937 chars, 478,485 tok): .exdf p50=40.315 ms (83,641 B), .exdfref p50=19.844 ms (1,453 B). Scanned PDF, 10 PNGs, JA/FR, OMML verified.
## 2. 24Q & Live Probes
- 24Q: BM25 Top-5 112,904 tok (41.426 ms unindexed) vs GEN0 68,816 tok (-39.05%, 2.359 ms FTS5) vs GEN1 34,408 tok (-69.52%, -50% calls), 24/24.
- Live 500p: BM25 6,431 tok (USD 0.026156) vs XDF 4,556 tok (-29.16%, USD 0.018656 = -28.6741%; combined 2-probe USD 0.044812). 17/17 security + Playwright PASS.
## 3. Audited Amendments
1. Arm A 128K (24/24) was analytical (truncating 478,485 tok drops 9/12 targets). 2. BM25/TF-IDF included per-query re-tokenization (remediated in EDT-BENCH-020). 3. Arm C cold query #1 (34.273 ms) yields p95 < mean; ENERGY_NOT_OBSERVABLE.
