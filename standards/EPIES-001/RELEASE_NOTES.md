# Release Notes — `EPIES-001-v1.1-RC1` (2026-12-02)

## Highlights
- Public release of the hardened **`EPIES-001-v1.1-RC1`** candidate evaluation standard, Draft 2020-12 JSON Schema, and independent evidence validator (`epies_verify.py`, 20/20 qualification tests PASS).
- Remediates audit finding `EPIES-VAL-001` (strict schema validation, untrusted path/symlink protections, bounded JSON/JSONL parsing, independent metric & statistical reconstruction, and refusal to self-award `E4`).
- Enforces symmetrical 8-component lifecycle cost accounting (separating ingestion API, marginal query generation/judge, and metered local CPU/RAM/SSD) and explicit Track C evidence-budget vs total-prompt-token honesty.
- Preserves `EPIES-001-v1.0` and all historical sealed evidence (`EDT-BENCH-001`, `EDT-BENCH-003`, `ExergyNet V5`, `CDCP-2026`) untouched.
- Companion PyPI CLI available via `pip install exergynet-gbench==0.2.1` (`exergynet-epies`).
- **Permanent Zenodo Archive:** [10.5281/zenodo.24763046](https://doi.org/10.5281/zenodo.24763046) (Concept DOI `10.5281/zenodo.24763045`, 17/17 files MD5-verified).
- **Independent E4 Reproduction Invitation:** See [E4_INDEPENDENT_REPRODUCTION_INVITATION.md](E4_INDEPENDENT_REPRODUCTION_INVITATION.md).
