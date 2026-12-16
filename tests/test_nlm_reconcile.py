import json
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
REG_PATH = REPO_ROOT / "standards" / "EDT-PUB-STD-001" / "nlm-indexing-registry.json"


def test_nlm_indexing_registry_invariants():
    reg = json.loads(REG_PATH.read_text(encoding="utf-8"))
    assert reg["operator_mode"] == "DETERMINISTIC_ZERO_LLM"
    records = reg["records"]
    assert len(records) == reg["unique_indexed_catalog_records"] == 8
    ids = [r["nlm_catalog_id"] for r in records]
    assert len(set(ids)) == 8
    families = {r["benchmark_id"] for r in records}
    assert len(families) == reg["unique_indexed_benchmark_families"] == 6
    hist = [r for r in records if r["is_historical_version"]]
    assert len(hist) == reg["indexed_historical_publication_versions"] == 2
    assert "0003553808" in ids
    for r in records:
        assert r["publication_doi"].startswith("10.5281/zenodo.")
        assert r["nlm_catalog_url"] == f"https://datasetcatalog.nlm.nih.gov/dataset?q={r['nlm_catalog_id']}"
        assert r["http_status"] == 200
