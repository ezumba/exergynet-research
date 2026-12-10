# Physical AI Developer Integration Guide — ExergyNet Governed Multimodal Cognition

**Benchmark Reference:** `EDT-BENCH-012-PHYSAI`  
**Title:** *Persistent Cognitive Infrastructure for Physical AI: A Controlled Evaluation of Governed Multimodal Cognition Using the Open Navigation Robotics Workload*  
**Disclosure Policy:** Public-safe WHAT-not-HOW integration documentation

---

## 1. Supported Multimodal Interfaces
ExergyNet integrates cleanly at the **higher-level cognitive request boundary** of autonomous robotics stacks (such as ROS 2 / Nav2 Behavior Trees) via the standard **OpenAI Chat Completions wire protocol** (`POST /v1/chat/completions`):
- Preserves raw multimodal visual inputs (`content: [{"type": "image_url", "image_url": {"url": "data:image/jpeg;base64,..."}}, {"type": "text", "text": "..."}]`) unmodified.
- Does not replace or destabilize real-time deterministic controllers (e.g., Nav2 MPPI, Hybrid-A\*, or hardware collision monitors).
- Compatible with OpenAI-style client libraries (`openai`, `vlm_client.py`) and ROS 2 perception nodes (`opennav_benchmark_vlm`).

## 2. Demonstrated Cognitive Capabilities (Simulation-Qualified Envelope)
- **Cognitive Acceleration:** `4.78×` mean (`203.1 ms` vs `971.0 ms`) and `20.38×` median (`39.2 ms` vs `798.8 ms`) latency reduction on full matched-demand recurring multimodal workloads (`N=500/arm`, `us.amazon.nova-lite-v1:0`), with `81.2%` fewer model invocations and `82.6%` fewer provider tokens; `49.7×` cognitive acceleration during completed simulated Nav2 missions (`1/1` across all four arms, `0` collision stops) and `58.7×` acceleration with `16.88×` VLM query throughput under saturation.
- **Persistent Operational Memory:** Deterministic local-first memory via `@lnes/vanguard-memory-node` verified at `100%` recall accuracy across `100` to `100,000` operational events (`2.55M` full-history tokens compressed to `~1.7 KB` constant context, `62–89 ms` post-restart recovery), with optional authenticated remote synchronization to LNES-17.
- **Governed Cognition & Authority Isolation:** Cryptographic execution authority separates perception capability from physical action authorization (`30/30` unauthorized simulated proposals blocked, `0` executed, `0` false positives across `8` simulated robotic capabilities including emergency-stop motion latching).
- **Cross-Agent / Cross-Robot Applicability:** Qualified cognition produced by one robot can be reused by an authorized peer robot in an equivalent environment (`18–20 ms`), while recipient-specific environmental validation and independent authority gates automatically reject stale scenes (`3/3` changed-environment invalidations) and unauthorized zones.

## 3. Supported Deployment Environments
- **Qualified Today:** Linux x86_64 simulation environments (Docker + ROS 2 Jazzy + Gazebo + Nav2) connected to OpenAI-compatible multimodal VLM endpoints.
- **Not Yet Qualified (Separate Hardware Qualification Required):** Physical mobile robots, embedded edge hardware (NVIDIA Jetson Thor, Jetson Orin AGX, AMD Strix Halo), GPU-rendered Gazebo sensor pipelines on bare-metal Linux, and hardware electrical energy (RAPL/NVML/INA3221) metering.

## 4. Scientific Limitations & Guardrails
- **Simulation-only qualification:** No physical robot or official Open Navigation hardware leaderboard parity is claimed.
- **No motor-policy claim:** ExergyNet accelerates and governs higher-level cognitive decisions; it does not train or modify low-level robotic motor policies.
- **Model-dependent memory sensitivity:** Injecting advisory text memory on single-frame visual queries reduced accuracy by `-5.8%` on `us.amazon.nova-lite-v1:0` (while `gemma-4-31b-it` maintained `0.900 == 0.900` parity).
- **Electrical energy unmeasured (`ENERGY_NOT_OBSERVABLE`):** Do not advertise measured Watt-hour or Joule savings from token reductions.

## 5. Developer Onboarding (Quickstart)
1. Install Python `>= 3.11` and point your OpenAI-compatible client (or ROS 2 `vlm_params.yaml`) at your ExergyNet cognitive endpoint (`EXERGYNET_BASE_URL` + `EXERGYNET_API_KEY`).
2. Pass explicit operational metadata headers (`X-ExergyNet-Architecture: gen1`, mission/zone context, and idempotency keys) while keeping raw camera frames in standard `image_url` blocks.
3. Run the minimal integration example (`physai_minimal_client.py`) against a local or cloud multimodal endpoint:
   ```bash
   export EXERGYNET_BASE_URL="https://portal.exergynet.org/v1"
   export EXERGYNET_API_KEY="<your-scoped-key>"
   export EXERGYNET_MODEL="vanguard-vision"
   python3 physai_minimal_client.py --image sample_aisle.jpg
   ```
   *(Use `--dry-run` to validate payload formatting and OpenNav boolean response parsing offline without network credentials.)*
