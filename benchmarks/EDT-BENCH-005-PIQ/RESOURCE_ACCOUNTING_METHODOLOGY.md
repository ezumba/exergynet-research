# EPIES-001-v1.1-RC1 Resource Accounting & Symmetrical Cost Methodology

**Standard Version:** `EPIES-001-v1.1-RC1`  
**Effective Date:** `2026-12-02`

## 1. Eight Mandatory Separated Cost Categories

Every `EPIES-001-v1.1-RC1` submission MUST report costs across eight non-overlapping categories in `resource_accounting.json` and `submission_manifest.json`:

1. `initial_ingestion_usd` — External LLM/embedding API charges for initial corpus ingestion and memory construction.
2. `incremental_writes_usd` — External API charges for online memory writes/updates during execution.
3. `memory_maintenance_usd` — External API charges for compaction, consolidation, or graph maintenance.
4. `retrieval_usd` — External API charges incurred during query-time retrieval or reranking.
5. `answer_generation_usd` — External LLM API charges for generating final answers.
6. `independent_judging_usd` — External LLM API charges for blinded/independent evaluation judging.
7. `retries_and_failures_usd` — Provider API expenditure consumed by retried or failed requests.
8. `local_compute_ram_storage_usd` — Explicitly metered local CPU, RAM, and SSD cost (never defaulted to `$0.00`).

## 2. Metered Local Infrastructure Tariffs

To eliminate asymmetric comparisons between local and API-driven architectures, local host consumption is metered uniformly at:

- **CPU:** `$0.04 / vCPU-hour`
- **RAM:** `$0.005 / GiB-hour`
- **SSD Storage:** `$0.10 / GB-month`

## 3. Provider Tariffs Applied (`EDT-BENCH-005-PIQ`)

- `gemini-3.5-flash-lite`: `$0.30 / 1M` input tokens, `$2.50 / 1M` output tokens
- `gemini-3.8-flash`: `$0.75 / 1M` input tokens, `$3.75 / 1M` output tokens
- `gemini-4-argon`: `$4.00 / 1M` input tokens, `$20.00 / 1M` output tokens
- `gemini-embedding-001`: `$0.15 / 1M` tokens
- ExergyNet Portal commercial tiers (for `EDT-BENCH-003` / live developer onboarding): `vanguard-pro` (`$4.00 / $16.00` per 1M), `vanguard-ultra` (`$8.00 / $32.00` per 1M).

## 4. Derived Aggregates & Prohibitions

- **Marginal Operating Cost (`marginal_cost_usd_total`):** `retrieval_usd + answer_generation_usd + independent_judging_usd + retries_and_failures_usd`
- **Fully Declared Lifecycle Cost (`lifecycle_cost_usd_total`):** Sum of all 8 categories.
- **Prohibition on Asymmetric Tables:** Generation-only costs MUST NEVER be placed under the same column heading as ingestion-inclusive lifecycle totals.
- **Hardware Energy Boundary:** Physical joules may ONLY be reported when directly captured via hardware telemetry (`NVML_DCGM` or `HOST_RAPL`). Otherwise, `ENERGY_NOT_OBSERVABLE` is mandatory.
