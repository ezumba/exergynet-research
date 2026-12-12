# Methodology and Limitations — ExergyNet State of AI 2027

**Report ID:** `EDT-STATE-OF-AI-2027` · **Version:** `1.0.0` · **Date:** `2026-12-12`

## 1. External Source Verification Protocol
Every third-party empirical figure cited in this report was independently located and verified against its primary publisher on December 12, 2026:
- **OpenRouter & Stripe (`State of AI 2026`, Dec 8, 2026):** Time-series values (`VIS-02`, `VIS-04`, `VIS-12` baseline) were extracted directly from `https://openrouter.ai/state-of-ai-2026.json` (`data_through: 2026-11-30`). Zero fabricated interpolation is introduced. Limitation: OpenRouter represents a single multi-model API gateway and excludes direct private cloud contracts on AWS Bedrock, Azure, or Google Cloud Vertex AI; behavioral key classification uses a seven-signal heuristic.
- **Meta Superintelligence Labs (`PSIVal v0.2.5`, Dec 11, 2026):** Pass rates, Pass@5, Pass^5, rollout costs, and maximum compaction counts were extracted directly from `https://research.meta.ai/blog/psival`. Limitation: vendor-reported exclusively on Meta Muse models; scenarios and graders remain held out from external verification.
- **International Energy Agency (`Key Questions on Energy and AI`, Apr 16, 2026):** Global data center electricity (~485 TWh in 2025, +17% YoY; +50% AI-focused) and ~950 TWh central 2030 projections reflect IEA estimates and modeled central outlooks rather than metered global telemetry.
- **Stanford HAI (`2026 AI Index Report`, Apr 13, 2026):** Benchmark gains and adoption statistics reflect the published index compilation.
- **Elon Musk X Post (Dec 11, 2026):** Treated strictly as an industry figure's directional forecast rather than an empirically derived projection.

## 2. Analytical Models and Disclaimers
- **Persistent Expenditure Model (`VIS-06`, `VIS-07`):**
  `C_persistent = N * [(1 - h) * C_n + h * C_r] + C_m`
  Base illustrations normalize `C_n = 1.0`, `C_r = 0.01 * C_n`, and exclude fixed maintenance baseline `C_m` unless explicitly parameterized (as in the interactive simulator and `VIS-06` Panel B overhead sensitivity). This model is analytical and does not represent a universal production performance guarantee.
- **Sequential Compounding Reliability (`VIS-08`):**
  `P_success = p^n` assumes independent step success probability `p`, no error-correction recovery loops, and strict all-operations-must-succeed gating. Real autonomous workflows exhibit correlated errors as well as bounded retry recovery.
- **2027 Market Scenarios (`VIS-12`):**
  Conservative (`30x`), Base (`80x`), and Accelerated (`250x`) trajectories are illustrative exponential interpolations anchored to OpenRouter's observed November 2026 ratio (`8.3x`). They are not statistically fitted time-series predictions.
- **Twelve Forecasts (`VIS-13`, Chapter 10):**
  Confidence labels (`Very high`, `High`, `Medium-high`) are qualitative directional assessments, not calibrated probabilities. Each forecast specifies falsification/invalidation criteria and observable 2027 indicators for retrospective scoring in *ExergyNet State of AI 2028*.

## 3. Published Benchmark Envelope Discipline
All ExergyNet benchmark results cited in Chapter 12 (`VIS-10`, `VIS-11`) reference previously published, disclosure-cleared Zenodo deposits:
- Metrics are never blended across different models, corpus sizes, or hardware targets.
- Unfavorable and failed acceptance criteria are explicitly preserved (`EDT-BENCH-003` `-26.79 pp` `single-session-assistant`; `EDT-BENCH-005` `-4.40 pp` on `gemini-3.8-flash`; `EDT-BENCH-008` 3B `ACQ-003` NI failure & unavailable `ACQ-L2` host RAPL; `EDT-BENCH-009` `-10.00 pp` GEN0 vs. Native & GEN1 Ergo hold; `EDT-BENCH-012` simulation-only & `-5.8%` GEN0 shift; `EDT-BENCH-015` failed `AC-02` relative latency growth & 50 Hz 80% miss boundary).
- Remote API evaluations strictly report `ENERGY_NOT_OBSERVABLE` and never equate token reductions to physical Joules without instrumentation.

## 4. Disclosure Discipline (`WHAT-not-HOW`)
Consistent with EDT INC publication standards, this report documents externally measurable capabilities, economic models, and verified benchmark envelopes while withholding proprietary indexing internals, compilation mechanisms, internal governance charters, and infrastructure secrets.
