# EXDF-003: Cognitive Interoperability

**Identifier:** `EXDF-003` (Proposed Standards Family Identifier; Subject to Registry Confirmation)  
**Version:** `1.0.0-rc1`  
**Steward:** `EDT INC`  
**Scope:** Interface-Only Standard Contract (Implementation-Neutral)

---

## 1. Design Principle: Standardized Interfaces, Not Mandated Engines

EXDF-003 specifies **what** information compatible AI and document systems exchange—structural section addressing, citation grounding, confidentiality policy enforcement, authority-vs-interpretation separation, and Universal AI-compatible wrappers—without prescribing any specific retrieval algorithm, vector/lexical index, or inference runtime.

---

## 2. Section-Addressed Retrieval & Grounding Contract

1. Compatible retrieval systems **SHOULD** index documents at `section_id` granularity, associating retrieved excerpts with `(doc_id, version_digest, section_id, section_digest)`.
2. Responses generated from EXDF documents **MUST** distinguish:
   - **`authority_state`:** Whether the underlying document version carries valid cryptographic signatures (`SIGNED_AUTHORITATIVE` vs `UNSIGNED_INFORMATIONAL`).
   - **`ai_interpretation`:** Any AI-generated summary, extraction, or answer derived from document sections. AI outputs **MUST NOT** inherit document signature authority or trigger privileged actions without independent authorization.
3. Context extraction pipelines **SHOULD** apply bounded prompt-injection neutralization and surface detection metadata flags (`prompt_injection_flagged: boolean`) to consuming orchestrators.

---

## 3. Confidentiality & External AI Provider Enforcement

Before transmitting any EXDF content to an AI provider, compliant implementations **MUST** evaluate `policy`:
- `classification == "RESTRICTED"` or `processing_mode == "sovereign"` or `allow_external_ai == false`: **MUST** block transmission to external third-party AI APIs (`RESTRICTED_EXTERNAL_BLOCKED` / `SOVEREIGN_EXTERNAL_BLOCKED`).
- `provider_id` not in `policy.approved_providers`: **MUST** fail closed (`PROVIDER_NOT_APPROVED`).
- `principal` in `policy.revoked_principals` or outside `policy.allowed_principals`: **MUST** fail closed (`ACCESS_REVOKED` / `UNAUTHORIZED_PRINCIPAL`).
- `organization_id` mismatch: **MUST** fail closed (`CROSS_ORG_ACCESS_DENIED`).

---

## 4. Universal Compatibility Wrappers (Third-Party Ecosystem Bridge)

Because third-party platforms (legacy viewers, office suites, and web AI uploaders) often filter out `.exdf` extensions, EXDF-003 defines four **standards-compliant** wrappers that preserve recoverable provenance without renaming `.exdf` files:

| Profile | Format | Embedded Native EXDF | Tamper / Derivative Detection |
|---|---|---|---|
| `EXDF_STANDARD_PDF_V1` | Standard PDF | No (clean shareable export) | N/A |
| `EXDF_UNIVERSAL_PDF_V1` | ISO 32000-1 PDF | `/EmbeddedFiles` (`exergy_native.exdf`) + `/EXDF-Provenance-Json` | Detects text edits (`\s+ -> " "` normalized), visual stream edits (`visual_stream_sha256` over per-page `{page, mediabox, rotate, contents_sha256}`), and stripped attachments (`MODIFIED_EXTERNAL_DERIVATIVE`) |
| `EXDF_STANDARD_DOCX_V1` | Standard DOCX | No (clean shareable export) | N/A |
| `EXDF_UNIVERSAL_DOCX_V1` | OOXML `.docx` | OPC `customXml/exdf_provenance.json` + `exdf/exergy_native.exdf` (rel type `http://schemas.exergynet.org/officeDocument/2026/relationships/exdfProvenance`) | Detects text edits (`\s+ -> " "` normalized), OOXML edits (`ooxml_visual_sha256` over `{document_xml_sha256, styles_xml_sha256, core_xml_sha256, media}`), and stripped native package |
| `EXDF_AI_COMPATIBLE_MD_V1` | Markdown + YAML | Signed YAML frontmatter (`compat_profile`, `doc_id`, `version_number`, `version_digest`, `content_digest`, `native_exdf_sha256`, `canonical_text_sha256`, `provenance_signature` signing `JCS` of the frontmatter map excluding `provenance_signature`) | Detects Markdown body modification (`SHA-256` of UTF-8 body following `^---\n(.*?)\n---\n\n?(.*)$`) |
| `EXDF_UNIVERSAL_JSON_V1` | RFC 8259 JSON | `canonical_document`, `ai_readable_text`, `native_exdf_base64` (standard Base64), signed `provenance` | Detects text/payload modification and recovers full `.exdf` |

*(Optional: Third-party platforms MAY implement deterministic index/reuse optimizations internally provided version, section-digest, and policy-epoch invalidation invariants hold.)*
