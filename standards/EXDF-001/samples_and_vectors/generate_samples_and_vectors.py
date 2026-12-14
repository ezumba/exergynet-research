"""Generate deterministic sample EXDF documents and all 11 conformance security test vectors."""

from __future__ import annotations

import io
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "validator"))

from exdf_ref import (
    ExdfDocument,
    canonical_json_bytes,
    create_new_version,
    export_ai_markdown,
    export_universal_docx,
    export_universal_json,
    export_universal_pdf,
    generate_ed25519_keypair,
    generate_x25519_keypair,
    inspect_artifact,
    pack_portable,
    pack_referenced,
    sha256_hex,
)

SAMPLES_DIR = ROOT / "samples_and_vectors" / "samples"
VECTORS_DIR = ROOT / "samples_and_vectors" / "vectors"


def main() -> None:
    SAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    VECTORS_DIR.mkdir(parents=True, exist_ok=True)

    auth_kp = generate_ed25519_keypair()
    signer_kp = generate_ed25519_keypair()
    rec_kp = generate_x25519_keypair()

    doc = ExdfDocument.create(
        doc_id="exdf_sample_interop_001",
        title="EXDF v1.0-RC1 Interoperability Reference Agreement",
        organization_id="org_reference_interop",
        owner_principal="author@example.org",
        authors=["Reference Author <author@example.org>"],
        classification="INTERNAL",
        processing_mode="enterprise",
        created_at="2026-12-13T00:00:00Z",
        sections=[
            {
                "section_id": "sec_001",
                "title": "1. Portability & Integrity",
                "blocks": [
                    {"block_id": "blk_1", "type": "paragraph", "text": "This reference document validates independent EXDF parsing and verification."},
                    {"block_id": "blk_2", "type": "table", "headers": ["Artifact", "Mode"], "rows": [[".exdf", "Offline Portable"], [".exdfref", "Network Referenced"]]},
                    {"block_id": "blk_3", "type": "math", "latex": "D = \\text{SHA256}(\\text{JCS}(M))", "display": True},
                    {"block_id": "blk_4", "type": "signature_field", "field_type": "signature", "recipient_role": "counterparty"},
                ],
            }
        ],
    )
    doc.sign(
        signer_principal="author@example.org",
        signer_kind="HUMAN_ELECTRONIC_SIGNATURE",
        private_hex=signer_kp.private_hex,
        public_hex=signer_kp.public_hex,
    )

    # Samples
    (SAMPLES_DIR / "sample_canonical_doc.json").write_bytes(canonical_json_bytes(doc.data))
    clear_pkg = pack_portable(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    (SAMPLES_DIR / "sample_clear.exdf").write_bytes(clear_pkg)

    enc_pkg = pack_portable(
        doc,
        authority_private_hex=auth_kp.private_hex,
        authority_public_hex=auth_kp.public_hex,
        encrypt_recipients=[{"principal": "recipient@example.org", "public_hex": rec_kp.public_hex}],
    )
    (SAMPLES_DIR / "sample_encrypted.exdf").write_bytes(enc_pkg)

    ref_pkg = pack_referenced(
        doc,
        retrieval_endpoints=["https://documents.example.org/exdf/objects"],
        authority_private_hex=auth_kp.private_hex,
        authority_public_hex=auth_kp.public_hex,
    )
    (SAMPLES_DIR / "sample_manifest.exdfref").write_bytes(canonical_json_bytes(ref_pkg))

    pdf_out = export_universal_pdf(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    (SAMPLES_DIR / "sample_universal.pdf").write_bytes(pdf_out["bytes"])

    docx_out = export_universal_docx(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    (SAMPLES_DIR / "sample_universal.docx").write_bytes(docx_out["bytes"])

    md_out = export_ai_markdown(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    (SAMPLES_DIR / "sample_ai_compatible.md").write_bytes(md_out["bytes"])

    json_out = export_universal_json(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    (SAMPLES_DIR / "sample_universal.json").write_bytes(json_out["bytes"])

    # Public test keypair fixture (explicitly non-production test key!)
    (SAMPLES_DIR / "test_keys_public_fixture.json").write_text(
        json.dumps(
            {
                "warning": "NON_PRODUCTION_CONFORMANCE_TEST_KEY_FIXTURE_ONLY",
                "authority_ed25519_public_hex": auth_kp.public_hex,
                "signer_ed25519_public_hex": signer_kp.public_hex,
                "recipient_x25519_public_hex": rec_kp.public_hex,
                "recipient_x25519_test_private_hex": rec_kp.private_hex,
            },
            indent=2,
        )
    )

    # 11 Conformance Security Test Vectors
    vectors_meta = []

    def _add_vec(vid: str, fname: str, raw: bytes, expected_valid: bool, expected_verdict: str, desc: str) -> None:
        (VECTORS_DIR / fname).write_bytes(raw)
        vectors_meta.append(
            {
                "vector_id": vid,
                "file": fname,
                "sha256": sha256_hex(raw),
                "expected_valid": expected_valid,
                "expected_verdict": expected_verdict,
                "description": desc,
            }
        )

    _add_vec("VEC-01", "vec_01_valid_clear.exdf", clear_pkg, True, "ORIGINAL_VERIFIED_NATIVE_EXDF", "Valid signed clear portable .exdf")
    _add_vec("VEC-02", "vec_02_valid_encrypted.exdf", enc_pkg, True, "ORIGINAL_VERIFIED_ENCRYPTED_EXDF", "Valid X25519+AES-256-GCM encrypted .exdf")
    _add_vec("VEC-03", "vec_03_valid_exdfref.exdfref", canonical_json_bytes(ref_pkg), True, "REFERENCED_MANIFEST_VERIFIED", "Valid .exdfref manifest failing closed offline")

    # VEC-04: Tampered document inside ZIP
    b_tamper = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(clear_pkg), "r") as zin, zipfile.ZipFile(b_tamper, "w") as zout:
        for info in zin.infolist():
            d = zin.read(info.filename)
            if info.filename == "canonical/document.json":
                d = d.replace(b"Portability", b"TamperedXXX")
            zout.writestr(info.filename, d)
    _add_vec("VEC-04", "vec_04_tampered_content.exdf", b_tamper.getvalue(), False, "TAMPERED_ARTIFACT", "Content mutation inside signed .exdf")

    # VEC-05: Unmanifested ZIP entry
    b_extra = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(clear_pkg), "r") as zin, zipfile.ZipFile(b_extra, "w") as zout:
        for info in zin.infolist():
            zout.writestr(info.filename, zin.read(info.filename))
        zout.writestr("shadow/unmanifested.txt", b"extra")
    _add_vec("VEC-05", "vec_05_unmanifested_entry.exdf", b_extra.getvalue(), False, "TAMPERED_ARTIFACT", "Unmanifested ZIP entry rejected")

    # VEC-06: ZIP-slip traversal
    b_slip = io.BytesIO()
    with zipfile.ZipFile(b_slip, "w") as zout:
        zout.writestr("../../etc/passwd", b"x")
    _add_vec("VEC-06", "vec_06_zip_slip.exdf", b_slip.getvalue(), False, "TAMPERED_ARTIFACT", "ZIP-slip path traversal rejected")

    # VEC-07: Foreign .xdf SCCN collision
    _add_vec("VEC-07", "vec_07_foreign_sccn.xdf", b"XDF:biosignal_stream", False, "FOREIGN_XDF_CONFLICT", "Foreign SCCN XDF binary rejected")

    # VEC-08: Foreign .xdf RFC 5874 xcap-diff collision
    _add_vec("VEC-08", "vec_08_foreign_xcap_diff.xdf", b'<?xml version="1.0"?><xcap-diff xmlns="urn:ietf:params:xml:ns:xcap-diff"/>', False, "FOREIGN_XDF_CONFLICT", "Foreign RFC 5874 XML rejected")

    # VEC-09: Valid Universal PDF
    _add_vec("VEC-09", "vec_09_universal.pdf", pdf_out["bytes"], True, "UNIVERSAL_PDF_VERIFIED", "Valid Universal PDF with embedded native .exdf")

    # VEC-10: Stripped Universal DOCX derivative
    b_stripped = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(docx_out["bytes"]), "r") as zin, zipfile.ZipFile(b_stripped, "w") as zout:
        for info in zin.infolist():
            if info.filename != "exdf/exergy_native.exdf":
                zout.writestr(info.filename, zin.read(info.filename))
    _add_vec("VEC-10", "vec_10_stripped_universal.docx", b_stripped.getvalue(), False, "MODIFIED_EXTERNAL_DERIVATIVE", "Universal DOCX stripped of embedded native EXDF")

    # VEC-11: Version v2 non-inheritance check JSON
    doc_v2 = create_new_version(doc, actor="author@example.org", title="v2 Revision")
    _add_vec("VEC-11", "vec_11_v2_non_inherited.exdf", pack_portable(doc_v2, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex), True, "ORIGINAL_VERIFIED_NATIVE_EXDF", "v2 package retaining v1 signature marked invalidated_by_new_version=1")

    (VECTORS_DIR / "VECTOR_MANIFEST.json").write_text(json.dumps({"standard": "EXDF-005-v1.0-RC1", "vectors": vectors_meta}, indent=2))
    print(f"Generated {len(vectors_meta)} vectors and samples successfully.")


if __name__ == "__main__":
    main()
