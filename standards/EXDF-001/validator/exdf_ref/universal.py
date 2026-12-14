"""EXDF-003 Universal Interoperability Wrappers (PDF, DOCX, AI-Markdown, Universal JSON) & Offline Inspector."""

from __future__ import annotations

import base64
import datetime
import io
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from typing import Any

import docx
import yaml
from pypdf import PdfReader, PdfWriter

from .canonical import canonical_json_bytes, sha256_hex, sha256_json_hex
from .container import (
    EXDF_ENC_MAGIC,
    LEGACY_ENC_MAGIC,
    detect_foreign_xdf_conflict,
    pack_portable,
    unpack_portable,
    verify_referenced,
)
from .crypto import SIG_SUITE_V1, TrustRegistry, ed25519_sign_json, ed25519_verify_json
from .document import EXDF_FORMAT_VERSION, ExdfDocument, ExdfError

EMBEDDED_EXDF_NAME = "exergy_native.exdf"
OPC_PROV_PART = "customXml/exdf_provenance.json"
OPC_EXDF_PART = "exdf/exergy_native.exdf"
OPC_REL_TYPE = "http://schemas.exergynet.org/officeDocument/2026/relationships/exdfProvenance"

UNIVERSAL_JSON_SCHEMA = "EXDF_UNIVERSAL_JSON_V1"
UNIVERSAL_PDF_PROFILE = "EXDF_UNIVERSAL_PDF_V1"
UNIVERSAL_DOCX_PROFILE = "EXDF_UNIVERSAL_DOCX_V1"
AI_MD_PROFILE = "EXDF_AI_COMPATIBLE_MD_V1"

MAX_ARTIFACT_BYTES = 25 * 1024 * 1024


def _norm_ws(txt: str) -> str:
    return re.sub(r"\s+", " ", str(txt or "")).strip()


def _minimal_pdf_from_text(title: str, body_text: str) -> bytes:
    """Create a minimal valid ISO 32000-1 PDF without external rendering daemons."""
    lines = [title, ""] + [line[:90] for line in body_text.splitlines() if line.strip()][:42]
    esc = lambda s: s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    content_ops = ["BT", "/F1 11 Tf", "50 750 Td", "14 TL"]
    for i, ln in enumerate(lines):
        if i == 0:
            content_ops.append(f"({esc(ln)}) Tj")
        else:
            content_ops.append(f"T* ({esc(ln)}) Tj")
    content_ops.append("ET")
    stream_bytes = "\n".join(content_ops).encode("latin-1", errors="replace")

    objs: list[bytes] = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n",
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n",
        f"5 0 obj\n<< /Length {len(stream_bytes)} >>\nstream\n".encode("ascii") + stream_bytes + b"\nendstream\nendobj\n",
    ]
    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for obj in objs:
        offsets.append(len(out))
        out.extend(obj)
    xref_pos = len(out)
    out.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
    )
    return bytes(out)


def _pdf_visual_fingerprint(reader: PdfReader) -> dict[str, Any]:
    page_digests = []
    for idx, page in enumerate(reader.pages):
        cobj = page.get_contents()
        cbytes = cobj.get_data() if cobj is not None else b""
        page_digests.append(
            {
                "page": idx + 1,
                "mediabox": str(page.get("/MediaBox") or ""),
                "rotate": str(page.get("/Rotate") or "0"),
                "contents_sha256": sha256_hex(cbytes),
            }
        )
    return {"visual_stream_sha256": sha256_json_hex(page_digests), "page_count": len(reader.pages)}


def _docx_visual_fingerprint(zf: zipfile.ZipFile) -> dict[str, Any]:
    names = set(zf.namelist())
    fp = {
        "document_xml_sha256": sha256_hex(zf.read("word/document.xml")) if "word/document.xml" in names else "",
        "styles_xml_sha256": sha256_hex(zf.read("word/styles.xml")) if "word/styles.xml" in names else "",
        "core_xml_sha256": sha256_hex(zf.read("docProps/core.xml")) if "docProps/core.xml" in names else "",
        "media": {n: sha256_hex(zf.read(n)) for n in sorted(names) if n.startswith("word/media/")},
    }
    return {"ooxml_visual_sha256": sha256_json_hex(fp)}


def _docx_text(docx_bytes: bytes) -> str:
    d = docx.Document(io.BytesIO(docx_bytes))
    chunks = [p.text.strip() for p in d.paragraphs if p.text.strip()]
    for tbl in d.tables:
        for row in tbl.rows:
            for cell in row.cells:
                if cell.text.strip():
                    chunks.append(cell.text.strip())
    return _norm_ws(" ".join(chunks))


def _eval_sig(core: dict[str, Any], sig: dict[str, Any] | None, trust_registry: TrustRegistry | None) -> dict[str, Any]:
    if not sig or not sig.get("public_hex") or not sig.get("signature_hex"):
        return {"math_valid": False, "trusted": False, "issuer_authenticity": "UNSIGNED"}
    pub = str(sig["public_hex"])
    if not ed25519_verify_json(pub, core, str(sig["signature_hex"])):
        return {"math_valid": False, "trusted": False, "issuer_authenticity": "SIGNATURE_INVALID"}
    if trust_registry is None:
        return {"math_valid": True, "trusted": False, "issuer_authenticity": "MATH_VALID_UNVERIFIED_ISSUER_NO_REGISTRY"}
    ev = trust_registry.evaluate_key(pub)
    return {"math_valid": True, "trusted": bool(ev.get("trusted")), "issuer_authenticity": ev["provenance_status"]}


def _require_plaintext_export_allowed(doc: ExdfDocument, allow_confidential_export: bool) -> None:
    cls = doc.data["policy"]["classification"]
    mode = doc.data["policy"]["processing_mode"]
    if (cls in ("CONFIDENTIAL", "RESTRICTED") or mode == "sovereign") and not allow_confidential_export:
        raise ExdfError(
            "PLAINTEXT_DISCLOSURE_AUTHORIZATION_REQUIRED",
            f"Protected EXDF ({cls}/{mode}) cannot be converted to plaintext wrapper without explicit authorization.",
            403,
        )


def _build_prov(
    doc: ExdfDocument,
    *,
    profile: str,
    text_sha256: str,
    native_exdf_sha256: str | None = None,
    visual_stream_sha256: str | None = None,
    ooxml_visual_sha256: str | None = None,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
) -> dict[str, Any]:
    core: dict[str, Any] = {
        "compat_profile": profile,
        "doc_id": doc.doc_id,
        "version_number": doc.version_number,
        "version_digest": doc.version_digest,
        "content_digest": doc.content_digest,
        "native_exdf_sha256": native_exdf_sha256,
        "canonical_text_sha256": text_sha256,
    }
    if visual_stream_sha256 is not None:
        core["visual_stream_sha256"] = visual_stream_sha256
    if ooxml_visual_sha256 is not None:
        core["ooxml_visual_sha256"] = ooxml_visual_sha256
    out = dict(core)
    if authority_private_hex and authority_public_hex:
        out["provenance_signature"] = {
            "suite": SIG_SUITE_V1,
            "public_hex": authority_public_hex,
            "signature_hex": ed25519_sign_json(authority_private_hex, core),
        }
    return out


def export_universal_pdf(
    doc: ExdfDocument,
    *,
    blobs_bytes: dict[str, bytes] | None = None,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
    allow_confidential_export: bool = False,
) -> dict[str, Any]:
    _require_plaintext_export_allowed(doc, allow_confidential_export)
    base_pdf = _minimal_pdf_from_text(doc.data["metadata"]["title"], doc.plain_text())
    exdf_bytes = pack_portable(
        doc,
        blobs_bytes=blobs_bytes,
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
    )
    exdf_sha = sha256_hex(exdf_bytes)

    writer = PdfWriter()
    writer.append(PdfReader(io.BytesIO(base_pdf)))
    writer.add_attachment(EMBEDDED_EXDF_NAME, exdf_bytes)
    pre_buf = io.BytesIO()
    writer.write(pre_buf)
    pre_reader = PdfReader(io.BytesIO(pre_buf.getvalue()))
    txt = _norm_ws(" ".join((pg.extract_text() or "") for pg in pre_reader.pages))
    vis = _pdf_visual_fingerprint(pre_reader)

    prov = _build_prov(
        doc,
        profile=UNIVERSAL_PDF_PROFILE,
        text_sha256=sha256_hex(txt.encode("utf-8")),
        native_exdf_sha256=exdf_sha,
        visual_stream_sha256=vis["visual_stream_sha256"],
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
    )
    writer.add_metadata(
        {
            "/Title": doc.data["metadata"]["title"],
            "/EXDF-DocId": doc.doc_id,
            "/EXDF-Version-Digest": doc.version_digest,
            "/EXDF-Provenance-Json": canonical_json_bytes(prov).decode("utf-8"),
        }
    )
    out = io.BytesIO()
    writer.write(out)
    out_bytes = out.getvalue()
    return {"format": "pdf", "mime_type": "application/pdf", "bytes": out_bytes, "sha256": sha256_hex(out_bytes), "provenance": prov}


def export_universal_docx(
    doc: ExdfDocument,
    *,
    blobs_bytes: dict[str, bytes] | None = None,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
    allow_confidential_export: bool = False,
) -> dict[str, Any]:
    _require_plaintext_export_allowed(doc, allow_confidential_export)
    d = docx.Document()
    d.core_properties.author = "EDT INC"
    d.core_properties.last_modified_by = "EXDF v1.0-RC1 Reference Builder"
    d.core_properties.comments = "EXDF v1.0-RC1 Universal Interoperability Artifact"
    fixed_dt = datetime.datetime(2026, 12, 13, 0, 0, 0)
    d.core_properties.created = fixed_dt
    d.core_properties.modified = fixed_dt
    d.add_heading(doc.data["metadata"]["title"], level=1)
    for sec in doc.data["structure"]["sections"]:
        d.add_heading(sec["title"], level=2)
        for blk in sec.get("blocks", []):
            if blk["type"] in ("paragraph", "heading", "blockquote"):
                d.add_paragraph(blk.get("text", ""))
            elif blk["type"] == "list":
                for it in blk.get("items", []):
                    d.add_paragraph(f"- {it}")
            elif blk["type"] == "code_block":
                d.add_paragraph(blk.get("code", ""))
            elif blk["type"] == "math":
                d.add_paragraph(blk.get("latex", ""))
            elif blk["type"] == "table":
                hdrs = blk.get("headers", [])
                rows = blk.get("rows", [])
                if hdrs:
                    tbl = d.add_table(rows=1 + len(rows), cols=len(hdrs))
                    for ci, h in enumerate(hdrs):
                        tbl.cell(0, ci).text = h
                    for ri, r in enumerate(rows):
                        for ci, c in enumerate(r[: len(hdrs)]):
                            tbl.cell(ri + 1, ci).text = c
    raw_buf = io.BytesIO()
    d.save(raw_buf)
    base_bytes = raw_buf.getvalue()

    exdf_bytes = pack_portable(
        doc,
        blobs_bytes=blobs_bytes,
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
    )
    exdf_sha = sha256_hex(exdf_bytes)
    txt = _docx_text(base_bytes)
    with zipfile.ZipFile(io.BytesIO(base_bytes), "r") as zin_fp:
        vis = _docx_visual_fingerprint(zin_fp)

    prov = _build_prov(
        doc,
        profile=UNIVERSAL_DOCX_PROFILE,
        text_sha256=sha256_hex(txt.encode("utf-8")),
        native_exdf_sha256=exdf_sha,
        ooxml_visual_sha256=vis["ooxml_visual_sha256"],
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
    )

    out_buf = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(base_bytes), "r") as zin, zipfile.ZipFile(out_buf, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == "[Content_Types].xml":
                root = ET.fromstring(data)
                ns = "http://schemas.openxmlformats.org/package/2006/content-types"
                ET.register_namespace("", ns)
                exts = {el.attrib.get("Extension", "").lower() for el in root.findall(f"{{{ns}}}Default")}
                if "json" not in exts:
                    ET.SubElement(root, f"{{{ns}}}Default", {"Extension": "json", "ContentType": "application/json"})
                if "exdf" not in exts:
                    ET.SubElement(root, f"{{{ns}}}Default", {"Extension": "exdf", "ContentType": "application/vnd.exdf+zip"})
                data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            elif info.filename == "_rels/.rels":
                root = ET.fromstring(data)
                ns = "http://schemas.openxmlformats.org/package/2006/relationships"
                ET.register_namespace("", ns)
                ids = {el.attrib.get("Id", "") for el in root.findall(f"{{{ns}}}Relationship")}
                if "rIdExdfProv" not in ids:
                    ET.SubElement(root, f"{{{ns}}}Relationship", {"Id": "rIdExdfProv", "Type": OPC_REL_TYPE, "Target": OPC_PROV_PART})
                data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            zout.writestr(info.filename, data)
        zout.writestr(OPC_PROV_PART, canonical_json_bytes(prov))
        zout.writestr(OPC_EXDF_PART, exdf_bytes)

    out_bytes = out_buf.getvalue()
    return {
        "format": "docx",
        "mime_type": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "bytes": out_bytes,
        "sha256": sha256_hex(out_bytes),
        "provenance": prov,
    }


def export_ai_markdown(
    doc: ExdfDocument,
    *,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
    allow_confidential_export: bool = False,
) -> dict[str, Any]:
    _require_plaintext_export_allowed(doc, allow_confidential_export)
    body = doc.plain_text().strip() + "\n"
    prov = _build_prov(
        doc,
        profile=AI_MD_PROFILE,
        text_sha256=sha256_hex(body.encode("utf-8")),
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
    )
    fm = yaml.safe_dump(prov, sort_keys=True, allow_unicode=True).strip()
    md_bytes = f"---\n{fm}\n---\n\n{body}".encode("utf-8")
    return {"format": "markdown", "mime_type": "text/markdown; charset=utf-8", "bytes": md_bytes, "sha256": sha256_hex(md_bytes), "provenance": prov}


def export_universal_json(
    doc: ExdfDocument,
    *,
    blobs_bytes: dict[str, bytes] | None = None,
    authority_private_hex: str | None = None,
    authority_public_hex: str | None = None,
    allow_confidential_export: bool = False,
) -> dict[str, Any]:
    _require_plaintext_export_allowed(doc, allow_confidential_export)
    exdf_bytes = pack_portable(
        doc,
        blobs_bytes=blobs_bytes,
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
    )
    txt = doc.plain_text()
    prov = _build_prov(
        doc,
        profile=UNIVERSAL_JSON_SCHEMA,
        text_sha256=sha256_hex(txt.encode("utf-8")),
        native_exdf_sha256=sha256_hex(exdf_bytes),
        authority_private_hex=authority_private_hex,
        authority_public_hex=authority_public_hex,
    )
    obj = {
        "compat_schema": UNIVERSAL_JSON_SCHEMA,
        "standard_version": EXDF_FORMAT_VERSION,
        "doc_id": doc.doc_id,
        "version_number": doc.version_number,
        "version_digest": doc.version_digest,
        "content_digest": doc.content_digest,
        "authority_state": "SIGNED_AUTHORITATIVE" if doc.data.get("signatures") else "UNSIGNED_INFORMATIONAL",
        "ai_readable_text": txt,
        "sections": [
            {
                "section_id": s["section_id"],
                "section_digest": s["section_digest"],
                "title": s["title"],
                "text": "\n".join(b.get("text", "") or b.get("code", "") or b.get("latex", "") for b in s.get("blocks", [])),
            }
            for s in doc.data["structure"]["sections"]
        ],
        "canonical_document": doc.data,
        "native_exdf_base64": base64.b64encode(exdf_bytes).decode("ascii"),
        "provenance": prov,
    }
    raw = canonical_json_bytes(obj)
    return {"format": "json", "mime_type": "application/json; charset=utf-8", "bytes": raw, "sha256": sha256_hex(raw), "object": obj}


def _extract_pdf_attachments(reader: PdfReader) -> dict[str, bytes]:
    found: dict[str, bytes] = {}
    root = reader.trailer.get("/Root")
    if not root:
        return found
    names = root.get_object().get("/Names")
    if not names:
        return found
    ef_tree = names.get_object().get("/EmbeddedFiles")
    if not ef_tree:
        return found

    def _walk(node: Any, depth: int = 0) -> None:
        if depth > 16:
            return
        arr = node.get("/Names")
        if arr:
            for i in range(0, len(arr) - 1, 2):
                fname = str(arr[i])
                fspec = arr[i + 1].get_object()
                ef = fspec.get("/EF")
                if hasattr(ef, "get_object"):
                    ef = ef.get_object()
                if ef and "/F" in ef:
                    found[fname] = ef["/F"].get_object().get_data()
        for kid in node.get("/Kids") or []:
            _walk(kid.get_object(), depth + 1)

    _walk(ef_tree.get_object())
    return found


def inspect_artifact(
    raw_bytes: bytes,
    *,
    filename: str = "",
    recipient_private_hex: str | None = None,
    trust_registry: TrustRegistry | None = None,
) -> dict[str, Any]:
    """Unified offline inspector returning EXDF_VERIFICATION_REPORT_V1."""
    art_sha = sha256_hex(raw_bytes)
    base: dict[str, Any] = {
        "report_schema": "EXDF_VERIFICATION_REPORT_V1",
        "validator_version": EXDF_FORMAT_VERSION,
        "artifact_sha256": art_sha,
        "format": "unknown",
        "valid": False,
        "verdict": "TAMPERED_ARTIFACT",
        "conformance_level": "C0",
        "doc_id": None,
        "version_number": None,
        "version_digest": None,
        "content_digest": None,
        "issuer_authenticity": "NONE",
        "native_exdf_recovered": False,
        "checks": {},
        "errors": [],
    }

    conflict = detect_foreign_xdf_conflict(raw_bytes)
    if conflict:
        base.update({"format": "foreign_xdf", "verdict": "FOREIGN_XDF_CONFLICT", "errors": [conflict]})
        return base

    if raw_bytes.startswith(EXDF_ENC_MAGIC) or raw_bytes.startswith(LEGACY_ENC_MAGIC):
        base["format"] = "exdf_encrypted"
        try:
            res = unpack_portable(raw_bytes, recipient_private_hex=recipient_private_hex, trust_registry=trust_registry)
            doc = res["document"]
            untrusted = trust_registry is not None and res["authority_provenance"] in (
                "UNTRUSTED_UNKNOWN_KEY",
                "KEY_REVOKED",
                "KEY_EXPIRED",
                "KEY_PRINCIPAL_MISMATCH",
            )
            base.update(
                {
                    "valid": not untrusted,
                    "verdict": "UNTRUSTED_OR_SUBSTITUTED_SIGNING_KEY" if untrusted else "ORIGINAL_VERIFIED_ENCRYPTED_EXDF",
                    "conformance_level": "C2" if not untrusted else "C0",
                    "doc_id": doc.doc_id,
                    "version_number": doc.version_number,
                    "version_digest": doc.version_digest,
                    "content_digest": doc.content_digest,
                    "issuer_authenticity": res["authority_provenance"],
                    "native_exdf_recovered": True,
                    "checks": {"decryption": "PASS", "digests": "PASS", "dependency_closure": res["dependency_closure"]},
                }
            )
        except ExdfError as exc:
            verdict = "DECRYPTION_UNAUTHORIZED" if exc.code in ("DECRYPTION_KEY_REQUIRED", "DECRYPTION_UNAUTHORIZED", "LOCAL_MANIFEST_REVOKED") else "TAMPERED_ARTIFACT"
            base.update({"verdict": verdict, "errors": [f"{exc.code}: {exc.message}"]})
        return base

    if raw_bytes.startswith(b"PK\x03\x04"):
        try:
            with zipfile.ZipFile(io.BytesIO(raw_bytes), "r") as zf:
                names = set(zf.namelist())
        except Exception as exc:
            base["errors"].append(f"BAD_ZIP: {exc}")
            return base

        if "META-INF/exdf-manifest.json" in names or filename.lower().endswith(".exdf"):
            base["format"] = "exdf"
            try:
                res = unpack_portable(raw_bytes, trust_registry=trust_registry)
                doc = res["document"]
                untrusted = trust_registry is not None and res["authority_provenance"] in (
                    "UNTRUSTED_UNKNOWN_KEY",
                    "KEY_REVOKED",
                    "KEY_EXPIRED",
                    "KEY_PRINCIPAL_MISMATCH",
                )
                base.update(
                    {
                        "valid": not untrusted,
                        "verdict": "UNTRUSTED_OR_SUBSTITUTED_SIGNING_KEY" if untrusted else "ORIGINAL_VERIFIED_NATIVE_EXDF",
                        "conformance_level": "C2" if not untrusted else "C0",
                        "doc_id": doc.doc_id,
                        "version_number": doc.version_number,
                        "version_digest": doc.version_digest,
                        "content_digest": doc.content_digest,
                        "issuer_authenticity": res["authority_provenance"],
                        "native_exdf_recovered": True,
                        "checks": {"zip_hygiene": "PASS", "digests": "PASS", "dependency_closure": res["dependency_closure"]},
                    }
                )
            except ExdfError as exc:
                base["errors"].append(f"{exc.code}: {exc.message}")
            return base

        if "word/document.xml" in names:
            base["format"] = "docx"
            try:
                txt = _docx_text(raw_bytes)
                txt_sha = sha256_hex(txt.encode("utf-8"))
                with zipfile.ZipFile(io.BytesIO(raw_bytes), "r") as zf:
                    vis = _docx_visual_fingerprint(zf)
                    prov_raw = zf.read(OPC_PROV_PART) if OPC_PROV_PART in names else None
                    exdf_raw = zf.read(OPC_EXDF_PART) if OPC_EXDF_PART in names else None
                if not prov_raw:
                    base["verdict"] = "PROVENANCE_UNAVAILABLE_EXTERNAL_FILE"
                    return base
                prov = json.loads(prov_raw.decode("utf-8"))
                sig_eval = _eval_sig({k: v for k, v in prov.items() if k != "provenance_signature"}, prov.get("provenance_signature"), trust_registry)
                if prov.get("provenance_signature") and not sig_eval["math_valid"]:
                    base["errors"].append("DOCX provenance Ed25519 signature invalid")
                    return base
                if exdf_raw is None:
                    base.update({"verdict": "MODIFIED_EXTERNAL_DERIVATIVE", "doc_id": prov.get("doc_id"), "version_digest": prov.get("version_digest"), "errors": ["NATIVE_EXDF_STRIPPED"]})
                    return base
                unpacked = unpack_portable(exdf_raw, trust_registry=trust_registry)
                doc = unpacked["document"]
                text_mod = txt_sha != prov.get("canonical_text_sha256")
                vis_mod = bool(prov.get("ooxml_visual_sha256") and prov["ooxml_visual_sha256"] != vis["ooxml_visual_sha256"])
                untrusted = trust_registry is not None and not sig_eval["trusted"]
                verdict = "UNTRUSTED_OR_SUBSTITUTED_SIGNING_KEY" if untrusted else ("MODIFIED_EXTERNAL_DERIVATIVE" if (text_mod or vis_mod) else "UNIVERSAL_DOCX_VERIFIED")
                base.update(
                    {
                        "valid": verdict == "UNIVERSAL_DOCX_VERIFIED",
                        "verdict": verdict,
                        "conformance_level": "C3" if verdict == "UNIVERSAL_DOCX_VERIFIED" else "C0",
                        "doc_id": doc.doc_id,
                        "version_number": doc.version_number,
                        "version_digest": doc.version_digest,
                        "content_digest": doc.content_digest,
                        "issuer_authenticity": sig_eval["issuer_authenticity"],
                        "native_exdf_recovered": True,
                        "checks": {"text_modified": text_mod, "visual_modified": vis_mod},
                    }
                )
            except Exception as exc:
                base["errors"].append(str(exc))
            return base

    if raw_bytes.lstrip().startswith(b"%PDF-"):
        base["format"] = "pdf"
        try:
            reader = PdfReader(io.BytesIO(raw_bytes))
            meta = dict(reader.metadata or {})
            vis = _pdf_visual_fingerprint(reader)
            txt = _norm_ws(" ".join((pg.extract_text() or "") for pg in reader.pages))
            txt_sha = sha256_hex(txt.encode("utf-8"))
            atts = _extract_pdf_attachments(reader)
            prov_raw = meta.get("/EXDF-Provenance-Json")
            exdf_raw = atts.get(EMBEDDED_EXDF_NAME)
            if not prov_raw and exdf_raw is None:
                base["verdict"] = "PROVENANCE_UNAVAILABLE_EXTERNAL_FILE"
                return base
            prov = json.loads(str(prov_raw)) if prov_raw else {}
            sig_eval = _eval_sig({k: v for k, v in prov.items() if k != "provenance_signature"}, prov.get("provenance_signature"), trust_registry)
            if prov.get("provenance_signature") and not sig_eval["math_valid"]:
                base["errors"].append("PDF provenance Ed25519 signature invalid")
                return base
            if exdf_raw is None:
                base.update({"verdict": "MODIFIED_EXTERNAL_DERIVATIVE", "doc_id": prov.get("doc_id"), "version_digest": prov.get("version_digest"), "errors": ["EMBEDDED_EXDF_STRIPPED"]})
                return base
            unpacked = unpack_portable(exdf_raw, trust_registry=trust_registry)
            doc = unpacked["document"]
            if prov.get("native_exdf_sha256") and sha256_hex(exdf_raw) != prov["native_exdf_sha256"]:
                base["errors"].append("Embedded EXDF SHA-256 mismatch")
                return base
            text_mod = bool(prov.get("canonical_text_sha256") and prov["canonical_text_sha256"] != txt_sha)
            vis_mod = bool(prov.get("visual_stream_sha256") and prov["visual_stream_sha256"] != vis["visual_stream_sha256"])
            untrusted = trust_registry is not None and not sig_eval["trusted"]
            verdict = "UNTRUSTED_OR_SUBSTITUTED_SIGNING_KEY" if untrusted else ("MODIFIED_EXTERNAL_DERIVATIVE" if (text_mod or vis_mod) else "UNIVERSAL_PDF_VERIFIED")
            base.update(
                {
                    "valid": verdict == "UNIVERSAL_PDF_VERIFIED",
                    "verdict": verdict,
                    "conformance_level": "C3" if verdict == "UNIVERSAL_PDF_VERIFIED" else "C0",
                    "doc_id": doc.doc_id,
                    "version_number": doc.version_number,
                    "version_digest": doc.version_digest,
                    "content_digest": doc.content_digest,
                    "issuer_authenticity": sig_eval["issuer_authenticity"],
                    "native_exdf_recovered": True,
                    "checks": {"text_modified": text_mod, "visual_modified": vis_mod},
                }
            )
        except Exception as exc:
            base["errors"].append(str(exc))
        return base

    # JSON (.exdfref or EXDF_UNIVERSAL_JSON_V1)
    stripped = raw_bytes.lstrip()
    if stripped.startswith(b"{"):
        try:
            obj = json.loads(raw_bytes.decode("utf-8"))
        except Exception as exc:
            base["errors"].append(f"INVALID_JSON: {exc}")
            return base
        if obj.get("package_profile") == "EXDF_REFERENCED_V1":
            base["format"] = "exdfref"
            try:
                verify_referenced(obj, remote_fetcher=None, trust_registry=trust_registry)
            except ExdfError as exc:
                if exc.code == "OFFLINE_RECOVERY_UNAVAILABLE":
                    base.update(
                        {
                            "valid": True,
                            "verdict": "REFERENCED_MANIFEST_VERIFIED",
                            "conformance_level": "C2",
                            "doc_id": obj.get("doc_id"),
                            "version_number": obj.get("version_number"),
                            "version_digest": obj.get("version_digest"),
                            "content_digest": obj.get("content_digest"),
                            "issuer_authenticity": "MATH_VERIFIED_NO_REGISTRY" if "manifest_signature" in obj else "UNSIGNED",
                            "checks": {"offline_recovery": "FAIL_CLOSED_503_AS_REQUIRED", "manifest_signature": "VERIFIED"},
                        }
                    )
                else:
                    base["errors"].append(f"{exc.code}: {exc.message}")
            return base
        if obj.get("compat_schema") == UNIVERSAL_JSON_SCHEMA:
            base["format"] = "json"
            prov = obj.get("provenance") or {}
            sig_eval = _eval_sig({k: v for k, v in prov.items() if k != "provenance_signature"}, prov.get("provenance_signature"), trust_registry)
            if prov.get("provenance_signature") and not sig_eval["math_valid"]:
                base["errors"].append("Universal JSON provenance signature invalid")
                return base
            txt_sha = sha256_hex(str(obj.get("ai_readable_text") or "").encode("utf-8"))
            text_mod = txt_sha != prov.get("canonical_text_sha256")
            exdf_b64 = obj.get("native_exdf_base64")
            recovered = False
            if exdf_b64:
                try:
                    unpacked = unpack_portable(base64.b64decode(exdf_b64), trust_registry=trust_registry)
                    recovered = unpacked["document"].version_digest == obj.get("version_digest")
                except Exception as exc:
                    base["errors"].append(str(exc))
                    return base
            verdict = "MODIFIED_EXTERNAL_DERIVATIVE" if text_mod else "UNIVERSAL_JSON_VERIFIED"
            base.update(
                {
                    "valid": verdict == "UNIVERSAL_JSON_VERIFIED",
                    "verdict": verdict,
                    "conformance_level": "C3" if verdict == "UNIVERSAL_JSON_VERIFIED" else "C0",
                    "doc_id": obj.get("doc_id"),
                    "version_number": obj.get("version_number"),
                    "version_digest": obj.get("version_digest"),
                    "content_digest": obj.get("content_digest"),
                    "issuer_authenticity": sig_eval["issuer_authenticity"],
                    "native_exdf_recovered": recovered,
                    "checks": {"text_modified": text_mod},
                }
            )
            return base

    # AI-Compatible Markdown
    if filename.lower().endswith(".md") or raw_bytes.startswith(b"---\n"):
        base["format"] = "markdown"
        text = raw_bytes.decode("utf-8", errors="replace")
        m = re.match(r"^---\n(.*?)\n---\n\n?(.*)$", text, re.DOTALL)
        if not m:
            base["verdict"] = "PROVENANCE_UNAVAILABLE_EXTERNAL_FILE"
            return base
        try:
            prov = yaml.safe_load(m.group(1))
            body = m.group(2)
            sig_eval = _eval_sig({k: v for k, v in prov.items() if k != "provenance_signature"}, prov.get("provenance_signature"), trust_registry)
            if prov.get("provenance_signature") and not sig_eval["math_valid"]:
                base["errors"].append("Markdown provenance signature invalid")
                return base
            body_sha = sha256_hex(body.encode("utf-8"))
            text_mod = body_sha != prov.get("canonical_text_sha256")
            verdict = "MODIFIED_EXTERNAL_DERIVATIVE" if text_mod else "AI_COMPATIBLE_MARKDOWN_VERIFIED"
            base.update(
                {
                    "valid": verdict == "AI_COMPATIBLE_MARKDOWN_VERIFIED",
                    "verdict": verdict,
                    "conformance_level": "C3" if verdict == "AI_COMPATIBLE_MARKDOWN_VERIFIED" else "C0",
                    "doc_id": prov.get("doc_id"),
                    "version_number": prov.get("version_number"),
                    "version_digest": prov.get("version_digest"),
                    "content_digest": prov.get("content_digest"),
                    "issuer_authenticity": sig_eval["issuer_authenticity"],
                    "checks": {"text_modified": text_mod},
                }
            )
        except Exception as exc:
            base["errors"].append(str(exc))
        return base

    base["verdict"] = "PROVENANCE_UNAVAILABLE_EXTERNAL_FILE"
    return base
