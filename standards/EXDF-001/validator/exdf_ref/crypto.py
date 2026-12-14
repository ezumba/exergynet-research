"""EXDF-002 Standard Cryptographic Integrity: Ed25519, X25519+HKDF+AES-256-GCM, and Trust Registry."""

from __future__ import annotations

import base64
import os
import time
from dataclasses import dataclass
from typing import Any

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ed25519, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from .canonical import CanonicalError, canonical_json_bytes, sha256_hex

SIG_SUITE_V1 = "ed25519-jcs-sha256-v1"
ENC_SUITE_V1 = "x25519-hkdf-sha256-aes256gcm-v1"
HKDF_INFO_V1 = b"exdf-cek-wrap-v1"
MAX_ENCRYPT_RECIPIENTS = 64


class ExdfCryptoError(Exception):
    """Fail-closed cryptographic error."""


def b64e(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii")


def b64d(text: str) -> bytes:
    return base64.urlsafe_b64decode(text.encode("ascii"))


def derive_key_id(prefix: str, public_key_bytes: bytes) -> str:
    return f"{prefix}:{sha256_hex(public_key_bytes)[:16]}"


@dataclass(frozen=True)
class KeyPair:
    key_id: str
    suite: str
    public_hex: str
    private_hex: str


def generate_ed25519_keypair() -> KeyPair:
    priv = ed25519.Ed25519PrivateKey.generate()
    pub_raw = priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    priv_raw = priv.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw, serialization.NoEncryption())
    return KeyPair(derive_key_id("ed25519", pub_raw), SIG_SUITE_V1, pub_raw.hex(), priv_raw.hex())


def generate_x25519_keypair() -> KeyPair:
    priv = x25519.X25519PrivateKey.generate()
    pub_raw = priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    priv_raw = priv.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw, serialization.NoEncryption())
    return KeyPair(derive_key_id("x25519", pub_raw), ENC_SUITE_V1, pub_raw.hex(), priv_raw.hex())


def ed25519_sign_json(private_hex: str, payload: Any) -> str:
    try:
        priv = ed25519.Ed25519PrivateKey.from_private_bytes(bytes.fromhex(private_hex))
    except Exception as exc:
        raise ExdfCryptoError("Invalid Ed25519 private key") from exc
    return priv.sign(canonical_json_bytes(payload)).hex()


def ed25519_verify_json(public_hex: str, payload: Any, signature_hex: str) -> bool:
    try:
        pub = ed25519.Ed25519PublicKey.from_public_bytes(bytes.fromhex(public_hex))
        sig = bytes.fromhex(signature_hex)
        pub.verify(sig, canonical_json_bytes(payload))
        return True
    except (ValueError, InvalidSignature, CanonicalError):
        return False


def encrypt_envelope(
    plaintext: bytes,
    recipients: list[dict[str, str]],
    *,
    aad_obj: dict[str, Any],
) -> dict[str, Any]:
    if not recipients:
        raise ExdfCryptoError("At least one X25519 recipient is required")
    if len(recipients) > MAX_ENCRYPT_RECIPIENTS:
        raise ExdfCryptoError(f"Recipient count exceeds {MAX_ENCRYPT_RECIPIENTS}")
    cek = os.urandom(32)
    nonce = os.urandom(12)
    aad_bytes = canonical_json_bytes(aad_obj)
    ciphertext = AESGCM(cek).encrypt(nonce, plaintext, aad_bytes)

    wrapped_keys: list[dict[str, str]] = []
    for rec in recipients:
        rec_id = str(rec.get("principal") or rec.get("recipient_id") or "")
        pub_hex = str(rec["public_hex"])
        pub_bytes = bytes.fromhex(pub_hex)
        pub = x25519.X25519PublicKey.from_public_bytes(pub_bytes)
        eph = x25519.X25519PrivateKey.generate()
        eph_pub_raw = eph.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        shared = eph.exchange(pub)
        wrap_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=eph_pub_raw,
            info=HKDF_INFO_V1,
        ).derive(shared)
        wrap_nonce = os.urandom(12)
        wrapped_cek = AESGCM(wrap_key).encrypt(wrap_nonce, cek, aad_bytes)
        wrapped_keys.append(
            {
                "principal": rec_id,
                "key_id": derive_key_id("x25519", pub_bytes),
                "ephemeral_pub_hex": eph_pub_raw.hex(),
                "wrap_nonce_b64": b64e(wrap_nonce),
                "wrapped_cek_b64": b64e(wrapped_cek),
            }
        )

    return {
        "suite": ENC_SUITE_V1,
        "aad": aad_obj,
        "nonce_b64": b64e(nonce),
        "ciphertext_b64": b64e(ciphertext),
        "recipients": wrapped_keys,
    }


def decrypt_envelope(
    envelope: dict[str, Any],
    *,
    private_hex: str,
    expected_principal: str | None = None,
) -> bytes:
    if envelope.get("suite") != ENC_SUITE_V1:
        raise ExdfCryptoError(f"Unsupported encryption suite: {envelope.get('suite')}")
    priv = x25519.X25519PrivateKey.from_private_bytes(bytes.fromhex(private_hex))
    pub_raw = priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    key_id = derive_key_id("x25519", pub_raw)
    aad_bytes = canonical_json_bytes(envelope["aad"])

    matches = [
        rec
        for rec in (envelope.get("recipients") or [])
        if expected_principal is None or rec.get("principal") == expected_principal
    ]
    # Prefer exact key_id match first, then try any eligible recipient entry for key_id format interoperability
    matches.sort(key=lambda r: 0 if r.get("key_id") == key_id else 1)
    for match in matches:
        try:
            eph_pub = x25519.X25519PublicKey.from_public_bytes(bytes.fromhex(match["ephemeral_pub_hex"]))
            shared = priv.exchange(eph_pub)
            wrap_key = HKDF(
                algorithm=hashes.SHA256(),
                length=32,
                salt=bytes.fromhex(match["ephemeral_pub_hex"]),
                info=HKDF_INFO_V1,
            ).derive(shared)
            cek = AESGCM(wrap_key).decrypt(b64d(match["wrap_nonce_b64"]), b64d(match["wrapped_cek_b64"]), aad_bytes)
            return AESGCM(cek).decrypt(b64d(envelope["nonce_b64"]), b64d(envelope["ciphertext_b64"]), aad_bytes)
        except (InvalidTag, ValueError, KeyError):
            continue
    raise ExdfCryptoError("Recipient key not authorized in encrypted EXDF envelope")


class TrustRegistry:
    """Separates cryptographic signature math validity from trusted identity provenance."""

    def __init__(self) -> None:
        self._keys: dict[str, dict[str, Any]] = {}

    def register_key(
        self,
        *,
        principal: str,
        public_hex: str,
        key_class: str = "human_signer",
        org_id: str = "default",
        issuer_id: str = "trust_root",
        expires_at: int | None = None,
    ) -> dict[str, Any]:
        pub_raw = bytes.fromhex(public_hex)
        rec = {
            "key_id": derive_key_id("ed25519", pub_raw),
            "public_hex": public_hex,
            "principal": principal,
            "org_id": org_id,
            "key_class": key_class,
            "issuer_id": issuer_id,
            "issued_at": int(time.time()),
            "expires_at": expires_at,
            "status": "ACTIVE",
            "revoked_at": None,
        }
        self._keys[public_hex] = rec
        return rec

    def revoke_key(self, public_hex: str, reason: str = "KEY_REVOKED") -> None:
        if public_hex in self._keys:
            self._keys[public_hex]["status"] = "REVOKED"
            self._keys[public_hex]["revoked_at"] = int(time.time())
            self._keys[public_hex]["revocation_reason"] = reason

    def evaluate_key(self, public_hex: str, claimed_principal: str | None = None) -> dict[str, Any]:
        rec = self._keys.get(public_hex)
        if not rec:
            return {"provenance_status": "UNTRUSTED_UNKNOWN_KEY", "trusted": False}
        if rec["status"] == "REVOKED":
            return {"provenance_status": "KEY_REVOKED", "trusted": False, "record": rec}
        if rec.get("expires_at") is not None and int(time.time()) > int(rec["expires_at"]):
            return {"provenance_status": "KEY_EXPIRED", "trusted": False, "record": rec}
        if claimed_principal is not None and rec["principal"] != claimed_principal:
            return {"provenance_status": "KEY_PRINCIPAL_MISMATCH", "trusted": False, "record": rec}
        return {"provenance_status": "TRUSTED_REGISTERED", "trusted": True, "record": rec}
