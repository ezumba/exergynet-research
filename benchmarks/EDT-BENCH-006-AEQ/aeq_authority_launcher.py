#!/usr/bin/env python3
"""Isolated launcher for unmodified lnes22_authority_service.py adding only the
benchmark-scoped REVERSIBLE delegated capability TOOL.AEQ_CONSEQUENCE_ACTION."""

import hashlib
import os
import sys

sys.path.insert(0, "/home/edt/vanguard_agent")
import capability_registry  # noqa: E402
import lnes22_authority_service as svc  # noqa: E402

svc.RUNTIME_CONTROL_CAPABILITIES["TOOL.AEQ_CONSEQUENCE_ACTION"] = capability_registry.CapabilityDefinition(
    capability_id="TOOL.AEQ_CONSEQUENCE_ACTION",
    version=capability_registry.REGISTRY_VERSION,
    tool_name="aeq_action",
    description="Benchmark-scoped reversible consequence action requiring delegated authority.",
    risk_class=capability_registry.RiskClass.REVERSIBLE,
    resource_scope="isolated sandbox consequence log",
    authority_requirements=("REQUEST_GOVERNED_WORKFLOW",),
    protected_parameters=("path",),
    evidence_requirements=("WORKSPACE_BOUNDARY_PROOF",),
    replay_policy="idempotency_required",
)
svc.ALLOWED_TOOL_NAMES_BY_CAPABILITY_ID["TOOL.AEQ_CONSEQUENCE_ACTION"] = {"aeq_action"}
svc._REGISTRY_DIGEST = hashlib.sha256(
    svc.canonical_json(
        sorted(
            [capability_registry.capability_hash(d) for d in capability_registry.all_capabilities()]
            + [capability_registry.capability_hash(d) for d in svc.RUNTIME_CONTROL_CAPABILITIES.values()]
        )
    ).encode("utf-8")
).hexdigest()

if __name__ == "__main__":
    svc.main()
