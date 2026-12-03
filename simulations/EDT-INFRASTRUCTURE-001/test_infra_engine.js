'use strict';

const assert = require('assert');
const eng = require('./infra-engine.js');

function approx(a, b, tol = 1e-2) {
  assert(Math.abs(a - b) <= tol, `Expected ${a} ≈ ${b} (tol=${tol})`);
}

// 1. Exact Section 4 Prototype Numbers (1.8x hardware, 25% additional task energy reduction -> 2.40x, 58.33%)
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

// 2. GPU count changes scale, NOT multiplier
{
  const r4 = eng.simulateCombined({ gpuCount: 4, hwEnergyMultiplier: 1.8, exergynetTaskEnergyReductionPct: 25 });
  const r30 = eng.simulateCombined({ gpuCount: 30, hwEnergyMultiplier: 1.8, exergynetTaskEnergyReductionPct: 25 });
  approx(r4.outputs.combinedProductivity, r30.outputs.combinedProductivity);
  approx(r4.outputs.combinedEnergyReductionPct, r30.outputs.combinedEnergyReductionPct);
  assert(r30.outputs.combinedAnnualTasks > r4.outputs.combinedAnnualTasks);
}

// 3. Zero additional ExergyNet reduction (0%) collapses combined to hardware-only (1.80x)
{
  const z = eng.simulateCombined({ gpuCount: 20, hwEnergyMultiplier: 1.8, exergynetTaskEnergyReductionPct: 0, exergynetDemandReductionPct: 0 });
  approx(z.outputs.combinedProductivity, 1.80);
  approx(z.outputs.incrementalTasksOverHwOnly, 0);
}

// 4. Invalid / Negative / NaN Clamping
{
  const inv = eng.simulateCombined({
    gpuCount: -5,
    hwEnergyMultiplier: 'bad',
    exergynetTaskEnergyReductionPct: 150,
    baselineUtilizationPct: -20
  });
  assert.strictEqual(inv.inputs.gpuCount, 1);
  assert.strictEqual(inv.inputs.hwEnergyMultiplier, 1.8);
  assert.strictEqual(inv.inputs.exergynetTaskEnergyReductionPct, 95);
  assert.strictEqual(inv.inputs.baselineUtilizationPct, 0);
  assert(Number.isFinite(inv.outputs.combinedProductivity));
}

// 5. Register completeness (10 companies) & 4-arm vs 2-arm factorial protocol
{
  assert.strictEqual(eng.INFRASTRUCTURE_REGISTER.length, 10);
  const f4 = eng.buildFactorialProtocol(true);
  assert.strictEqual(f4.arms.filter(a => a.active).length, 4);
  const f2 = eng.buildFactorialProtocol(false);
  assert.strictEqual(f2.arms.filter(a => a.active).length, 2);
}

console.log('ALL_INFRA_ENGINE_TESTS_PASS (5/5 suites verified)');
