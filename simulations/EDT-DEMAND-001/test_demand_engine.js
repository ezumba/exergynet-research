'use strict';

const assert = require('assert');
const eng = require('./demand-engine.js');

function approx(a, b, tol = 1e-2) {
  assert(Math.abs(a - b) <= tol, `Expected ${a} ≈ ${b} (tol=${tol})`);
}

// 1. Order 5: 8-Control Authority Readiness Assessment
{
  const none = eng.evaluateAuthorityReadiness([]);
  assert.strictEqual(none.demonstratedCount, 0);
  assert.strictEqual(none.controlsRequiringQualificationCount, 8);
  assert.strictEqual(none.recommendedQualificationObjectives.length, 8);
  assert(none.disclaimer.includes('NOT a regulatory compliance certification'));

  const half = eng.evaluateAuthorityReadiness(['machine_identity', 'evidence_integrity', 'revocation_enforcement', 'customer_controlled_state']);
  assert.strictEqual(half.demonstratedCount, 4);
  assert.strictEqual(half.controlsRequiringQualificationCount, 4);

  const all = eng.evaluateAuthorityReadiness(eng.AUTHORITY_CONTROLS.map(c => c.id));
  assert.strictEqual(all.demonstratedCount, 8);
  assert.strictEqual(all.controlsRequiringQualificationCount, 0);
}

// 2. Order 6: Agent Platform Economics Simulator (Default & Boundary Tests)
{
  const def = eng.simulateAgentEconomics();
  assert(def.outputs.baselineAnnualSpendUsd > def.outputs.projectedTotalAnnualCostUsd);
  assert(def.outputs.conditionalNetEconomicOpportunityUsd > 0);
  assert(def.outputs.adoptedCostPerCorrectWithOverheadUsd < def.outputs.baselineCostPerCorrectUsd);
  assert.strictEqual(def.outputs.meetsAccuracySla, true);

  // Zero agents & zero penetration
  const zAgents = eng.simulateAgentEconomics({ numAgents: 0 });
  assert.strictEqual(zAgents.outputs.totalQueriesPerYr, 0);
  assert.strictEqual(zAgents.outputs.conditionalNetEconomicOpportunityUsd, 0);

  const zPen = eng.simulateAgentEconomics({ penetrationPct: 0 });
  assert.strictEqual(zPen.outputs.adoptedQueriesPerYr, 0);
  approx(zPen.outputs.projectedTotalAnnualCostUsd, zPen.outputs.baselineAnnualSpendUsd);

  // Accuracy SLA breach detection
  const slaFail = eng.simulateAgentEconomics({ xlmpAccuracyPct: 55.0, requiredMinAccuracyPct: 65.0 });
  assert.strictEqual(slaFail.outputs.meetsAccuracySla, false);
  assert(slaFail.warnings.some(w => w.includes('SLA threshold')));

  // Invalid / NaN clamping
  const inv = eng.simulateAgentEconomics({ numAgents: -10, queriesPerAgentPerDay: 'bad', inputPricePer1MTokUsd: NaN });
  assert.strictEqual(inv.inputs.numAgents, 0);
  assert.strictEqual(inv.inputs.queriesPerAgentPerDay, 20);
  assert.strictEqual(inv.inputs.inputPricePer1MTokUsd, 2.00);
}

// 3. Order 7: Sovereign Dependency Audit
{
  const sovLocal = eng.auditSovereignReadiness({ inferenceMode: 'local_vllm' });
  assert.strictEqual(sovLocal.runtimeCloudDependency, false);
  assert.strictEqual(sovLocal.airGappedQualificationStatus, 'NOT_YET_QUALIFIED_UNDER_ENFORCED_NETWORK_ISOLATION');
  assert.strictEqual(sovLocal.complianceCertificationsHeld.length, 0);

  const sovHosted = eng.auditSovereignReadiness({ inferenceMode: 'hosted_portal' });
  assert.strictEqual(sovHosted.runtimeCloudDependency, true);
}

console.log('ALL_DEMAND_ENGINE_TESTS_PASS (3/3 suites verified)');
