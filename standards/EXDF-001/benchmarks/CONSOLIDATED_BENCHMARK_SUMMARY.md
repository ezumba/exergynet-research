# EXDF Consolidated Qualification Evidence (`EDT-BENCH-017`, `EDT-BENCH-018`, `EDT-BENCH-020`)

**Steward:** `EDT INC`  
**Disclosure Policy:** `WHAT-not-HOW` (Proprietary memory sharding and cognitive compilation internals withheld)  
**Benchmark Integrity Policy:** Original benchmark IDs (`EDT-BENCH-017`, `EDT-BENCH-018`, `EDT-BENCH-020`) are preserved independently and are **never blended** into composite averages. All audited amendments and negative findings are preserved transparently.

---

## 1. Benchmark Identity Matrix

| Benchmark ID | Status | Corpus & Workload | Key Verified Outcomes | Preserved Limitations / Audited Amendments |
|---|---|---|---|---|
| **`EDT-BENCH-017`** | `QUALIFIED` | 33-page, 50-section engineering agreement (`69,855` chars, `~17,464` est. tok); 10Q local + live probes | Portable `.exdf` `9,738` B (`2.65 ms`); encrypted `.exdf` `14,156` B (`1.20 ms` offline verify); `.exdfref` `1,414` B (`offline_recoverable=false`); `11/11` security vectors PASS; live probe `-76.91%` input tokens (`1,402` vs `6,072`), `-75.9103%` exact nanoUSD (`$0.005928` vs `$0.024608`) | Markdown re-import produced `52` sections (`50` + frontmatter + H1); DOCX export vs re-import differed on UTC timestamp; rounded vs exact nanoUSD cost noted (`76.02%` vs `75.9103%`) |
| **`EDT-BENCH-018`** | `QUALIFIED` | 500-page manual (`1,913,937` chars, `~478,485` est. tok); `n=5` export distributions; scanned/image/multilingual/OMML; 24Q + live 500p probes | `.exdf` `p50=40.32 ms` (`83,641` B); `.exdfref` `p50=19.84 ms` (`1,453` B); scanned PDF flagged; `10` PNGs `+1.56%` DEFLATE check; multilingual `JA`/`FR` exact hit; `24/24` accuracy at `-39.05%` (`GEN0`) to `-69.52%` (`GEN1`) tokens; live 500p probe `-29.16%` tokens, `-28.6741%` exact nanoUSD | `Arm A` `128K`-capped baseline assumed `24/24` analytically without LLM execution; `17.56x` latency compared cold unindexed Python scan vs pre-indexed FTS5 (remediated in `EDT-BENCH-020`) |
| **`EDT-BENCH-020`** | `QUALIFIED_WITH_LIMITATIONS` | 15 representations across 10 classes; `1`–`10,000` PDF pages (`high_info` & `repetitive`); 30Q 5-arm pre-indexed lifecycle; tamper/recovery; Universal interop | Portable `.exdf` `+9.83%` over raw ZIP; `10,000p` high-info `7.83 MB` (`2.86x`, `32.88 ms` `p50` retrieval) vs repetitive `21.80x`; `-97.73%` (`GEN0`) to `-98.45%` (`GEN1` seq) tokens vs full-context (`642,972 -> 9,944`); `0` model calls on exact repeats; Universal PDF/DOCX/MD/JSON `200 OK` extraction vs native `.exdf` `HTTP 400` in third-party AI uploaders | `29/30` (`96.67%`) vs `30/30` pre-indexed BM25 on hyphenated multi-section query; `0%` paraphrase reuse (fail-closed); hard caps `MAX_TOTAL_BLOCKS=10,000` & `32 MiB`; `ENERGY_NOT_OBSERVABLE` in cloud/virtualized test host |

---

## 2. Independent Conformance Verification (`EXDF v1.0-RC1`)

In addition to the three historical benchmark records above, the standalone `exdf-validator` reference implementation (`0` ExergyNet runtime dependencies) passes `7/7` conformance test suites and `11/11` security vectors (`VEC-01`–`VEC-11`) covering Draft 2020-12 schema checks, RFC 8785 JCS parity, X25519+AES-256-GCM decryption, `.exdfref` offline `503` refusal, tamper/ZIP-slip/unmanifested-entry rejection, foreign `.xdf` collision rejection, `v1 -> v2` signature invalidation, and Universal PDF/DOCX derivative detection.
