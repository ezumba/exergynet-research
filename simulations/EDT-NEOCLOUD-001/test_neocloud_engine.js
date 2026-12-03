'use strict';

const assert = require('assert');
const engine = require('./sim-engine.js');

function approxEqual(a, b, tol = 1e-6) {
  assert(Math.abs(a - b) <= tol, `Expected ${a} ≈ ${b} (tol=${tol})`);
}

// 1. Exact CoreWeave Reference Reproduction (Section 3)
{
  const cw = engine.simulate({
    fleetGpus: 1000000,
    eligibleSharePct: 30,
    penetrationPct: 50,
    gpuTimeReductionPct: 40,
    baselineUtilizationPct: 75,
    avoidablePowerKw: 1.5,
    electricityPriceUsdPerKwh: 0.08,
    gpuHourRentalRateUsd: 2.50
  });
  approxEqual(cw.outputs.fleetTimeReleasedPct, 6.00);
  approxEqual(cw.outputs.retainedDemandPct, 94.00);
  approxEqual(cw.outputs.gpuEquivalentsReleased, 60000);
  approxEqual(cw.outputs.annualGpuHoursReleased, 394200000);
  approxEqual(cw.outputs.optionA.grossRentalValueUsd, 985500000);
  approxEqual(cw.outputs.optionB.annualEnergyAvoidedMwh, 591300);
  approxEqual(cw.outputs.optionB.annualElectricitySavingsUsd, 47304000);
  assert.strictEqual(cw.outputs.optionA.mutuallyExclusiveWithOptionB, true);
  assert.strictEqual(cw.outputs.optionB.mutuallyExclusiveWithOptionA, true);
  assert.strictEqual(cw.classification, 'SIMULATED');
}

// 2. Exact Section 4 Comparative Economics Across 5 Operators
{
  const expected = [
    ['coreweave', 1000000, 60000, 394200000, 985500000],
    ['crusoe', 400000, 24000, 157680000, 394200000],
    ['nebius', 160000, 9600, 63072000, 157680000],
    ['lambda', 50000, 3000, 19710000, 49275000],
    ['fluidstack', 35000, 2100, 13797000, 34492500]
  ];
  let sumGpus = 0;
  let sumHrs = 0;
  let sumUsd = 0;
  for (const [slug, gpus, expEquiv, expHrs, expUsd] of expected) {
    const op = engine.getOperator(slug);
    assert(op, `Operator ${slug} missing`);
    assert.strictEqual(op.modeledGpus, gpus);
    const res = engine.simulate({
      fleetGpus: op.modeledGpus,
      eligibleSharePct: 30,
      penetrationPct: 50,
      gpuTimeReductionPct: 40,
      baselineUtilizationPct: 75,
      gpuHourRentalRateUsd: op.defaultRateUsdPerHr
    });
    approxEqual(res.outputs.gpuEquivalentsReleased, expEquiv);
    approxEqual(res.outputs.annualGpuHoursReleased, expHrs);
    approxEqual(res.outputs.optionA.grossRentalValueUsd, expUsd);
    sumGpus += res.outputs.gpuEquivalentsReleased;
    sumHrs += res.outputs.annualGpuHoursReleased;
    sumUsd += res.outputs.optionA.grossRentalValueUsd;
  }
  approxEqual(sumGpus, 98700);
  approxEqual(sumHrs, 648459000);
  approxEqual(sumUsd, 1621147500);
}

// 3. Zero-Adoption Case (Order 7)
{
  const z = engine.simulate({ fleetGpus: 1000000, penetrationPct: 0 });
  assert.strictEqual(z.outputs.fleetTimeReleasedPct, 0);
  assert.strictEqual(z.outputs.gpuEquivalentsReleased, 0);
  assert.strictEqual(z.outputs.annualGpuHoursReleased, 0);
  assert.strictEqual(z.outputs.optionA.grossRentalValueUsd, 0);
  assert.strictEqual(z.outputs.optionB.annualEnergyAvoidedMwh, 0);
  assert.strictEqual(z.outputs.optionB.annualElectricitySavingsUsd, 0);
}

// 4. Zero-Eligibility Case (Order 7)
{
  const ze = engine.simulate({ fleetGpus: 400000, eligibleSharePct: 0 });
  assert.strictEqual(ze.outputs.fleetTimeReleasedPct, 0);
  assert.strictEqual(ze.outputs.gpuEquivalentsReleased, 0);
  assert.strictEqual(ze.outputs.optionA.grossRentalValueUsd, 0);
  const ze2 = engine.simulate({
    fleetGpus: 400000,
    deriveEligibleFromInference: true,
    inferenceSharePct: 0,
    persistentOfInferencePct: 50
  });
  assert.strictEqual(ze2.inputs.eligibleSharePct, 0);
  assert.strictEqual(ze2.outputs.gpuEquivalentsReleased, 0);
}

// 5. Zero-Utilization / Missing Data Guard (no NaN / Infinity)
{
  const zu = engine.simulate({ fleetGpus: 160000, baselineUtilizationPct: 0 });
  assert.strictEqual(zu.outputs.annualGpuHoursReleased, 0);
  assert.strictEqual(zu.outputs.gpuEquivalentsReleased, 0);
  assert(Number.isFinite(zu.outputs.optionA.grossRentalValueUsd));
}

// 6. Maximum-Adoption Case (Order 7)
{
  const mx = engine.simulate({
    fleetGpus: 50000,
    eligibleSharePct: 100,
    penetrationPct: 100,
    gpuTimeReductionPct: 100,
    baselineUtilizationPct: 100,
    concurrencyEfficiencyFactor: 1.0,
    gpuHourRentalRateUsd: 2.50
  });
  approxEqual(mx.outputs.fleetTimeReleasedPct, 100);
  approxEqual(mx.outputs.retainedDemandPct, 0);
  approxEqual(mx.outputs.gpuEquivalentsReleased, 50000);
  approxEqual(mx.outputs.annualGpuHoursReleased, 50000 * 8760);
  assert.strictEqual(mx.outputs.exceedsPrefillCeiling, true);
  assert(mx.warnings.length >= 1);
}

// 7. Invalid / Negative / Overflow Inputs (Order 7)
{
  const inv = engine.simulate({
    fleetGpus: -500,
    eligibleSharePct: 'not-a-number',
    penetrationPct: 250,
    gpuTimeReductionPct: -10,
    baselineUtilizationPct: NaN,
    electricityPriceUsdPerKwh: -1,
    gpuHourRentalRateUsd: Infinity
  });
  assert.strictEqual(inv.inputs.fleetGpus, 0);
  assert.strictEqual(inv.inputs.eligibleSharePct, 30);
  assert.strictEqual(inv.inputs.penetrationPct, 100);
  assert.strictEqual(inv.inputs.gpuTimeReductionPct, 0);
  assert.strictEqual(inv.inputs.baselineUtilizationPct, 75);
  assert.strictEqual(inv.inputs.electricityPriceUsdPerKwh, 0);
  assert.strictEqual(inv.inputs.gpuHourRentalRateUsd, 2.50);
  assert(inv.warnings.length >= 5);
  assert(Number.isFinite(inv.outputs.optionA.grossRentalValueUsd));
}

// 8. Integration Cost Net Economic Impact & Derived Inference Mode
{
  const net = engine.simulate({
    fleetGpus: 100000,
    deriveEligibleFromInference: true,
    inferenceSharePct: 60,
    persistentOfInferencePct: 50,
    penetrationPct: 50,
    gpuTimeReductionPct: 40,
    concurrencyEfficiencyFactor: 0.9,
    baselineUtilizationPct: 75,
    gpuHourRentalRateUsd: 2.50,
    integrationCostUsdPerReleasedHr: 0.25
  });
  approxEqual(net.inputs.eligibleSharePct, 30);
  approxEqual(net.outputs.fleetTimeReleasedPct, 5.4);
  approxEqual(
    net.outputs.optionA.netEconomicValueUsd,
    net.outputs.optionA.grossRentalValueUsd - net.outputs.optionA.annualIntegrationCostUsd
  );
}

// 9. Deterministic Reproducibility + Register Completeness (16 Operators) + Bounded Eval Plans
{
  const r1 = JSON.stringify(engine.simulate({ fleetGpus: 160000 }));
  const r2 = JSON.stringify(engine.simulate({ fleetGpus: 160000 }));
  assert.strictEqual(r1, r2);
  assert.strictEqual(engine.REGISTER_OPERATORS.length, 16);
  for (const g of [8, 64, 256]) {
    const plan = engine.buildEvaluationPlan(g);
    assert.strictEqual(plan.gpus, g);
    assert.strictEqual(plan.nodes8x, g / 8);
    assert(plan.requiredMetrics.length >= 8);
  }
  const presets = engine.buildScenarioComparison({ fleetGpus: 1000000 });
  assert(presets.conservative.simulation.outputs.gpuEquivalentsReleased < presets.reference.simulation.outputs.gpuEquivalentsReleased);
  assert(presets.reference.simulation.outputs.gpuEquivalentsReleased < presets.high_adoption.simulation.outputs.gpuEquivalentsReleased);
  const sens = engine.buildSensitivityMatrix({ fleetGpus: 1000000 });
  assert.strictEqual(sens.length, 4);
  assert.strictEqual(sens[0].cells.length, 5);
}

// 10. Order 5 Evaluation Feasibility Gate (EDT-NEOCLOUD-001A)
{
  const okReq = engine.validateEvaluationRequest({
    organization: 'CoreWeave',
    contact: 'infra@coreweave.com',
    gpuArch: 'NVIDIA H100 / H200 SXM',
    workload: 'Long-context persistent agent memory',
    scaleGpus: 64,
    executionEnv: 'Operator VPC / Cluster',
    hasTelemetry: true,
    hasMatchedArmA: true,
    nonConfidentialOk: true
  });
  assert.strictEqual(okReq.eligibleFor48HourTarget, true);
  assert.strictEqual(okReq.blockers.length, 0);

  const amdReq = engine.validateEvaluationRequest({
    organization: 'TensorWave',
    contact: 'eval@tensorwave.com',
    gpuArch: 'AMD MI300X / MI355X (ROCm Pre-Qual)',
    scaleGpus: 64,
    hasTelemetry: true,
    hasMatchedArmA: true,
    nonConfidentialOk: true
  });
  assert.strictEqual(amdReq.eligibleFor48HourTarget, false);
  assert(amdReq.blockers.length >= 1);

  const missingContact = engine.validateEvaluationRequest({
    organization: 'CoreWeave',
    contact: '',
    gpuArch: 'NVIDIA H100 / H200 SXM',
    scaleGpus: 64,
    hasTelemetry: true,
    hasMatchedArmA: true,
    nonConfidentialOk: true
  });
  assert.strictEqual(missingContact.eligibleFor48HourTarget, false);
}

console.log('ALL_NEOCLOUD_ENGINE_TESTS_PASS (10/10 suites verified)');
