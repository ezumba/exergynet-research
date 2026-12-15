# EDT-PUB-STD-001 v1.2 & EDT-DESIGN-SYS-001 — Canonical Scientific Publication Standard

**Standard ID:** `EDT-PUB-STD-001` (`v1.2`)  
**Design System:** `EDT-DESIGN-SYS-001`  
**Ratified Under:** `EDT-PUBLICATION-QUALITY-REMEDIATION-002` (`2026-12-15`)  
**Steward:** EDT INC / ExergyNet Research (`ai@exergynet.org`)  
**Schema:** [`EDT_PUBLICATION_METADATA_SCHEMA.json`](./EDT_PUBLICATION_METADATA_SCHEMA.json)

---

## 1. Governing Invariants

1. **Canonical Single Source of Truth (Order 8):** Every public release maintains one canonical `EDT-PUB-STD-001` metadata manifest from which Zenodo, DataCite 4.5, Schema.org JSON-LD, `CITATION.cff`, and NIH/NLM DATMM 6.0.0 surfaces are generated programmatically. Resource-type distinctions (`Dataset`, `Report`, `Preprint`, `Standard`, `Software`) and licensing are preserved strictly.
2. **Scientific Authorship Preservation (Order 3):**
   - Preserve `Ezumba, Seven` (ORCID `0009-0008-4212-1739`) and co-authors as `Personal` scientific authors wherever they reflect the historical research contribution.
   - Use `EDT INC` (`Organizational`) as institutional affiliation and public engagement entity (`ai@exergynet.org`), and `ExergyNet Research` as the canonical research identity.
   - Never expose protected ownership structures in public metadata (Order M Trust Shield).
3. **Technology Discoverability (Order 4):** Titles must be concise, authoritative, and preserve the evaluated technology or benchmark system name without internal directive prefixes or operational flags.
4. **Editorial & Visual Excellence (Orders 6, 7, 10):**
   - Abstracts use clean paragraph-separated HTML (`<p>...</p>\n\n<p>...</p>`) free of unspaced tag concatenation, raw Markdown, stacked `<hr>` changelogs, `<h2>`/`<table>` dumps, or internal logs/hashes.
   - Target `150–250` words for ordinary abstracts where appropriate (with explicit `justified_length_exception` for concise historical errata/prototypes—never pad or truncate limitations).
   - Multi-page scientific reports use `EDT-DESIGN-SYS-001` typography and layout verified visually across desktop, mobile, light/dark themes, and PDF pages.
5. **Authenticated Publication Quality Gate (Order 5):**
   - Enforces all 16 fail-closed controls (`CTRL-01`..`CTRL-16`) via `scripts/edt_publication_quality_gate.py`.
   - Publication authorization requires an authenticated Ed25519 `IndependentReviewRecord` (separate reviewer identity, separate `reviewExecutionId`, exact artifact and canonical metadata digests) paired with a live, unexpired, unrevoked `LNES-22` authority decision (`production_mode=true`). Simulated/test authorizations fail closed.
6. **Order M Disclosure Gate:** Strictly enforces `WHAT-not-HOW` boundaries and excludes withdrawn records or prohibited references.
