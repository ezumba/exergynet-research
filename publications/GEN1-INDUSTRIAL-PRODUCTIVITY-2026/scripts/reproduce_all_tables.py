#!/usr/bin/env python3
import json, jsonschema, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ds = json.loads((ROOT / "dataset/gen1_industrial_public_benchmarks_30.json").read_text())
schema = json.loads((ROOT / "dataset/exergynet_research_result.schema.json").read_text())
jsonschema.validate(instance=ds, schema=schema)
print(f"Schema validation PASS: {len(ds['records'])} records.")

agg = json.loads((ROOT / "dataset/aggregate_summary_tables.json").read_text())
r2 = agg["core_r2_unseen"]["arms"]
pi_c = r2["Conventional"]["prod_correct"] / r2["Conventional"]["c_life"]
pi_g0 = r2["GEN0"]["prod_correct"] / r2["GEN0"]["c_life"]
pi_g1 = r2["GEN1_Cold"]["prod_correct"] / r2["GEN1_Cold"]["c_life"]
pi_g1m = r2["GEN1_Mature"]["prod_correct"] / r2["GEN1_Mature"]["c_life"]
print(f"CORE R2 Pi: Conv={pi_c:.4f}, GEN0={pi_g0:.4f}, GEN1_Cold={pi_g1:.4f} ({pi_g1/pi_c:.4f}x Conv, {pi_g1/pi_g0:.4f}x GEN0), GEN1_Mat={pi_g1m:.4f}")
print(f"CORE R2 Debit Red: {100*(1 - r2['GEN1_Cold']['c_infer']/r2['GEN0']['c_infer']):.3f}%, Call Red: {100*(1 - r2['GEN1_Cold']['calls']/r2['GEN0']['calls']):.3f}%")

for mult in (1, 10, 100):
    c_life_s = r2["GEN1_Cold"]["c_infer"] + mult * r2["GEN1_Cold"]["c_infra_modeled"]
    pi_s = r2["GEN1_Cold"]["prod_correct"] / c_life_s
    print(f"Sensitivity {mult:3d}x infra (${mult*r2['GEN1_Cold']['c_infra_modeled']:.6f}): C_life=${c_life_s:.6f}, Pi={pi_s:.4f}, Ratio={pi_s/pi_c:.4f}x")

m5 = agg["five_model_canonical_portability"]["models"]
c5_tot = sum(v["conv_usd"] for v in m5.values())
g5_tot = sum(v["gen1_usd"] for v in m5.values())
print(f"5-Model Canonical: Conv=${c5_tot:.6f}, GEN1=${g5_tot:.6f}, Reduction={100*(1-g5_tot/c5_tot):.2f}%")

acq = agg["acq_004_v2_tesla_t4_nvml"]
print(f"ACQ-004 V2 J/correct: Conv={acq['conventional']['j_per_correct']:.4f}, GEN0={acq['gen0_xlmp']['j_per_correct']:.4f}, Cold={acq['gen1_cold']['j_per_correct']:.4f}, MatGross={acq['gen1_mature']['total_j_per_correct']:.4f}, MatMarg={acq['gen1_mature']['marginal_j_per_correct']:.4f}")
print(f"ACQ-004 V2 Reductions: per-item={100*(1-acq['gen1_mature']['total_measured_lifecycle_j_per_item']/acq['conventional']['j_per_item']):.2f}%, per-correct={100*(1-acq['gen1_mature']['total_j_per_correct']/acq['conventional']['j_per_correct']):.2f}%")
