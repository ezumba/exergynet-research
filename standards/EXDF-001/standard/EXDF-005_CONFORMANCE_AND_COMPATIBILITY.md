# EXDF-005: Conformance and Compatibility

**Identifier:** `EXDF-005` (Proposed Standards Family Identifier; Subject to Registry Confirmation)  
**Version:** `1.0.0-rc1`  
**Steward:** `EDT INC`

---

## 1. Conformance Tiers (`C0`–`C4`)

| Tier | Label | Normative Requirements |
|---|---|---|
| **`C0`** | `NON_CONFORMANT` | Fails schema validation, JCS canonicalization, ZIP hygiene, or digest verification. |
| **`C1`** | `STRUCTURAL_CONFORMANT` | Validates against Draft 2020-12 JSON Schemas (`exdf-document-v1`, `exdf-manifest-v1`), enforces RFC 8785 JCS, rejects ZIP-slip/ZIP-bombs/unmanifested entries, and rejects foreign `.xdf` collisions. |
| **`C2`** | `CRYPTOGRAPHIC_CONFORMANT` | `C1` + recomputes/verifies `EXDF-002` SHA-256 digest tree, verifies Ed25519 signatures, enforces version non-inheritance (`v1 -> v2`), separates key trust provenance, supports `.exdfref` fail-closed offline refusal, and optionally decrypts `EXDFENC1\x00` envelopes. |
| **`C3`** | `INTEROPERABILITY_CONFORMANT` | `C2` + produces/inspects Universal PDF, Universal DOCX, AI Markdown, and Universal JSON wrappers, detects stripped/modified external derivatives (`MODIFIED_EXTERNAL_DERIVATIVE`), enforces `EXDF-003` confidentiality blocks, and passes all 11 conformance security test vectors (`VEC-01`..`VEC-11`). |
| **`C4`** | `INDEPENDENT_IMPLEMENTATION` | **Cannot be self-awarded.** Reserved for third-party implementations independently verified against the `EXDF-005` test vector suite outside EDT INC infrastructure (current external `C4` count: `0`). |

*(Note: When evaluating an artifact in `exdf-verification-report-v1.schema.json`, `conformance_level` reflects the verified tier of that artifact; any rejected, tampered, untrusted, or conflicting artifact **MUST** report `conformance_level: "C0"` regardless of the verifier's own capabilities.)*

---

## 2. Mandatory vs. Optional Capabilities

- **Mandatory (`MUST`):** RFC 8785 JCS serialization, SHA-256 digest verification, ZIP security hygiene, foreign `.xdf` rejection, Ed25519 signature verification, version non-inheritance, key-provenance separation, `.exdfref` `offline_recoverable=false` enforcement.
- **Optional (`SHOULD` / `MAY`):** X25519+AES-256-GCM decryption (required if claiming encrypted-document support), Universal PDF/DOCX/MD/JSON wrapper generation/inspection (required for `C3`), section-level cognitive retrieval adapters (`EXDF-003`), legacy `XDFPKG1\x00` / `vnd.exergynet.xdf+*` transition compatibility, and `extensions` / `external_commitments` preservation.

---

## 3. Normative Security Test Vectors (`VEC-01`–`VEC-11`)

| Vector | Artifact | Expected `valid` | Expected `verdict` | Control Tested |
|---|---|---|---|---|
| `VEC-01` | `vec_01_valid_clear.exdf` | `true` | `ORIGINAL_VERIFIED_NATIVE_EXDF` | Valid signed portable `.exdf` |
| `VEC-02` | `vec_02_valid_encrypted.exdf` | `true` | `ORIGINAL_VERIFIED_ENCRYPTED_EXDF` | Authorized offline X25519+AES-GCM decryption |
| `VEC-03` | `vec_03_valid_exdfref.exdfref` | `true` | `REFERENCED_MANIFEST_VERIFIED` | `.exdfref` signature check + offline `503` fail-closed |
| `VEC-04` | `vec_04_tampered_content.exdf` | `false` | `TAMPERED_ARTIFACT` | Content mutation inside signed container |
| `VEC-05` | `vec_05_unmanifested_entry.exdf` | `false` | `TAMPERED_ARTIFACT` | Unmanifested ZIP entry rejection |
| `VEC-06` | `vec_06_zip_slip.exdf` | `false` | `TAMPERED_ARTIFACT` | ZIP-slip `../` path traversal rejection |
| `VEC-07` | `vec_07_foreign_sccn.xdf` | `false` | `FOREIGN_XDF_CONFLICT` | Foreign SCCN `XDF:` binary collision rejection |
| `VEC-08` | `vec_08_foreign_xcap_diff.xdf` | `false` | `FOREIGN_XDF_CONFLICT` | Foreign RFC 5874 XML collision rejection |
| `VEC-09` | `vec_09_universal.pdf` | `true` | `UNIVERSAL_PDF_VERIFIED` | Universal PDF embedded `.exdf` + visual/text check |
| `VEC-10` | `vec_10_stripped_universal.docx` | `false` | `MODIFIED_EXTERNAL_DERIVATIVE` | Stripped native `.exdf` detection in DOCX |
| `VEC-11` | `vec_11_v2_non_inherited.exdf` | `true` | `ORIGINAL_VERIFIED_NATIVE_EXDF` | `v2` container (`v1` sigs report `INVALIDATED_BY_NEW_VERSION`) |

---

## 4. Independent Verification Command

```bash
exdf-validator verify samples_and_vectors/vectors/vec_01_valid_clear.exdf \
  --trusted-key-hex <AUTHORITY_ED25519_PUBLIC_HEX>
```
