# EXDF v1.0-RC1 Developer Quickstart Guide

**Steward:** `EDT INC`  
**Package:** `exdf-validator` (`BSD-3-Clause`, zero ExergyNet dependencies, no implied patent grant)

---

## 1. Install and Run Without ExergyNet

Any developer can parse, create, encrypt, export Universal wrappers, and verify EXDF documents offline using standard Python (`>=3.10`) and standard cryptography (`Ed25519`, `X25519`, `AES-256-GCM`, `SHA-256`).

```bash
cd validator
pip install -e ".[universal,dev]"
pytest -v tests/test_conformance.py
```

## 2. Verify a Portable `.exdf` or Universal PDF/DOCX Offline

```bash
exdf-validator verify ../samples_and_vectors/samples/sample_clear.exdf \
  --trusted-key-hex <AUTHORITY_PUBLIC_HEX>
```

Verify an encrypted `.exdf` offline with a recipient X25519 private key:

```bash
exdf-validator verify ../samples_and_vectors/samples/sample_encrypted.exdf \
  --private-key-hex <RECIPIENT_X25519_PRIVATE_HEX> \
  --trusted-key-hex <AUTHORITY_PUBLIC_HEX>
```

Validate any canonical document JSON against the Draft 2020-12 schema:

```bash
exdf-validator validate-schema exdf-document-v1.schema.json \
  ../samples_and_vectors/samples/sample_canonical_doc.json
```

## 3. Minimal Python Integration

```python
from exdf_ref import ExdfDocument, generate_ed25519_keypair, pack_portable, inspect_artifact

kp = generate_ed25519_keypair()
doc = ExdfDocument.create(
    title="Vendor Interop Agreement",
    owner_principal="legal@vendor.example",
    sections=[{"section_id": "sec_1", "title": "Terms", "blocks": [{"type": "paragraph", "text": "Portable and verifiable."}]}],
)
pkg_bytes = pack_portable(doc, authority_private_hex=kp.private_hex, authority_public_hex=kp.public_hex)
report = inspect_artifact(pkg_bytes)
assert report["valid"] and report["verdict"] == "ORIGINAL_VERIFIED_NATIVE_EXDF"
```
