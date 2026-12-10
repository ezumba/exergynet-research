# Navigation Mission & Saturation Qualification Summary — `EDT-BENCH-012-PHYSAI`

**Title:** Persistent Cognitive Infrastructure for Physical AI: A Controlled Evaluation of Governed Multimodal Cognition Using the Open Navigation Robotics Workload  
**Date (UTC):** `2026-12-10T14:44:35Z`  
**Upstream Reference:** `open-navigation/opennav_robotics_workload_benchmark` (`f9cc1a51fc471f6c07e3241378ce3443227a87a1`, unmodified)  
**Matched VLM:** `us.amazon.nova-lite-v1:0` across all 4 arms

## Environment & Sensor Disclosure
- Headless ROS 2 Jazzy + Gazebo + Nav2 executed on virtualized Linux CPU (`Intel Core Ultra 9 288V`, `8` logical cores, measured Gazebo CPU Real-Time Factor `0.31×`).
- Because hardware GPU EGL rendering for Gazebo camera sensors was unavailable on the virtualized host, ROS 2 camera topics were driven by an adapted OpenCV warehouse camera feeder publishing official upstream Open Navigation warehouse images.
- Direct audit of raw ROS 2 logs confirms **`0` collision stops** across all arms (`0` proximity notices in saturation; `3, 3, 2, 1` `FootprintApproach` proximity notices in completed-mission runs).

## Workload 1: Upstream Saturation (`160s`/arm, unmodified 1 Hz BT, `145m` random pick leg)

| Arm | Missions Completed | Collision Stops | Control-Loop Misses | ROS VLM OK | Model Calls / Total | Cognitive Mean Latency | Host CPU Mean |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ARM_A_NATIVE` | `0` *(~55m of 145m at 0.31× RTF)* | `0` | `15` | `100` | `101 / 101` | `1,465.52 ms` | `53.32%` |
| `ARM_B_GEN0` | `0` | `0` | `14` | `100` | `101 / 101` | `1,363.79 ms` | `55.76%` |
| `ARM_C_GEN1_COLD` | `0` | `0` | `8` | `105` | `106 / 106` | `1,374.66 ms` | `46.04%` |
| `ARM_D_GEN1_MATURE` | `0` | `0` | **`1`** | **`1,688` (`16.88×`)** | **`0 / 1,689`** | **`24.95 ms` (`58.7×`)** | `56.22%` |

## Workload 2: Completed-Mission Qualification (`180s`/arm, nearby real upstream slots `~15–20m`, live visual obstruction invalidation)

| Arm | Missions Completed | Collision Stops | FootprintApproach Notices | Control-Loop Misses | ROS VLM OK | Model Calls / Total | Live Visual Invalidations | Cognitive Mean Latency | Host CPU Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ARM_A_NATIVE` | **`1`** | `0` | `3` | `11` | `122` | `123 / 123` | `0` | `1,251.04 ms` | `39.46%` |
| `ARM_B_GEN0` | **`1`** | `0` | `3` | `20` | `117` | `118 / 118` | `0` | `1,302.91 ms` | `44.25%` |
| `ARM_C_GEN1_COLD` | **`1`** | `0` | `2` | `44` | `111` | `112 / 112` | `0` | `1,315.98 ms` | `48.69%` |
| `ARM_D_GEN1_MATURE` | **`1`** | `0` | `1` | **`10`** | `1,993` | **`3 / 1,994`** | **`3`** | **`25.16 ms` (`49.7×`)** | `51.56%` |
