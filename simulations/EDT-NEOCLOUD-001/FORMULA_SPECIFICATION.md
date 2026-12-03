# EDT-NEOCLOUD-001 Formula Specification

**Engine Identifier:** `EDT-NEOCLOUD-001-v1.0.0`  
**Execution Model:** Deterministic, browser-local / offline CLI (`HOURS_PER_YEAR = 8760`).

## 1. Input Variables & Clamping Bounds

| Symbol | Parameter | Default (Reference) | Clamped Bounds | Provenance Class |
|---|---|---:|---|---|
| $G$ | `fleetGpus` | Operator baseline | $[0, 10^8]$ (integer) | `ESTIMATED` / Operator-supplied |
| $w_{\text{inf}}$ | `inferenceSharePct` | $60\%$ | $[0, 100]\%$ | `ASSUMED` |
| $w_{\text{pers}}$ | `persistentOfInferencePct` | $50\%$ | $[0, 100]\%$ | `ASSUMED` |
| $e$ | `eligibleSharePct / 100` | $0.30$ | $[0, 1]$ | `ASSUMED` (Training locked at $0\%$) |
| $p$ | `penetrationPct / 100` | $0.50$ | $[0, 1]$ | `ASSUMED` |
| $r_{\text{raw}}$ | `gpuTimeReductionPct / 100` | $0.40$ | $[0, 1]$ | `ASSUMED` (Conservative vs $-88.06\%$ prompt tokens) |
| $c$ | `concurrencyEfficiencyFactor` | $1.00$ | $[0.25, 1.00]$ | `ASSUMED` |
| $u$ | `baselineUtilizationPct / 100` | $0.75$ | $[0, 1]$ | `ASSUMED` |
| $P_{\text{gpu}}$ | `avoidablePowerKw` | $1.50\ \text{kW}$ | $[0, 20]\ \text{kW}$ | `ASSUMED` |
| $\text{PUE}$ | `pueFactor` | $1.00$ | $[1.00, 2.50]$ | `ASSUMED` |
| $\pi_{\text{elec}}$ | `electricityPriceUsdPerKwh` | $\$0.08/\text{kWh}$ | $[0, 5]$ | `ASSUMED` |
| $\pi_{\text{gpu}}$ | `gpuHourRentalRateUsd` | $\$2.50/\text{hr}$ | $[0, 200]$ | `ASSUMED` |
| $\pi_{\text{int}}$ | `integrationCostUsdPerReleasedHr` | $\$0.00/\text{hr}$ (Ref) | $[0, 200]$ | `ASSUMED` |
| $K_{\text{capex}}$ | `capexPerGpuUsd` | $\$40,000$ | $[0, 500,000]$ | `ASSUMED` |

When `deriveEligibleFromInference = true`, $e = (w_{\text{inf}} / 100) \cdot (w_{\text{pers}} / 100)$, preserving $0\%$ eligibility on training workloads.

## 2. Core Deterministic Equations

1. **Effective GPU-Time Reduction on Deployed Eligible Workloads:**
   $$r_{\text{eff}} = r_{\text{raw}} \cdot c$$
2. **Fleet-Wide Computational Time Released Fraction:**
   $$f_{\text{rel}} = e \cdot p \cdot r_{\text{eff}}$$
   At Reference defaults ($e = 0.30, p = 0.50, r_{\text{raw}} = 0.40, c = 1.00$): $f_{\text{rel}} = 0.0600$ ($6.00\%$).
3. **Retained Workload Demand Fraction:**
   $$f_{\text{ret}} = 1 - f_{\text{rel}}$$
4. **Annual Baseline Busy GPU-Hours & Released GPU-Hours:**
   $$H_{\text{busy}} = G \cdot u \cdot 8760$$
   $$H_{\text{rel}} = H_{\text{busy}} \cdot f_{\text{rel}} = G \cdot u \cdot 8760 \cdot f_{\text{rel}}$$
5. **GPU-Equivalent Capacity Released (at Baseline Utilization Duty Cycle):**
   $$G_{\text{equiv}} = \begin{cases} \dfrac{H_{\text{rel}}}{u \cdot 8760} = G \cdot f_{\text{rel}}, & u > 0 \\ 0, & u = 0 \end{cases}$$
6. **Option A — Redeploy Released Capacity (Mutually Exclusive with Option B):**
   $$V_{\text{gross}} = H_{\text{rel}} \cdot \pi_{\text{gpu}}$$
   $$V_{\text{net}} = V_{\text{gross}} - H_{\text{rel}} \cdot \pi_{\text{int}}$$
7. **Option B — Reduce Power Consumption (Mutually Exclusive with Option A):**
   $$E_{\text{kWh}} = H_{\text{rel}} \cdot P_{\text{gpu}} \cdot \text{PUE}, \qquad E_{\text{MWh}} = \frac{E_{\text{kWh}}}{1000}$$
   $$S_{\text{elec}} = E_{\text{kWh}} \cdot \pi_{\text{elec}}$$
   $$P_{\text{avg,MW}} = \frac{E_{\text{kWh}}}{8760 \cdot 1000}$$
8. **Deferred Infrastructure CapEx Lens (Non-Additive Reference):**
   $$C_{\text{defer}} = G_{\text{equiv}} \cdot K_{\text{capex}}$$

## 3. Integrity & Guard Rules

- **Mutual Exclusivity:** $V_{\text{gross}}$ (Option A) and $S_{\text{elec}}$ (Option B) represent alternative allocations of the exact same $H_{\text{rel}}$ and **must never be summed**.
- **Prefill Ceiling Warning:** If $r_{\text{raw}} > (w_{\text{prefill}} / 100) \cdot 0.8806$, the engine emits a non-blocking warning flagging that assumed GPU-time savings exceed the prefill-only bound implied by `EDT-BENCH-003`.
- **Anti-Double-Counting:** Aggregate 5-operator totals ($98,700$ GPU-equivalents / $648.46\text{M}$ GPU-hours / $\$1.62\text{B}$) are illustrative non-deduplicated sums; colocation hosts and cloud tenants overlap unless explicitly deduplicated.
