# EDT-BENCH-009-R2 Budget-Bounded Qualification: Causal Audit & Matched N=100 Economic Attribution

**Closure Disposition:** `EDT_BENCH_009_R2_BUDGET_BOUNDED_QUALIFICATION_COMPLETE`  
**Pilot Archive (Immutable):** `10.5281/zenodo.24944380` (Concept `10.5281/zenodo.24944379`)  
**Foundation Model:** `us.amazon.ergo-1.0` (Official AWS US East `standard`: `$1.10` in / `$1.375` cw / `$0.033` cr / `$3.30` out per 1M)  
**Disclosure Policy:** `WHAT-NOT-HOW`

> **Supersession & Scope Notice:** Preliminary 30Q pilot cost-per-correct estimates (`3.16x` under `$1.00/$4.00` pre-lookup rates) are superseded by Official AWS US-rate accounting (`1.33x` on the 30Q pilot; **`15.48x`** on the identically matched `N=100` uncached R2 subset). Native `LongMemEval-S` remains `100/500` (`400` pending) and `SkillLearnBench` remains `15/20` task families (`5` heavy Dockerfiles pending); this campaign is classified as **budget-bounded qualification**, not full 500Q/20-task completion.

---

## 1. Strictly Matched `N = 100` Economic Attribution (Identical Question Set, Zero Provider Cache)

| Condition (`N=100` Identical Pairs) | Correct | Accuracy | Input+Cache Tok | Output Tok | AWS US Std USD | $/Correct | Median Latency |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A_ERGO_NATIVE` | 64/100 | 64.00% | 10,941,187 | 37,585 | $15.168053 | $0.237001 | 5,493.5 ms |
| `B_ERGO_GEN0` | 38/100 | 38.00% | 297,791 (**-97.28%**) | 52,293 | **$0.581668** (**-96.17%**) | **$0.015307** (**15.48x**) | 1,982.9 ms |
| `C1_ERGO_GEN1_COLD` | 39/100 | 39.00% | 298,191 | 47,679 | $0.566993 | $0.014538 | 1,934.6 ms |
| `C2_ERGO_GEN1_MATURE` | 37/100 | 37.00% | 298,191 | 44,313 | $0.555890 | $0.015024 | 1,958.2 ms |

*(Full 500-question architectural arm totals retained separately: `B_GEN0` `148/500` `29.60%` `$3.060680` `$0.020680`/correct; `C1_GEN1_COLD` `145/500` `29.00%` `$3.049660`; `C2_GEN1_MATURE` `143/500` `28.60%` `$2.984871`.)*

---

## 2. Causal Origin of the `-26.00 pp` GEN0 Accuracy Degradation (`N=100` & `500Q` Forensic Audit)

Auditing retrieved evidence snippets against `LongMemEval-S` ground-truth `answer_session_ids` and answer tokens (at `$0.00` additional paid inference) resolves the causal mechanism:

- **Session-Level Retrieval Was High (`99/100` on matched set; `460/500` all-gold + `32/500` partial = `98.4%` across 500Q; only `8/500` zero-gold misses).**
- **Breakdown of All `29` Matched `A_NATIVE=1, B_GEN0=0` Failures (`N=100`):**
  1. **`EVIDENCE_CHUNK_TRUNCATION_WITHIN_RETRIEVED_SESSION`: `17 / 29` (`58.6%`)** — Session-level search identified the correct session, but narrow sub-session window extraction discarded the answer-bearing sentences inside that session.
  2. **`MODEL_REASONING_OR_CONTEXT_COMPATIBILITY_FAILURE`: `11 / 29` (`37.9%`)** — Both gold sessions and answer evidence were present in the compact snippet, yet `us.amazon.ergo-1.0` failed under fragmented excerpts (most pronounced in `multi-session` `6/10 -> 1/10`).
  3. **`RETRIEVAL_PARTIAL_MULTI_SESSION_MISS`: `1 / 29` (`3.4%`)** — One of multiple required gold sessions was omitted.
  4. **`SCORING_THRESHOLD_ARTIFACT`: `0 / 29` (`0.0%`)** — Zero failures fell in the `[0.30, 0.45)` near-cutoff F1 band. (Both Native and GEN0 scored `0/10` on `single-session-preference` rubric descriptions under F1/substring matching.)

### Proposed Corrective Qualification Protocol (`EDT_BENCH_009_R3_XLMP_REMEDIATION_PROTOCOL_V1` — Staged, Unexecuted)
1. Preserve full retrieved session text (rather than fragmented sub-session sentences) within an `8k–16k` token envelope when session-level BM25/recency hits fit.
2. Add multi-hop query expansion for `multi-session` and `temporal-reasoning` questions.
3. Add chronological date-range anchoring for `temporal-reasoning` and `knowledge-update` sessions.

---

## 3. Pending Execution & Exact Incremental Expenditure Requirement

- **Remaining Authorized Balance:** `$8.574595` of `$65.00` shared campaign ceiling (`$56.425405` spent).
- **Explicitly Pending Work:**
  1. Remaining `400` `A_NATIVE` uncached `LongMemEval-S` questions (`~$60.40` at `$0.151/Q`).
  2. Remaining `5` heavy/apt-timeout `SkillLearnBench` task families (`fix-security-bug`, `schedule-planning`, `stock-data-visualization`, `video-object-counting`, `weighted-gdp-calculation`: `~$1.50` inference + container build).
- **Incremental Authorization Required:** `~$61.90` gross (`+$53.33` net above remaining `$8.57` balance).
