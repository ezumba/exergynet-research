# EXDF Candidate Standard v1.0-RC1 (`EXDF-001` through `EXDF-005`)

**Steward:** `EDT INC` (`ExergyNet Research, Indianapolis, IN, USA`)  
**Version:** `1.0.0-rc1`  
**Status:** `PUBLISHED` (Candidate Interoperability Standard; current external third-party `C4` attestations: `0`; zero SDO/IANA approval claimed)  
**Zenodo DOI:** [`10.5281/zenodo.25173745`](https://doi.org/10.5281/zenodo.25173745) (Concept DOI: `10.5281/zenodo.25173744`)  
**Canonical Specification Page:** https://exergynet.org/standards-exdf.html  
**Hugging Face Conformance Dataset:** https://huggingface.co/datasets/exergynet/ExergyNet-EXDF-v1.0-RC1-Conformance  
**PyPI Reference Validator:** [`exdf-validator==1.0.0rc1`](https://pypi.org/project/exdf-validator/1.0.0rc1/) (`pip install exdf-validator==1.0.0rc1`)

## Sealed Release Digests (`66` Public Files)

| Artifact | SHA-256 |
|---|---|
| `PUBLIC_SHA256SUMS.txt` | `5dc77b5dd2014533620ed38ff2fc938ecf757672f44b745474a55b64dd8735d3` |
| `exdf-v1.0-rc1-public.tar.gz` (Zenodo) | `325ac1be643f04b39c135dfb50478838d65f6165c6b856dca274b2d81d160aa5` |
| `exdf-v1.0-rc1-public.zip` (Zenodo) | `e70f7b6543414b181b26d795326212065fd4c12c8813367ada559807b5fd430b` |

## Package Contents

- `standard/` — Normative `EXDF-001`..`EXDF-005` specifications (`CC-BY-4.0`), `LICENSE`, and `PATENT_NOTICE.md`
- `schemas/` — Six Draft 2020-12 JSON Schemas (`BSD-3-Clause`)
- `validator/` — Standalone `exdf-validator` reference implementation + pytest suite (`BSD-3-Clause`, zero ExergyNet runtime imports)
- `samples_and_vectors/` — Eight sample artifacts + `11` conformance security test vectors (`BSD-3-Clause`)
- `benchmarks/` — Non-blended `EDT-BENCH-017`, `EDT-BENCH-018`, and `EDT-BENCH-020` qualification summaries (`CC-BY-4.0`)
- `adoption/` — Developer quickstart, ecosystem adoption & enterprise engagement program, OS MIME templates, and staged IANA RFC 6838 drafts (`CC-BY-4.0`)

## Licensing & Patent Boundary

Specifications and documentation are licensed under `CC-BY-4.0`. Schemas, reference code, samples, and vectors are licensed under `BSD-3-Clause`. Neither license conveys any patent grant; all EDT INC patent rights remain reserved (`PATENT_NOTICE.md`). Proprietary cognitive execution, memory sharding, and internal authority engines remain excluded.
