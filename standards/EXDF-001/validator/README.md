# `exdf-validator` — Standalone EXDF v1.0-RC1 Reference Validator

Independent reference implementation and conformance validator for **EXDF Candidate Standard v1.0-RC1** (`EXDF-001` through `EXDF-005`), published under the **BSD 3-Clause License** by **EDT INC** (zero implied patent grant; see `PATENT_NOTICE.md`).

- Zero ExergyNet runtime or proprietary dependencies
- Validates Draft 2020-12 JSON Schemas
- Verifies RFC 8785 JCS canonicalization, SHA-256 digests, Ed25519 signatures, and X25519+HKDF+AES-256-GCM encryption
- Enforces `.exdfref` offline fail-closed semantics, foreign `.xdf` collision rejection, and Universal PDF/DOCX/MD/JSON derivative detection

```bash
pip install -e ".[universal,dev]"
pytest -v tests/test_conformance.py
exdf-validator verify ../samples_and_vectors/samples/sample_clear.exdf
```
