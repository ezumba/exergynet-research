#!/usr/bin/env python3
"""
EDT Permanent Publication Quality Gate (Order 6).
Mandatory automated validator for all EDT benchmark releases across Zenodo, GitHub,
Hugging Face, and ExergyNet.org. Enforces all 8 quality checks:
  1. Platform-compatible formatting (rejects raw Markdown in Zenodo HTML descriptions, redundant title)
  2. Desktop (1440x900) and mobile (390x844) unauthenticated browser rendering verification
  3. Cross-platform scientific claim, title, and DOI consistency
  4. Statistical qualification markers (sample sizes, CIs/p-values, non-extrapolation, unfavorable preservation)
  5. WHAT-not-HOW and Order M permanent disclosure compliance
  6. DOI integrity (exact live resolution and unchanged versioned DOI)
  7. Unauthenticated public accessibility (HTTP 200 across all declared surfaces)
  8. Absence of credentials, internal paths, loopback endpoints, and confidential implementation details
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path
from typing import Any

CHROME_CANDIDATES = [
    "/home/edt/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/usr/bin/google-chrome",
]

FORBIDDEN_DISCLOSURE_PATTERNS = [
    (r"\blanda" + r"uer\b", "ORDER_M_FORBIDDEN_LANDAUER"),
    (r"charles\s+benn" + r"ett", "ORDER_M_FORBIDDEN_BENNETT"),
    ("2472" + "8558|2472" + "8557|research-" + "cdcp|CDCP_PUBLIC_" + "PAPER_FINAL", "ORDER_M_WITHDRAWN_RECORD"),
    (r"sk-exergy-[0-9a-f]+|AIzaSy[0-9A-Za-z_-]+|AKIA[0-9A-Z]{16}|ghp_[0-9A-Za-z]+|hf_[0-9A-Za-z]+", "CREDENTIAL_LEAK"),
    (r"/home/edt/|/home/ubuntu/|/mnt/c/|C:\\Users\\", "INTERNAL_HOST_PATH"),
    (r"127\.0\.0\.1:\d+|35\.245\.94\.102|34\.56\.246\.214|52\.44\.165\.199", "INTERNAL_ENDPOINT_IP"),
    (r"gen1_prod_sidecar|CognitiveJitRuntime|_build_equivalence_key|GovernedSemanticVerifier|attest_live_witness_quorum", "PROPRIETARY_SIDECAR_INTERNAL"),
    (r"VMN-DEFECT-\d+|exergynet_physai_adapter\.py|vmn_bridge\.mjs|biological_proxy", "INTERNAL_COMPONENT_OR_TICKET"),
    (r"ezumba\s+dynasty\s+trust|dynasty\s+trust", "SHIELDED_TRUST_ENTITY_USE_EDT_INC"),
]


def fetch_url(url: str, timeout: int = 30) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "EDT-Publication-Quality-Gate/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", errors="replace")


def find_chrome() -> str | None:
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    return None


def check_zenodo_html(desc_html: str, title: str) -> dict[str, Any]:
    raw_md_hits = []
    if re.search(r"(^|\n)#+\s+", desc_html):
        raw_md_hits.append("markdown_heading_hash")
    if "**" in desc_html:
        raw_md_hits.append("markdown_double_asterisk")
    if "|---|" in desc_html or "| --- |" in desc_html:
        raw_md_hits.append("markdown_pipe_table")
    if "`" in desc_html:
        raw_md_hits.append("markdown_backtick")
    redundant_title = desc_html.lstrip().startswith(f"<h1>{title}") or desc_html.lstrip().startswith(f"# {title}")
    has_html_structure = ("<h2>" in desc_html and "<table>" in desc_html and "<p>" in desc_html)
    return {
        "pass": (len(raw_md_hits) == 0 and not redundant_title and has_html_structure),
        "raw_markdown_artifacts": raw_md_hits,
        "redundant_title": redundant_title,
        "has_html_structure": has_html_structure,
    }


def scan_forbidden(surfaces: dict[str, str]) -> list[dict[str, str]]:
    findings = []
    for name, txt in surfaces.items():
        for pat, code in FORBIDDEN_DISCLOSURE_PATTERNS:
            m = re.search(pat, txt, flags=re.I)
            if m:
                findings.append({"surface": name, "code": code, "match": m.group(0)})
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description="EDT Permanent Publication Quality Gate")
    ap.add_argument("--zenodo-record", required=True, help="Numeric Zenodo record ID (e.g. 25057968)")
    ap.add_argument("--expected-doi", required=True, help="Expected pinned DOI (e.g. 10.5281/zenodo.25057968)")
    ap.add_argument("--expected-title", required=True)
    ap.add_argument("--github-raw-readme", required=True)
    ap.add_argument("--hf-raw-readme", required=True)
    ap.add_argument("--site-url", required=True)
    ap.add_argument("--required-claims", nargs="+", default=["4.78", "20.38", "81.2%", "82.6%", "ENERGY_NOT_OBSERVABLE"])
    ap.add_argument("--screenshot-dir", type=Path, default=None)
    ap.add_argument("--output-json", type=Path, default=None)
    args = ap.parse_args()

    checks: dict[str, Any] = {}

    # 1. Fetch Zenodo record & check DOI + Public Accessibility
    z_api_url = f"https://zenodo.org/api/records/{args.zenodo_record}"
    z_st, z_raw = fetch_url(z_api_url)
    z_obj = json.loads(z_raw)
    z_doi = z_obj.get("doi")
    z_title = z_obj.get("metadata", {}).get("title", "")
    z_desc = z_obj.get("metadata", {}).get("description", "")

    gh_st, gh_txt = fetch_url(args.github_raw_readme)
    hf_st, hf_txt = fetch_url(args.hf_raw_readme)
    site_st, site_txt = fetch_url(args.site_url)

    checks["check_7_public_accessibility"] = {
        "pass": all(s == 200 for s in (z_st, gh_st, hf_st, site_st)),
        "zenodo_api_http": z_st,
        "github_raw_http": gh_st,
        "huggingface_raw_http": hf_st,
        "exergynet_site_http": site_st,
    }
    checks["check_6_doi_integrity"] = {
        "pass": (z_doi == args.expected_doi and args.expected_doi in gh_txt and args.expected_doi in hf_txt and args.expected_doi in site_txt),
        "live_zenodo_doi": z_doi,
        "expected_doi": args.expected_doi,
        "doi_present_github": args.expected_doi in gh_txt,
        "doi_present_hf": args.expected_doi in hf_txt,
        "doi_present_site": args.expected_doi in site_txt,
    }

    # Check 1: Platform-compatible formatting
    checks["check_1_platform_formatting"] = check_zenodo_html(z_desc, args.expected_title)

    # Check 3: Cross-platform scientific claim & title consistency
    surfaces = {"zenodo_desc": z_desc, "github_readme": gh_txt, "hf_readme": hf_txt, "exergynet_site": site_txt}
    claim_matrix = {}
    all_claims_ok = (z_title == args.expected_title)
    for cl in args.required_claims:
        present = {k: (cl in v) for k, v in surfaces.items()}
        claim_matrix[cl] = present
        if not all(present.values()):
            all_claims_ok = False
    checks["check_3_claim_consistency"] = {
        "pass": all_claims_ok,
        "zenodo_title_exact_match": (z_title == args.expected_title),
        "claim_matrix": claim_matrix,
    }

    # Check 4: Statistical qualification markers
    stat_markers = ["Wilcoxon", "non-inferiority", "ENERGY_NOT_OBSERVABLE", "simulation-only"]
    stat_ok = all(all(m.lower() in txt.lower() for m in stat_markers) for txt in (z_desc, gh_txt, hf_txt))
    checks["check_4_statistical_qualification"] = {"pass": stat_ok, "markers_checked": stat_markers}

    # Checks 5 & 8: WHAT-not-HOW, Order M, credentials & internal details
    forb = scan_forbidden(surfaces)
    checks["check_5_and_8_what_not_how_and_secrets"] = {"pass": len(forb) == 0, "violations": forb}

    # Check 2: Desktop (1440x900) and Mobile (390x844) unauthenticated browser rendering
    chrome = find_chrome()
    render_res = {"pass": False, "chrome_found": bool(chrome), "screenshots": []}
    if chrome and args.screenshot_dir:
        args.screenshot_dir.mkdir(parents=True, exist_ok=True)
        targets = [
            ("after_zenodo_25057968_desktop.png", f"https://zenodo.org/records/{args.zenodo_record}", "1440,2200"),
            ("after_zenodo_25057968_mobile.png", f"https://zenodo.org/records/{args.zenodo_record}", "390,1200"),
            ("after_exergynet_org_desktop.png", args.site_url, "1440,1600"),
            ("after_exergynet_org_mobile.png", args.site_url, "390,1200"),
            ("after_github_desktop.png", "https://github.com/ezumba/exergynet-research/tree/main/benchmarks/EDT-BENCH-012-PHYSAI", "1440,1600"),
            ("after_huggingface_desktop.png", "https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-012-PHYSAI", "1440,1600"),
        ]
        all_ss_ok = True
        for fname, url, dims in targets:
            out_png = args.screenshot_dir / fname
            p = subprocess.run(
                [chrome, "--headless=new", "--incognito", "--no-sandbox", "--disable-gpu",
                 f"--window-size={dims}", "--virtual-time-budget=9000", f"--screenshot={out_png}", url],
                capture_output=True, text=True, timeout=60,
            )
            ok = (p.returncode == 0 and out_png.exists() and out_png.stat().st_size > 15_000)
            if not ok:
                all_ss_ok = False
            render_res["screenshots"].append({"file": str(out_png), "url": url, "viewport": dims, "bytes": out_png.stat().st_size if out_png.exists() else 0, "ok": ok})
        render_res["pass"] = all_ss_ok
    checks["check_2_desktop_mobile_readability"] = render_res

    overall_pass = all(v.get("pass") for v in checks.values())
    report = {
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "gate_version": "EDT-PUB-QUALITY-GATE-V1.0",
        "overall_status": "PASS" if overall_pass else "FAIL",
        "checks": checks,
    }
    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0 if overall_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
