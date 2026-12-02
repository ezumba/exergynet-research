"""Standalone qualification tests for EPIES-001-v1.1-RC1 validator in exergynet-research."""
from __future__ import annotations
import json, shutil, sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import epies_verify  # noqa: E402

def test_positive_control_e3_xlmp_38_n500():
    res = epies_verify.validate_bundle(ROOT / "examples/xlmp_rc_v2_gemini38_n500", min_level="E3")
    assert res["ok"] is True
    assert res["certified_level"] == "E3"
    assert res["reconstructed"]["n"] == 500
    assert res["reconstructed"]["correct"] == 394

def test_positive_control_e3_track_c_512():
    res = epies_verify.validate_bundle(ROOT / "examples/track_c_xlmp_rc_v2_rank_compact_512", min_level="E3")
    assert res["ok"] is True
    assert res["certified_level"] == "E3"
    assert res["reconstructed"]["n"] == 60

def test_negative_control_epies_val_001_rejected():
    res = epies_verify.validate_bundle(ROOT / "fixtures/negative_controls/epies_val_001", min_level="E1")
    assert res["ok"] is False
    assert res["certified_level"] == "E0"
    assert len(res["errors"]) >= 8

def test_self_awarded_e4_prohibited(tmp_path):
    dst = tmp_path / "b"
    shutil.copytree(ROOT / "examples/xlmp_rc_v2_gemini38_n500", dst)
    m = json.loads((dst / "submission_manifest.json").read_text(encoding="utf-8"))
    m["certification_claim"]["requested_level"] = "E4"
    (dst / "submission_manifest.json").write_text(json.dumps(m, indent=2), encoding="utf-8")
    res = epies_verify.validate_bundle(dst, min_level="E4")
    assert res["ok"] is False
    assert res["certified_level"] != "E4"

def test_tampered_checksum_rejected(tmp_path):
    dst = tmp_path / "b"
    shutil.copytree(ROOT / "examples/track_c_xlmp_rc_v2_rank_compact_512", dst)
    (dst / "generations.jsonl").write_text((dst / "generations.jsonl").read_text(encoding="utf-8") + "\n", encoding="utf-8")
    res = epies_verify.validate_bundle(dst, min_level="E1")
    assert res["ok"] is False
    assert any("SHA" in e["code"] or "CHECKSUM" in e["code"] for e in res["errors"])
