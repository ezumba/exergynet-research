"""RFC 8785 (JSON Canonicalization Scheme) deterministic serialization and SHA-256 helpers."""

from __future__ import annotations

import hashlib
import json
import math
from typing import Any

MAX_CANONICAL_JSON_BYTES = 32 * 1024 * 1024  # 32 MiB


class CanonicalError(ValueError):
    """Raised when an object violates deterministic RFC 8785 JCS rules."""


def _es_number_to_string(val: float) -> str:
    """Format IEEE-754 double per ECMAScript / RFC 8785 Section 3.2.2.3."""
    if not math.isfinite(val):
        raise CanonicalError(f"Non-finite float disallowed in EXDF canonical JSON: {val}")
    if val == 0.0:
        return "0"
    sign = "-" if val < 0 else ""
    x = abs(val)
    if x.is_integer() and x < (1 << 53):
        return sign + str(int(x))

    # Python repr(float) produces the shortest decimal round-trip representation
    raw = repr(x)
    if "e" in raw or "E" in raw:
        mant_str, exp_str = raw.lower().split("e", 1)
        exp = int(exp_str)
    else:
        mant_str = raw
        exp = 0

    if "." in mant_str:
        int_part, frac_part = mant_str.split(".", 1)
        digits = (int_part + frac_part).lstrip("0")
        n = len(int_part.lstrip("0")) + exp if int_part.lstrip("0") else exp - (len(frac_part) - len(frac_part.lstrip("0")))
        if not int_part.lstrip("0"):
            digits = frac_part.lstrip("0")
    else:
        digits = mant_str.lstrip("0")
        n = len(digits) + exp

    digits = digits.rstrip("0")
    k = len(digits)

    if k <= n <= 21:
        body = digits + ("0" * (n - k))
    elif 0 < n <= 21:
        body = digits[:n] + "." + digits[n:]
    elif -6 < n <= 0:
        body = "0." + ("0" * (-n)) + digits
    else:
        mant = digits[0] if k == 1 else f"{digits[0]}.{digits[1:]}"
        e = n - 1
        body = f"{mant}e{'+' if e >= 0 else '-'}{abs(e)}"
    return sign + body


def _encode_jcs(val: Any) -> str:
    """Serialize any JSON value directly according to RFC 8785."""
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        return _es_number_to_string(val)
    if isinstance(val, str):
        try:
            val.encode("utf-8", errors="strict")
        except UnicodeEncodeError as exc:
            raise CanonicalError("Invalid UTF-8 surrogate in string") from exc
        return json.dumps(val, ensure_ascii=False, allow_nan=False)
    if isinstance(val, (list, tuple)):
        return "[" + ",".join(_encode_jcs(x) for x in val) + "]"
    if isinstance(val, dict):
        items = []
        for k, v in val.items():
            ks = str(k)
            try:
                k_u16 = ks.encode("utf-16-be", errors="strict")
            except UnicodeEncodeError as exc:
                raise CanonicalError("Invalid UTF-8 surrogate in object key") from exc
            items.append((k_u16, ks, _encode_jcs(v)))
        items.sort(key=lambda t: t[0])
        return "{" + ",".join(f"{json.dumps(ks, ensure_ascii=False)}:{v_enc}" for _, ks, v_enc in items) + "}"
    raise CanonicalError(f"Unsupported type in canonical JSON: {type(val).__name__}")


def canonical_json_bytes(obj: Any) -> bytes:
    """Return RFC 8785 JCS UTF-8 canonical JSON bytes with zero insignificant whitespace."""
    raw = _encode_jcs(obj).encode("utf-8", errors="strict")
    if len(raw) > MAX_CANONICAL_JSON_BYTES:
        raise CanonicalError(f"Canonical JSON exceeds {MAX_CANONICAL_JSON_BYTES} bytes")
    return raw


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_json_hex(obj: Any) -> str:
    return sha256_hex(canonical_json_bytes(obj))
