#!/usr/bin/env python3
"""
EDT-PUB-STD-001 v1.2 — Publication Standard Core Library & Canonical Multi-Format Generators.

Reconciled under EDT-PUBLICATION-QUALITY-REMEDIATION-002:
- Order 3: Preserves Seven Ezumba and co-authors as Personal ScientificAuthors alongside
  institutional affiliation (EDT INC / ExergyNet Research) and Organizational creators
  only where institutionally appropriate.
- Order 4: Preserves technology/system discoverability in concise authoritative titles.
- Order 8: Generates Zenodo, DataCite 4.5, Schema.org, CITATION.cff, and NLM DATMM 6.0.0
  representations strictly from one canonical manifest while preserving resource-type
  and license distinctions.
"""
from __future__ import annotations

import hashlib
import html as html_lib
import json
import re
from pathlib import Path
from typing import Any

import jsonschema

SCHEMA_PATH = Path(__file__).resolve().parent.parent / "standards" / "EDT-PUB-STD-001" / "EDT_PUBLICATION_METADATA_SCHEMA.json"


def load_schema(schema_path: Path = SCHEMA_PATH) -> dict[str, Any]:
    return json.loads(schema_path.read_text(encoding="utf-8"))


def validate_manifest_schema(manifest: dict[str, Any], schema_path: Path = SCHEMA_PATH) -> list[str]:
    schema = load_schema(schema_path)
    validator = jsonschema.Draft202012Validator(schema)
    errors = []
    for err in sorted(validator.iter_errors(manifest), key=lambda e: list(e.path)):
        path = ".".join(str(p) for p in err.path) or "<root>"
        errors.append(f"SCHEMA_ERROR:{path}:{err.message}")
    return errors


def canonical_json_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def compute_canonical_metadata_digest(manifest: dict[str, Any]) -> str:
    return hashlib.sha256(canonical_json_bytes(manifest)).hexdigest()


def render_abstract_dual(paragraphs: list[str]) -> dict[str, Any]:
    """Render clean paragraph-separated HTML and plain text from validated paragraph strings."""
    cleaned = [re.sub(r"\s+", " ", p).strip() for p in paragraphs if p.strip()]
    html_parts = [f"<p>{html_lib.escape(p)}</p>" for p in cleaned]
    html_str = "\n\n".join(html_parts)
    plain_str = "\n\n".join(cleaned)
    words = len(plain_str.split())
    return {
        "paragraphs": cleaned,
        "html": html_str,
        "plain_text": plain_str,
        "word_count": words,
    }


def html_to_plain_text_strict(html_str: str) -> str:
    """Reproduce strict tag-stripping behavior to detect word concatenation across boundaries."""
    text = re.sub(r"<[^>]+>", "", html_str)
    return html_lib.unescape(text)


def detect_tag_concatenation(html_str: str) -> list[str]:
    """Detect missing whitespace/newlines around closing->opening block or list tags."""
    patterns = [
        r"[A-Za-z0-9\)\.\!\?:,;](?:</(?:p|li|ul|ol|div|h[1-6]|tr|td|th|blockquote)>)+<(?:p|li|ul|ol|div|h[1-6]|tr|td|th|blockquote)[^>]*>[A-Za-z0-9]",
        r"</(?:p|li|h[1-6])><(?:p|li|ul|ol|h[1-6])",
    ]
    hits: list[str] = []
    for pat in patterns:
        for m in re.finditer(pat, html_str):
            hits.append(m.group(0))
    return hits


def _zenodo_license_slug(spdx: str | None) -> str | None:
    if not spdx:
        return None
    s = spdx.strip().lower()
    mapping = {
        "cc-by-4.0": "cc-by-4.0",
        "apache-2.0": "apache2.0",
        "apache2.0": "apache2.0",
        "bsd-3-clause": "bsd-3-clause",
        "mit": "mit",
        "zenodo-freetoread-1.0": "zenodo-freetoread-1.0",
    }
    return mapping.get(s, s)


def to_zenodo_metadata(manifest: dict[str, Any]) -> dict[str, Any]:
    rt = manifest["resource_type"]
    creators = []
    for c in manifest["attribution"]["creators"]:
        item: dict[str, Any] = {"name": c["name"]}
        if c.get("affiliation"):
            item["affiliation"] = c["affiliation"]
        if c.get("orcid"):
            item["orcid"] = c["orcid"]
        creators.append(item)

    rel_ids = []
    for r in manifest["identifiers"].get("related_identifiers", []):
        rt_map = {
            "Dataset": "dataset",
            "Report": "publication-report",
            "Software": "software",
            "Preprint": "publication-preprint",
            "Standard": "publication-other",
            "Text": "publication-other",
            "Other": "other",
        }
        rel_val = r["relation_type"]
        rel_camel = rel_val[0].lower() + rel_val[1:]
        rel_ids.append(
            {
                "identifier": r["identifier"],
                "relation": rel_camel,
                "resource_type": rt_map.get(r["resource_type_general"], "other"),
            }
        )

    meta: dict[str, Any] = {
        "title": manifest["title"],
        "upload_type": rt["zenodo_type"],
        "publication_date": manifest["publication_date"],
        "creators": creators,
        "description": manifest["scientific_abstract"]["html"],
        "access_right": "open",
        "keywords": manifest["keywords"],
        "notes": (
            f"Identifier: {manifest['benchmark_id']}. "
            f"Status: {manifest['qualification_status']}. "
            f"Affiliation: {manifest['attribution'].get('institutional_affiliation') or manifest['attribution']['external_engagement_entity']} "
            f"({manifest['attribution']['contact_email']})."
        ),
    }
    if manifest.get("publication_version"):
        meta["version"] = manifest["publication_version"]
    if rel_ids:
        meta["related_identifiers"] = rel_ids
    lic_slug = _zenodo_license_slug(manifest["license"].get("primary_spdx"))
    if lic_slug:
        meta["license"] = lic_slug
    elif manifest["license"].get("preserved_historical_unspecified"):
        meta["license"] = "notspecified"
    if rt["zenodo_type"] == "publication" and rt.get("zenodo_subtype"):
        meta["publication_type"] = rt["zenodo_subtype"]
    return {"metadata": meta}


def to_datacite_json(manifest: dict[str, Any]) -> dict[str, Any]:
    rt = manifest["resource_type"]
    doi = manifest["identifiers"].get("doi") or ""
    prefix, suffix = (doi.split("/", 1) if "/" in doi else ("10.5281", "pending"))
    creators = []
    for c in manifest["attribution"]["creators"]:
        cr: dict[str, Any] = {
            "name": c["name"],
            "nameType": c["name_type"],
            "affiliation": [{"name": c["affiliation"]}] if c.get("affiliation") else [],
            "nameIdentifiers": [],
        }
        if c.get("orcid"):
            cr["nameIdentifiers"].append(
                {
                    "nameIdentifier": f"https://orcid.org/{c['orcid']}",
                    "nameIdentifierScheme": "ORCID",
                    "schemeUri": "https://orcid.org",
                }
            )
        creators.append(cr)

    rel_ids = [
        {
            "relatedIdentifier": r["identifier"],
            "relatedIdentifierType": r["scheme"].upper(),
            "relationType": r["relation_type"],
            "resourceTypeGeneral": r["resource_type_general"],
        }
        for r in manifest["identifiers"].get("related_identifiers", [])
    ]
    attrs: dict[str, Any] = {
        "doi": doi,
        "prefix": prefix,
        "suffix": suffix,
        "identifiers": [
            {
                "identifier": manifest["benchmark_id"],
                "identifierType": "EDT_BENCHMARK_ID",
            }
        ],
        "creators": creators,
        "titles": [{"title": manifest["title"]}],
        "publisher": manifest["attribution"]["publisher"],
        "publicationYear": int(manifest["publication_date"][:4]),
        "subjects": [{"subject": kw} for kw in manifest["keywords"]],
        "dates": [{"date": manifest["publication_date"], "dateType": "Issued"}],
        "language": "en",
        "types": {
            "resourceTypeGeneral": rt["datacite_general"],
            "resourceType": rt["edt_object_class"],
        },
        "relatedIdentifiers": rel_ids,
        "version": manifest["publication_version"],
        "descriptions": [
            {
                "description": manifest["scientific_abstract"]["plain_text"],
                "descriptionType": "Abstract",
            }
        ],
    }
    if manifest["license"].get("primary_spdx"):
        attrs["rightsList"] = [{"rights": manifest["license"]["primary_spdx"], "rightsIdentifier": manifest["license"]["primary_spdx"]}]
    return {"data": {"type": "dois", "attributes": attrs}}


def to_schema_org_jsonld(manifest: dict[str, Any]) -> dict[str, Any]:
    rt = manifest["resource_type"]
    ids = manifest["identifiers"]
    creators = []
    for c in manifest["attribution"]["creators"]:
        if c["name_type"] == "Personal":
            person: dict[str, Any] = {"@type": "Person", "name": c["name"]}
            if c.get("orcid"):
                person["sameAs"] = f"https://orcid.org/{c['orcid']}"
            if c.get("affiliation"):
                person["affiliation"] = {"@type": "Organization", "name": c["affiliation"]}
            creators.append(person)
        else:
            creators.append({"@type": "Organization", "name": c["name"], "url": "https://exergynet.org"})

    ld: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": rt["schema_org_type"],
        "name": manifest["title"],
        "description": manifest["scientific_abstract"]["plain_text"],
        "datePublished": manifest["publication_date"],
        "version": manifest["publication_version"],
        "creator": creators[0] if len(creators) == 1 else creators,
        "publisher": {"@type": "Organization", "name": manifest["attribution"]["publisher"], "url": "https://exergynet.org"},
        "keywords": manifest["keywords"],
    }
    if ids.get("doi"):
        ld["identifier"] = f"https://doi.org/{ids['doi']}"
        ld["sameAs"] = f"https://doi.org/{ids['doi']}"
    if ids.get("canonical_url"):
        ld["url"] = ids["canonical_url"]
    if manifest["license"].get("primary_spdx"):
        ld["license"] = manifest["license"]["primary_spdx"]
    return ld


def to_citation_cff(manifest: dict[str, Any]) -> str:
    authors_lines = []
    for c in manifest["attribution"]["creators"]:
        if c["name_type"] == "Personal":
            if "," in c["name"]:
                fam, giv = [p.strip() for p in c["name"].split(",", 1)]
                authors_lines.append(f"  - family-names: {json.dumps(fam)}\n    given-names: {json.dumps(giv)}")
            else:
                authors_lines.append(f"  - name: {json.dumps(c['name'])}")
            if c.get("orcid"):
                authors_lines[-1] += f"\n    orcid: {json.dumps('https://orcid.org/' + c['orcid'])}"
        else:
            authors_lines.append(f"  - name: {json.dumps(c['name'])}")
    lines = [
        "cff-version: 1.2.0",
        'message: "If you use this publication or artifact, please cite it using the metadata below."',
        f"title: {json.dumps(manifest['title'])}",
        "authors:",
        "\n".join(authors_lines),
        f"version: {json.dumps(manifest['publication_version'])}",
        f"date-released: {json.dumps(manifest['publication_date'])}",
    ]
    if manifest["identifiers"].get("doi"):
        lines.append(f"doi: {json.dumps(manifest['identifiers']['doi'])}")
    if manifest["license"].get("primary_spdx"):
        lines.append(f"license: {json.dumps(manifest['license']['primary_spdx'])}")
    if manifest["identifiers"].get("canonical_url"):
        lines.append(f"url: {json.dumps(manifest['identifiers']['canonical_url'])}")
    return "\n".join(lines) + "\n"


def check_nlm_datmm_6_0_0_compatibility(manifest: dict[str, Any]) -> dict[str, Any]:
    """Verify NIH NLM Dataset Catalog DATMM 6.0.0 compatibility without altering non-dataset types."""
    dc = to_datacite_json(manifest)["data"]["attributes"]
    errors: list[str] = []
    warnings: list[str] = []

    if not dc.get("doi"):
        errors.append("DATMM_MISSING_DOI")
    if not dc.get("titles"):
        errors.append("DATMM_MISSING_TITLE")
    if not dc.get("creators"):
        errors.append("DATMM_MISSING_CREATOR")
    if not dc.get("publicationYear"):
        errors.append("DATMM_MISSING_PUBLICATION_YEAR")
    if not dc.get("descriptions"):
        errors.append("DATMM_MISSING_ABSTRACT_DESCRIPTION")

    desc_text = dc["descriptions"][0]["description"] if dc.get("descriptions") else ""
    wc = len(desc_text.split())
    if wc > 400:
        warnings.append(f"DATMM_LONG_DESCRIPTION_WORD_COUNT:{wc}")

    rt_gen = dc.get("types", {}).get("resourceTypeGeneral")
    dataset_catalog_eligible = rt_gen == "Dataset"
    if not dataset_catalog_eligible:
        warnings.append(f"NON_DATASET_RESOURCE_TYPE_PRESERVED:{rt_gen}")

    return {
        "datmm_version": "6.0.0",
        "compatible": len(errors) == 0,
        "dataset_catalog_eligible": dataset_catalog_eligible,
        "plain_text_word_count": wc,
        "errors": errors,
        "warnings": warnings,
    }
