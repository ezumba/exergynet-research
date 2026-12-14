# EXDF-002: Cryptographic Integrity

**Identifier:** `EXDF-002` (Proposed Standards Family Identifier; Subject to Registry Confirmation)  
**Version:** `1.0.0-rc1`  
**Steward:** `EDT INC`

---

## 1. Standard Cryptographic Primitives

EXDF-002 relies exclusively on standardized, publicly audited cryptographic primitives:
- **Content Hashing:** SHA-256 (FIPS 180-4), lowercase 64-character hexadecimal.
- **Digital Signatures:** PureEdDSA Ed25519 (`RFC 8032`) signing raw UTF-8 `JCS(obj)` canonical JSON bytes directly without pre-hashing (`suite: "ed25519-jcs-sha256-v1"`).
- **Authenticated Encryption:** Multi-recipient X25519 (`RFC 7748`, raw 32-byte public keys in `ephemeral_pub_hex`) key agreement + HKDF-SHA256 (`RFC 5869`, `info="exdf-cek-wrap-v1"`) + AES-256-GCM (`NIST SP 800-38D`, `suite: "x25519-hkdf-sha256-aes256gcm-v1"`).

---

## 2. Digest Computation and Verification

1. **`section_digest`:** `SHA-256(JCS({section_id, title, blocks, subsections, relationships}))` for each section (omitted optional `subsections` and `relationships` fields **MUST** default to `[]` during digest computation).
2. **`content_digest`:** `SHA-256(JCS({schema, format_version, doc_id, metadata, sections, citations, attachments, blobs}))`, where `metadata` comprises `{title, authors, language, keywords, classification}` (excluding `created_at` and `updated_at`).
3. **`layout_digest`:** `SHA-256(JCS(layout))`.
4. **`provenance_digest`:** `SHA-256(JCS(provenance))`.
5. **`version_digest`:** `SHA-256(JCS({doc_id, version_number, parent_version_digest, content_digest, layout_digest, provenance_digest}))`.

Verifiers **MUST** recompute all digests from `canonical/document.json` and fail closed (`DOCUMENT_DIGEST_TAMPERED`) on any mismatch.

---

## 3. Document Signatures and Version Non-Inheritance

1. Document signatures bind `(protocol="EXDF-SIG-V1", doc_id, version_number, content_digest, version_digest, rendered_pdf_sha256, original_artifact_sha256, signer_principal, signer_kind, consent_digest, signed_at)`.
2. **Strict Non-Inheritance (Normative):** Any edit to content, layout, or provenance **MUST** increment `version_number` and compute a new `version_digest`. Prior-version signatures retained in `signatures[]` **MUST** be classified `INVALIDATED_BY_NEW_VERSION` when `sig.payload.version_digest != doc.digests.version_digest`. Implementations **MUST NOT** represent prior signatures as valid for a revised version.
3. **Key Provenance Separation (Normative):** Verifiers **MUST** distinguish mathematical signature validity (`crypto_ok == true`) from trusted identity provenance (`TRUSTED_REGISTERED` vs `UNTRUSTED_UNKNOWN_KEY` vs `KEY_REVOKED` vs `KEY_EXPIRED` vs `KEY_PRINCIPAL_MISMATCH`). A valid signature from an unregistered key **MUST NOT** be reported as trusted.

---

## 4. Encrypted Portable Container (`EXDFENC1\x00`)

1. Encrypted portable `.exdf` files **MUST** begin with the 9-byte magic header `EXDFENC1\x00` (parsers **MAY** also accept 8-byte legacy magic `XDFPKG1\x00`), followed by a UTF-8 JCS JSON object conforming to `exdf-encrypted-envelope-v1.schema.json`.
2. A fresh 256-bit Content Encryption Key (CEK) and 96-bit GCM nonce **MUST** be generated per encryption operation.
3. For each recipient X25519 public key, an ephemeral X25519 keypair is generated (`ephemeral_pub_hex`, raw 32-byte key as 64 lowercase hex chars), and the wrapping key is derived via `HKDF-SHA256(ikm=ECDH(ephemeral_priv, recipient_pub), salt=ephemeral_pub_raw_32_bytes, info=b"exdf-cek-wrap-v1", length=32)`. The recommended `key_id` format is `<alg>:<first_16_hex_of_sha256(pub_raw)>` (e.g., `x25519:...`, `ed25519:...`); decryptors **SHOULD** attempt unwrap across eligible recipient entries rather than failing on `key_id` formatting variations alone.
4. Encrypted envelope fields `nonce_b64` (12 bytes), `ciphertext_b64` (`ciphertext || 16-byte GCM tag`), `wrap_nonce_b64` (12 bytes), and `wrapped_cek_b64` (`wrapped_cek || 16-byte GCM tag`) **MUST** use RFC 4648 URL-safe Base64 (`urlsafe_b64encode` with `=` padding). (Note: `native_exdf_base64` in `EXDF_UNIVERSAL_JSON_V1` uses standard Base64.)
5. The `aad` object (binding `doc_id`, `version_number`, `version_digest`, `content_digest`, `classification`, `offline_recoverable`, and `offline_revocation_disclosure`) **MUST** be serialized as `JCS(envelope.aad)` UTF-8 bytes and authenticated as Additional Authenticated Data in both CEK wrapping and payload encryption. When `outer_signature` is present, it signs `JCS(envelope.aad)` UTF-8 bytes directly.
6. Wrong recipient keys, missing keys, or modified AAD/ciphertext **MUST** fail closed (`DECRYPTION_UNAUTHORIZED` / `TAMPERED_ARTIFACT`).
7. **Mandatory Offline Revocation Disclosure:** Every encrypted portable `.exdf` **MUST** carry an explicit notice that already-delivered, decryptable portable files cannot be remotely revoked once the recipient possesses the decryption key or decrypted plaintext.

---

## 5. Confidentiality and Plaintext Conversion Boundary

Documents marked `classification: "CONFIDENTIAL"` or `"RESTRICTED"`, or `processing_mode: "sovereign"`, **MUST NOT** be silently converted into unencrypted plaintext exports (`.pdf`, `.docx`, `.md`, `.json`) without explicit authenticated authorization (`PLAINTEXT_DISCLOSURE_AUTHORIZATION_REQUIRED`).
