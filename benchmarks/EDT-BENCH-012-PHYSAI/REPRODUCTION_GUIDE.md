# Public Reproduction Guide — `EDT-BENCH-012-PHYSAI`

**Title:** Persistent Cognitive Infrastructure for Physical AI: A Controlled Evaluation of Governed Multimodal Cognition Using the Open Navigation Robotics Workload  
**Upstream Reference:** `https://github.com/open-navigation/opennav_robotics_workload_benchmark` (pin commit `f9cc1a51fc471f6c07e3241378ce3443227a87a1`)

## Requirements
- Linux host with Docker Engine `>= 24.0` (bare-metal Linux with GPU EGL recommended for rendered Gazebo cameras; CPU virtualization uses an adapted ROS 2 camera publisher).
- Python `>= 3.11` (`pillow`, `numpy`, `scipy`, `psutil`, `pynacl`, `boto3`) and Node.js `>= 22`.
- OpenAI-compatible multimodal VLM endpoint credentials (`gemma-4-31b-it` and/or `us.amazon.nova-lite-v1:0`, matched identically across arms).
- ExergyNet Vanguard Memory Node (`@lnes/vanguard-memory-node`) and ExergyNet cryptographic authority service configured for simulation-only evaluation.

## Verification of Published Datasets
Verify file integrity inside the downloaded channel archive:
```bash
sha256sum -c SHA256SUMS
```
All paired latency, mission-clustered (`M=30`), repetition-clustered (`R=5`), and non-inferiority statistics can be independently recomputed directly from `NATIVE_BASELINE_RESULTS.jsonl`, `GEN0_RESULTS.jsonl`, `GEN1_COLD_RESULTS.jsonl`, and `GEN1_MATURE_RESULTS.jsonl`.
