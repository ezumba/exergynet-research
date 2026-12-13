# Deterministic Memory Indexing Acceleration, Governed Cognitive Persistence, and Non-Destructive Evidence Preservation in ExergyNet

- **Issuing Entity:** EDT INC (Ezumba Dynasty Trust)
- **Author:** Seven Ezumba (`ORCID: 0009-0008-4212-1739`)
- **Reference Qualification:** `EDT-BENCH-022` (Isolated Engineering Verification Subset)
- **Publication Governance:** Order M (`WHAT-not-HOW`) — reports demonstrated performance, explicit qualification envelopes, and material trade-offs; restricted architectural internals and unrelated experimental discovery records remain segregated internally.

---

## Executive Summary

Across three isolated qualification tracks under `EDT-BENCH-022`, we independently verified three foundational capabilities for deterministic agent memory and governed reasoning:

1. **VMN Indexing Acceleration (`@lnes/vanguard-memory-node@2.2.1-rc.2` Isolated Candidate):** Eliminating unindexed scan overhead during local memory root updates delivered **`14.52×` faster fresh ingestion** (`4,683.33 ms -> 322.61 ms`), **`9.06×` faster repeated root replacement** (`9,588.32 ms -> 1,058.88 ms`), **`14.05×` faster incremental insertion** (`287.68 ms -> 20.47 ms`), and **`7.75×` faster deletion** (`174.40 ms -> 22.49 ms`) at `N = 6,000` roots against `2.2.0` in head-to-head benchmarking, while preserving **`25/25` (`100%`) query and relevance-ranking equivalence** and **`85/85` regression tests**.
2. **Verified GEN1 Cognitive Persistence (`10/10` Lifecycle Behaviors):** Under governed persistence, invalidation, concurrency, and restart checks, the GEN1 controller passed **`10/10` behaviors** with **`0` stale cognitive reuse incidents**, **`0` cross-tenant leaks**, and fail-closed exclusion of unverified open-ended inference outputs from mature reuse.
3. **Non-Destructive Multi-Source Evidence Preservation (`14/14` Adversarial Checks):** A non-destructive evidence fusion capability preserved **`100%` of admitted baseline memory passages** (`0` suppressed pages across `150` SEC financial queries vs `502` suppressed in an earlier uncoordinated merge harness; `30.79` shards/query preserved across `100` multi-document queries vs `24.26` under fixed-budget substitution), while enforcing hard model-facing capacity limits and distinct per-source provenance.

---

## 1. Deterministic Memory Indexing Acceleration (`v2.2.1-rc.2` vs `v2.2.0`)

![VMN Indexing Acceleration and Equivalence Qualification](figures/fig1_vmn_indexing_scaling.png)

### What Was Demonstrated (Head-to-Head on `2.2.1-rc.2`)

In matched head-to-head runs comparing the unmodified `2.2.0` baseline against the isolated `2.2.1-rc.2` release candidate:

| Corpus Size (`N` Roots) | `2.2.0` Fresh (ms) | `2.2.1-rc.2` Fresh (ms) | Fresh Speedup | `2.2.0` Repeat (ms) | `2.2.1-rc.2` Repeat (ms) | Repeat Speedup | `2.2.1-rc.2` RSS (MB) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `200` | `19.43` | `17.44` | `1.11×` | `12.19` | `12.28` | `0.99×` | `60.87` |
| `1,000` | `148.99` | `46.31` | `3.22×` | `259.61` | `63.64` | `4.08×` | `69.74` |
| `3,000` | `1,091.77` | `183.02` | `5.97×` | `2,393.40` | `325.66` | `7.35×` | `107.98` |
| `6,000` | `4,683.33` | `322.61` | **`14.52×`** | `9,588.32` | `1,058.88` | **`9.06×`** | `162.30` |
| `20,000` | *(not run; >100s proj.)* | **`2,839.47`** | — | *(not run)* | **`2,936.10`** | — | `291.06` |

Additional verified `2.2.1-rc.2` qualification results:
- **Multi-Segment Production-Shaped Stress Test:** `5,000` multi-segment roots (`15,000` segments) ingested in **`364.98 ms`** at **`133 MB` RSS** with 100% mapping consistency.
- **Exact Retrieval & Ranking Equivalence:** Across `25` expanded multi-namespace queries (`search_vault` and `retrieve_evidence_adaptive`), `2.2.1-rc.2` produced **`25/25` (`100%`) identical root lists and relevance scores** relative to `2.2.0`.
- **Upgrade, Rollback, Re-Upgrade & Concurrency:** Passed `85/85` regression tests, `2.2.0 -> 2.2.1-rc.2 -> 2.2.0` mutation rollback `-> 2.2.1-rc.2` re-upgrade, interrupted/partial/stale mapping fault injection, mixed-version writer rejection, and `4`-process simultaneous migration and ingestion (`15,400/15,400` consistent).

### Qualification Envelope & Material Trade-Off
- Verified strictly in isolated local test environments for candidate `2.2.1-rc.2`; production `2.2.0` remains untouched.
- Root-validation and schema-consistency checks add modest constant per-root overhead (`~162 MB` RSS at `6,000` roots vs `~75 MB` in `2.2.0`). Isolated storage optimization does not by itself authorize production rollout without separate operational governance.

---

## 2. Governed Cognitive Persistence & Zero-Stale-Reuse Lifecycle

![GEN1 Governed Cognitive Persistence Lifecycle](figures/fig2_gen1_cognitive_lifecycle.png)

### What Was Demonstrated
Under controlled lifecycle qualification across `10` mandatory operational scenarios:
- **Zero-Token Warm Reuse:** Verified identical requests resolved from governed cognitive state in **`1.29 ms`** with **`0` external model calls**.
- **Selective Invalidation & Safety (`10/10` PASS):** Content edits, cross-reference changes, policy updates, and authority revocations (`HTTP 403` security block) selectively invalidated affected branches while preserving independent verified branches (`0` stale cognitive reuse incidents across `40/40` concurrent reads and restart recovery).
- **Conservative Fallback:** Incomplete dependencies, stale witnesses, and kill-switch activations safely triggered `CONSERVATIVE_AUTHORITATIVE_FALLBACK`.

### Qualification Envelope & Material Trade-Off
- Selective reuse applies solely to verified deterministic and source-grounded claims. Unverified open-ended reasoning outputs remain fail-closed excluded from mature reuse, trading raw cache hit rate for strict epistemic reliability.

---

## 3. Non-Destructive Multi-Source Evidence Preservation

![Non-Destructive Multi-Source Evidence Preservation](figures/fig3_evidence_preservation_comparison.png)

### What Was Demonstrated
1. **Zero Baseline Passage Suppression:** Across `150` SEC financial filing queries (FinanceBench), uncoordinated page-key merging suppressed **`502` baseline memory passages** (`4,452.9` est. tokens), whereas non-destructive fusion preserved **`100%` of admitted baseline passages (`0` suppressed)** across both standard fusion (`8,470.2` est. tokens, `55.33%` evidence page hit) and bounded expansion (`9,896.9` est. tokens, `56.67%` evidence page hit).
2. **Additive Preservation vs Fixed-Budget Substitution (`100` Multi-Document Queries):** Preserving the full `48K`-char baseline allocation (`30.79` shards/query) while adding supplemental structural passages (`D2`/`D3`) kept displacement at **`0.0`**, increasing gold token coverage from `66.02%` to **`68.46%`** and document-set coverage from `86.17%` to **`92.74%`** — whereas fixed-budget substitution (`D4`) dropped baseline shards to `24.26` and reduced coverage to `64.85%`.
3. **Adversarial & Hard-Boundary Acceptance (`14/14` PASS):** Preserved per-source provenance across identical passages in different documents/versions, handled partial span overlaps and conflicting numeric figures without suppression, enforced strict model-facing character limits (`<= max_total_chars`), and filtered cross-tenant/unauthorized inputs fail-closed.

### Qualification Envelope & Material Trade-Off
- Evidence preservation guarantees (`0` suppressed baseline passages, `14/14` adversarial checks) were verified deterministically (`$0.00` inference).
- **Important Epistemic Boundary:** Deterministic preservation of suppressed passages does **not** by itself establish downstream LLM reasoning accuracy improvement; live end-to-end model accuracy under corrected fusion remains unmeasured and held pending separately authorized financial capacity.
