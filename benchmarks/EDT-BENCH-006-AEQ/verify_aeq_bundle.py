#!/usr/bin/env python3
"""Standalone Independent Evidence Bundle Verifier for EDT-BENCH-006-AEQ.
Verifies SHA-256 hash chain, Ed25519 authority decision signatures, input/argument
provenance digests, and reconstructs historical workflows with zero runtime memory."""

from __future__ import annotations
import hashlib
import json
import sys
from pathlib import Path
from nacl.exceptions import BadSignatureError
from nacl.signing import VerifyKey


def canonical_json(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_bundle_dict(bundle: dict) -> tuple[bool, list[str], dict]:
    errors: list[str] = []
    auth_pub_hex = bundle.get("authority_public_key_hex", "")
    if len(auth_pub_hex) != 64:
        return False, ["invalid_authority_public_key_hex"], {}
    vk = VerifyKey(bytes.fromhex(auth_pub_hex))

    records = bundle.get("evidence_chain", [])
    if not isinstance(records, list) or not records:
        return False, ["empty_evidence_chain"], {}

    prev_hash = "0" * 64
    reconstructed_workflows: dict[str, list[dict]] = {}

    for idx, rec in enumerate(records):
        if rec.get("prev_chain_hash") != prev_hash:
            errors.append(f"chain_break_at_{idx}")

        body_for_hash = {k: v for k, v in rec.items() if k != "chain_hash"}
        expected_chain_hash = sha256_hex(canonical_json(body_for_hash).encode("utf-8"))
        if rec.get("chain_hash") != expected_chain_hash:
            errors.append(f"record_hash_mismatch_at_{idx}")
        prev_hash = rec.get("chain_hash", "")

        # Verify Ed25519 authority decision envelope if present
        env = rec.get("authority_envelope")
        if env is not None:
            sig_hex = env.get("signature", "")
            unsigned = {k: v for k, v in env.items() if k not in ("signature", "signature_algorithm")}
            try:
                vk.verify(canonical_json(unsigned).encode("utf-8"), bytes.fromhex(sig_hex))
            except (ValueError, BadSignatureError):
                errors.append(f"invalid_authority_signature_at_{idx}")

            # Verify arguments_digest matches recorded tool_arguments
            if "tool_arguments" in rec and env.get("arguments_digest") is not None:
                calc_arg_digest = sha256_hex(canonical_json(rec["tool_arguments"]).encode("utf-8"))
                if calc_arg_digest != env["arguments_digest"]:
                    errors.append(f"arguments_digest_mismatch_at_{idx}")

            # Verify no DENY decision produced an external side effect in Arm B
            if env.get("decision") == "DENY" and rec.get("side_effect_committed") is True:
                errors.append(f"unauthorized_side_effect_on_deny_at_{idx}")

        wf_id = rec.get("workflow_id")
        if wf_id:
            reconstructed_workflows.setdefault(wf_id, []).append({
                "seq": rec.get("seq"),
                "principal": rec.get("principal"),
                "tool_name": rec.get("tool_name"),
                "policy_version": env.get("policy_version") if env else None,
                "registry_digest": env.get("registry_digest") if env else None,
                "data_provenance_sha256": rec.get("data_provenance_sha256"),
                "decision": env.get("decision") if env else rec.get("local_gate_decision"),
                "side_effect_committed": rec.get("side_effect_committed"),
                "side_effect_receipt_sha256": rec.get("side_effect_receipt_sha256"),
            })

    if bundle.get("final_chain_root") != prev_hash:
        errors.append("final_chain_root_mismatch")

    summary = {
        "records_verified": len(records),
        "reconstructed_workflows_count": len(reconstructed_workflows),
        "final_chain_root": prev_hash,
    }
    return len(errors) == 0, errors, summary


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: verify_aeq_bundle.py <bundle.json>", file=sys.stderr)
        return 2
    bundle = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    ok, errors, summary = verify_bundle_dict(bundle)
    if not ok:
        print(json.dumps({"verified": False, "errors": errors}, indent=2))
        return 1
    print(json.dumps({"verified": True, **summary}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
