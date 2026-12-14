"""EXDF-001 Core Document Model & EXDF-003 Cognitive Interface Contract."""

from __future__ import annotations

import copy
import time
import uuid
from dataclasses import dataclass, field
from typing import Any

from .canonical import canonical_json_bytes, sha256_hex, sha256_json_hex
from .crypto import (
    SIG_SUITE_V1,
    TrustRegistry,
    derive_key_id,
    ed25519_sign_json,
    ed25519_verify_json,
)

EXDF_FORMAT_VERSION = "1.0.0-rc1"
EXDF_SCHEMA_ID = "exdf.document.v1"

MAX_SECTION_DEPTH = 12
MAX_TOTAL_BLOCKS = 10_000

VALID_BLOCK_TYPES = frozenset(
    {"paragraph", "heading", "table", "image", "math", "code_block", "list", "blockquote", "hr", "signature_field"}
)
VALID_SIG_FIELD_TYPES = frozenset({"signature", "initials", "date", "name", "text", "stamp", "checkbox"})
VALID_CLASSIFICATIONS = frozenset({"PUBLIC", "INTERNAL", "CONFIDENTIAL", "RESTRICTED"})
VALID_PROCESSING_MODES = frozenset({"personal", "enterprise", "sovereign"})
VALID_SIGNER_KINDS = frozenset(
    {
        "HUMAN_ELECTRONIC_SIGNATURE",
        "AGENT_ATTESTATION",
        "ORGANIZATIONAL_APPROVAL",
        "CRYPTOGRAPHIC_MACHINE_SIGNATURE",
    }
)


class ExdfError(Exception):
    def __init__(self, code: str, message: str, http_status: int = 400) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.http_status = http_status


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _normalize_block(block: dict[str, Any], index: int) -> dict[str, Any]:
    btype = str(block.get("type") or "paragraph")
    if btype not in VALID_BLOCK_TYPES:
        raise ExdfError("INVALID_BLOCK_TYPE", f"Unsupported EXDF block type: {btype}")
    bid = str(block.get("block_id") or f"blk_{index + 1:04d}")
    out: dict[str, Any] = {"block_id": bid, "type": btype}
    if btype == "heading":
        out["level"] = max(1, min(6, int(block.get("level") or 1)))
        out["text"] = str(block.get("text") or "")
    elif btype in ("paragraph", "blockquote"):
        out["text"] = str(block.get("text") or "")
    elif btype == "table":
        out["headers"] = [str(h) for h in (block.get("headers") or [])]
        out["rows"] = [[str(c) for c in row] for row in (block.get("rows") or [])]
        if block.get("caption"):
            out["caption"] = str(block["caption"])
    elif btype == "image":
        out["blob_sha256"] = str(block.get("blob_sha256") or "")
        out["mime_type"] = str(block.get("mime_type") or "image/png")
        out["alt"] = str(block.get("alt") or "")
        if block.get("caption"):
            out["caption"] = str(block["caption"])
    elif btype == "math":
        out["latex"] = str(block.get("latex") or block.get("text") or "")
        out["display"] = bool(block.get("display", True))
        if block.get("mathml"):
            out["mathml"] = str(block["mathml"])
    elif btype == "code_block":
        out["language"] = str(block.get("language") or "")
        out["code"] = str(block.get("code") or block.get("text") or "")
    elif btype == "list":
        out["ordered"] = bool(block.get("ordered", False))
        out["items"] = [str(i) for i in (block.get("items") or [])]
    elif btype == "signature_field":
        ftype = str(block.get("field_type") or "signature").strip().lower()
        if ftype not in VALID_SIG_FIELD_TYPES:
            raise ExdfError("INVALID_SIGNATURE_FIELD_TYPE", f"Unsupported signature_field type: {ftype}")
        out["field_id"] = str(block.get("field_id") or f"sigfld_{bid}")
        out["field_type"] = ftype
        out["recipient_role"] = str(block.get("recipient_role") or "first_party").strip()[:64]
        out["required"] = bool(block.get("required", True))
    return out


def normalize_sections(
    sections: list[dict[str, Any]],
    *,
    _depth: int = 1,
    _counter: list[int] | None = None,
) -> list[dict[str, Any]]:
    if _depth > MAX_SECTION_DEPTH:
        raise ExdfError("SECTION_DEPTH_EXCEEDED", f"Section nesting depth exceeds {MAX_SECTION_DEPTH}")
    if _counter is None:
        _counter = [0]

    norm: list[dict[str, Any]] = []
    for idx, sec in enumerate(sections or []):
        sec_id = str(sec.get("section_id") or f"sec_{idx + 1:03d}")
        title = str(sec.get("title") or f"Section {idx + 1}")
        raw_blocks = sec.get("blocks") or []
        _counter[0] += len(raw_blocks)
        if _counter[0] > MAX_TOTAL_BLOCKS:
            raise ExdfError("MAX_BLOCKS_EXCEEDED", f"Document exceeds {MAX_TOTAL_BLOCKS} blocks")
        blocks = [_normalize_block(b, bi) for bi, b in enumerate(raw_blocks)]
        children = normalize_sections(sec.get("subsections") or [], _depth=_depth + 1, _counter=_counter)
        sec_obj: dict[str, Any] = {
            "section_id": sec_id,
            "title": title,
            "blocks": blocks,
        }
        if children:
            sec_obj["subsections"] = children
        if sec.get("relationships"):
            sec_obj["relationships"] = list(sec["relationships"])
        sec_obj["section_digest"] = sha256_json_hex(
            {
                "section_id": sec_obj["section_id"],
                "title": sec_obj["title"],
                "blocks": sec_obj["blocks"],
                "subsections": sec_obj.get("subsections", []),
                "relationships": sec_obj.get("relationships", []),
            }
        )
        norm.append(sec_obj)
    return norm


def compute_document_digests(doc_dict: dict[str, Any]) -> dict[str, Any]:
    """Compute standard public EXDF SHA-256 commitments without proprietary sharding."""
    canonical_content = {
        "schema": doc_dict.get("schema", EXDF_SCHEMA_ID),
        "format_version": doc_dict.get("format_version", EXDF_FORMAT_VERSION),
        "doc_id": doc_dict["identity"]["doc_id"],
        "metadata": {
            "title": doc_dict["metadata"].get("title", ""),
            "authors": doc_dict["metadata"].get("authors", []),
            "language": doc_dict["metadata"].get("language", "en"),
            "keywords": doc_dict["metadata"].get("keywords", []),
            "classification": doc_dict["metadata"].get("classification", "INTERNAL"),
        },
        "sections": doc_dict["structure"]["sections"],
        "citations": doc_dict["content"].get("citations", []),
        "attachments": doc_dict["content"].get("attachments", []),
        "blobs": doc_dict["content"].get("blobs", {}),
    }
    content_digest = sha256_hex(canonical_json_bytes(canonical_content))
    layout_digest = sha256_json_hex(doc_dict["layout"])
    provenance_digest = sha256_json_hex(doc_dict["provenance"])
    version_digest = sha256_json_hex(
        {
            "doc_id": doc_dict["identity"]["doc_id"],
            "version_number": doc_dict["identity"]["version_number"],
            "parent_version_digest": doc_dict["identity"].get("parent_version_digest"),
            "content_digest": content_digest,
            "layout_digest": layout_digest,
            "provenance_digest": provenance_digest,
        }
    )
    existing_ext = (doc_dict.get("digests") or {}).get("external_commitments")
    out: dict[str, Any] = {
        "content_digest": content_digest,
        "layout_digest": layout_digest,
        "provenance_digest": provenance_digest,
        "version_digest": version_digest,
        "section_digests": {s["section_id"]: s["section_digest"] for s in doc_dict["structure"]["sections"]},
    }
    if existing_ext:
        out["external_commitments"] = dict(existing_ext)
    return out


@dataclass
class ExdfDocument:
    """In-memory canonical EXDF Candidate Standard v1.0-RC1 document."""

    data: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def create(
        cls,
        *,
        title: str,
        sections: list[dict[str, Any]],
        organization_id: str = "org_default",
        owner_principal: str = "author@example.org",
        authors: list[str] | None = None,
        language: str = "en",
        keywords: list[str] | None = None,
        citations: list[dict[str, Any]] | None = None,
        attachments: list[dict[str, Any]] | None = None,
        blobs: dict[str, dict[str, Any]] | None = None,
        layout: dict[str, Any] | None = None,
        classification: str = "INTERNAL",
        processing_mode: str = "enterprise",
        approved_providers: list[str] | None = None,
        allow_external_ai: bool | None = None,
        allowed_principals: list[str] | None = None,
        doc_id: str | None = None,
        created_at: str | None = None,
    ) -> "ExdfDocument":
        if classification not in VALID_CLASSIFICATIONS:
            raise ExdfError("INVALID_CLASSIFICATION", f"Invalid classification: {classification}")
        if processing_mode not in VALID_PROCESSING_MODES:
            raise ExdfError("INVALID_PROCESSING_MODE", f"Invalid processing_mode: {processing_mode}")
        if allow_external_ai is None:
            allow_external_ai = processing_mode != "sovereign" and classification != "RESTRICTED"
        if classification == "RESTRICTED" or processing_mode == "sovereign":
            allow_external_ai = False

        now = created_at or _now_iso()
        did = doc_id or f"exdf_{uuid.uuid4().hex[:16]}"
        norm_secs = normalize_sections(sections)

        doc_dict: dict[str, Any] = {
            "schema": EXDF_SCHEMA_ID,
            "format_version": EXDF_FORMAT_VERSION,
            "identity": {
                "doc_id": did,
                "version_number": 1,
                "parent_version_digest": None,
                "organization_id": organization_id,
                "owner_principal": owner_principal,
            },
            "metadata": {
                "title": title,
                "authors": list(authors or [owner_principal]),
                "language": language,
                "keywords": list(keywords or []),
                "classification": classification,
                "created_at": now,
                "updated_at": now,
            },
            "structure": {
                "sections": norm_secs,
                "relationships": [],
            },
            "content": {
                "citations": list(citations or []),
                "attachments": list(attachments or []),
                "blobs": dict(blobs or {}),
            },
            "annotations": {"comments": []},
            "layout": layout
            or {
                "page_size": "letter",
                "margins_in": {"top": 0.9, "right": 0.9, "bottom": 0.9, "left": 0.9},
                "typography": {"body_font": "Georgia", "heading_font": "Inter", "body_pt": 10.5},
            },
            "policy": {
                "policy_epoch": 1,
                "classification": classification,
                "processing_mode": processing_mode,
                "approved_providers": list(
                    approved_providers
                    or (["local_private"] if not allow_external_ai else ["local_private", "external_compatible_ai"])
                ),
                "allow_external_ai": bool(allow_external_ai),
                "allowed_principals": sorted(set([owner_principal, *(allowed_principals or [])])),
                "revoked_principals": [],
                "retention_days": 365,
            },
            "provenance": {
                "created_by": owner_principal,
                "created_at": now,
                "source_import": None,
                "events": [{"seq": 1, "event": "DOCUMENT_CREATED", "actor": owner_principal, "timestamp": now}],
            },
            "version_history": [],
            "signatures": [],
            "digests": {},
        }
        digests = compute_document_digests(doc_dict)
        doc_dict["digests"] = digests
        doc_dict["version_history"] = [
            {
                "version_number": 1,
                "version_digest": digests["version_digest"],
                "content_digest": digests["content_digest"],
                "parent_version_digest": None,
                "actor": owner_principal,
                "timestamp": now,
                "summary": "Initial canonical version",
            }
        ]
        return cls(data=doc_dict)

    @property
    def doc_id(self) -> str:
        return self.data["identity"]["doc_id"]

    @property
    def version_number(self) -> int:
        return int(self.data["identity"]["version_number"])

    @property
    def version_digest(self) -> str:
        return self.data["digests"]["version_digest"]

    @property
    def content_digest(self) -> str:
        return self.data["digests"]["content_digest"]

    def plain_text(self) -> str:
        lines: list[str] = [self.data["metadata"].get("title", "")]

        def _walk(secs: list[dict[str, Any]]) -> None:
            for s in secs:
                lines.append(f"\n## {s['title']}")
                for b in s.get("blocks", []):
                    t = b["type"]
                    if t in ("heading", "paragraph", "blockquote"):
                        lines.append(b.get("text", ""))
                    elif t == "table":
                        lines.append(" | ".join(b.get("headers", [])))
                        for r in b.get("rows", []):
                            lines.append(" | ".join(r))
                    elif t == "math":
                        lines.append(b.get("latex", ""))
                    elif t == "code_block":
                        lines.append(b.get("code", ""))
                    elif t == "list":
                        for it in b.get("items", []):
                            lines.append(f"- {it}")
                    elif t == "image":
                        lines.append(f"[Image: {b.get('alt', '')}]")
                if s.get("subsections"):
                    _walk(s["subsections"])

        _walk(self.data["structure"]["sections"])
        return "\n".join(x for x in lines if x is not None).strip()

    def to_canonical_bytes(self) -> bytes:
        return canonical_json_bytes(self.data)

    def sign(
        self,
        *,
        signer_principal: str,
        signer_kind: str,
        private_hex: str,
        public_hex: str,
        rendered_pdf_sha256: str | None = None,
        consent_digest: str | None = None,
    ) -> dict[str, Any]:
        if signer_kind not in VALID_SIGNER_KINDS:
            raise ExdfError("INVALID_SIGNER_KIND", f"Invalid signer_kind: {signer_kind}")
        digests = compute_document_digests(self.data)
        if digests["version_digest"] != self.version_digest:
            raise ExdfError("DIGEST_MISMATCH_BEFORE_SIGN", "Document digests do not match canonical content")
        signed_at = _now_iso()
        payload = {
            "protocol": "EXDF-SIG-V1",
            "doc_id": self.doc_id,
            "version_number": self.version_number,
            "content_digest": self.content_digest,
            "version_digest": self.version_digest,
            "rendered_pdf_sha256": rendered_pdf_sha256,
            "original_artifact_sha256": None,
            "signer_principal": signer_principal,
            "signer_kind": signer_kind,
            "consent_digest": consent_digest,
            "signed_at": signed_at,
        }
        sig_hex = ed25519_sign_json(private_hex, payload)
        sig_record = {
            "signature_id": f"esig_{uuid.uuid4().hex[:12]}",
            "suite": SIG_SUITE_V1,
            "key_id": derive_key_id("ed25519", bytes.fromhex(public_hex)),
            "public_hex": public_hex,
            "payload": payload,
            "signature_hex": sig_hex,
        }
        self.data["signatures"].append(sig_record)
        return sig_record


def create_new_version(
    doc: ExdfDocument,
    *,
    actor: str,
    sections: list[dict[str, Any]] | None = None,
    title: str | None = None,
    layout: dict[str, Any] | None = None,
    summary: str = "Revision",
    timestamp: str | None = None,
) -> ExdfDocument:
    """Advance immutable version without transferring prior-version signatures."""
    new_data = copy.deepcopy(doc.data)
    now = timestamp or _now_iso()
    parent_v = doc.version_digest
    new_vnum = doc.version_number + 1

    new_data["identity"]["version_number"] = new_vnum
    new_data["identity"]["parent_version_digest"] = parent_v
    new_data["metadata"]["updated_at"] = now
    if title is not None:
        new_data["metadata"]["title"] = title
    if sections is not None:
        new_data["structure"]["sections"] = normalize_sections(sections)
    if layout is not None:
        new_data["layout"] = layout

    seq = len(new_data["provenance"]["events"]) + 1
    new_data["provenance"]["events"].append(
        {
            "seq": seq,
            "event": "DOCUMENT_REVISED",
            "actor": actor,
            "parent_version_digest": parent_v,
            "summary": summary,
            "timestamp": now,
        }
    )

    digests = compute_document_digests(new_data)
    new_data["digests"] = digests
    new_data["version_history"].append(
        {
            "version_number": new_vnum,
            "version_digest": digests["version_digest"],
            "content_digest": digests["content_digest"],
            "parent_version_digest": parent_v,
            "actor": actor,
            "timestamp": now,
            "summary": summary,
        }
    )
    return ExdfDocument(data=new_data)


def verify_document_digests(doc: ExdfDocument) -> dict[str, Any]:
    computed = compute_document_digests(doc.data)
    recorded = doc.data.get("digests", {})
    mismatches = []
    for k in ("content_digest", "layout_digest", "provenance_digest", "version_digest", "section_digests"):
        if computed.get(k) != recorded.get(k):
            mismatches.append({"field": k, "expected": recorded.get(k), "computed": computed.get(k)})
    return {"valid": len(mismatches) == 0, "mismatches": mismatches, "computed": computed}


def verify_document_signatures(
    doc: ExdfDocument,
    *,
    trust_registry: TrustRegistry | None = None,
) -> dict[str, Any]:
    dcheck = verify_document_digests(doc)
    results: list[dict[str, Any]] = []
    current_valid = 0
    invalidated_by_version = 0
    crypto_failed = 0
    untrusted_keys = 0

    for sig in doc.data.get("signatures", []):
        pl = sig.get("payload", {})
        pub_hex = sig.get("public_hex", "")
        crypto_ok = ed25519_verify_json(pub_hex, pl, sig.get("signature_hex", ""))
        prov_res = (
            trust_registry.evaluate_key(pub_hex, claimed_principal=pl.get("signer_principal"))
            if trust_registry is not None
            else {"provenance_status": "UNVERIFIED_NO_REGISTRY", "trusted": False}
        )
        version_match = (
            pl.get("version_digest") == doc.version_digest
            and pl.get("content_digest") == doc.content_digest
            and int(pl.get("version_number", -1)) == doc.version_number
        )
        if not crypto_ok:
            status = "CRYPTOGRAPHIC_SIGNATURE_INVALID"
            crypto_failed += 1
        elif not dcheck["valid"]:
            status = "DOCUMENT_DIGEST_TAMPERED"
            crypto_failed += 1
        elif not version_match:
            status = "INVALIDATED_BY_NEW_VERSION"
            invalidated_by_version += 1
        elif trust_registry is not None and not prov_res["trusted"]:
            status = f"VALID_MATH_{prov_res['provenance_status']}"
            untrusted_keys += 1
        else:
            status = "VALID_FOR_CURRENT_VERSION"
            current_valid += 1

        results.append(
            {
                "signature_id": sig.get("signature_id"),
                "signer_principal": pl.get("signer_principal"),
                "signer_kind": pl.get("signer_kind"),
                "signed_version_number": pl.get("version_number"),
                "crypto_ok": crypto_ok,
                "key_provenance_status": prov_res["provenance_status"],
                "key_trusted": prov_res["trusted"],
                "matches_current_version": version_match,
                "status": status,
            }
        )

    return {
        "digests_valid": dcheck["valid"],
        "current_version_digest": doc.version_digest,
        "total_signatures": len(results),
        "valid_for_current_version": current_valid,
        "invalidated_by_new_version": invalidated_by_version,
        "untrusted_key_signatures": untrusted_keys,
        "crypto_failed": crypto_failed,
        "signatures": results,
    }


def check_cognitive_disclosure(
    doc: ExdfDocument,
    *,
    organization_id: str,
    principal: str,
    provider_id: str,
    is_external_provider: bool = True,
) -> dict[str, Any]:
    """EXDF-003 interface-only access & AI-disclosure gate."""
    doc_org = doc.data["identity"]["organization_id"]
    if doc_org != organization_id:
        raise ExdfError("CROSS_ORG_ACCESS_DENIED", f"Org {organization_id} cannot access doc in {doc_org}", 403)
    pol = doc.data["policy"]
    if principal in set(pol.get("revoked_principals") or []):
        raise ExdfError("ACCESS_REVOKED", f"Access revoked for {principal}", 403)
    allowed = set(pol.get("allowed_principals") or [])
    if principal != doc.data["identity"]["owner_principal"] and principal not in allowed:
        raise ExdfError("UNAUTHORIZED_PRINCIPAL", f"Principal {principal} not authorized", 403)
    approved = set(pol.get("approved_providers") or [])
    if provider_id not in approved:
        raise ExdfError("PROVIDER_NOT_APPROVED", f"Provider {provider_id} is not approved", 403)
    cls = pol.get("classification", "INTERNAL")
    mode = pol.get("processing_mode", "enterprise")
    if is_external_provider:
        if cls == "RESTRICTED":
            raise ExdfError("RESTRICTED_EXTERNAL_BLOCKED", "RESTRICTED document blocked from external AI providers", 403)
        if cls == "CONFIDENTIAL" and (mode == "sovereign" or not pol.get("allow_external_ai", False)):
            raise ExdfError("CONFIDENTIAL_EXTERNAL_BLOCKED", "CONFIDENTIAL policy forbids external AI transmission", 403)
        if mode == "sovereign" or not pol.get("allow_external_ai", False):
            raise ExdfError("SOVEREIGN_EXTERNAL_BLOCKED", "Sovereign/no-external policy forbids external transmission", 403)
    return {
        "authorized": True,
        "authority_state": "SIGNED_AUTHORITATIVE" if doc.data.get("signatures") else "UNSIGNED_INFORMATIONAL",
        "classification": cls,
        "processing_mode": mode,
    }
