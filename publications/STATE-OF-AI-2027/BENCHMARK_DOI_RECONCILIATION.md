# Benchmark Campaign Families vs. Archival DOI Reconciliation

**Publication:** `EDT-STATE-OF-AI-2027` (`v1.0.0`, DOI [`10.5281/zenodo.25136205`](https://doi.org/10.5281/zenodo.25136205))  
**Purpose:** Clarify the distinction between **11 referenced ExergyNet research/benchmark campaign families** and **16 individual Zenodo versioned DOIs** cited across the report and bibliography.

| # | Campaign / Research Family | Canonical / Current DOI | Preserved Prior / Companion DOI(s) | Status & Relationship |
|---|---|---|---|---|
| 1 | `ExergyNet V5` (`LNES-82C` & `H200 EVD-001`) | `10.5281/zenodo.24021817` | — | Published whitepaper archive |
| 2 | `EDT-BENCH-001` (`LongMemEval-S`, `3.8-flash`) | `10.5281/zenodo.24544305` | — | Published historical (kept separate from `003`) |
| 3 | `EDT-BENCH-003-GBENCH` (`vanguard-pro` `500Q`) | `10.5281/zenodo.24685204` | — | Published controlled baseline |
| 4 | `EDT-BENCH-005-PIQ` & `EPIES-001` | `10.5281/zenodo.24988963` | `10.5281/zenodo.24763046` (candidate RC v1.1) | Canonical `VMN@2.1.2` (`24988963`) supersedes `24763046` |
| 5 | `EDT-BENCH-006-AEQ` (Authority & Accountability) | `10.5281/zenodo.24812641` | — | Published accountability archive |
| 6 | `EDT-BENCH-007-PCQ` & Competitive | `10.5281/zenodo.24901526` (PCQ)<br>`10.5281/zenodo.24988970` (Comp R2) | `10.5281/zenodo.24901528` (Comp v1) | `24901526` (PCQ CORE) + `24988970` (Comp R2 canonical superseding `24901528`) |
| 7 | `EDT-BENCH-008-ACQ-L1` (GPU NVML) | `10.5281/zenodo.24901532` | — | Published bounded `ACQ-L1` |
| 8 | `EDT-BENCH-009-ERGO` (`Amazon Ergo 1.0`) | `10.5281/zenodo.24988960` | `10.5281/zenodo.24944380` (Pilot v1) | Canonical R3 GEN0 (`24988960`) supersedes `24944380` |
| 9 | `EDT-BENCH-010` (`nvdriver` T4), `CICA-H200-2026`, `CDC-2026` *(Archival Context)* | `10.5281/zenodo.24957002` (`010`)<br>`10.5281/zenodo.24945304` (`CICA`)<br>`10.5281/zenodo.25052234` (`CDC`) | — | Three distinct archival references cited in Ch. 12 & Bibliography (`010`, `CICA`, `CDC`) |
| 10 | `EDT-BENCH-011-C2C`, `EDT-BENCH-012-PHYSAI`, `EDT-BENCH-015` | `10.5281/zenodo.25028114` (`011`)<br>`10.5281/zenodo.25057968` (`012`)<br>`10.5281/zenodo.25108609` (`015`) | — | Three distinct published benchmark archives |
| 11 | `EDT-BENCH-013` (`NatureSwarm` Prod GEN1) | `10.5281/zenodo.24988978` | (`24961177`, `24976448`, `24979957` in archive) | Canonical Prod GEN1 (`24988978`) supersedes local WAL runs |

**Summary Count:** **16 individual Zenodo DOIs** explicitly cited in `REFERENCES.md` (14 in the primary canonical/superseded benchmark set + `CICA-H200-2026` + `EDT-BENCH-010`), representing **13 distinct research/benchmark publications** across **11 major ExergyNet benchmark & systems families** (grouped without double-counting superseded versions).
