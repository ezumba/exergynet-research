# Architectural Attribution & Scope Boundary Disclosure — `EDT-BENCH-012-PHYSAI`

**Title:** Persistent Cognitive Infrastructure for Physical AI: A Controlled Evaluation of Governed Multimodal Cognition Using the Open Navigation Robotics Workload  
**Date (UTC):** `2026-12-10T14:44:35Z`  
**Disclosure Policy:** EDT WHAT-not-HOW

## Separation of Canonically Exercised vs Experimental Adapter Components

| Functional Layer | Attribution in `EDT-BENCH-012-PHYSAI` | Scope Note |
| --- | --- | --- |
| **Persistent Operational Memory** | **Canonical ExergyNet component** (Vanguard Memory Node v2.1.2) | Exercised unmodified across Tracks A–F (up to 100,000 operational events; 1,000,000-event ceiling recorded as a local JSON inverted-index serialization bottleneck). |
| **Cryptographic Execution Authority** | **Canonical ExergyNet authority service** (Track F) + **Simulation-only native robotics extension** (8 simulated robotic capabilities) | Live cryptographic `ALLOW`/`DENY` enforcement verified; simulation-only (no physical actuation authorized). |
| **Production GEN1 Text Contracts** | **Canonical production ExergyNet GEN1** | Independently verified on text contracts (`4/4` verified reuse). Current production text endpoints do not serve vision encoders (`HTTP 502` on image payloads). |
| **Multimodal Cognitive Reuse & Visual Environmental Invalidation** | **Experimental robotics adapter boundary** | Implemented specifically for this controlled physical AI qualification wrapping matched cloud VLMs (`us.amazon.nova-lite-v1:0` and `gemma-4-31b-it`). Preserves raw multimodal image inputs unmodified. Not claimed as deployed inside current production text-only endpoints. |
