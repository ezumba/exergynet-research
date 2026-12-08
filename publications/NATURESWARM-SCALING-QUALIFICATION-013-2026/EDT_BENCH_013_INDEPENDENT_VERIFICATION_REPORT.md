# EDT-BENCH-013-NATURESWARM Independent Verification Report

**Verified (UTC):** 2026-12-08T02:12:11.634938+00:00
**Sealed Protocol SHA-256:** `3aaf1e8daf15dc68fd9e4176763d12731188e4c36357dd7deee39e88ff9ab52e`
**Total Episodes Audited:** 39 (`36` completed, `3` preserved infrastructure failures)
**Recomputed Cost Mismatches:** `0` (0 discrepancies)

## Paired Comparative Outcomes (`simple`, `seed=0`, `vanguard-pro`)

### n_8
- `ARM_A_COORDINATOR`: `{"status": "COMPLETED", "score": 0.7222222222222222, "llm_calls": 22, "total_decisions": 22, "wal_elided": 0, "total_tokens": 22854, "list_tariff_cost_usd": 0.111564, "cost_per_verified_outcome_usd": 0.154473, "lnes22_checks": 0}`
- `ARM_B_NATURESWARM`: `{"status": "COMPLETED", "score": 0.9444444444444444, "llm_calls": 77, "total_decisions": 77, "wal_elided": 0, "total_tokens": 95085, "list_tariff_cost_usd": 0.446868, "cost_per_verified_outcome_usd": 0.473154, "lnes22_checks": 0}`
- `ARM_C_GEN0_COORD`: `{"status": "COMPLETED", "score": 0.7222222222222222, "llm_calls": 22, "total_decisions": 22, "wal_elided": 0, "total_tokens": 22854, "list_tariff_cost_usd": 0.111564, "cost_per_verified_outcome_usd": 0.154473, "lnes22_checks": 0}`
- `ARM_C_GEN0_NS`: `{"status": "COMPLETED", "score": 0.9444444444444444, "llm_calls": 77, "total_decisions": 77, "wal_elided": 0, "total_tokens": 95085, "list_tariff_cost_usd": 0.446868, "cost_per_verified_outcome_usd": 0.473154, "lnes22_checks": 0}`
- `ARM_D_GEN1_COLD`: `{"status": "COMPLETED", "score": 0.8888888888888888, "llm_calls": 81, "total_decisions": 81, "wal_elided": 0, "total_tokens": 102207, "list_tariff_cost_usd": 0.46878, "cost_per_verified_outcome_usd": 0.527378, "lnes22_checks": 0}`
- `ARM_E1_GEN1_MATURE_REPEAT`: `{"status": "COMPLETED", "score": 1.0, "llm_calls": 46, "total_decisions": 96, "wal_elided": 50, "total_tokens": 57997, "list_tariff_cost_usd": 0.272452, "cost_per_verified_outcome_usd": 0.272452, "lnes22_checks": 0}`
- `ARM_F_NS_EXERGYNET`: `{"status": "COMPLETED", "score": 1.0, "llm_calls": 46, "total_decisions": 96, "wal_elided": 50, "total_tokens": 57997, "list_tariff_cost_usd": 0.272452, "cost_per_verified_outcome_usd": 0.272452, "lnes22_checks": 74}`
- `delta_GEN1_MATURE_vs_NATIVE_NS`: `{"score_pp_delta": 5.56, "llm_call_reduction_pct": 40.26, "token_reduction_pct": 39.01, "list_cost_reduction_pct": 39.03}`
- `delta_ARM_F_vs_NATIVE_NS`: `{"score_pp_delta": 5.56, "llm_call_reduction_pct": 40.26, "token_reduction_pct": 39.01, "lnes22_checks": 74}`

### n_32
- `ARM_A_COORDINATOR`: `{"status": "COMPLETED", "score": 0.5, "llm_calls": 25, "total_decisions": 25, "wal_elided": 0, "total_tokens": 87278, "list_tariff_cost_usd": 0.392204, "cost_per_verified_outcome_usd": 0.784408, "lnes22_checks": 0}`
- `ARM_B_NATURESWARM`: `{"status": "COMPLETED", "score": 0.8611111111111112, "llm_calls": 313, "total_decisions": 313, "wal_elided": 0, "total_tokens": 476362, "list_tariff_cost_usd": 2.150332, "cost_per_verified_outcome_usd": 2.49716, "lnes22_checks": 0}`
- `ARM_C_GEN0_COORD`: `{"status": "COMPLETED", "score": 0.5, "llm_calls": 25, "total_decisions": 25, "wal_elided": 0, "total_tokens": 87278, "list_tariff_cost_usd": 0.392204, "cost_per_verified_outcome_usd": 0.784408, "lnes22_checks": 0}`
- `ARM_E_GEN1_MATURE`: `{"status": "COMPLETED", "score": 0.9305555555555556, "llm_calls": 198, "total_decisions": 311, "wal_elided": 113, "total_tokens": 311369, "list_tariff_cost_usd": 1.40834, "cost_per_verified_outcome_usd": 1.51344, "lnes22_checks": 0}`
- `ARM_F_NS_EXERGYNET`: `{"status": "COMPLETED", "score": 0.9305555555555556, "llm_calls": 198, "total_decisions": 311, "wal_elided": 113, "total_tokens": 311369, "list_tariff_cost_usd": 1.40834, "cost_per_verified_outcome_usd": 1.51344, "lnes22_checks": 166}`
- `delta_GEN1_MATURE_vs_NATIVE_NS`: `{"score_pp_delta": 6.94, "llm_call_reduction_pct": 36.74, "token_reduction_pct": 34.64, "list_cost_reduction_pct": 34.51}`
- `delta_ARM_F_vs_NATIVE_NS`: `{"score_pp_delta": 6.94, "llm_call_reduction_pct": 36.74, "token_reduction_pct": 34.64, "lnes22_checks": 166}`

### n_128
- `ARM_A_COORDINATOR`: `{"status": "FAILED_INFRA_OR_TIMEOUT", "score": 0.0, "llm_calls": 0, "total_decisions": 0, "wal_elided": 0, "total_tokens": 0, "list_tariff_cost_usd": 0.0, "cost_per_verified_outcome_usd": null, "lnes22_checks": 0}`
- `ARM_B_NATURESWARM`: `{"status": "COMPLETED", "score": 0.90625, "llm_calls": 1196, "total_decisions": 1196, "wal_elided": 0, "total_tokens": 1916699, "list_tariff_cost_usd": 8.601572, "cost_per_verified_outcome_usd": 9.49139, "lnes22_checks": 0}`
- `ARM_C_GEN0_COORD`: `{"status": "FAILED_INFRA_OR_TIMEOUT", "score": 0.0, "llm_calls": 0, "total_decisions": 0, "wal_elided": 0, "total_tokens": 0, "list_tariff_cost_usd": 0.0, "cost_per_verified_outcome_usd": null, "lnes22_checks": 0}`
- `ARM_C_GEN0_NS`: `{"status": "COMPLETED", "score": 0.90625, "llm_calls": 1196, "total_decisions": 1196, "wal_elided": 0, "total_tokens": 1916699, "list_tariff_cost_usd": 8.601572, "cost_per_verified_outcome_usd": 9.49139, "lnes22_checks": 0}`
- `ARM_E_GEN1_MATURE`: `{"status": "FAILED_INFRA_OR_TIMEOUT", "score": 0.0, "llm_calls": 229, "total_decisions": 488, "wal_elided": 259, "total_tokens": 395281, "list_tariff_cost_usd": 1.777984, "cost_per_verified_outcome_usd": null, "lnes22_checks": 0}`
- `ARM_E_GEN1_MATURE_BOUNDED256`: `{"status": "COMPLETED", "score": 0.9270833333333334, "llm_calls": 899, "total_decisions": 1272, "wal_elided": 373, "total_tokens": 1546433, "list_tariff_cost_usd": 6.918968, "cost_per_verified_outcome_usd": 7.463156, "lnes22_checks": 0}`
- `ARM_F_NS_EXERGYNET_BOUNDED256`: `{"status": "COMPLETED", "score": 0.9270833333333334, "llm_calls": 899, "total_decisions": 1272, "wal_elided": 373, "total_tokens": 1546433, "list_tariff_cost_usd": 6.918968, "cost_per_verified_outcome_usd": 7.463156, "lnes22_checks": 432}`
- `delta_GEN1_MATURE_vs_NATIVE_NS`: `{"score_pp_delta": 2.08, "llm_call_reduction_pct": 24.83, "token_reduction_pct": 19.32, "list_cost_reduction_pct": 19.56}`
- `delta_ARM_F_vs_NATIVE_NS`: `{"score_pp_delta": 2.08, "llm_call_reduction_pct": 24.83, "token_reduction_pct": 19.32, "lnes22_checks": 432}`

## Scaling Law & Stage 3 Projections
```json
{
  "ARM_B_NATIVE_NS": {
    "observed_points": [
      {
        "n": 8,
        "tokens": 95085,
        "list_cost_usd": 0.446868,
        "score": 0.9444444444444444
      },
      {
        "n": 32,
        "tokens": 476362,
        "list_cost_usd": 2.150332,
        "score": 0.8611111111111112
      },
      {
        "n": 128,
        "tokens": 1916699,
        "list_cost_usd": 8.601572,
        "score": 0.90625
      }
    ],
    "token_scaling_exponent_alpha": 1.0833,
    "cost_scaling_exponent_alpha": 1.0667,
    "scaling_regime": "near-linear",
    "projected_512_drones_1ep_vanguard_pro_usd": 38.92,
    "projected_1024_drones_1ep_vanguard_pro_usd": 81.52
  },
  "ARM_E_GEN1_MATURE": {
    "observed_points": [
      {
        "n": 8,
        "tokens": 57997,
        "list_cost_usd": 0.272452,
        "score": 1.0
      },
      {
        "n": 32,
        "tokens": 311369,
        "list_cost_usd": 1.40834,
        "score": 0.9305555555555556
      },
      {
        "n": 128,
        "tokens": 1546433,
        "list_cost_usd": 6.918968,
        "score": 0.9270833333333334
      }
    ],
    "token_scaling_exponent_alpha": 1.1842,
    "cost_scaling_exponent_alpha": 1.1666,
    "scaling_regime": "superlinear",
    "projected_512_drones_1ep_vanguard_pro_usd": 35.16,
    "projected_1024_drones_1ep_vanguard_pro_usd": 78.94
  },
  "ARM_F_NS_EXERGYNET": {
    "observed_points": [
      {
        "n": 8,
        "tokens": 57997,
        "list_cost_usd": 0.272452,
        "score": 1.0
      },
      {
        "n": 32,
        "tokens": 311369,
        "list_cost_usd": 1.40834,
        "score": 0.9305555555555556
      },
      {
        "n": 128,
        "tokens": 1546433,
        "list_cost_usd": 6.918968,
        "score": 0.9270833333333334
      }
    ],
    "token_scaling_exponent_alpha": 1.1842,
    "cost_scaling_exponent_alpha": 1.1666,
    "scaling_regime": "superlinear",
    "projected_512_drones_1ep_vanguard_pro_usd": 35.16,
    "projected_1024_drones_1ep_vanguard_pro_usd": 78.94
  }
}
```
