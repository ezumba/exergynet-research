'use strict';

const assert = require('assert');
const eng = require('./infra-engine.js');

function approx(a, b, tol = 1e-2) {
  assert(Math.abs(a - b) <= tol, `Expected ${a} ≈ ${b} (tol=${tol})`);
}

// 1. Preserved LIQID 001 Standalone Mode (1.8x hardware + 25% additional task energy reduction -> 2.40x, 58.33%)
{
  const res = eng.simulateCombined({
    gpuCount: 30,
    hwEnergyMultiplier: 1.8,
    exergynetTaskEnergyReductionPct: 25
  });
  approx(res.outputs.traditionalProductivity, 1.00);
  approx(res.outputs.liqidOnlyProductivity, 1.80);
  approx(res.outputs.combinedProductivity, 2.40);
  approx(res.outputs.combinedEnergyReductionPct, 58.33);
  assert.strictEqual(res.inputs.hbm3eTotalGb, 30 * 144);
  assert.strictEqual(res.classification, 'CONDITIONAL_SIMULATION_ONLY');
}

// 2. All 10 Company Profiles Validated + Neutral 1.00x Baseline for Non-LIQID Targets
{
  assert.strictEqual(eng.INFRASTRUCTURE_REGISTER.length, 10);
  for (const entry of eng.INFRASTRUCTURE_REGISTER) {
    const prof = eng.getProfile(entry.slug);
    assert.strictEqual(prof.slug, entry.slug);
    if (entry.slug !== 'liqid') {
      assert.strictEqual(prof.hwEnergyMultiplier, 1.00, `${entry.slug} must default to neutral 1.00x HW energy`);
      assert.strictEqual(prof.hwThroughputMultiplier, 1.00, `${entry.slug} must default to neutral 1.00x HW tput`);
    }
    const sim = eng.simulateCompany(entry.slug);
    assert(Number.isFinite(sim.outputs.combinedProductivity) && sim.outputs.combinedProductivity >= 1.0);
    assert(Number.isFinite(sim.outputs.computationalCapacityReleasedPct));
    assert(Number.isFinite(sim.outputs.potentialCapexDeferredUsd));
    assert(Number.isFinite(sim.outputs.potentialOpsCostReductionUsd));
    assert(Number.isFinite(sim.outputs.modeledCostPerCorrectOutcomeUsd));
    assert(sim.outputs.baselineTasksPerGpuHr > 0);
    assert(sim.outputs.combinedTasksPerGpuHr >= sim.outputs.baselineTasksPerGpuHr);
  }
}

// 3. Zero Input Tests (Zero GPUs, Zero Penetration, Zero Utilization, Zero Reduction)
{
  const z0 = eng.simulateCompany('nvidia', { gpuCount: 0 });
  assert.strictEqual(z0.outputs.gpuEquivalentsReleased, 0);
  assert.strictEqual(z0.outputs.annualGpuHoursReleased, 0);
  assert.strictEqual(z0.outputs.baselineAnnualTasks, 0);

  const zPen = eng.simulateCompany('amd', { penetrationPct: 0 });
  assert.strictEqual(zPen.outputs.computationalCapacityReleasedPct, 0);
  approx(zPen.outputs.combinedProductivity, 1.00);

  const zUtil = eng.simulateCompany('dell', { baselineUtilizationPct: 0 });
  assert.strictEqual(zUtil.outputs.annualGpuHoursReleased, 0);
  assert.strictEqual(zUtil.outputs.avoidedKwhConstantWork, 0);

  const zRed = eng.simulateCompany('cisco', { exergynetDemandReductionPct: 0, exergynetTaskEnergyReductionPct: 0 });
  assert.strictEqual(zRed.outputs.computationalCapacityReleasedPct, 0);
  approx(zRed.outputs.combinedProductivity, 1.00);
}

// 4. Maximum Input Tests
{
  const mx = eng.simulateCompany('supermicro', {
    eligibleWorkloadSharePct: 100,
    penetrationPct: 100,
    exergynetDemandReductionPct: 88.06,
    exergynetTaskEnergyReductionPct: 88.06,
    integrationOverheadPct: 0
  });
  approx(mx.outputs.computationalCapacityReleasedPct, 88.06);
  assert(mx.outputs.effectiveInfraProductivityMultiplier > 8.0);
  assert(mx.warnings.length >= 2);
}

// 5. Missing-Data & Invalid-Range Clamping
{
  const inv = eng.simulateCompany('hpe', {
    gpuCount: -50,
    hwEnergyMultiplier: 'bad',
    exergynetDemandReductionPct: 150,
    baselineUtilizationPct: -10,
    acquisitionCostUsd: NaN
  });
  assert.strictEqual(inv.inputs.gpuCount, 0);
  assert.strictEqual(inv.inputs.hwEnergyMultiplier, 1.00);
  assert.strictEqual(inv.inputs.exergynetDemandReductionPct, 88.06);
  assert.strictEqual(inv.inputs.baselineUtilizationPct, 0);
  assert(Number.isFinite(inv.outputs.potentialCapexDeferredUsd));
}

// 6. Invalid Metric Combination Rejection (Order 4 & Order 11)
{
  assert.throws(() => eng.simulateCompany('liqid', { multiplyTokenCompressionByHardwareTokPerWatt: true }), /INVALID_METRIC_COMBINATION/);
  assert.throws(() => eng.simulateCompany('nvidia', { substituteTokenCompressionForEnergy: true }), /INVALID_METRIC_COMBINATION/);
  assert.throws(() => eng.simulateCompany('cisco', { substituteTokenCompressionForNetwork: true }), /INVALID_METRIC_COMBINATION/);
  assert.throws(() => eng.simulateCompany('amd', { requiresMatchedAccuracy: false }), /INVALID_SLA_RELAXATION/);
}

// 7. Factorial Protocol (4-Arm & 2-Arm Fallback) & Deterministic Reproducibility
{
  const f4 = eng.buildFactorialProtocol(true, 'Cisco UCS AI Pod');
  assert.strictEqual(f4.arms.filter(a => a.active).length, 4);
  const f2 = eng.buildFactorialProtocol(false, 'GigaIO Gryf');
  assert.strictEqual(f2.arms.filter(a => a.active).length, 2);

  const a = JSON.stringify(eng.simulateCompany('memverge'));
  const b = JSON.stringify(eng.simulateCompany('memverge'));
  assert.strictEqual(a, b);
}

console.log('ALL_INFRA_ENGINE_TESTS_PASS (7/7 suites across all 10 companies verified)');
