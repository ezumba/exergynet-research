# IANA Media Type Registration Drafts (RFC 6838 — Staged Only, Not Submitted)

**Status:** `STAGED_DRAFT_SUBJECT_TO_TRUSTEE_AND_LEGAL_AUTHORIZATION`  
**Contact / Change Controller:** `EDT INC` (`ai@exergynet.org`)

---

## 1. `application/vnd.exdf+zip`

- **Type name:** `application`
- **Subtype name:** `vnd.exdf+zip`
- **Required parameters:** N/A
- **Optional parameters:** `version` (e.g., `1.0`)
- **Encoding considerations:** Binary (ZIP container per PKWARE APPNOTE + EXDF-001)
- **Security considerations:** Container parsers MUST enforce ZIP-slip path rejection, uncompressed size caps, compression ratio caps, and strict manifest entry completeness per EXDF-001 Section 4 and EXDF-002.
- **Interoperability considerations:** Replaces ambiguous `.xdf` usage (RFC 5874 `<xcap-diff>`, SCCN `XDF:`, NASA `<XDF>`). Transition alias: `application/vnd.exergynet.xdf+zip`.
- **Published specification:** `EXDF-001 Core Document Specification v1.0-RC1`
- **File extension(s):** `.exdf`
- **Magic number(s):** `50 4B 03 04` (`PK\x03\x04`) containing `META-INF/exdf-manifest.json`

## 2. `application/vnd.exdf+enc`

- **Type name:** `application`
- **Subtype name:** `vnd.exdf+enc`
- **Encoding considerations:** Binary header (`EXDFENC1\x00`, 8 bytes) followed by UTF-8 JSON envelope
- **Security considerations:** X25519 + HKDF-SHA256 + AES-256-GCM authenticated encryption; offline-recoverable by authorized key holders with explicit offline revocation limitation disclosure per EXDF-002. Transition alias: `application/vnd.exergynet.xdf+enc`.
- **File extension(s):** `.exdf`
- **Magic number(s):** `45 58 44 46 45 4E 43 31 00` (`EXDFENC1\x00`; legacy `58 44 46 50 4B 47 31 00` `XDFPKG1\x00`)

## 3. `application/vnd.exdfref+json`

- **Type name:** `application`
- **Subtype name:** `vnd.exdfref+json`
- **Encoding considerations:** UTF-8 JSON (RFC 8259)
- **Security considerations:** Contains signed network retrieval pointers (`offline_recoverable: false`); parsers MUST verify retrieved content digests against `version_digest` and `content_digest` per EXDF-004. Transition alias: `application/vnd.exergynet.xdfref+json`.
- **File extension(s):** `.exdfref`

## 4. `application/vnd.exdf+json`

- **Type name:** `application`
- **Subtype name:** `vnd.exdf+json`
- **Encoding considerations:** UTF-8 RFC 8785 JCS JSON
- **Published specification:** `EXDF-001 Core Document Specification v1.0-RC1`
- **File extension(s):** `.json`
