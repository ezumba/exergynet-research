"""Standalone CLI (`exdf-validator`) for independent EXDF verification & schema checks."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .crypto import TrustRegistry
from .universal import inspect_artifact
from .validator import validate_against_schema


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="exdf-validator", description="Independent EXDF v1.0-RC1 Conformance Validator")
    sub = ap.add_subparsers(dest="cmd", required=True)

    vp = sub.add_parser("verify", help="Inspect and cryptographically verify an EXDF or Universal artifact")
    vp.add_argument("file", help="Path to .exdf, .exdfref, .pdf, .docx, .md, or .json")
    vp.add_argument("--private-key-hex", dest="priv", default=None, help="X25519 private key hex for encrypted .exdf")
    vp.add_argument("--trusted-key-hex", dest="trusted", action="append", default=[], help="Trusted Ed25519 authority public key hex")

    sp = sub.add_parser("validate-schema", help="Validate a JSON instance against a Draft 2020-12 EXDF schema")
    sp.add_argument("schema", help="Schema filename (e.g. exdf-document-v1.schema.json)")
    sp.add_argument("json_file", help="Path to JSON file")

    args = ap.parse_args(argv)
    if args.cmd == "verify":
        reg = None
        if args.trusted:
            reg = TrustRegistry()
            for idx, pk in enumerate(args.trusted):
                reg.register_key(principal=f"trusted_{idx}@example.org", public_hex=pk, key_class="authority_service")
        raw = Path(args.file).read_bytes()
        rep = inspect_artifact(raw, filename=Path(args.file).name, recipient_private_hex=args.priv, trust_registry=reg)
        errs = validate_against_schema(rep, "exdf-verification-report-v1.schema.json")
        if errs:
            rep["errors"].extend(errs)
            rep["valid"] = False
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0 if rep["valid"] else 2

    if args.cmd == "validate-schema":
        inst = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
        errs = validate_against_schema(inst, args.schema)
        print(json.dumps({"valid": len(errs) == 0, "errors": errs}, indent=2))
        return 0 if not errs else 2

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
