# EXDF-004: Referenced Documents

**Identifier:** `EXDF-004` (Proposed Standards Family Identifier; Subject to Registry Confirmation)  
**Version:** `1.0.0-rc1`  
**Media Type:** `application/vnd.exdfref+json`  
**Extension:** `.exdfref`  
**Steward:** `EDT INC`

---

## 1. Purpose and Truthfulness Invariant

`.exdfref` enables connected workspaces to exchange lightweight (`~1–2 KB`) cryptographically signed document references without duplicating multi-megabyte payloads over email or messaging channels.

**Mandatory Truthfulness Invariant:**
1. Every `.exdfref` manifest **MUST** set `"offline_recoverable": false` and `"required_network": true`.
2. A `.exdfref` manifest **MUST NEVER** claim offline availability or lossless compression; it is a network-dependent pointer, not a compressed document archive.

---

## 2. Manifest Structure (`exdfref-manifest-v1.schema.json`)

A conformant `.exdfref` file is a UTF-8 JSON object containing:
- `package_profile`: `"EXDF_REFERENCED_V1"`
- `standard_version`: `"1.0.0-rc1"`
- `media_type`: `"application/vnd.exdfref+json"`
- `doc_id`, `version_number`, `version_digest`, `content_digest`
- `offline_recoverable`: `false`
- `required_network`: `true`
- `storage_dependencies`:
  - `retrieval_endpoints`: Non-empty list of HTTPS URIs where the referenced EXDF object may be requested
  - `required_blobs`: Sorted list of required SHA-256 blob hashes
  - `disclosure`: Explicit human-readable statement that body bytes are absent and require authenticated retrieval
- Optional `policy_summary` (`classification`, `policy_epoch`)
- Optional `manifest_signature` (`ed25519-jcs-sha256-v1`)

---

## 3. Resolution and Fail-Closed Verification

When resolving a `.exdfref` manifest:
1. **Signature & Schema Check:** Validate against `exdfref-manifest-v1.schema.json` and verify `manifest_signature` (and trust registry if configured).
2. **Offline Fail-Closed:** If no authenticated network fetcher or repository endpoint is reachable, resolution **MUST** fail closed with `OFFLINE_RECOVERY_UNAVAILABLE` (HTTP `503`).
3. **Post-Retrieval Integrity Check:** Upon fetching the canonical EXDF document from an authorized endpoint, the client **MUST** recompute `version_digest` and `content_digest` per EXDF-002 and reject (`REMOTE_DIGEST_MISMATCH`) if either differs from the signed `.exdfref` manifest.
