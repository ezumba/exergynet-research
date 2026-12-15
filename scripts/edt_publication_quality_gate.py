#!/usr/bin/env python3
"""
EDT-PUB-QUALITY-GATE-V2.0 (Authenticated ExergyCode + LNES-22 Edition)

Reconciled under EDT-PUBLICATION-QUALITY-REMEDIATION-002 (Orders 3, 4, 5, 6, 8, 10, 12):
- Integrates directly with ExergyCode's Ed25519 IndependentReviewRecord schema and
  live LNES-22 (:8931) authority verification (decision_ref_id, arguments_digest,
  Ed25519 signature, revocation, UTC expiry, and production_mode check).
- Refuses simulated/test-mode authorizations, self-reviews, forged signatures,
  tampered artifact/metadata digests, expired approvals, and revoked references.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from edt_pub_std_001 import (
    canonical_json_bytes,
    check_nlm_datmm_6_0_0_compatibility,
    compute_canonical_metadata_digest,
    detect_tag_concatenation,
    html_to_plain_text_strict,
    validate_manifest_schema,
)

DEFAULT_REGISTRY_PATH = Path("/mnt/c/Users/ezumb/EDT_MASTER_BENCHMARK_REGISTRY_V1.json")
PINNED_LNES22_URL = "http://127.0.0.1:8931"
PINNED_LNES22_PUBKEY_HEX = "b7caf414660eddf7eda2ae50271a18e160e40b9a6c843440bd76f8d2599c624d"

ORDER_M_AND_DISCLOSURE_PATTERNS = [
    ("ORDER_M_WITHDRAWN_RECORD_1", re.compile(r"\b" + "2472" + "8558" + r"\b")),
    ("ORDER_M_WITHDRAWN_RECORD_2", re.compile(r"\b" + "2472" + "8557" + r"\b")),
    ("ORDER_M_WITHDRAWN_SURFACE", re.compile("research-" + "cdcp" + r"\.html|" + "CDCP_PUBLIC_" + "PAPER_FINAL", re.I)),
    ("ORDER_M_FORBIDDEN_PHYS_1", re.compile(r"\blanda" + r"uer\b", re.I)),
    ("ORDER_M_FORBIDDEN_PHYS_2", re.compile(r"\bcharles\s+(?:h\.\s*)?benn" + r"ett\b|\bbenn" + r"ett\s*\(2003\)", re.I)),
    ("SHIELDED_TRUST_ENTITY", re.compile(r"ezumba\s+dynasty\s+trust|dynasty\s+trust", re.I)),
    ("PROPRIETARY_INTERNAL", re.compile(r"gen1_prod_sidecar|CognitiveJitRuntime|_build_equivalence_key|GovernedSemanticVerifier|attest_live_witness_quorum|biological_proxy", re.I)),
    ("RESTRICTED_SURFACE_FORMALISM", re.compile(r"\\Sigma_" + "J|J_\\\\mathrm\\{select\\}|J_\\\\mathrm\\{verify\\}|\\\\mathcal\\{K\\}_q|U_\\\\mathrm\\{net\\}")),
]

SECRET_AND_PATH_PATTERNS = [
    ("CREDENTIAL_LEAK", re.compile(r"sk-exergy-[0-9a-f]+|AIzaSy[0-9A-Za-z_-]+|AKIA[0-9A-Z]{16}|ghp_[0-9A-Za-z]+|hf_[0-9A-Za-z]+|xoxb-[0-9A-Za-z-]+")),
    ("INTERNAL_HOST_PATH", re.compile(r"/home/edt/|/home/ubuntu/|/mnt/c/|C:\\Users\\")),
    ("INTERNAL_ENDPOINT_IP", re.compile(r"127\.0\.0\.1:\d+|35\.245\.94\.102|34\.56\.246\.214|52\.44\.165\.199")),
]

RAW_MARKDOWN_PATTERNS = [
    ("MARKDOWN_HEADING", re.compile(r"(^|\n)#+\s+")),
    ("MARKDOWN_BOLD", re.compile(r"\*\*")),
    ("MARKDOWN_TABLE", re.compile(r"\|---\|")),
    ("MARKDOWN_BACKTICK", re.compile(r"`")),
]

INTERNAL_TITLE_LEAK_RE = re.compile(
    r"REQUAL[-_]00\d|EDT-SCIENTIFIC-INTEGRITY|CognitionWAL|canonical-vmn212-requalified",
    re.I,
)


def parse_utc_iso(ts: str) -> datetime.datetime | None:
    if not isinstance(ts, str) or not ts.strip():
        return None
    s = ts.strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return dt.astimezone(datetime.timezone.utc)
    except ValueError:
        return None


def verify_ed25519_hex(payload_bytes: bytes, signature_hex: str, pubkey_hex: str) -> bool:
    pub_clean = (pubkey_hex or "").strip().lower()
    sig_clean = (signature_hex or "").strip().lower()
    if not re.match(r"^[0-9a-f]{64}$", pub_clean) or not re.match(r"^[0-9a-f]{128}$", sig_clean):
        return False
    try:
        pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(pub_clean))
        pub.verify(bytes.fromhex(sig_clean), payload_bytes)
        return True
    except (InvalidSignature, ValueError):
        return False


def compute_implementation_artifact_digest(
    mutated_file_paths: list[str],
    delivered_artifacts: list[dict[str, Any]] | None = None,
) -> str:
    """Matches ExergyCode computeImplementationArtifactDigest exactly."""
    files = []
    for p in sorted(mutated_file_paths):
        fp = Path(p)
        if fp.is_file():
            h = hashlib.sha256(fp.read_bytes()).hexdigest()
            files.append(f"{p}:{h}")
        else:
            files.append(f"{p}:missing")
    delivs = []
    for d in sorted(
        [
            x
            for x in (delivered_artifacts or [])
            if x.get("exists") and x.get("nonzeroSize") and x.get("sha256")
        ],
        key=lambda x: str(x["absoluteExportPath"]),
    ):
        delivs.append(f"{d['absoluteExportPath']}:{d['sha256']}")
    return hashlib.sha256(
        json.dumps({"files": files, "delivs": delivs}, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def compute_publication_arguments_digest(canonical_metadata_digest: str, implementation_digest: str) -> str:
    return hashlib.sha256(f"{canonical_metadata_digest}:{implementation_digest}".encode("utf-8")).hexdigest()


def verify_authenticated_independent_review(
    review: dict[str, Any] | None,
    *,
    authoring_agent_id: str,
    authoring_session_id: str,
    current_implementation_digest: str,
    current_metadata_digest: str,
    trusted_reviewer_keys: set[str],
    revoked_reviewer_keys: set[str] | None = None,
) -> tuple[bool, str]:
    if not isinstance(review, dict):
        return False, "INDEPENDENT_REVIEW_RECORD_MISSING"
    reviewer_id = str(review.get("reviewerAgentId") or "").strip()
    exec_id = str(review.get("reviewExecutionId") or "").strip()
    if not reviewer_id or not exec_id:
        return False, "REVIEW_IDENTITY_OR_EXECUTION_MISSING"
    if reviewer_id in {authoring_agent_id, authoring_session_id, review.get("implementingAgentId"), review.get("implementingSessionId")}:
        return False, f"SELF_REVIEW_REJECTED:{reviewer_id}"
    if exec_id in {authoring_session_id, review.get("implementingSessionId")}:
        return False, f"REVIEW_NOT_SEPARATE_EXECUTION:{exec_id}"
    if not review.get("evidenceRefs"):
        return False, "REVIEW_EVIDENCE_REFS_EMPTY"
    if review.get("verdict") != "PASS":
        return False, f"REVIEW_VERDICT_NOT_PASS:{review.get('verdict')}"
    if review.get("implementationDigest") != current_implementation_digest:
        return False, "REVIEW_IMPLEMENTATION_DIGEST_MISMATCH_OR_STALE"
    if review.get("canonicalMetadataDigest") != current_metadata_digest:
        return False, "REVIEW_CANONICAL_METADATA_DIGEST_MISMATCH_OR_STALE"
    pub_hex = str(review.get("reviewerPublicKeyHex") or "").strip().lower()
    if pub_hex in (revoked_reviewer_keys or set()):
        return False, f"REVIEWER_KEY_REVOKED:{pub_hex}"
    if pub_hex not in {k.strip().lower() for k in trusted_reviewer_keys}:
        return False, "REVIEWER_PUBLIC_KEY_NOT_TRUSTED"
    if review.get("signatureAlgorithm") != "ed25519":
        return False, "REVIEW_UNSUPPORTED_SIGNATURE_ALGORITHM"

    unsigned_body = {k: v for k, v in review.items() if k != "reviewSignature" and v is not None}
    if not verify_ed25519_hex(canonical_json_bytes(unsigned_body), str(review.get("reviewSignature") or ""), pub_hex):
        return False, "REVIEW_ED25519_SIGNATURE_INVALID"
    return True, "AUTHENTICATED_INDEPENDENT_REVIEW_VERIFIED"


def verify_lnes22_publication_authority(
    envelope: dict[str, Any] | None,
    *,
    expected_principal: str,
    expected_arguments_digest: str,
    expected_pubkey_hex: str = PINNED_LNES22_PUBKEY_HEX,
    revoked_decision_refs: set[str] | None = None,
    lnes22_url: str | None = PINNED_LNES22_URL,
    now_utc: datetime.datetime | None = None,
) -> tuple[bool, str]:
    if not isinstance(envelope, dict):
        return False, "LNES22_DECISION_ENVELOPE_MISSING"
    if envelope.get("schema_version") != "LNES22_AUTHORITY_V1":
        return False, f"LNES22_UNEXPECTED_SCHEMA:{envelope.get('schema_version')}"
    if envelope.get("signature_algorithm") != "ed25519":
        return False, "LNES22_UNSUPPORTED_SIGNATURE_ALGORITHM"
    ref_id = str(envelope.get("decision_ref_id") or "").strip()
    if not ref_id:
        return False, "LNES22_DECISION_REF_MISSING"
    if ref_id in (revoked_decision_refs or set()):
        return False, f"LNES22_DECISION_REF_REVOKED:{ref_id}"
    if envelope.get("decision") != "ALLOW":
        return False, f"LNES22_DECISION_DENIED:{envelope.get('decision')}"
    if envelope.get("principal") != expected_principal:
        return False, f"LNES22_PRINCIPAL_MISMATCH:{envelope.get('principal')}!={expected_principal}"
    if envelope.get("arguments_digest") != expected_arguments_digest:
        return False, "LNES22_ARGUMENTS_DIGEST_MISMATCH"

    exp_dt = parse_utc_iso(str(envelope.get("expires_at") or ""))
    now = now_utc or datetime.datetime.now(datetime.timezone.utc)
    if exp_dt is None or exp_dt <= now:
        return False, f"LNES22_APPROVAL_EXPIRED:{envelope.get('expires_at')}"

    unsigned = {k: v for k, v in envelope.items() if k not in {"signature", "signature_algorithm"}}
    canonical_payload = canonical_json_bytes(unsigned)
    if not verify_ed25519_hex(canonical_payload, str(envelope.get("signature") or ""), expected_pubkey_hex):
        return False, "LNES22_ED25519_SIGNATURE_INVALID"

    if lnes22_url:
        base = lnes22_url.rstrip("/")
        try:
            with urllib.request.urlopen(f"{base}/v1/authority/health", timeout=5) as r:
                health = json.loads(r.read().decode())
            if health.get("test_mode") is True or health.get("production_mode") is not True:
                return False, "LNES22_NON_PRODUCTION_MODE"
            if str(health.get("authority_public_key_hex") or "").lower() != expected_pubkey_hex.lower():
                return False, "LNES22_AUTHORITY_PUBKEY_MISMATCH"
            with urllib.request.urlopen(f"{base}/v1/authority/decisions/{ref_id}", timeout=5) as r2:
                rec = json.loads(r2.read().decode()).get("decision_ref") or {}
            if rec.get("decision") != "ALLOW":
                return False, f"LNES22_LIVE_DECISION_NOT_ALLOW:{rec.get('decision')}"
            expected_env_pre = {k: v for k, v in unsigned.items() if k != "decision_ref_id"}
            expected_env_digest = hashlib.sha256(canonical_json_bytes(expected_env_pre)).hexdigest()
            if rec.get("envelope_digest") != expected_env_digest:
                return False, "LNES22_LIVE_ENVELOPE_DIGEST_MISMATCH"
            if rec.get("arguments_digest") != expected_arguments_digest:
                return False, "LNES22_LIVE_ARGUMENTS_DIGEST_MISMATCH"
        except urllib.error.HTTPError as exc:
            return False, f"LNES22_LIVE_DECISION_LOOKUP_FAILED:HTTP_{exc.code}"
        except Exception as exc:
            return False, f"LNES22_AUTHORITY_UNREACHABLE:{exc}"

    return True, "LNES22_AUTHORITY_VERIFIED"


def evaluate_publication_quality_gate(
    manifest: dict[str, Any],
    *,
    private_governance: dict[str, Any] | None = None,
    registry_path: Path = DEFAULT_REGISTRY_PATH,
    existing_catalog: list[dict[str, Any]] | None = None,
    artifact_base_dir: Path | None = None,
    lnes22_url: str | None = PINNED_LNES22_URL,
    now_utc: datetime.datetime | None = None,
) -> dict[str, Any]:
    """Run all 16 fail-closed prepublication checks and return structured audit report."""
    controls: dict[str, dict[str, Any]] = {}
    failures: list[str] = []

    def rec(cid: str, name: str, errs: list[str], extra: dict[str, Any] | None = None) -> None:
        ok = len(errs) == 0
        controls[cid] = {"name": name, "passed": ok, "errors": errs, **(extra or {})}
        for e in errs:
            failures.append(f"{cid}:{e}")

    # 1. Schema validation
    c1_errs = validate_manifest_schema(manifest)
    if any(k in manifest for k in ("authorization_token", "trustee_signature", "internal_notes", "private_governance")):
        c1_errs.append("PRIVATE_GOVERNANCE_FIELDS_LEAKED_INTO_PUBLIC_MANIFEST")
    rec("CTRL-01", "Metadata Schema Validation", c1_errs)

    # 2. DOI relationship validation
    c2_errs: list[str] = []
    ids = manifest.get("identifiers") or {}
    doi = ids.get("doi")
    cdoi = ids.get("concept_doi")
    if doi and cdoi and doi == cdoi:
        c2_errs.append("VERSION_DOI_EQUALS_CONCEPT_DOI")
    for ri in ids.get("related_identifiers", []):
        ident = str(ri.get("identifier") or "")
        if "2472" + "8558" in ident or "2472" + "8557" in ident:
            c2_errs.append(f"WITHDRAWN_DOI_IN_RELATED_IDENTIFIERS:{ident}")
        if ri.get("scheme") == "doi" and not re.match(r"^10\.\d+/.+$", ident):
            c2_errs.append(f"INVALID_RELATED_DOI_FORMAT:{ident}")
    rec("CTRL-02", "DOI & Related Identifier Validation", c2_errs)

    # 3. Benchmark registry reconciliation
    c3_errs: list[str] = []
    bid = str(manifest.get("benchmark_id") or "")
    if registry_path.is_file():
        reg = json.loads(registry_path.read_text(encoding="utf-8")).get("benchmarks", {})
        if bid.startswith("EDT-BENCH-"):
            base_bid = re.sub(r"-(?:PIQ|PHYSAI|NVDRIVER-T4|C2C|NATURESWARM|ERGO|COMPETITIVE|PCQ|AEQ|ACQ-L1|R\d+)$", "", bid)
            if bid not in reg and base_bid not in reg and bid[:13] not in reg:
                c3_errs.append(f"UNREGISTERED_BENCHMARK_ID:{bid}")
    else:
        c3_errs.append(f"REGISTRY_FILE_NOT_FOUND:{registry_path}")
    rec("CTRL-03", "Benchmark Registry Reconciliation", c3_errs)

    # 4. Duplicate publication & Order 4 title discoverability
    c4_errs: list[str] = []
    title_str = str(manifest.get("title") or "")
    if INTERNAL_TITLE_LEAK_RE.search(title_str):
        c4_errs.append(f"INTERNAL_OPERATIONAL_TOKEN_IN_TITLE:{title_str}")
    if existing_catalog:
        title_norm = re.sub(r"\s+", " ", title_str).strip().lower()
        for item in existing_catalog:
            item_doi = item.get("doi")
            item_status = str(item.get("status") or "")
            if doi and item_doi == doi and item.get("benchmark_id") != bid:
                c4_errs.append(f"DOI_COLLISION_WITH_OTHER_BENCHMARK:{doi}")
            if (
                item.get("title_norm") == title_norm
                and item.get("benchmark_id") == bid
                and item_doi != doi
                and "SUPERSEDED" not in item_status
                and item_doi not in (manifest.get("scientific_integrity") or {}).get("supersedes_dois", [])
            ):
                c4_errs.append(f"DUPLICATE_ACTIVE_TITLE_WITHOUT_SUPERSESSION:{item_doi}")
    rec("CTRL-04", "Duplicate Publication & Title Discoverability", c4_errs)

    # 5. HTML validity & raw Markdown check
    c5_errs: list[str] = []
    abs_obj = manifest.get("scientific_abstract") or {}
    html_str = str(abs_obj.get("html") or "")
    for pat_name, rx in RAW_MARKDOWN_PATTERNS:
        if rx.search(html_str):
            c5_errs.append(f"RAW_MARKDOWN_IN_HTML:{pat_name}")
    if "<p>" not in html_str or "</p>" not in html_str:
        c5_errs.append("MISSING_PARAGRAPH_HTML_TAGS")
    if "<hr" in html_str.lower():
        c5_errs.append("STACKED_HR_CHANGELOG_PROHIBITED_IN_ABSTRACT")
    if re.search(r"<script|<iframe|<style|onerror=|onload=", html_str, re.I):
        c5_errs.append("UNSAFE_HTML_TAG_OR_HANDLER")
    for tag in ("p", "ul", "ol", "li", "strong", "em"):
        opens = len(re.findall(rf"<{tag}(?:\s|>)", html_str, re.I))
        closes = len(re.findall(rf"</{tag}>", html_str, re.I))
        if opens != closes:
            c5_errs.append(f"UNBALANCED_HTML_TAG:{tag}:{opens}!={closes}")
    rec("CTRL-05", "HTML Validity & Markdown Hygiene", c5_errs)

    # 6. Plain-text readability & Order 10 word-count discipline
    c6_errs: list[str] = []
    plain_str = str(abs_obj.get("plain_text") or "")
    concat_hits = detect_tag_concatenation(html_str)
    if concat_hits:
        c6_errs.append(f"HTML_TAG_STRIP_CONCATENATION:{len(concat_hits)}_HITS")
    stripped_plain = re.sub(r"\s+", " ", html_to_plain_text_strict(html_str)).strip()
    norm_plain = re.sub(r"\s+", " ", plain_str).strip()
    if stripped_plain != norm_plain:
        c6_errs.append("HTML_AND_PLAIN_TEXT_CONTENT_DIVERGENCE")
    wc = len(norm_plain.split())
    if abs_obj.get("word_count") != wc:
        c6_errs.append(f"WORD_COUNT_MISMATCH:declared={abs_obj.get('word_count')}!=actual={wc}")
    if not abs_obj.get("justified_length_exception", False):
        if wc < 115 or wc > 265:
            c6_errs.append(f"ABSTRACT_OUTSIDE_APPROX_150_250_TARGET:{wc}_words")
    elif not abs_obj.get("length_exception_reason"):
        c6_errs.append("MISSING_LENGTH_EXCEPTION_REASON")
    if len(abs_obj.get("paragraphs") or []) < 2:
        c6_errs.append("INSUFFICIENT_PARAGRAPH_BOUNDARIES")
    rec("CTRL-06", "Plain-Text Readability & Abstract Length", c6_errs, {"word_count": wc})

    # 7. Statistical & quantitative consistency
    c7_errs: list[str] = []
    combined_txt = norm_plain + "\n" + " ".join(manifest.get("limitations") or [])
    if not re.search(r"\d+%|\d+\.\d+|n\s*=\s*\d+|\d+-question|\d+\s+question|\d+\s+episodes|\d+\s+trials|\d+\s+tests", combined_txt, re.I):
        c7_errs.append("MISSING_QUANTITATIVE_EVIDENCE_IN_ABSTRACT_OR_LIMITATIONS")
    if not re.search(r"significant|confidence|p\s*=|mcnemar|wilcoxon|bound|limitation|trade-off|scope|envelope", combined_txt, re.I):
        c7_errs.append("MISSING_STATISTICAL_OR_ENVELOPE_QUALIFIER")
    rec("CTRL-07", "Statistical Consistency & Qualification Markers", c7_errs)

    # 8. Resource classification (Order 8: preserve distinctions)
    c8_errs: list[str] = []
    rt = manifest.get("resource_type") or {}
    z_type = rt.get("zenodo_type")
    dc_gen = rt.get("datacite_general")
    so_type = rt.get("schema_org_type")
    expected_map = {
        "dataset": ("Dataset", "Dataset"),
        "publication": ("Report", "ScholarlyArticle"),
        "software": ("Software", "SoftwareSourceCode"),
    }
    if z_type in expected_map:
        exp_dc, exp_so = expected_map[z_type]
        if dc_gen != exp_dc and not (z_type == "publication" and dc_gen in ("Report", "Standard", "Text", "Preprint")):
            c8_errs.append(f"DATACITE_TYPE_MISMATCH:{z_type}->{dc_gen}")
        if so_type != exp_so and not (z_type == "publication" and so_type in ("ScholarlyArticle", "TechArticle")):
            c8_errs.append(f"SCHEMA_ORG_TYPE_MISMATCH:{z_type}->{so_type}")
    datmm_res = check_nlm_datmm_6_0_0_compatibility(manifest)
    if not datmm_res["compatible"]:
        c8_errs.extend(f"DATMM:{e}" for e in datmm_res["errors"])
    rec("CTRL-08", "Resource Classification & DATMM 6.0.0 Alignment", c8_errs, {"datmm": datmm_res})

    # 9. License verification (Order 7/8: preserve historical unspecified without unauthorized mutation)
    c9_errs: list[str] = []
    lic = manifest.get("license") or {}
    if not lic.get("primary_spdx") and lic.get("preserved_historical_unspecified") is not True:
        c9_errs.append("MISSING_PRIMARY_LICENSE")
    for tp in lic.get("third_party_attributions", []):
        if "nc" in str(tp.get("license") or "").lower() and tp.get("commercial_eligible") is True:
            c9_errs.append(f"NONCOMMERCIAL_DATASET_MARKED_COMMERCIAL_ELIGIBLE:{tp.get('name')}")
    rec("CTRL-09", "License Verification & Third-Party Segregation", c9_errs)

    # 10. Artifact integrity
    c10_errs: list[str] = []
    for art in manifest.get("artifacts") or []:
        fn = str(art.get("filename") or "")
        sha = str(art.get("sha256") or "")
        if not re.match(r"^[a-f0-9]{64}$", sha):
            c10_errs.append(f"INVALID_SHA256:{fn}")
        if artifact_base_dir is not None:
            fp = artifact_base_dir / fn
            if not fp.is_file():
                c10_errs.append(f"ARTIFACT_FILE_MISSING:{fn}")
            else:
                actual = hashlib.sha256(fp.read_bytes()).hexdigest()
                if actual != sha:
                    c10_errs.append(f"ARTIFACT_SHA256_MISMATCH:{fn}")
    rec("CTRL-10", "Artifact Manifest & Checksum Integrity", c10_errs)

    # 11. Authorship & Institutional Attribution (Order 3: Personal authorship preserved!)
    c11_errs: list[str] = []
    attr = manifest.get("attribution") or {}
    creators = attr.get("creators") or []
    if not creators:
        c11_errs.append("MISSING_CREATORS")
    for cr in creators:
        cname = str(cr.get("name") or "")
        ctype = cr.get("name_type")
        aff = str(cr.get("affiliation") or "")
        if ctype not in ("Personal", "Organizational"):
            c11_errs.append(f"INVALID_CREATOR_NAME_TYPE:{ctype}")
        if re.search(r"ezumba\s+dynasty\s+trust|dynasty\s+trust", cname + " " + aff, re.I):
            c11_errs.append("SHIELDED_TRUST_ENTITY_IN_CREATORS")
        if cname == "Exergy Dynamic Technologies (EDT) Research":
            c11_errs.append("UNNORMALIZED_CREATOR_VARIANT_USE_EDT_INC_OR_AUTHOR")
    if attr.get("research_brand") != "ExergyNet Research":
        c11_errs.append(f"NON_CANONICAL_RESEARCH_BRAND:{attr.get('research_brand')}")
    if attr.get("external_engagement_entity") != "EDT INC":
        c11_errs.append(f"NON_CANONICAL_ENGAGEMENT_ENTITY:{attr.get('external_engagement_entity')}")
    rec("CTRL-11", "Scientific Authorship & Institutional Attribution", c11_errs)

    # 12. Scientific claim boundaries
    c12_errs: list[str] = []
    si = manifest.get("scientific_integrity") or {}
    if si.get("universal_claim") is not False:
        c12_errs.append("UNIVERSAL_CLAIM_MUST_BE_FALSE")
    if not manifest.get("limitations"):
        c12_errs.append("MISSING_BOUNDED_LIMITATIONS")
    if re.search(r"\b(?:NIH|NLM)\s+(?:endorsed|certified|approved|adopted|validated|funded)\b", combined_txt, re.I):
        c12_errs.append("PROHIBITED_FEDERAL_ENDORSEMENT_CLAIM")
    rec("CTRL-12", "Scientific Claim Boundaries & Non-Endorsement", c12_errs)

    # 13. Intellectual property disclosure review (WHAT-not-HOW & Order M)
    c13_errs: list[str] = []
    public_blob = json.dumps(manifest, ensure_ascii=False)
    for code, rx in ORDER_M_AND_DISCLOSURE_PATTERNS:
        m = rx.search(public_blob)
        if m:
            c13_errs.append(f"{code}:{m.group(0)}")
    rec("CTRL-13", "IP Disclosure Review (WHAT-not-HOW & Order M)", c13_errs)

    # 14. Secret & credential detection
    c14_errs: list[str] = []
    for code, rx in SECRET_AND_PATH_PATTERNS:
        m = rx.search(public_blob)
        if m:
            c14_errs.append(f"{code}:{m.group(0)}")
    rec("CTRL-14", "Secret, Credential & Internal Path Detection", c14_errs)

    # 15. Superseded result identification
    c15_errs: list[str] = []
    if si.get("negative_findings_preserved") is not True:
        c15_errs.append("NEGATIVE_FINDINGS_MUST_BE_PRESERVED")
    if si.get("status") == "SUPERSEDED_PRESERVED" and not si.get("superseded_by_doi"):
        c15_errs.append("SUPERSEDED_RECORD_MISSING_SUPERSEDED_BY_DOI")
    if si.get("supersedes_dois") and not re.search(r"superseded|supersedes|superseding|historical|prior|consolidated", combined_txt, re.I):
        c15_errs.append("MISSING_SUPERSESSION_CONTEXT_IN_ABSTRACT_OR_LIMITATIONS")
    rec("CTRL-15", "Superseded Result Identification & Integrity", c15_errs)

    # 16. Authenticated Publication Authorization (Order 5 fail-closed!)
    c16_errs: list[str] = []
    pg = private_governance or {}
    if pg.get("simulated") is True or pg.get("test_mode") is True:
        c16_errs.append("SIMULATED_OR_TEST_AUTHORIZATION_REJECTED")
    if pg.get("publication_authorized") is not True:
        c16_errs.append("PUBLICATION_NOT_AUTHORIZED")
    if pg.get("disclosure_cleared") is not True:
        c16_errs.append("DISCLOSURE_CLEARANCE_REQUIRED")
    if not str(pg.get("authorization_ref") or "").strip():
        c16_errs.append("MISSING_AUTHORIZATION_REF")

    canon_meta_digest = compute_canonical_metadata_digest(manifest)
    artifact_paths = list(pg.get("artifact_paths") or [])
    if artifact_base_dir is not None and not artifact_paths:
        artifact_paths = [str(artifact_base_dir / a["filename"]) for a in (manifest.get("artifacts") or [])]
    impl_digest = compute_implementation_artifact_digest(
        artifact_paths,
        delivered_artifacts=pg.get("delivered_artifacts"),
    )
    expected_args_digest = compute_publication_arguments_digest(canon_meta_digest, impl_digest)

    rev_ok, rev_reason = verify_authenticated_independent_review(
        pg.get("independent_review_record"),
        authoring_agent_id=str(pg.get("authoring_agent_id") or ""),
        authoring_session_id=str(pg.get("authoring_session_id") or ""),
        current_implementation_digest=impl_digest,
        current_metadata_digest=canon_meta_digest,
        trusted_reviewer_keys=set(pg.get("trusted_reviewer_public_keys") or []),
        revoked_reviewer_keys=set(pg.get("revoked_reviewer_keys") or []),
    )
    if not rev_ok:
        c16_errs.append(rev_reason)

    auth_ok, auth_reason = verify_lnes22_publication_authority(
        pg.get("lnes22_decision_envelope"),
        expected_principal=str(pg.get("authoring_agent_id") or ""),
        expected_arguments_digest=expected_args_digest,
        expected_pubkey_hex=str(pg.get("expected_lnes22_pubkey_hex") or PINNED_LNES22_PUBKEY_HEX),
        revoked_decision_refs=set(pg.get("revoked_decision_refs") or []),
        lnes22_url=lnes22_url,
        now_utc=now_utc,
    )
    if not auth_ok:
        c16_errs.append(auth_reason)

    rec(
        "CTRL-16",
        "Authenticated Publication Authorization (ExergyCode + LNES-22)",
        c16_errs,
        {
            "canonical_metadata_digest": canon_meta_digest,
            "implementation_digest": impl_digest,
            "arguments_digest": expected_args_digest,
        },
    )

    overall_pass = len(failures) == 0
    return {
        "gate_id": "EDT-PUB-QUALITY-GATE-V2.0",
        "gate_edition": "AUTHENTICATED_EXERGYCODE_LNES22",
        "benchmark_id": bid,
        "overall_status": "PASS" if overall_pass else "FAIL",
        "controls_passed": sum(1 for c in controls.values() if c["passed"]),
        "controls_total": 16,
        "controls": controls,
        "failures": failures,
    }
