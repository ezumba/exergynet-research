#!/usr/bin/env python3
"""CI-safe regression tests for EDT-PUB-STD-001 v1.2 & Authenticated Publication Gate."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from edt_pub_std_001 import (
    canonical_json_bytes,
    compute_canonical_metadata_digest,
    render_abstract_dual,
)
from edt_publication_quality_gate import (
    compute_implementation_artifact_digest,
    compute_publication_arguments_digest,
    evaluate_publication_quality_gate,
)


def make_keypair():
    priv = Ed25519PrivateKey.generate()
    pub_hex = priv.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()
    return priv, pub_hex


def build_signed_fixture(tmp_path: Path):
    reg_file = tmp_path / "registry.json"
    reg_file.write_text(json.dumps({"benchmarks": {"EDT-BENCH-010": {"status": "QUALIFIED"}}}), encoding="utf-8")

    art_file = tmp_path / "report.pdf"
    art_bytes = b"%PDF-1.4\n%EDT-BENCH-010 fixture\n"
    art_file.write_bytes(art_bytes)
    art_sha = hashlib.sha256(art_bytes).hexdigest()

    paragraphs = [
        "This technical dataset and qualification report documents independent kernel build validation for nvdriver v0.2.0 and sealed native baseline telemetry on a Cloud Hyper-V DDA Azure Tesla T4 GPU across n = 128 arithmetic, memory-transfer, and driver lifecycle trials.",
        "Across Linux 6.17.0-1022-azure and 7.0.0-1020-azure kernels, the nvdriver kernel module compiled cleanly and passed 1,942 Rust workspace tests alongside 14/14 uninstallation and stock-driver restoration safety checks. The stock NVIDIA 595.84-open driver baseline achieved 44.72 TFLOPS FP16 Tensor Core and 146.10 GB/s device-to-device bandwidth with zero numerical deviation across controlled validation sweeps.",
        "An independent arithmetic audit reclassified a previously reported 17.7127 TFLOPS FP32 figure as cuBLAS Tensor-Op math mode rather than pure scalar FP32 arithmetic. Stage 2 live kernel module insertion on the TrustedLaunch host remained blocked by UEFI Secure Boot signature enforcement (-EKEYREJECTED), preserving an explicit bounded operational envelope without universal superiority claims.",
    ]
    abs_obj = render_abstract_dual(paragraphs)

    manifest = {
        "schema_version": "EDT-PUB-STD-001-v1.2",
        "benchmark_id": "EDT-BENCH-010",
        "title": "Independent Qualification of nvdriver: GPU Driver Build Validation and Tesla T4 Performance Baseline",
        "resource_type": {
            "edt_object_class": "benchmark_dataset",
            "zenodo_type": "dataset",
            "zenodo_subtype": None,
            "datacite_general": "Dataset",
            "schema_org_type": "Dataset",
        },
        "publication_version": "1.1.0",
        "qualification_status": "QUALIFIED_WITH_LIMITATIONS",
        "publication_date": "2026-12-07",
        "attribution": {
            "creators": [
                {
                    "name": "Ezumba, Seven",
                    "name_type": "Personal",
                    "affiliation": "EDT INC",
                    "orcid": "0009-0008-4212-1739",
                    "role": "ScientificAuthor",
                }
            ],
            "institutional_affiliation": "EDT INC",
            "publisher": "ExergyNet Research",
            "research_brand": "ExergyNet Research",
            "external_engagement_entity": "EDT INC",
            "contact_email": "ai@exergynet.org",
        },
        "scientific_abstract": {**abs_obj, "justified_length_exception": False},
        "keywords": ["nvdriver", "Tesla T4", "GPU driver", "CUDA", "Secure Boot"],
        "license": {
            "primary_spdx": "CC-BY-4.0",
            "commercial_eligible": True,
            "third_party_attributions": [],
        },
        "identifiers": {
            "zenodo_id": "24957002",
            "doi": "10.5281/zenodo.24957002",
            "concept_doi": "10.5281/zenodo.24954707",
            "nlm_dataset_id": "0003541307",
            "canonical_url": "https://exergynet.org/benchmarks/edt-bench-010/",
            "related_identifiers": [],
        },
        "citation": {
            "preferred_citation": "Ezumba, S. (2026). Independent Qualification of nvdriver. ExergyNet Research / EDT INC.",
            "bibtex_key": "ezumba2026nvdriver",
        },
        "research_objects": ["scientific_abstract", "benchmark_dataset"],
        "limitations": [
            "Stage 2 live kernel loading blocked by Secure Boot (-EKEYREJECTED) within the tested host envelope.",
        ],
        "scientific_integrity": {
            "status": "CANONICAL_CURRENT",
            "universal_claim": False,
            "negative_findings_preserved": True,
            "supersedes_dois": [],
        },
        "artifacts": [
            {
                "filename": "report.pdf",
                "sha256": art_sha,
                "size_bytes": len(art_bytes),
                "object_class": "research_report",
            }
        ],
    }

    meta_digest = compute_canonical_metadata_digest(manifest)
    impl_digest = compute_implementation_artifact_digest([str(art_file)])
    args_digest = compute_publication_arguments_digest(meta_digest, impl_digest)

    rev_priv, rev_pub = make_keypair()
    auth_priv, auth_pub = make_keypair()

    rev_body = {
        "reviewId": "rev_ci_001",
        "reviewerAgentId": "sentinel-ci-001",
        "reviewerPublicKeyHex": rev_pub,
        "implementingAgentId": "author-agent-001",
        "implementingSessionId": "sess_author_001",
        "reviewExecutionId": "sess_sentinel_001",
        "implementationDigest": impl_digest,
        "canonicalMetadataDigest": meta_digest,
        "testEvidenceDigest": hashlib.sha256(b"ok").hexdigest(),
        "verdict": "PASS",
        "evidenceRefs": ["evd_ci_001"],
        "findingsSummary": "Verified",
        "signatureAlgorithm": "ed25519",
        "verifiedAt": "2026-12-15T22:00:00Z",
    }
    review = {**rev_body, "reviewSignature": rev_priv.sign(canonical_json_bytes(rev_body)).hex()}

    now = datetime.datetime.now(datetime.timezone.utc)
    env_body = {
        "schema_version": "LNES22_AUTHORITY_V1",
        "decision_ref_id": "ref_ci_001",
        "principal": "author-agent-001",
        "decision": "ALLOW",
        "arguments_digest": args_digest,
        "issued_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "expires_at": (now + datetime.timedelta(minutes=30)).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    envelope = {**env_body, "signature_algorithm": "ed25519", "signature": auth_priv.sign(canonical_json_bytes(env_body)).hex()}

    gov = {
        "publication_authorized": True,
        "disclosure_cleared": True,
        "authorization_ref": "ref_ci_001",
        "authoring_agent_id": "author-agent-001",
        "authoring_session_id": "sess_author_001",
        "trusted_reviewer_public_keys": [rev_pub],
        "expected_lnes22_pubkey_hex": auth_pub,
        "independent_review_record": review,
        "lnes22_decision_envelope": envelope,
    }
    return manifest, gov, reg_file


def test_authenticated_gate_pass_and_personal_author_preserved(tmp_path):
    manifest, gov, reg_file = build_signed_fixture(tmp_path)
    res = evaluate_publication_quality_gate(
        manifest, private_governance=gov, registry_path=reg_file, artifact_base_dir=tmp_path, lnes22_url=None
    )
    assert res["overall_status"] == "PASS", res["failures"]
    assert res["controls_passed"] == 16


def test_fail_closed_controls(tmp_path):
    manifest, gov, reg_file = build_signed_fixture(tmp_path)
    gov["simulated"] = True
    res = evaluate_publication_quality_gate(
        manifest, private_governance=gov, registry_path=reg_file, artifact_base_dir=tmp_path, lnes22_url=None
    )
    assert res["overall_status"] == "FAIL"
    assert any("SIMULATED_OR_TEST_AUTHORIZATION_REJECTED" in f for f in res["failures"])

    manifest2, gov2, reg_file2 = build_signed_fixture(tmp_path)
    gov2["revoked_decision_refs"] = ["ref_ci_001"]
    res2 = evaluate_publication_quality_gate(
        manifest2, private_governance=gov2, registry_path=reg_file2, artifact_base_dir=tmp_path, lnes22_url=None
    )
    assert any("LNES22_DECISION_REF_REVOKED" in f for f in res2["failures"])
