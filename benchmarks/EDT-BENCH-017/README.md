# EDT-BENCH-017: ExergyNet XDF Core Qualification on a 33-Page, 50-Section Agreement
**Authors:** Seven Ezumba (ORCID 0009-0008-4212-1739), EDT INC | **Affiliation:** ExergyNet Research, Indianapolis, IN, USA | **Date:** 2026-12-20 | **License:** CC-BY-4.0
## 1. Portability
- .exdf: 9,738 B (2.65 ms, 7.17x vs 69,855 B); enc .exdf: 14,156 B; .exdfref: 1,414 B (offline_recoverable=false).
## 2. Efficiency & Live Probes
- 10Q local: Full 174,773 tok vs GEN0 5,175 tok (-97.04%) vs GEN1 3,171 tok (-98.19%, -40.0% calls), 10/10.
- Live Vanguard Pro (15-sec): 6,072 tok (USD 0.024608) vs XDF 1,402 tok (-76.91%, USD 0.005928 = -75.9103% exact); 50-sec doc (21,255 tok) blocked pre-HTTP by 8,192-tok firewall. Sec 14 revision triggered ADMIT_VERIFIED_COGNITION; 9/9 unit/security PASS (11/11 tamper vectors).
## 3. Audited Amendments & Limitations
1. Markdown re-import yields 52 sections (50 + YAML frontmatter + H1); HTML/PDF lossy; DOCX export/re-import SHA-256 differs (core.xml UTC timestamp). 2. Local 10Q used deterministic extraction; exact live nanoUSD reduction 75.9103% (vs 76.02% rounded); ENERGY_NOT_OBSERVABLE.
