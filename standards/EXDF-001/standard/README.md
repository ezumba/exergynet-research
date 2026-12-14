# EXDF Candidate Standard v1.0-RC1 (Exergy Document Format)

**Standard Identifier:** `EXDF-v1.0-RC1`  
**Steward / Publisher:** `EDT INC` (`https://exergynet.org`)  
**Status:** `CANDIDATE_STANDARD_STAGED_PENDING_AUTHORIZATION`  
**Disclosure Policy:** `WHAT-not-HOW` (Interoperability Contract Only)

---

## 1. Purpose and Scope

**EXDF** (Exergy Document Format) is an open, platform-independent candidate interoperability standard for **portable, cryptographically verifiable, AI-accessible documents**.

ExergyDocs serves as a reference authoring environment for EXDF, **not** an exclusive operating requirement. Any third-party software vendor, AI provider, enterprise platform, or open-source developer can create, parse, verify, and exchange compliant `.exdf`, `.exdfref`, and Universal wrapper documents using standard cryptography (SHA-256, Ed25519, X25519, HKDF-SHA256, AES-256-GCM) and Draft 2020-12 JSON Schemas without migrating infrastructure to ExergyNet.

---

## 2. EXDF Standards Family

| Identifier | Title | Scope |
|---|---|---|
| **EXDF-001** | [Core Document Specification](EXDF-001_CORE_DOCUMENT_SPECIFICATION.md) | File extensions (`.exdf`, `.exdfref`), media types, legacy `.xdf` collision rejection, RFC 8785 JCS canonicalization, 10 block types, extensions slot |
| **EXDF-002** | [Cryptographic Integrity](EXDF-002_CRYPTOGRAPHIC_INTEGRITY.md) | SHA-256 digest tree, Ed25519 signatures, X25519+HKDF+AES-256-GCM encryption, key-provenance separation, version non-inheritance, offline revocation disclosure |
| **EXDF-003** | [Cognitive Interoperability](EXDF-003_COGNITIVE_INTEROPERABILITY.md) | Interface-only section retrieval, citation grounding, confidentiality policy blocks, authority vs AI interpretation separation, Universal PDF/DOCX/MD/JSON wrappers |
| **EXDF-004** | [Referenced Documents](EXDF-004_REFERENCED_DOCUMENTS.md) | `.exdfref` external reference manifest, `offline_recoverable=false` truthfulness invariant, fail-closed offline handling, post-retrieval verification |
| **EXDF-005** | [Conformance and Compatibility](EXDF-005_CONFORMANCE_AND_COMPATIBILITY.md) | Normative conformance tiers (`C0`–`C4`), mandatory vs optional requirements, 11 conformance security vectors, independent validator CLI |

---

## 3. Licensing Summary

- **Specifications and Documentation (`standard/`, `adoption/`, `benchmarks/`):** Creative Commons Attribution 4.0 International (`CC-BY-4.0`).
- **JSON Schemas, Reference Validator (`exdf-validator`), Sample Documents, and Conformance Vectors (`schemas/`, `validator/`, `samples_and_vectors/`):** BSD 3-Clause License (`BSD-3-Clause`, conveying zero implied patent grant).
- **Patent Reservation:** All EDT INC patent rights remain expressly reserved; no rights are granted to proprietary ExergyNet cognitive execution, memory indexing, or authority engines. See [`LICENSE`](LICENSE) and [`PATENT_NOTICE.md`](PATENT_NOTICE.md).
