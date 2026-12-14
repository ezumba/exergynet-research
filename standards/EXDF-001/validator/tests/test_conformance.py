"""EXDF-005 Independent Conformance & Security Vector Test Suite (Zero ExergyNet Dependencies)."""

from __future__ import annotations

import io
import json
import sys
import zipfile
from pathlib import Path

import pytest

VALIDATOR_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(VALIDATOR_ROOT))

from exdf_ref import (
    ExdfDocument,
    ExdfError,
    TrustRegistry,
    canonical_json_bytes,
    check_cognitive_disclosure,
    create_new_version,
    detect_foreign_xdf_conflict,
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
    unpack_portable,
    verify_document_digests,
    verify_document_signatures,
    verify_referenced,
)
from exdf_ref.cli import main as cli_main
from exdf_ref.validator import validate_against_schema


def _sample_doc(*, classification: str = "INTERNAL", processing_mode: str = "enterprise") -> ExdfDocument:
    return ExdfDocument.create(
        title="EXDF Candidate Standard Conformance Sample",
        organization_id="org_acme_interop",
        owner_principal="author@acme.example",
        authors=["Author One <author@acme.example>"],
        classification=classification,
        processing_mode=processing_mode,
        sections=[
            {
                "section_id": "sec_001",
                "title": "1. Scope and Portability",
                "blocks": [
                    {"block_id": "blk_1", "type": "paragraph", "text": "EXDF separates content integrity from rendering."},
                    {"block_id": "blk_2", "type": "table", "headers": ["Format", "Offline"], "rows": [[".exdf", "Yes"], [".exdfref", "No"]]},
                    {"block_id": "blk_3", "type": "math", "latex": "H = \\text{SHA256}(\\text{JCS}(D))", "display": True},
                    {"block_id": "blk_4", "type": "code_block", "language": "json", "code": "{\"schema\": \"exdf.document.v1\"}"},
                    {"block_id": "blk_5", "type": "list", "ordered": True, "items": ["Portability", "Integrity", "Governance"]},
                    {"block_id": "blk_6", "type": "signature_field", "field_type": "signature", "recipient_role": "counterparty"},
                ],
            }
        ],
    )


def test_01_jcs_canonicalization_and_schema_conformance() -> None:
    b1 = canonical_json_bytes({"z": 1.0, "a": -0.0, "nested": {"b": 2, "a": 1}})
    b2 = canonical_json_bytes({"nested": {"a": 1.0, "b": 2}, "a": 0, "z": 1})
    assert b1 == b2 == b'{"a":0,"nested":{"a":1,"b":2},"z":1}'

    doc = _sample_doc()
    assert validate_against_schema(doc.data, "exdf-document-v1.schema.json") == []
    assert verify_document_digests(doc)["valid"] is True


def test_02_portable_clear_and_encrypted_offline_recovery() -> None:
    auth_kp = generate_ed25519_keypair()
    rec_kp = generate_x25519_keypair()
    wrong_kp = generate_x25519_keypair()
    reg = TrustRegistry()
    reg.register_key(principal="authority@acme.example", public_hex=auth_kp.public_hex, key_class="authority_service")

    doc = _sample_doc()
    clear_bytes = pack_portable(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    rep_clear = inspect_artifact(clear_bytes, trust_registry=reg)
    assert rep_clear["valid"] is True
    assert rep_clear["verdict"] == "ORIGINAL_VERIFIED_NATIVE_EXDF"
    assert validate_against_schema(rep_clear, "exdf-verification-report-v1.schema.json") == []

    enc_bytes = pack_portable(
        doc,
        authority_private_hex=auth_kp.private_hex,
        authority_public_hex=auth_kp.public_hex,
        encrypt_recipients=[{"principal": "reader@acme.example", "public_hex": rec_kp.public_hex}],
    )
    rep_enc = inspect_artifact(enc_bytes, recipient_private_hex=rec_kp.private_hex, trust_registry=reg)
    assert rep_enc["valid"] is True
    assert rep_enc["verdict"] == "ORIGINAL_VERIFIED_ENCRYPTED_EXDF"

    rep_wrong = inspect_artifact(enc_bytes, recipient_private_hex=wrong_kp.private_hex, trust_registry=reg)
    assert rep_wrong["valid"] is False
    assert rep_wrong["verdict"] == "DECRYPTION_UNAUTHORIZED"


def test_03_security_vectors_tamper_zip_slip_unmanifested_and_foreign_xdf() -> None:
    auth_kp = generate_ed25519_keypair()
    doc = _sample_doc()
    pkg = pack_portable(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)

    # 1. Tamper canonical/document.json inside ZIP
    buf_tamper = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(pkg), "r") as zin, zipfile.ZipFile(buf_tamper, "w") as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == "canonical/document.json":
                data = data.replace(b"Portability", b"TamperedXXX")
            zout.writestr(info.filename, data)
    rep_tamper = inspect_artifact(buf_tamper.getvalue())
    assert rep_tamper["valid"] is False
    assert rep_tamper["verdict"] == "TAMPERED_ARTIFACT"

    # 2. Unmanifested ZIP entry
    buf_extra = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(pkg), "r") as zin, zipfile.ZipFile(buf_extra, "w") as zout:
        for info in zin.infolist():
            zout.writestr(info.filename, zin.read(info.filename))
        zout.writestr("evil/injected.txt", b"shadow")
    with pytest.raises(ExdfError) as e_extra:
        unpack_portable(buf_extra.getvalue())
    assert e_extra.value.code == "UNMANIFESTED_ZIP_ENTRY"

    # 3. ZIP-slip path traversal
    buf_slip = io.BytesIO()
    with zipfile.ZipFile(buf_slip, "w") as zout:
        zout.writestr("../../etc/passwd", b"root:x:0:0")
    with pytest.raises(ExdfError) as e_slip:
        unpack_portable(buf_slip.getvalue())
    assert e_slip.value.code == "ZIP_SLIP_DETECTED"

    # 4. Foreign .xdf collision rejection
    assert detect_foreign_xdf_conflict(b"XDF:binary_biosignal") == "FOREIGN_XDF_SCCN_BIOSIGNAL"
    assert detect_foreign_xdf_conflict(b'<?xml version="1.0"?><xcap-diff xmlns="urn:ietf:params:xml:ns:xcap-diff"/>') == "FOREIGN_XDF_RFC5874_XCAP_DIFF"
    assert detect_foreign_xdf_conflict(b"<XDF><array/></XDF>") == "FOREIGN_XDF_NASA_XML"
    rep_foreign = inspect_artifact(b"XDF:header")
    assert rep_foreign["verdict"] == "FOREIGN_XDF_CONFLICT"


def test_04_version_non_inheritance_and_key_provenance_separation() -> None:
    signer_kp = generate_ed25519_keypair()
    untrusted_kp = generate_ed25519_keypair()
    reg = TrustRegistry()
    reg.register_key(principal="author@acme.example", public_hex=signer_kp.public_hex)

    doc_v1 = _sample_doc()
    doc_v1.sign(
        signer_principal="author@acme.example",
        signer_kind="HUMAN_ELECTRONIC_SIGNATURE",
        private_hex=signer_kp.private_hex,
        public_hex=signer_kp.public_hex,
    )
    v1_check = verify_document_signatures(doc_v1, trust_registry=reg)
    assert v1_check["valid_for_current_version"] == 1

    # Advance to v2 -> v1 signature MUST be invalidated
    doc_v2 = create_new_version(doc_v1, actor="author@acme.example", title="Revised Title v2")
    v2_check = verify_document_signatures(doc_v2, trust_registry=reg)
    assert v2_check["valid_for_current_version"] == 0
    assert v2_check["invalidated_by_new_version"] == 1

    # Untrusted key separation
    doc_untrusted = _sample_doc()
    doc_untrusted.sign(
        signer_principal="author@acme.example",
        signer_kind="HUMAN_ELECTRONIC_SIGNATURE",
        private_hex=untrusted_kp.private_hex,
        public_hex=untrusted_kp.public_hex,
    )
    u_check = verify_document_signatures(doc_untrusted, trust_registry=reg)
    assert u_check["untrusted_key_signatures"] == 1
    assert u_check["signatures"][0]["crypto_ok"] is True
    assert u_check["signatures"][0]["key_trusted"] is False


def test_05_referenced_exdfref_fail_closed_and_online_resolution() -> None:
    auth_kp = generate_ed25519_keypair()
    doc = _sample_doc()
    ref_manifest = pack_referenced(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    assert validate_against_schema(ref_manifest, "exdfref-manifest-v1.schema.json") == []

    with pytest.raises(ExdfError) as e_off:
        verify_referenced(ref_manifest, remote_fetcher=None)
    assert e_off.value.code == "OFFLINE_RECOVERY_UNAVAILABLE"

    resolved = verify_referenced(ref_manifest, remote_fetcher=lambda _vd: doc.data)
    assert resolved["offline_recoverable"] is False
    assert resolved["document"].version_digest == doc.version_digest


def test_06_universal_wrappers_derivative_detection_and_confidentiality() -> None:
    auth_kp = generate_ed25519_keypair()
    reg = TrustRegistry()
    reg.register_key(principal="authority@acme.example", public_hex=auth_kp.public_hex, key_class="authority_service")

    doc = _sample_doc(classification="INTERNAL")
    pdf_out = export_universal_pdf(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    docx_out = export_universal_docx(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    md_out = export_ai_markdown(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)
    json_out = export_universal_json(doc, authority_private_hex=auth_kp.private_hex, authority_public_hex=auth_kp.public_hex)

    assert validate_against_schema(json_out["object"], "exdf-universal-json-v1.schema.json") == []

    for label, blob, fname in [
        ("UNIVERSAL_PDF_VERIFIED", pdf_out["bytes"], "doc.pdf"),
        ("UNIVERSAL_DOCX_VERIFIED", docx_out["bytes"], "doc.docx"),
        ("AI_COMPATIBLE_MARKDOWN_VERIFIED", md_out["bytes"], "doc.md"),
        ("UNIVERSAL_JSON_VERIFIED", json_out["bytes"], "doc.json"),
    ]:
        rep = inspect_artifact(blob, filename=fname, trust_registry=reg)
        assert rep["valid"] is True
        assert rep["verdict"] == label

    # Strip embedded EXDF from DOCX (simulating external editor resave)
    buf_stripped = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(docx_out["bytes"]), "r") as zin, zipfile.ZipFile(buf_stripped, "w") as zout:
        for info in zin.infolist():
            if info.filename != "exdf/exergy_native.exdf":
                zout.writestr(info.filename, zin.read(info.filename))
    rep_stripped = inspect_artifact(buf_stripped.getvalue(), filename="edited.docx", trust_registry=reg)
    assert rep_stripped["valid"] is False
    assert rep_stripped["verdict"] == "MODIFIED_EXTERNAL_DERIVATIVE"

    # Confidential / Restricted blocks silent plaintext conversion and external AI
    restricted_doc = _sample_doc(classification="RESTRICTED", processing_mode="sovereign")
    with pytest.raises(ExdfError) as e_exp:
        export_universal_pdf(restricted_doc, allow_confidential_export=False)
    assert e_exp.value.code == "PLAINTEXT_DISCLOSURE_AUTHORIZATION_REQUIRED"

    with pytest.raises(ExdfError) as e_ai:
        check_cognitive_disclosure(
            restricted_doc,
            organization_id="org_acme_interop",
            principal="author@acme.example",
            provider_id="local_private",
            is_external_provider=True,
        )
    assert e_ai.value.code == "RESTRICTED_EXTERNAL_BLOCKED"


def test_07_standalone_cli_verify(tmp_path: Path) -> None:
    doc = _sample_doc()
    pkg = pack_portable(doc)
    f = tmp_path / "sample.exdf"
    f.write_bytes(pkg)
    rc = cli_main(["verify", str(f)])
    assert rc == 0
