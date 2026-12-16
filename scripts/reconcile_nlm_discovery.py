#!/usr/bin/env python3
"""
Deterministic NIH/NLM Dataset Catalog External Indexing Reconciliation Operator
(EDT-RESEARCH-NLM-DISCOVERY-INTEGRATION-001 Order 8).

Zero LLM calls. Queries https://datasetcatalog.nlm.nih.gov/public/api/v1 and
verifies exact DOI-to-catalog correspondence via Schema.org JSON-LD.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from typing import Any

import os
REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "standards" / "EDT-PUB-STD-001" / "nlm-indexing-registry.json"
CANON_LOCAL = pathlib.Path(os.environ["EDT_CANONICAL_MANIFEST"]) if os.environ.get("EDT_CANONICAL_MANIFEST") else (pathlib.Path.home() / "EDT_PUBLICATION_RECON_002" / "EDT_PUBLICATION_CANONICAL_METADATA_MANIFEST.json")
PUBLIC_CATALOG_URL = "https://exergynet.org/research/publications-catalog.json"

NLM_SEARCH_URL = "https://datasetcatalog.nlm.nih.gov/public/api/v1"
NLM_DATASET_URL = "https://datasetcatalog.nlm.nih.gov/dataset?q="

PREVIOUS_REFRESH_REQUEST_IDS = {
    "0003517067",
    "0003523906",
    "0003538437",
    "0003541307",
    "0003545208",
    "0003545209",
    "0003551810",
}


def _urlopen_retry(req: urllib.request.Request, timeout: int = 20, retries: int = 4):
    last_exc = None
    for attempt in range(retries):
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code >= 500 and attempt < retries - 1:
                time.sleep(1.0 * (attempt + 1))
                continue
            raise
        except Exception as exc:
            last_exc = exc
            if attempt < retries - 1:
                time.sleep(1.0 * (attempt + 1))
                continue
            raise
    raise last_exc


def nlm_post_search(query: str) -> dict[str, Any]:
    body = json.dumps(
        {
            "q": query,
            "page": 1,
            "size": 50,
            "sort": "relevancy",
            "exclude_future": False,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        NLM_SEARCH_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "EDT-NLM-Reconcile-Operator/1.0",
        },
        method="POST",
    )
    with _urlopen_retry(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_nlm_record_jsonld(nlm_id: str) -> tuple[int, dict[str, Any], str]:
    url = f"{NLM_DATASET_URL}{nlm_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "EDT-NLM-Reconcile-Operator/1.0"})
    with _urlopen_retry(req, timeout=20) as resp:
        status = resp.status
        html_txt = resp.read().decode("utf-8", errors="ignore")
    m = re.search(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', html_txt, re.S)
    ld = json.loads(m.group(1)) if m else {}
    return status, ld, url


def load_doi_lookup() -> dict[str, dict[str, Any]]:
    if CANON_LOCAL.is_file():
        canon = json.loads(CANON_LOCAL.read_text(encoding="utf-8"))
        out = {}
        for r in canon["records"]:
            m = r["manifest"]
            out[m["identifiers"]["doi"].lower()] = {
                "benchmark_id": m["benchmark_id"],
                "concept_doi": m["identifiers"]["concept_doi"],
                "publication_version": m["publication_version"],
                "title": m["title"],
                "plain_text": m["scientific_abstract"]["plain_text"],
                "is_historical": m["scientific_integrity"]["status"] == "SUPERSEDED_PRESERVED",
            }
        return out

    req = urllib.request.Request(PUBLIC_CATALOG_URL, headers={"User-Agent": "EDT-NLM-Reconcile-Operator/1.0"})
    with _urlopen_retry(req, timeout=20) as resp:
        cat = json.loads(resp.read().decode("utf-8"))
    out = {}
    for r in cat.get("records", []):
        if r.get("doi"):
            out[r["doi"].lower()] = {
                "benchmark_id": r["benchmark_id"],
                "concept_doi": r.get("concept_doi"),
                "publication_version": r.get("version"),
                "title": r["title"],
                "plain_text": r.get("summary", ""),
                "is_historical": r.get("version_status") in ("Historical", "Erratum"),
            }
    return out


def build_queries(by_doi: dict[str, dict[str, Any]]) -> list[str]:
    queries = [
        'ExergyNet OR "ExergyNet Research" OR "EDT INC" OR "Seven Ezumba" OR "Ezumba, Seven" OR "0009-0008-4212-1739"',
        '"Exergy Dynamic Technologies" OR "EDT-BENCH-001" OR "EDT-BENCH-003" OR "EDT-BENCH-005" OR "EDT-BENCH-006"',
        '"EDT-BENCH-007" OR "EDT-BENCH-008" OR "EDT-BENCH-009" OR "EDT-BENCH-010" OR "EDT-BENCH-011" OR "EDT-BENCH-012"',
        '"EDT-BENCH-013" OR "EDT-BENCH-014" OR "EDT-BENCH-015" OR "EDT-BENCH-022" OR "EXDF-001" OR "EPIES-001"',
    ]
    cdois = sorted({v["concept_doi"] for v in by_doi.values() if v.get("concept_doi")})
    batch: list[str] = []
    for item in sorted(by_doi.keys()) + cdois:
        cand = " OR ".join(f'"{x}"' for x in batch + [item])
        if len(cand) > 175:
            queries.append(" OR ".join(f'"{x}"' for x in batch))
            batch = [item]
        else:
            batch.append(item)
    if batch:
        queries.append(" OR ".join(f'"{x}"' for x in batch))
    return queries


def check_mode() -> int:
    if not REGISTRY_PATH.is_file():
        print("FAIL: nlm-indexing-registry.json missing", file=sys.stderr)
        return 1
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    seen_ids = set()
    errors: list[str] = []

    for r in reg.get("records", []):
        nid = r["nlm_catalog_id"]
        if nid in seen_ids:
            errors.append(f"DUPLICATE_NLM_RECORD:{nid}")
        seen_ids.add(nid)
        if not r["publication_doi"].startswith("10.5281/zenodo."):
            errors.append(f"MISSING_DOI_CORRESPONDENCE:{nid}")
        try:
            st, ld, _ = fetch_nlm_record_jsonld(nid)
            if st != 200:
                errors.append(f"BROKEN_NLM_URL:{nid}:HTTP_{st}")
            ids = json.dumps(ld.get("identifier") or []).lower()
            if r["publication_doi"].lower() not in ids:
                errors.append(f"DOI_MISMATCH:{nid}:{r['publication_doi']}")
        except Exception as exc:
            errors.append(f"NLM_VERIFY_ERROR:{nid}:{exc}")

    if len(seen_ids) != reg.get("unique_indexed_catalog_records"):
        errors.append("AGGREGATE_COUNT_MISMATCH")

    if errors:
        print("NLM CHECK FAILED:", errors, file=sys.stderr)
        return 1
    print(f"NLM CHECK PASS: {len(seen_ids)} unique records, {reg['unique_indexed_benchmark_families']} families.")
    return 0


def discover_mode(apply_updates: bool = False) -> int:
    by_doi = load_doi_lookup()
    now_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    queries = build_queries(by_doi)
    candidates: dict[str, dict[str, Any]] = {}
    for q in queries:
        res = nlm_post_search(q)
        for item in res.get("results") or []:
            ds_url = str(item.get("dataset_url") or "")
            nid = ds_url.split("q=")[-1] if "q=" in ds_url else str(item.get("id", "")).split("/")[-1]
            if nid and nid not in candidates:
                candidates[nid] = item
        time.sleep(0.08)

    verified = []
    for nid in sorted(candidates):
        st, ld, url = fetch_nlm_record_jsonld(nid)
        ids = [str(x).lower() for x in (ld.get("identifier") or [])]
        matched = sorted(d for d in by_doi if any(d in ident for ident in ids))
        if not matched:
            continue
        doi = matched[0]
        cm = by_doi[doi]
        nlm_title = str(ld.get("name") or "").strip()
        is_hist = cm["is_historical"]
        verified.append(
            {
                "benchmark_id": cm["benchmark_id"],
                "publication_doi": doi,
                "concept_doi": cm.get("concept_doi"),
                "nlm_catalog_id": nid,
                "nlm_catalog_url": url,
                "http_status": st,
                "is_historical_version": is_hist,
                "catalog_title": nlm_title,
                "canonical_title": cm["title"],
                "verified_at_utc": now_utc,
            }
        )
        time.sleep(0.08)

    print(
        json.dumps(
            {
                "verified_at_utc": now_utc,
                "unique_indexed_catalog_records": len(verified),
                "unique_indexed_benchmark_families": len({r["benchmark_id"] for r in verified}),
                "nlm_ids": [r["nlm_catalog_id"] for r in verified],
            },
            indent=2,
        )
    )
    if apply_updates:
        REGISTRY_PATH.write_text(
            json.dumps(
                {
                    **json.loads(REGISTRY_PATH.read_text(encoding="utf-8")),
                    "verified_at_utc": now_utc,
                    "unique_indexed_catalog_records": len(verified),
                    "unique_indexed_benchmark_families": len({r["benchmark_id"] for r in verified}),
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="Verify tracked NLM registry against live NLM catalog")
    ap.add_argument("--discover", action="store_true", help="Run full deterministic query sweep against NLM API")
    ap.add_argument("--apply", action="store_true", help="Update tracked registry timestamp/counts")
    args = ap.parse_args()
    if args.discover:
        return discover_mode(apply_updates=args.apply)
    return check_mode()


if __name__ == "__main__":
    raise SystemExit(main())
