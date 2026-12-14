"""EXDF-001 / EXDF-002 / EXDF-004 Portable Container (.exdf) and Referenced Manifest (.exdfref)."""

from __future__ import annotations

import io
import json
import zipfile
from typing import Any, Callable

from .canonical import canonical_json_bytes, sha256_hex
from .crypto import (
    SIG_SUITE_V1,
    ExdfCryptoError,
    TrustRegistry,
    decrypt_envelope,
    ed25519_sign_json,
    ed25519_verify_json,
    encrypt_envelope,
)
from .document import EXDF_FORMAT_VERSION, ExdfDocument, ExdfError, verify_document_digests

EXDF_ENC_MAGIC = b"EXDFENC1\x00"
LEGACY_ENC_MAGIC = b"XDFPKG1\x00"
MAX_ZIP_ENTRIES = 512
MAX_UNCOMPRESSED_BYTES = 64 * 1024 * 1024
MAX_ENCRYPTED_ENVELOPE_BYTES = 80 * 1024 * 1024
MAX_ZIP_COMPRESSION_RATIO = 100

OFFLINE_REVOCATION_DISCLOSURE = (
    "OFFLINE_REVOCATION_LIMITATION: Previously delivered, decryptable portable .exdf packages "
    "cannot be remotely revoked once the recipient possesses the decryption key or decrypted bytes."
)

MEDIA_TYPES = {
    "canonical_json": "application/vnd.exdf+json",
    "portable_zip": "application/vnd.exdf+zip",
    "portable_encrypted": "application/vnd.exdf+enc",
    "root_referenced": "application/vnd.exdfref+json",
}


def detect_foreign_xdf_conflict(raw_bytes: bytes) -> str | None:
    head = raw_bytes[:512].lstrip()
    if head.startswith(b"XDF:") or head.startswith(b"XDF\x00"):
        return "FOREIGN_XDF_SCCN_BIOSIGNAL"
    if head.startswith(b"<") and (b"xcap-diff" in head or b"urn:ietf:params:xml:ns:xcap-diff" in head):
        return "FOREIGN_XDF_RFC5874_XCAP_DIFF"
    if head.startswith(b"<") and (b"<XDF" in head or b"<xdf" in head):
        return "FOREIGN_XDF_NASA_XML"
    return None


def _collect_referenced_blob_hashes(doc: ExdfDocument) -> set[str]:
    refs: set[str] = set(doc.data.get("content", {}).get("blobs", {}).keys())
    for att in doc.data.get("content", {}).get("attachments", []):
        if att.get("sha256"):
            refs.add(str(att["sha256"]))

    def _walk(secs: list[dict[str, Any]]) -> None:
        for s in secs:
            for b in s.get("blocks", []):
                if b.get("type") == "image" and b.get("blob_sha256"):
                    refs.add(str(b["blob_sha256"]))
            if s.get("subsections"):
                _walk(s["subsections"])

    _walk(doc.data.get("structure", {}).get("sections", []))
    return {r for r in refs if r}


def _build_portable_zip_bytes(
    doc: ExdfDocument,
    *,
    blobs_bytes: dict[str, bytes] | None = None,
    rendered_pdf_bytes: bytes | None = None,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
    allow_partial_closure: bool = False,
) -> bytes:
    blobs_bytes = blobs_bytes or {}
    needed_blobs = _collect_referenced_blob_hashes(doc)
    missing_blobs = sorted(h for h in needed_blobs if h not in blobs_bytes)
    if missing_blobs and not allow_partial_closure:
        raise ExdfError("INCOMPLETE_DEPENDENCY_CLOSURE", f"Missing referenced blobs: {missing_blobs}", 400)

    canonical_bytes = doc.to_canonical_bytes()
    manifest_entries: dict[str, dict[str, Any]] = {
        "canonical/document.json": {"sha256": sha256_hex(canonical_bytes), "size_bytes": len(canonical_bytes)}
    }

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("canonical/document.json", canonical_bytes)
        for bhash, bdata in sorted(blobs_bytes.items()):
            actual = sha256_hex(bdata)
            if actual != bhash:
                raise ExdfError("BLOB_HASH_MISMATCH", f"Blob {bhash} does not match SHA-256 {actual}")
            arc = f"blobs/{bhash}"
            zf.writestr(arc, bdata)
            manifest_entries[arc] = {"sha256": actual, "size_bytes": len(bdata)}

        if rendered_pdf_bytes is not None:
            rhash = sha256_hex(rendered_pdf_bytes)
            arc = f"renders/{rhash}.pdf"
            zf.writestr(arc, rendered_pdf_bytes)
            manifest_entries[arc] = {"sha256": rhash, "size_bytes": len(rendered_pdf_bytes)}

        manifest_core = {
            "package_profile": "EXDF_PORTABLE_V1",
            "standard_version": EXDF_FORMAT_VERSION,
            "media_type": MEDIA_TYPES["portable_zip"],
            "doc_id": doc.doc_id,
            "version_number": doc.version_number,
            "version_digest": doc.version_digest,
            "content_digest": doc.content_digest,
            "dependency_closure": "COMPLETE" if not missing_blobs else "PARTIAL_MISSING_BLOBS",
            "missing_blobs": missing_blobs,
            "offline_recoverable": not bool(missing_blobs),
            "offline_revocation_disclosure": OFFLINE_REVOCATION_DISCLOSURE,
            "entries": manifest_entries,
        }
        manifest_obj: dict[str, Any] = dict(manifest_core)
        if authority_private_hex and authority_public_hex:
            manifest_obj["package_signature"] = {
                "suite": SIG_SUITE_V1,
                "public_hex": authority_public_hex,
                "signature_hex": ed25519_sign_json(authority_private_hex, manifest_core),
            }
        zf.writestr("META-INF/exdf-manifest.json", canonical_json_bytes(manifest_obj))
    return buf.getvalue()


def pack_portable(
    doc: ExdfDocument,
    *,
    blobs_bytes: dict[str, bytes] | None = None,
    rendered_pdf_bytes: bytes | None = None,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
    encrypt_recipients: list[dict[str, str]] | None = None,
    allow_partial_closure: bool = False,
) -> bytes:
    zip_bytes = _build_portable_zip_bytes(
        doc,
        blobs_bytes=blobs_bytes,
        rendered_pdf_bytes=rendered_pdf_bytes,
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
        allow_partial_closure=allow_partial_closure,
    )
    if not encrypt_recipients:
        return zip_bytes

    aad_obj = {
        "package_profile": "EXDF_PORTABLE_ENCRYPTED_V1",
        "media_type": MEDIA_TYPES["portable_encrypted"],
        "doc_id": doc.doc_id,
        "version_number": doc.version_number,
        "version_digest": doc.version_digest,
        "content_digest": doc.content_digest,
        "classification": doc.data["policy"]["classification"],
        "offline_recoverable": True,
        "offline_revocation_disclosure": OFFLINE_REVOCATION_DISCLOSURE,
    }
    env = encrypt_envelope(zip_bytes, encrypt_recipients, aad_obj=aad_obj)
    if authority_private_hex and authority_public_hex:
        env["outer_signature"] = {
            "suite": SIG_SUITE_V1,
            "public_hex": authority_public_hex,
            "signature_hex": ed25519_sign_json(authority_private_hex, aad_obj),
        }
    return EXDF_ENC_MAGIC + canonical_json_bytes(env)


def _safe_extract_zip(zip_bytes: bytes) -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    total_size = 0
    with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as zf:
        infos = zf.infolist()
        if len(infos) > MAX_ZIP_ENTRIES:
            raise ExdfError("ZIP_TOO_MANY_ENTRIES", "Portable EXDF exceeds entry limit", 400)
        for info in infos:
            name = info.filename
            if name.startswith("/") or "\\" in name or ".." in name.split("/"):
                raise ExdfError("ZIP_SLIP_DETECTED", f"Unsafe ZIP path: {name}", 400)
            if info.file_size > MAX_UNCOMPRESSED_BYTES:
                raise ExdfError("ZIP_BOMB_DETECTED", f"Entry {name} exceeds uncompressed cap", 400)
            if info.compress_size > 0 and (info.file_size / info.compress_size) > MAX_ZIP_COMPRESSION_RATIO:
                raise ExdfError("ZIP_BOMB_RATIO_EXCEEDED", f"Suspicious compression ratio on {name}", 400)
            with zf.open(info, "r") as member:
                chunks: list[bytes] = []
                entry_len = 0
                while True:
                    chunk = member.read(65536)
                    if not chunk:
                        break
                    entry_len += len(chunk)
                    total_size += len(chunk)
                    if entry_len > MAX_UNCOMPRESSED_BYTES or total_size > MAX_UNCOMPRESSED_BYTES:
                        raise ExdfError("ZIP_BOMB_DETECTED", f"Decompressed size exceeds {MAX_UNCOMPRESSED_BYTES} bytes", 400)
                    chunks.append(chunk)
                out[name] = b"".join(chunks)
    return out


def unpack_portable(
    package_bytes: bytes,
    *,
    recipient_private_hex: str | None = None,
    expected_principal: str | None = None,
    require_package_signature: bool = False,
    trust_registry: TrustRegistry | None = None,
    require_trusted_authority: bool = False,
) -> dict[str, Any]:
    conflict = detect_foreign_xdf_conflict(package_bytes)
    if conflict:
        raise ExdfError(conflict, f"Rejected foreign .xdf payload ({conflict})", 415)

    was_encrypted = False
    magic_len = 0
    if package_bytes.startswith(EXDF_ENC_MAGIC):
        magic_len = len(EXDF_ENC_MAGIC)
    elif package_bytes.startswith(LEGACY_ENC_MAGIC):
        magic_len = len(LEGACY_ENC_MAGIC)

    if magic_len > 0:
        was_encrypted = True
        if len(package_bytes) > MAX_ENCRYPTED_ENVELOPE_BYTES:
            raise ExdfError("ENCRYPTED_EXDF_TOO_LARGE", "Encrypted EXDF exceeds size cap", 413)
        if not recipient_private_hex:
            raise ExdfError("DECRYPTION_KEY_REQUIRED", "Encrypted EXDF requires recipient X25519 private key", 401)
        try:
            enc_env = json.loads(package_bytes[magic_len:].decode("utf-8"))
        except Exception as exc:
            raise ExdfError("CORRUPT_ENCRYPTED_EXDF", f"Invalid encrypted EXDF header: {exc}", 400) from exc
        if "outer_signature" in enc_env:
            osig = enc_env["outer_signature"]
            if not ed25519_verify_json(osig["public_hex"], enc_env["aad"], osig["signature_hex"]):
                raise ExdfError("OUTER_SIGNATURE_INVALID", "Encrypted EXDF outer signature invalid", 400)
        try:
            zip_bytes = decrypt_envelope(enc_env, private_hex=recipient_private_hex, expected_principal=expected_principal)
        except ExdfCryptoError as exc:
            raise ExdfError("DECRYPTION_UNAUTHORIZED", str(exc), 403) from exc
    else:
        zip_bytes = package_bytes

    entries = _safe_extract_zip(zip_bytes)
    manifest_path = "META-INF/exdf-manifest.json" if "META-INF/exdf-manifest.json" in entries else None
    if not manifest_path or "canonical/document.json" not in entries:
        raise ExdfError("INVALID_EXDF_CONTAINER", "Missing META-INF/exdf-manifest.json or canonical/document.json", 400)

    manifest = json.loads(entries[manifest_path].decode("utf-8"))
    authority_provenance = "NO_PACKAGE_SIGNATURE"
    if "package_signature" in manifest:
        psig = manifest["package_signature"]
        core = {k: v for k, v in manifest.items() if k != "package_signature"}
        if not ed25519_verify_json(psig["public_hex"], core, psig["signature_hex"]):
            raise ExdfError("MANIFEST_SIGNATURE_INVALID", "Portable EXDF manifest signature invalid", 400)
        if trust_registry is not None:
            pev = trust_registry.evaluate_key(psig["public_hex"])
            authority_provenance = pev["provenance_status"]
            if require_trusted_authority and not pev["trusted"]:
                raise ExdfError("UNTRUSTED_PACKAGE_AUTHORITY", f"Package signer untrusted: {authority_provenance}", 403)
        else:
            authority_provenance = "MATH_VERIFIED_NO_REGISTRY"
            if require_trusted_authority:
                raise ExdfError("TRUST_REGISTRY_REQUIRED", "TrustRegistry required for authority check", 403)
    elif require_package_signature or require_trusted_authority:
        raise ExdfError("MANIFEST_SIGNATURE_MISSING", "Portable EXDF manifest signature required", 400)

    manifest_entries = manifest.get("entries") or {}
    allowed = set(manifest_entries.keys()) | {manifest_path}
    extra = sorted(set(entries.keys()) - allowed)
    if extra:
        raise ExdfError("UNMANIFESTED_ZIP_ENTRY", f"Unmanifested ZIP entries rejected: {extra}", 400)

    for arc, meta in manifest_entries.items():
        if arc not in entries:
            raise ExdfError("MISSING_CONTAINER_ENTRY", f"Manifest references missing entry: {arc}", 400)
        actual_sha = sha256_hex(entries[arc])
        if actual_sha != meta.get("sha256"):
            raise ExdfError("ENTRY_TAMPERED", f"Entry {arc} hash mismatch ({actual_sha} != {meta.get('sha256')})", 400)

    doc_dict = json.loads(entries["canonical/document.json"].decode("utf-8"))
    doc = ExdfDocument(data=doc_dict)
    dcheck = verify_document_digests(doc)
    if not dcheck["valid"]:
        raise ExdfError("DOCUMENT_DIGEST_MISMATCH", f"Canonical digest mismatch: {dcheck['mismatches']}", 400)

    if doc.version_digest != manifest.get("version_digest") or doc.content_digest != manifest.get("content_digest"):
        raise ExdfError("MANIFEST_DIGEST_MISMATCH", "Manifest digests disagree with canonical document", 400)

    blobs = {k.split("/", 1)[1]: v for k, v in entries.items() if k.startswith("blobs/")}
    needed = _collect_referenced_blob_hashes(doc)
    missing = sorted(h for h in needed if h not in blobs)
    if missing and manifest.get("dependency_closure") == "COMPLETE":
        raise ExdfError("MISSING_REFERENCED_BLOBS", f"Complete container missing blobs: {missing}", 400)

    if expected_principal and expected_principal in set(doc.data.get("policy", {}).get("revoked_principals") or []):
        raise ExdfError("LOCAL_MANIFEST_REVOKED", f"Principal {expected_principal} is revoked in package policy", 403)

    return {
        "document": doc,
        "manifest": manifest,
        "was_encrypted": was_encrypted,
        "offline_recoverable": not bool(missing),
        "offline_revocation_disclosure": OFFLINE_REVOCATION_DISCLOSURE,
        "authority_provenance": authority_provenance,
        "dependency_closure": "COMPLETE" if not missing else "PARTIAL_MISSING_BLOBS",
        "blobs": blobs,
    }


def pack_referenced(
    doc: ExdfDocument,
    *,
    retrieval_endpoints: list[str] | None = None,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
) -> dict[str, Any]:
    manifest_core = {
        "package_profile": "EXDF_REFERENCED_V1",
        "standard_version": EXDF_FORMAT_VERSION,
        "media_type": MEDIA_TYPES["root_referenced"],
        "doc_id": doc.doc_id,
        "version_number": doc.version_number,
        "version_digest": doc.version_digest,
        "content_digest": doc.content_digest,
        "offline_recoverable": False,
        "required_network": True,
        "storage_dependencies": {
            "retrieval_endpoints": list(retrieval_endpoints or ["https://documents.example.org/exdf/objects"]),
            "required_blobs": sorted(doc.data["content"].get("blobs", {}).keys()),
            "disclosure": (
                "Root-referenced .exdfref does NOT contain document body bytes. Retrieval requires "
                "authenticated network access to an authorized repository endpoint."
            ),
        },
        "policy_summary": {
            "classification": doc.data["policy"]["classification"],
            "policy_epoch": doc.data["policy"]["policy_epoch"],
        },
    }
    out = dict(manifest_core)
    if authority_private_hex and authority_public_hex:
        out["manifest_signature"] = {
            "suite": SIG_SUITE_V1,
            "public_hex": authority_public_hex,
            "signature_hex": ed25519_sign_json(authority_private_hex, manifest_core),
        }
    return out


def verify_referenced(
    manifest: dict[str, Any],
    *,
    remote_fetcher: Callable[[str], dict[str, Any] | None] | None = None,
    trust_registry: TrustRegistry | None = None,
    require_trusted_authority: bool = False,
) -> dict[str, Any]:
    if manifest.get("package_profile") != "EXDF_REFERENCED_V1":
        raise ExdfError("INVALID_EXDFREF_MANIFEST", "Not an EXDF_REFERENCED_V1 manifest")
    if manifest.get("offline_recoverable") is not False or manifest.get("required_network") is not True:
        raise ExdfError("INVALID_EXDFREF_FLAGS", ".exdfref MUST declare offline_recoverable=false and required_network=true")

    authority_provenance = "NO_MANIFEST_SIGNATURE"
    if "manifest_signature" in manifest:
        msig = manifest["manifest_signature"]
        core = {k: v for k, v in manifest.items() if k != "manifest_signature"}
        if not ed25519_verify_json(msig["public_hex"], core, msig["signature_hex"]):
            raise ExdfError("MANIFEST_SIGNATURE_INVALID", "Referenced manifest signature invalid", 400)
        if trust_registry is not None:
            pev = trust_registry.evaluate_key(msig["public_hex"])
            authority_provenance = pev["provenance_status"]
            if require_trusted_authority and not pev["trusted"]:
                raise ExdfError("UNTRUSTED_MANIFEST_AUTHORITY", f"Manifest signer untrusted: {authority_provenance}", 403)
        else:
            authority_provenance = "MATH_VERIFIED_NO_REGISTRY"
    elif require_trusted_authority:
        raise ExdfError("MANIFEST_SIGNATURE_MISSING", "Manifest signature required", 400)

    if remote_fetcher is None:
        raise ExdfError(
            "OFFLINE_RECOVERY_UNAVAILABLE",
            "Root-referenced .exdfref is not offline-portable; authenticated network retrieval is required.",
            503,
        )

    fetched = remote_fetcher(manifest["version_digest"])
    if not fetched:
        raise ExdfError("REMOTE_OBJECT_NOT_FOUND", "Referenced EXDF object not found at endpoint", 404)

    doc = ExdfDocument(data=fetched)
    dcheck = verify_document_digests(doc)
    if not dcheck["valid"] or doc.version_digest != manifest["version_digest"] or doc.content_digest != manifest["content_digest"]:
        raise ExdfError("REMOTE_DIGEST_MISMATCH", "Retrieved object failed digest verification against .exdfref", 500)

    return {
        "document": doc,
        "offline_recoverable": False,
        "authority_provenance": authority_provenance,
    }
