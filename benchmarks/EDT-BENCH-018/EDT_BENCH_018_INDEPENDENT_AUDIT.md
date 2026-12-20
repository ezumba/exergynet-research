# EDT-BENCH-018 Independent Audit Summary
- Raw SHA-256 verified against EDT_BENCH_018_RESULTS.json.
- Amendment #1: Arm A 128K (24/24) was analytical; 478,485-tok truncation drops 9/12 late-manual targets.
- Amendment #2: BM25/TF-IDF retrieval latency (41.426/48.945 ms) included per-query chunk re-tokenization vs pre-indexed FTS5 (2.359 ms).
- Amendment #3: Arm C cold query #1 (34.273 ms) yields p95 (3.275 ms) < mean (3.699 ms); 10 noisy PNGs expand +1.564% in .exdf.
- Amendment #4: Exact live nanoUSD reduction is -28.6741% (18,656,000 vs 26,156,000 nUSD; combined 2-probe spend USD 0.044812).
