# EDT-BENCH-003-GBENCH — Public Evaluation Methodology

**Benchmark ID:** `EDT-BENCH-003-GBENCH`  
**Title:** *ExergyNet: Controlled Evaluation of Model-Independent Context Delivery Through gBench*  
**Date:** `2026-11-29`  
**Publisher:** EDT INC (`ai@exergynet.org`)  
**Disclosure Policy:** Publishes all methodological parameters necessary to interpret and reproduce the evaluation through authorized ExergyNet interfaces without disclosing proprietary internal implementation details.

---

## 1. Research Question

Can ExergyNet xLMP deliver comparable or improved long-term conversational memory accuracy while using fewer computational context resources (prompt tokens, end-to-end query latency, and attributed inference API cost per correct answer) than conventional context delivery when the underlying language model, workload, prompt instructions, generation parameters, execution order, and evaluation judge are held constant?

## 2. Dataset & Sample Scope

- **Primary Dataset:** `LongMemEval-S` (`longmemeval_s_cleaned.json`, SHA-256 `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`, Wu et al., 2024, arXiv:2410.10813, ICLR 2025, MIT License).
- **Oracle Reference Split:** `LongMemEval-Oracle` (`longmemeval_oracle.json`, SHA-256 `821a2034d219ab45846873dd14c14f12cfe7776e73527a483f9dac095d38620c`).
- **Sample Size:** Complete `n = 500` unique questions across all 6 categories (`single-session-user = 70`, `single-session-assistant = 56`, `knowledge-update = 78`, `multi-session = 133`, `temporal-reasoning = 133`, `single-session-preference = 30`).
- **Disjoint Pilot:** A separate 12-question synthetic multi-session pilot (`2` per category) validated retrieval, `gbench` execution, telemetry capture, resumability, and blinded judge parsing prior to scored execution and is excluded from all reported benchmark metrics.

## 3. Experimental Arms & Accurate Interface Attribution

All three arms execute through Google DeepMind's `gbench==0.5.0.post1` evaluation framework (`--eval-plugins-dir`) via published `exergynet==0.1.0` and `exergynet-gbench==0.1.0` against the production `vanguard-pro` serving endpoint (`https://portal.exergynet.org/v1/chat/completions`).

### Arm A — Conventional Context Delivery (`conventional_bm25_top5`)
- **Retriever:** Standard session-level `BM25Okapi` (`rank-bm25`, `k1 = 1.5, b = 0.75`, lowercase alphanumeric tokenization).
- **Indexed Content:** Complete conversation sessions (both user and assistant turns with session timestamps) so facts occurring in assistant responses remain fully retrievable.
- **Selection:** Top-5 ranked sessions ordered chronologically by session date. Top-5 was selected prior to scored execution so 500/500 prompts fit within `vanguard-pro`'s effective `32,768`-token context capacity with zero truncation or overflow rejections.

### Arm B — ExergyNet Governed Context (`exergynet_xlmp`)
- **Accurate Attribution:** The governed experimental arm uses ExergyNet's published persistent-context integration to prepare question-specific context, followed by inference through the same Vanguard Pro serving interface used by the conventional comparison arm.
- **Published Context Package:** `@lnes/vanguard-memory-node` (`v2.1.2`), initialized in a fresh isolated evaluation state per question with zero cross-question memory carryover and zero access to ground-truth labels.
- **Source Equivalence:** Receives the identical authorized source conversation corpus (both user and assistant turns) as Arm A and prepares bounded question-specific context ordered chronologically.
- **Overhead Accounting:** One-time corpus ingestion latency is recorded separately from recurring per-query retrieval, context assembly, and inference latency.
- **Scope Note on Live Interoperability vs Scored Benchmark:** A separate bounded 6-sample live interoperability qualification verified published `exergynet==0.1.0` and `exergynet-gbench==0.1.0` against the Portal's hosted `/api/xlmp/*` routes; the full 500-question controlled comparative benchmark used ExergyNet's published local persistent-context package (`@lnes/vanguard-memory-node v2.1.2`) followed by matched-model inference on `vanguard-pro` so both comparative arms invoked the exact same single inference call per question.

### Arm C — Evidence-Only Oracle Reference (`oracle_reference`)
- **Context:** Benchmark-provided evidence sessions from `longmemeval_oracle.json`, formatted identically to Arm A.
- **Classification:** Ideal-retrieval upper-bound reference baseline only; never classified as conventional production RAG.

## 4. Matched Controls & Execution Integrity

- **Generation Model:** `vanguard-pro` (`Qwen/Qwen2.5-14B-Instruct-AWQ`, AWQ 4-bit quantization, effective context capacity `32,768` tokens) held constant across all three arms.
- **Generation Parameters:** `temperature = 0.0`, `max_tokens = 512`, `stream = false`, identical system and user prompt templates including `Current Date: {question_date}`.
- **Interleaved Execution Order:** Executed in 20 resumable `gbench` batches of 25 questions (`75` requests/batch) using deterministic cyclic per-question arm rotation (`Q[i]`: `A,B,C` / `B,C,A` / `C,A,B`) at fixed `concurrency = 2` and smooth rate pacing (`<= 52 RPM`).
- **Retry & Failure Policy:** Bounded retries (`max_retries = 3`) on transient HTTP `429/502/503/504` or transport timeouts; all retries and failures are logged explicitly without creating duplicate final outcomes or silently omitting failed questions.
- **Ground Truth Protection:** Reference answers are excluded from all context and generation artifacts and accessed solely during post-generation blinded evaluation.

## 5. Scoring, Economics & Statistical Plan

- **Blinded Evaluation Judge:** All 1,500 responses (500 × 3 arms) are shuffled deterministically (`seed = 20261129`, arm identity removed) and scored by `vanguard-ultra` (`Qwen/Qwen2.5-32B-Instruct-AWQ`, `temperature = 0.0`, `max_tokens = 16`) using the official LongMemEval category-specific `get_anscheck_prompt()` templates, followed by a deterministic category-stratified discordant scoring audit (`60` questions / `180` arm verdicts across all 6 categories).
- **Paired Statistics:** Exact two-tailed McNemar test on paired discordant outcomes `(b, c)`, absolute accuracy difference in percentage points with paired 95% confidence interval, Wilson 95% CIs per arm and per category, and paired Wilcoxon signed-rank tests on prompt tokens and latency. Non-significance is never interpreted as demonstrated equivalence.
- **Token & Latency Accounting:** Provider-reported prompt and completion tokens are reported separately from local `tiktoken` estimates; one-time ingestion latency is reported separately from recurring per-query retrieval, assembly, and HTTP inference latency.
- **Monetary Accounting:** Exact integer micro-USDC (`1 USD = 1,000,000 micro-USDC`) computed from published Portal split tariffs (`vanguard-pro`: `$4/1M` input, `$16/1M` output; `vanguard-ultra`: `$8/1M` input, `$32/1M` output) and reconciled against Portal billing headers and live balance deltas. Promotional research credit deductions are explicitly distinguished from actual cash expenditure (`$0.00`). Hardware GPU electrical energy was not directly instrumented and is not inferred from token reductions.
