# EXDF-001: Core Document Specification

**Identifier:** `EXDF-001` (Proposed Standards Family Identifier; Subject to Registry Confirmation)  
**Version:** `1.0.0-rc1`  
**Schema:** `exdf.document.v1`  
**Steward:** `EDT INC`  
**Normative Keywords:** `MUST`, `MUST NOT`, `REQUIRED`, `SHALL`, `SHOULD`, `MAY` per RFC 2119.

---

## 1. File Identification, Extensions, and Media Types

### 1.1 Primary Extensions and Media Types

| Artifact Class | Extension | Proposed IANA Media Type | Legacy Transition Alias | Container Format | Offline Recoverable |
|---|---|---|---|---|---|
| **EXDF Portable Document (Clear)** | `.exdf` | `application/vnd.exdf+zip` | `application/vnd.exergynet.xdf+zip` | ZIP (`PK\x03\x04`) | **Yes** (when `dependency_closure == "COMPLETE"`) |
| **EXDF Portable Document (Encrypted)** | `.exdf` | `application/vnd.exdf+enc` | `application/vnd.exergynet.xdf+enc` | `EXDFENC1\x00` + Canonical JSON (`XDFPKG1\x00` legacy) | **Yes** (with authorized X25519 key) |
| **EXDF Canonical JSON** | `.json` | `application/vnd.exdf+json` | `application/vnd.exergynet.xdf+json` | UTF-8 RFC 8785 JCS JSON | Content-only (external blobs not bundled) |
| **EXDF Referenced Manifest** | `.exdfref` | `application/vnd.exdfref+json` | `application/vnd.exergynet.xdfref+json` | UTF-8 Signed JSON | **No** (`offline_recoverable: false` always) |

### 1.2 Legacy `.xdf` Collision Resolution (Normative)

Prior external ecosystems assign `.xdf` to incompatible formats:
- **RFC 5874:** `application/xcap-diff+xml` (`<xcap-diff` / `urn:ietf:params:xml:ns:xcap-diff`)
- **SCCN / EEG Biosignal:** Binary `XDF:` / `XDF\x00` streams
- **NASA Goddard XML:** `<XDF` / `<xdf` Extensible Data Format

Accordingly:
1. Conformant producers **MUST** emit `.exdf` (portable) or `.exdfref` (referenced) and **MUST NOT** emit `.xdf` as a primary extension.
2. Conformant parsers accepting legacy `.xdf` inputs **MUST** perform magic-byte sniffing prior to parsing and **MUST** fail closed (`FOREIGN_XDF_CONFLICT` / HTTP `415`) upon detecting `XDF:`, `XDF\x00`, `<xcap-diff`, or `<XDF`.

---

## 2. Deterministic Canonical Serialization (RFC 8785 / JCS)

All JSON objects participating in cryptographic digest computation or signature verification **MUST** be serialized as UTF-8 without BOM using deterministic JSON Canonicalization Scheme (JCS, RFC 8785):
- Object keys **MUST** be sorted lexicographically by UTF-16 code units at every nesting depth.
- Minimal separators `(",", ":")` **MUST** be used with zero insignificant whitespace.
- Non-finite floats (`NaN`, `Infinity`, `-Infinity`) **MUST** be rejected fail-closed.
- `-0.0` **MUST** normalize to `0`, and integral floats within IEEE-754 safe integer bounds (`|x| < 2^53`) **MUST** serialize as integers.
- Maximum canonical JSON payload size **MUST** default to `32 MiB` (`33,554,432` bytes).

---

## 3. Canonical Document Data Model (`exdf.document.v1`)

A conformant EXDF document **MUST** validate against `exdf-document-v1.schema.json` and contain the following top-level planes:

1. **`identity` (REQUIRED):** `doc_id`, `version_number` (integer `>= 1`), `parent_version_digest` (`null` for `v1`, 64-hex SHA-256 for `vN > 1`), `organization_id`, `owner_principal`.
2. **`metadata` (REQUIRED):** `title`, `authors[]`, `language` (BCP 47), `keywords[]`, `classification` (`PUBLIC | INTERNAL | CONFIDENTIAL | RESTRICTED`), `created_at`, `updated_at`.
3. **`structure` (REQUIRED):** Hierarchical `sections[]` (max depth `12`, max total blocks `10,000`) and optional `relationships[]`. Each section carries `section_id`, `title`, `blocks[]`, optional `subsections[]`, and `section_digest`.
4. **`content` (REQUIRED):** `citations[]`, `attachments[]`, and content-addressed `blobs` keyed by lowercase 64-hex SHA-256.
5. **`annotations` (REQUIRED):** `comments[]`.
6. **`layout` (REQUIRED):** Declarative presentation hints (`page_size`, `margins_in`, `typography`). Layout **MAY** be omitted by headless processors when computing `content_digest`.
7. **`policy` (REQUIRED):** `policy_epoch`, `classification`, `processing_mode` (`personal | enterprise | sovereign`), `approved_providers[]`, `allow_external_ai` (boolean), `allowed_principals[]`, `revoked_principals[]`, `retention_days`.
8. **`provenance` (REQUIRED):** `created_by`, `created_at`, optional `source_import` (`original_sha256`, `source_format`, `fidelity_report`), and monotonic `events[]`.
9. **`version_history` (REQUIRED):** Monotonic revision ledger preserving `version_number`, `version_digest`, `content_digest`, `parent_version_digest`.
10. **`signatures` (REQUIRED):** Array of version-bound cryptographic signatures (may be empty `[]`).
11. **`digests` (REQUIRED):** `content_digest`, `layout_digest`, `provenance_digest`, `version_digest`, `section_digests{}`, and optional opaque `external_commitments{}`.
12. **`extensions` (OPTIONAL):** Non-normative extension object ignored by standard interoperability validators.

### 3.1 Supported Canonical Block Types (10 Mandatory Types)

| Block Type | Required Fields | Optional Fields |
|---|---|---|
| `paragraph`, `blockquote` | `block_id`, `type`, `text` | `runs` |
| `heading` | `block_id`, `type`, `level` (1–6), `text` | `runs` |
| `table` | `block_id`, `type`, `headers[]`, `rows[][]` | `caption` |
| `image` | `block_id`, `type`, `blob_sha256`, `mime_type`, `alt` | `caption`, `width_px`, `height_px` |
| `math` | `block_id`, `type`, `latex`, `display` | `mathml`, `omml` |
| `code_block` | `block_id`, `type`, `language`, `code` | — |
| `list` | `block_id`, `type`, `ordered`, `items[]` | — |
| `hr` | `block_id`, `type` | — |
| `signature_field` | `block_id`, `type`, `field_id`, `field_type` (`signature\|initials\|date\|name\|text\|stamp\|checkbox`), `recipient_role`, `required` | `label`, `width_pct`, `height_pct` |

---

## 4. Portable Container Layout (`.exdf`)

A clear portable `.exdf` file **MUST** be a standard ZIP container containing:
```
document.exdf (ZIP)
├── META-INF/exdf-manifest.json     # REQUIRED: Per-entry SHA-256 + optional package_signature
├── canonical/document.json         # REQUIRED: RFC 8785 JCS exdf.document.v1 payload
├── blobs/<sha256>                  # Embedded content-addressed images & attachments
├── renders/<sha256>.pdf            # OPTIONAL: Exact rendered PDF snapshot
└── originals/<sha256>.bin          # OPTIONAL: Preserved original imported source artifact
```

Parsers **MUST** enforce:
- Zero path traversal (`..`, leading `/`, or `\` rejected fail-closed as `ZIP_SLIP_DETECTED`).
- Entry count cap (`<= 512`), uncompressed cap (`<= 64 MiB`), and compression ratio cap (`<= 100:1`).
- **Strict manifest completeness:** Every ZIP entry other than `META-INF/exdf-manifest.json` **MUST** appear in `manifest.entries` with an exact SHA-256 match. Unmanifested entries **MUST** fail closed (`UNMANIFESTED_ZIP_ENTRY`).
- **Dependency closure:** When `dependency_closure == "COMPLETE"`, every blob SHA-256 referenced by `image` blocks, `attachments`, or `blobs` **MUST** exist under `blobs/<sha256>`.
