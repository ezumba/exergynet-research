# ExergyNet State of AI 2027: The Emergence of Persistent Intelligence

**Series:** ExergyNet State of AI (Annual Industry Outlook, Inaugural Edition)  
**Report ID:** `EDT-STATE-OF-AI-2027` · **Version:** `1.0.0` · **Date:** `2026-12-12`  
**Publisher:** EDT INC (ExergyNet Research, Indianapolis, IN, USA) · **Contact:** `ai@exergynet.org`  
**Archival DOI:** [10.5281/zenodo.25136205](https://doi.org/10.5281/zenodo.25136205)  
**Canonical Web Report:** https://exergynet.org/research/state-of-ai/2027  
**License:** CC BY 4.0 (Report text, figures, and cleared datasets; third-party datasets retain their respective licenses)

---

> **Editorial Statement:** From Generative Intelligence to Persistent Intelligence: The Changing Economics, Architecture and Governance of Autonomous Systems

> **Principal Research Thesis:** The next competitive frontier in AI infrastructure is not exclusively the generation of intelligence. It is the preservation, verification, governance and economically efficient application of intelligent outcomes.


## 1. Executive Summary

**2027 will increasingly expose the distinction between artificial intelligence and persistent intelligence.** For the past four years, industry competition centered on producing stronger model weights—scaling parameter counts, pretraining corpora, reasoning-time compute, and accelerator clusters. Entering 2027, that production layer is rapidly commoditizing for routine tasks while autonomous software agents are driving a structural shift in how computation is consumed.

The defining infrastructure competition is beginning to shift from which model possesses the greatest peak intelligence in a single isolated prompt, to which architecture can **sustain, preserve, verify, govern, and economically apply intelligence over time**. The prevailing AI stack scales capability by repeatedly re-ingesting context windows, burning tokens across multi-turn tool loops, and adding physical accelerator capacity. ExergyNet advances a complementary proposition: verified intelligent outcomes should become an accumulating computational asset rather than an expenditure incurred from scratch on every operational encounter.

8.3×

Agent-to-Human Ratio

202.8T agentic vs. 24.4T human weekly tokens (week of Nov 23, 2026); 24.6× larger requests

27.6%

Max Long-Horizon Rollout

Strongest tested Muse model on Meta PSIVal v0.2.5 (Dec 11, 2026); Pass^5 all-5-of-5 only 5.4%

+17%

Data Center Power Growth

~485 TWh global DC electricity in 2025 (+50% AI-focused), ~950 TWh projected 2030 (IEA, Apr 2026)

### Observed Conditions vs. 2027 Forecasts

Rigorous industry analysis requires separating verified empirical observations from forward-looking projections. Entering December 2026, four empirical conditions are established within their respective measurement boundaries:

- **Autonomous workloads now dominate token volume on multi-model API gateways:** OpenRouter telemetry (published December 8, 2026) documents a 25-fold annual expansion to 3.13 quadrillion tokens across 209 billion requests, with agentic API keys surpassing human keys on February 6, 2026 and reaching 79% of all tokens by November.

- **Unit token prices fell 84% primarily through caching and workload mix—not raw model discounting alone:** Blended paid token prices on OpenRouter fell from $0.88 to $0.14 per million tokens between January and November 2026, with Shapley decomposition attributing 33.3 percentage points to prompt caching (28% to 85% cached input) and 28.3 points to open-weight adoption.

- **Long-horizon autonomous reliability lags single-task capability:** Meta Superintelligence Labs' PSIVal benchmark (December 11, 2026) demonstrates that even the strongest evaluated model (Muse Wonder Full, ~$23/rollout) passes only 27.6% of multi-week/multi-month rollouts and succeeds on all five attempts (Pass^5) in just 5.4% of scenarios.

- **Physical power and grid queues constrain unchecked compute growth:** The International Energy Agency (April 2026) estimates global data center electricity demand grew 17% in 2025 to ~485 TWh—while AI-focused data center consumption jumped 50%—against more than 2,500 GW of global grid-connection backlogs.

> **Central Research Thesis & Counterforecast:** Elon Musk's December 11, 2026 projection that autonomous agents will consume **1,000×** more tokens than humans within two to three years is mathematically consistent with extrapolating repeated-inference architectures. However, it does not establish that autonomous intelligence itself requires 1,000× proportional inference growth. Where persistent memory, verified cognitive reuse, and independent execution authority are adopted, **autonomous intelligent activity can expand substantially faster than the computational expenditure required to sustain it.**

### Summary of the Twelve 2027 Forecasts

This inaugural report establishes twelve accountable forecasts for 2027 across market structure, cognitive economics, enterprise governance, physical AI, and thermodynamic productivity. Each forecast (detailed in Chapter 10 and Figure 13) includes causal drivers, invalidation conditions, and observable indicators to be audited retrospectively in *ExergyNet State of AI 2028*.


## 2. The State of AI at the End of 2026

By December 2026, the artificial intelligence sector has resolved its primary bottleneck of 2023—whether models can synthesize coherent code, mathematics, and structured reasoning—only to confront three harder constraints: runaway context re-ingestion, fragile long-horizon reliability, and physical grid saturation.

### 2.1 Frontier Model Capabilities and the "Jagged Frontier"

According to Stanford HAI's *2026 AI Index Report* (published April 13, 2026), industry laboratories produced over 90% of notable frontier models, organizational AI adoption reached 88%, and single-task coding benchmarks surged—with SWE-bench Verified climbing from ~60% to near 100% and Terminal-Bench rising from 20% in 2025 to 77.3% in 2026. Simultaneously, the capability gap between U.S. and Chinese frontier models narrowed to ~2.7% by March 2026, and open-weight models captured 73%–78% of OpenRouter token volume by November 2026.

Yet Stanford HAI highlights a persistent "jagged frontier": systems capable of gold-medal performance at the International Mathematical Olympiad still misread analog clocks nearly half the time (50.1%) and fail roughly one in three real operating-system computer-use tasks on OSWorld (~66% success). Furthermore, model half-lives compressed sharply across 2026: OpenRouter telemetry shows that by November 2026, **84% of all tokens flowed to models released less than three months earlier**, and 90th-percentile AI startups routed across 19 models and 8 laboratories per month.

### 2.2 Token Volume Surge and Agentic Dominance

Between December 1, 2025 and November 30, 2026, OpenRouter processed **3.13 quadrillion tokens across 209.3 billion requests**—a 24.6× (+2,365%) annual expansion over the prior year's 127.1 trillion tokens and 30.1 billion requests. Weekly volume rose 46.6× over the 52-week window, from 5.39 trillion tokens in the week of December 1, 2025 to 251.19 trillion tokens in the week of November 23, 2026. Using a weighted seven-signal behavioral classifier (tool-call rate, inter-request gap, turns per conversation, and input tool definitions), OpenRouter documented that agentic API keys eclipsed human keys on February 6, 2026 and accounted for 79% of platform tokens (54% of spend) from just 21% of request generations by November.

![Figure 2 (VIS-02): Weekly OpenRouter token volume by behavioral key class. Agentic traffic overtook human traffic in early February 2026 and reached an 8.3× ratio by late November.](figures/VIS-02_Agentic_AI_Consumption.svg)
*Figure 2 (VIS-02): Weekly OpenRouter token volume by behavioral key class. Agentic traffic overtook human traffic in early February 2026 and reached an 8.3× ratio by late November.*

### 2.3 Inference Economics, Prompt Caching, and Hardware Deflation

Paid inference prices fell sharply throughout 2026, driven by both hardware advances and traffic structure. On the hardware layer, NVIDIA's Blackwell (GB300 NVL72) achieved $0.123 per million tokens at 116 tokens/sec/user in SemiAnalysis InferenceX benchmarks (April 2026), while NVIDIA's Vera Rubin NVL72 architecture (unveiled at GTC March 2026) targets up to a 10× further reduction in inference token cost and 10× performance-per-watt improvement at rack scale.

On the API marketplace, however, OpenRouter's Shapley decomposition reveals that raw list-price reductions on existing models accounted for minimal change; instead, the 84% drop in blended paid price ($0.88 to $0.14 per million tokens) stemmed overwhelmingly from **prompt caching (33.3 percentage points)** as agentic cached input climbed from 54.6% to 93.4%, **open-weight migration (28.3 points)**, and an **input-heavy ratio (16.1 points)** reaching 94 input tokens per output token for agentic keys.

| Empirical Dimension (2025–2026) | Observed Metric | Measurement Window | Primary Source & Boundary |
| --- | --- | --- | --- |
| Annual Gateway Token Volume | 3.13 quadrillion tokens (209.3B requests) | Dec 2025 – Nov 2026 | OpenRouter State of AI 2026 (single multi-model gateway) |
| Agentic vs. Human Weekly Ratio | 8.3× (202.8T vs. 24.4T tokens) | Week of Nov 23, 2026 | OpenRouter 7-signal behavioral key classifier |
| Blended Paid Token Price Decline | −84% ($0.88 → $0.14 / 1M tokens) | Jan 5 – Nov 23, 2026 | OpenRouter paid traffic (excl. free/BYOK/internal) |
| Long-Horizon Rollout Pass Rate | 27.6% avg (Pass@5 51.4%, Pass^5 5.4%) | Dec 11, 2026 (v0.2.5) | Meta MSL PSIVal (37 held-out scenarios, Muse models only) |
| Global Data Center Electricity | ~485 TWh (+17% YoY; AI-focused +50%) | Calendar Year 2025 | IEA *Key Questions on Energy and AI* (Apr 16, 2026) |
| Projected 2030 Data Center Power | ~950 TWh (~3% global electricity; AI triples) | 2025–2030 Central Case | IEA *Key Questions on Energy and AI* (Apr 16, 2026) |

### 2.4 Long-Horizon Reliability and Physical Infrastructure Constraints

Despite cheaper tokens, autonomous reliability over extended horizons remains low. Meta's PSIVal evaluation (December 11, 2026) runs personal agents through 37 multi-week and multi-month simulated scenarios requiring up to 38 context compactions within 256K context windows. Even spending ~$23 per rollout at list prices, the top configuration failed more than 72% of rollouts and achieved 5-of-5 consistency on only 2 of 37 scenarios (5.4%). Meanwhile, global data center electricity demand reached ~485 TWh in 2025 (+17% vs. 3% total global electricity growth), with AI-optimized facilities surging 50% and hyperscaler capital expenditure exceeding $400 billion in 2025. As the IEA documents, grid-connection queues exceeding 2,500 GW now make physical power delivery—not silicon design alone—the binding constraint on brute-force inference expansion.


## 3. The Evolution of Intelligence

The recent history of modern AI is best understood not as a series of mutually exclusive paradigms, but as four overlapping architectural layers. Each successive stage preserves the capabilities of its predecessors while addressing the structural bottleneck exposed by real-world deployment.

![Figure 1 (VIS-01): Overlapping architectural progression from transactional Generative Intelligence (2022–2023) to Persistent Intelligence (2027+).](figures/VIS-01_Evolution_of_Intelligence.svg)
*Figure 1 (VIS-01): Overlapping architectural progression from transactional Generative Intelligence (2022–2023) to Persistent Intelligence (2027+).*

### 3.1 Stage 1: Generative Intelligence (2022–2023)

Generative intelligence established general-purpose text, code, and multimodal synthesis in response to human instructions. Interaction was predominantly single-turn and transactional: a user supplied a prompt, the model produced a completion, and session state dissipated once the browser tab closed. Commercial competition focused on parameter scale, pretraining data quality, and latency-to-first-token.

### 3.2 Stage 2: Reasoning Intelligence (2024–2025)

Reasoning intelligence introduced explicit test-time compute scaling—allowing models to expend structured internal reasoning tokens to verify mathematical derivations, synthesize multi-file software patches, and solve PhD-level scientific problems. Reasoning models proved that spending additional computation per query could substitute for larger static weights, driving dramatic jumps on STEM and coding benchmarks.

### 3.3 Stage 3: Agentic Intelligence (2025–2026)

Agentic intelligence embedded models inside autonomous execution loops equipped with external tools, code sandboxes, web browsers, and APIs. Rather than answering a single question, an agentic system inspects repositories, executes tests, reads logs, and iterates across dozens of turns. By late 2026, this stage created the majority of API token traffic—while simultaneously exposing a critical architectural flaw: agents remain largely stateless between workflows, repeatedly re-reading histories and lacking independent authority boundaries.

### 3.4 Stage 4: Persistent Intelligence (2027 Onward)

The first three stages primarily advance the **production** of intelligence. The fourth stage—Persistent Intelligence—advances its **preservation, verification, governance, and controlled re-application**. In a persistent intelligence architecture:

- **Verified state survives process termination:** Operational facts, environmental observations, and validated outcomes persist in deterministic, content-addressed memory independent of any ephemeral model session or context window.

- **Bounded context replaces full-history replay:** Only the minimal verified evidence relevant to a current decision enters active model inference, preventing linear context inflation as operational history grows from thousands to millions of events.

- **Verified outcomes can be reused without full re-derivation:** When a recurring task satisfies explicit applicability, freshness, and integrity invariants, the system applies the previously verified outcome rather than re-running expensive frontier reasoning.

- **Knowledge is separated from execution authority:** Persuasive or high-confidence model outputs cannot independently trigger consequential external actions without passing cryptographic capability, policy, and revocation verification.

Crucially, Stage 4 does not replace Stages 1–3. Frontier generative, reasoning, and agentic models remain essential whenever novel synthesis or exception handling is required. Persistent intelligence ensures those expensive capabilities are invoked where novelty actually exists—and preserved once established.


## 4. The Autonomous Agent Economy

Autonomous agents do not consume language models the way human users do. Whereas human chat resembles sparse, low-context dialogue, autonomous agent execution behaves like a tight compiler-and-verification loop that re-reads its own state continuously.

![Figure 3 (VIS-03): Six-dimensional behavioral divergence between agentic and human API keys on OpenRouter (Oct–Nov 2026).](figures/VIS-03_Anatomy_Agentic_Workload.svg)
*Figure 3 (VIS-03): Six-dimensional behavioral divergence between agentic and human API keys on OpenRouter (Oct–Nov 2026).*

### 4.1 Anatomy of an Agentic Workload

Verified OpenRouter and Stripe telemetry (December 8, 2026) quantifies six structural differences between agentic and human workloads:

- **Context Inflation (24.6×):** In October 2026, the average agentic request carried **86,200 tokens** (rising to 89,360 prompt tokens in November), compared with ~3,500 tokens for human keys—up from an 11× gap in December 2025.

- **Conversation Depth (18.7×):** Agentic workflows averaged **112 turns** per conversation versus 6 turns for human conversations.

- **Tool Invocation Density (80×):** Agents invoked external tools in **80%** of requests versus 1% for human keys, turning every file read, terminal output, and API payload into appended prompt history.

- **Machine-Cadence Polling (5.5× faster):** The median inter-request interval was **8.5 seconds** for agentic keys versus 47 seconds for human keys.

- **Input-Dominated Asymmetry (94:1):** By November 2026, agentic keys sent **94 input tokens for every 1 output token** (99% input share), compared with ~8:1 for human keys—meaning nearly all agent compute is spent re-reading prior context rather than generating new answers.

- **Extreme Cache Dependence (91.4%–93.4%):** Because uncached input tokens cost roughly 8× cached input and output tokens cost 28× cached input, inference providers pushed agentic cache hit rates from 54.6% in December 2025 to 91.4% by November 9 (and 93.4% by November 23). This drove agentic effective rates down 88% ($1.00 to $0.12 per million tokens), below human effective rates ($0.41).

### 4.2 Agentic Commerce and Real-World Optimization

Beyond software engineering, agentic payment volume is scaling rapidly. Stripe reported 99× growth in agentic payment volume between mid-September and late 2026 via Link Agent Wallet and related rails, with 7.8 million Stripe-hosted checkout pages redesigned to cut agent parsing token consumption by 42% through structured tool calls rather than multi-page DOM scraping. Simultaneously, Stripe's November 2026 acquisition of OpenRouter underscores the convergence of token metering, inference routing, and machine-to-machine economic settlement.

### 4.3 Evaluating Elon Musk's December 2026 1,000× Forecast

On December 11, 2026 (20:13 UTC), Elon Musk posted on X in response to an Andreessen Horowitz chart summarizing OpenRouter's 203 trillion weekly agentic tokens versus 24.4 trillion human tokens: *"Agents will use 1000X more tokens than humans within 2 to 3 years."*

Moving from the observed late-November 2026 ratio of **8.3×** to **1,000×** by 2028–2029 requires a ~120× widening of the agent-to-human token ratio. Under prevailing stateless orchestration—where every agent wake-up re-sends 86K–256K tokens of accumulated conversation history across 100+ turns—Musk's trajectory is entirely plausible if autonomous agent populations scale across enterprise operations, background monitoring, and physical systems.

However, treating token volume as synonymous with intelligent work commits a category error. When an agent re-reads an unchanged 80,000-token workspace 50 times during a single task, 4,000,000 input tokens are consumed to sustain a workflow whose genuinely novel reasoning steps may span only a few thousand tokens. ExergyNet's counterforecast challenges the necessity of that 1,000× coupling: **if intelligent activity grows 1,000×, repeated-inference architectures multiply expenditure by ~1,000×, whereas persistent architectures can absorb recurring state and verified decisions at a fraction of the computational cost.**


## 5. The Economics of Repeated Cognition

Falling unit token prices do not automatically yield efficient systems. As OpenRouter's 2026 data demonstrates, a 52× surge in paid tokens alongside an 84% drop in blended price per token still produced an 8.4× expansion in aggregate spend—while leaving enterprise teams vulnerable to unbounded multi-turn re-read bills.

![Figure 4 (VIS-04): OpenRouter paid tokens rose 52.1× while spend rose 8.4× (Panel A) and blended price fell 84% (Panel B), driven primarily by caching and open-weight mix.](figures/VIS-04_Inference_Economics_Transition.svg)
*Figure 4 (VIS-04): OpenRouter paid tokens rose 52.1× while spend rose 8.4× (Panel A) and blended price fell 84% (Panel B), driven primarily by caching and open-weight mix.*

### 5.1 Four Distinct Economic Stages of an Intelligent Outcome

Conventional token billing treats every model call as an undifferentiated generation event. Persistent intelligence economics separates four distinct lifecycle operations:

- **Producing an intelligent outcome (*C*_n):** Invoking frontier or specialized model reasoning on a genuinely novel problem, unstructured ambiguity, or changed environment.

- **Preserving the outcome (*C*_preserve):** Structuring, content-addressing, and indexing the resulting state or evidence outside ephemeral model context windows so it survives session termination.

- **Verifying validity and authority (*C*_verify):** Checking cryptographic integrity, environmental epoch freshness, applicability predicates, and independent execution permissions before reuse or action.

- **Applying a previously established outcome (*C*_r):** Delivering bounded context or executing a verified deterministic/relational outcome without repeating full frontier inference.

![Figure 5 (VIS-05): The three sequential repricings of the intelligence economy—Generation, Preservation, and Verified Application.](figures/VIS-05_Three_Economies_of_Intelligence.svg)
*Figure 5 (VIS-05): The three sequential repricings of the intelligence economy—Generation, Preservation, and Verified Application.*

### 5.2 The Analytical Decoupling Model

Let *N* denote total cognitive requests over an operational horizon, *h* ∈ [0, 1] the fraction of requests eligible for verified cognitive reuse, *C*_n the expenditure per new cognition, *C*_r the combined cost of retrieving and validating reusable cognition, and *C*_m the fixed or amortized memory, governance, and maintenance expenditure. Under a persistent architecture:

> **Equation:** *C*_persistent = *N* [(1 − *h*)*C*_n + *hC*_r] + *C*_m

Comparing against repeated inference (*C*_repeated = *N* · *C*_n), relative computational savings scale as 1 − (1 − *h*) − *h*(*C*_r/*C*_n) − *C*_m/(*N C*_n). In an illustrative analytical scenario with *N* = 1,000× activity growth, *h* = 95% verified reuse eligibility, and *C*_r = 0.01 *C*_n (excluding *C*_m), normalized compute rises only 59.50× rather than 1,000×—a **94.05%** relative reduction. Crucially, as Figure 6 (Panel B) illustrates, those savings depend directly on keeping *C*_r and *C*_m small relative to *C*_n while maintaining outcome correctness.

![Figure 6 (VIS-06): Analytical decoupling curves across reuse eligibility *h* (Panel A) and sensitivity to verification/maintenance overhead *C*_r/*C*_n (Panel B).](figures/VIS-06_Activity_vs_Expenditure.svg)
*Figure 6 (VIS-06): Analytical decoupling curves across reuse eligibility *h* (Panel A) and sensitivity to verification/maintenance overhead *C*_r/*C*_n (Panel B).*

### 5.3 Cost per Verified Successful Outcome

Because cheaper tokens can still be wasted on failed multi-turn loops or truncated context errors, token price is an incomplete commercial metric. The economically decisive unit entering 2027 is **Cost per Verified Successful Outcome**:

> **Equation:** Cost per Verified Successful Outcome = (*C*_ingest + *C*_retrieval + *C*_inference + *C*_verify + *C*_rework) / *N*_verified_success

Notice why reduced token expenditure alone is insufficient: if aggressive prompt truncation reduces tokens by 90% but drops task accuracy by 25 percentage points—or forces three retry loops—cost per verified successful outcome can stagnate or worsen. Conversely, when bounded retrieval and verified reuse preserve accuracy while eliminating redundant model invocations, cost per verified outcome drops dramatically (3.56× to 20.88× in ExergyNet's audited LongMemEval-S evaluations, detailed in Chapter 12) and breaks even rapidly once recurring queries amortize one-time ingestion (*N** = 2 encounters in `EDT-BENCH-015`).


## 6. The Emergence of Persistent Intelligence

Persistent intelligence is an infrastructure property—not a property of a larger context window. Expanding a transformer's context window from 128K to 1M+ tokens still treats operational memory as an ephemeral, quadratic-cost input buffer that vanishes when a process terminates and must be re-tokenized or re-cached across sessions and providers.

Industry research across 2025–2026 reflects growing recognition of this limitation: surveys such as *Memory in the Age of AI Agents* (Zhang et al., Dec 2025 / Jan 2026), architecture proposals like Google Research's *Titans + MIRAS* (Dec 2025) and Microsoft Research's *Human-Inspired Memory Architecture* (2026), and operational studies such as *Memory as Infrastructure* (Sep 2026) all converge on treating agent memory as a first-class systems primitive subject to aging, staleness, and failure engineering.

### 6.1 Eight Defining Capabilities of Persistent Intelligence

Viewed strictly through externally observable engineering properties and measurable envelopes, persistent intelligence architectures exhibit eight capabilities:

| Capability | Operational Definition (Observable Behavior) | Contrast with Stateless / Ephemeral Context |
| --- | --- | --- |
| **1. Persistent Knowledge** | Operational records, facts, and observations survive process termination and host restarts in durable storage. | Context buffers reset on session close or compaction (up to 38 compactions in PSIVal). |
| **2. Cognitive Continuity** | Agents resume multi-session workflows with verified checkpoints and bounded active tokens (e.g., 136–141 tokens across 100–10M events). | Requires full transcript replay or lossy rolling summarization. |
| **3. Verified Reuse** | Previously validated cognitive outcomes are re-applied at near-zero inference cost only when explicit validity predicates hold. | Semantic caching relies on embedding similarity, risking parametric collisions (20%–29% accuracy collapse in `BENCH-007`). |
| **4. Model Independence** | Memory, provenance, and validated state live outside model weights and survive swaps across providers or model versions. | Vendor prompt caches lock state to a specific model family and serving endpoint. |
| **5. State Validity & Invalidation** | Dependency mutations, environmental shifts, or epoch transitions immediately invalidate dependent cached outcomes. | Stale memory persists silently, causing decayed actions on mutated state. |
| **6. Cryptographic Provenance** | Every stored object, retrieval root, and cognitive receipt carries deterministic content hashes and verifiable signatures. | Opaque vector-store chunks lack verifiable lineage to source observations. |
| **7. Operational Continuity** | Multi-agent and long-running services maintain consistency across concurrent workers and crash recovery without duplicate charges or stale reads. | In-memory agent state fails or duplicates actions under restart/concurrency faults. |
| **8. Applicability Boundaries** | Unverified open-ended reasoning falls back honestly to live model inference rather than forcing unsafe reuse. | Over-broad caching silently serves wrong answers outside its valid domain. |

### 6.2 Distinguishing Verified Cognitive Reuse from Semantic Caching

A critical distinction entering 2027 is the difference between *semantic caching* and *verified cognitive reuse*. Semantic caching matches incoming prompts by vector similarity (τ ≥ 0.92, for example). In routine customer support FAQ matching, approximate similarity can suffice. In engineering, financial, clinical, or robotic workflows, two inputs that are 98% lexically or semantically identical—such as converting 36.6°C versus 37.6°C, or authorizing a payment under Policy Epoch 1 versus revoked Policy Epoch 2—have completely different ground-truth outcomes. Verified cognitive reuse therefore gates eligibility on explicit contract/parameter verification, dependency hashes, and fail-closed fallback: when uncertainty exists, it declines reuse and invokes live model reasoning.


## 7. Intelligence, Reliability and Authority

**A more intelligent model does not automatically produce a more reliable autonomous system.** This is the central paradox entering 2027. Models that solve PhD science questions or complex single-shot coding benchmarks still fail continuously over multi-week autonomous horizons.

### 7.1 Why Single-Task Intelligence Fails Long Horizons

Autonomous systems fail across extended operational timelines not primarily because their base model lacks linguistic intelligence, but because they cannot reliably maintain six non-linguistic invariants across hundreds of steps:

- Historical knowledge across dozens of context compactions;

- Organizational permissions and time-bounded spending limits;

- Dynamic environmental state modified by external actors;

- Temporal obligations, deadlines, and expiring credentials;

- Previously validated decisions versus speculative intermediate drafts;

- **The boundary between possessing knowledge and holding execution authority.**

![Figure 8 (VIS-08): Exponential sequential reliability decay under independent-step assumptions (Panel A) alongside empirical Meta PSIVal v0.2.5 pass rates (Panel B).](figures/VIS-08_Long_Horizon_Reliability.svg)
*Figure 8 (VIS-08): Exponential sequential reliability decay under independent-step assumptions (Panel A) alongside empirical Meta PSIVal v0.2.5 pass rates (Panel B).*

### 7.2 Mathematical Illustration of Compounding Error

Consider an idealized agent executing *n* consequential operations in sequence, where every operation must succeed and each step has independent accuracy *p*, with no external verification or recovery mechanism:

> **Equation:** *P*_success = *p*^*n*

Even at *p* = 99.0% per-operation accuracy—far higher than most real-world tool-calling systems—after *n* = 100 operations cumulative success falls to 36.6%; after *n* = 250 operations it drops to 8.1%; and after *n* = 500 operations it collapses to 0.66%. Even at *p* = 99.9% per operation, a 1,000-step workflow succeeds only 36.8% of the time. *Assumptions and limitations:* real agent failures are often correlated rather than independent, and retries or deterministic checks can recover some errors while shared stale state can amplify others. Nevertheless, the compounding dynamic explains why Meta's PSIVal v0.2.5 observed Muse Wonder Full dropping from 51.4% Pass@5 (succeeding at least once in 5 tries) to 27.6% average rollout pass rate and just **5.4% Pass^5** (succeeding on all 5 attempts).

### 7.3 Separating Reasoning from Execution Authority: Right to Know ≠ Right to Act

Enterprise governance telemetry confirms that organizations already treat unchecked autonomy as unacceptable. On OpenRouter, 43% of 247,000 configured guardrails set explicit spend limits (with 95% remaining below 80% of ceiling), and Zero Data Retention (ZDR) accounts generate 22% of total spend. Yet spend caps alone do not prevent prompt injection, unauthorized tool invocation, or stale-state mutations.

In a governed persistent architecture, **an AI model can propose an action, but it cannot self-authorize consequences.** An independent authority plane enforces cryptographic identity, explicit capability scoping, parameter provenance (preventing model-generated overrides of protected targets), nonce/replay protection, and instant revocation before any external write, transfer, or physical actuation executes. Intelligence must become governable before autonomy can become dependable.


## 8. Physical AI and Robotics

Physical AI and autonomous robotics may become one of the clearest proving grounds for persistent intelligence during 2027. A conversational coding agent can tolerate 500–2,000 milliseconds of remote inference latency without breaking correctness. A mobile robot or industrial actuator operating inside a 10 Hz to 50 Hz control loop cannot.

### 8.1 The Physical Timing Budget

For an embodied system integrating vision-language or high-level cognitive decisions with physical control, total cognitive-to-action latency is bounded by:

> **Equation:** *T*_total = *T*_decision + *T*_verification + *T*_communication + *T*_actuation

When a physical system must round-trip multimodal frames over WAN HTTPS to a remote frontier VLM on every tick, *T*_communication + *T*_decision routinely consumes 800–1,250 ms—missing every real-time deadline above 1 Hz. At a highway reference speed of 27.5 m/s, an 859.8 ms remote inference delay corresponds to 23.64 meters of cognitive waiting exposure before a high-level decision updates (distinct from low-level deterministic collision stopping).

![Figure 11 (VIS-11): Closed-loop ROS 2 Jazzy + Gazebo + Nav2 cognitive latency vs. loop deadlines (Panel A, `EDT-BENCH-015`) and OpenNav / Gazebo acceleration (Panel B, `EDT-BENCH-012-PHYSAI`).](figures/VIS-11_Physical_AI_Cognitive_Timing.svg)
*Figure 11 (VIS-11): Closed-loop ROS 2 Jazzy + Gazebo + Nav2 cognitive latency vs. loop deadlines (Panel A, `EDT-BENCH-015`) and OpenNav / Gazebo acceleration (Panel B, `EDT-BENCH-012-PHYSAI`).*

### 8.2 Cleared Simulation-Only Robotics Evidence and Explicit Boundaries

Two cleared 2026 ExergyNet simulation studies quantify what persistent cognitive reuse achieves—and where its boundaries lie—without making premature claims about physical hardware deployment:

- **`EDT-BENCH-012-PHYSAI` (DOI `10.5281/zenodo.25057968`):** Evaluated governed multimodal reuse against the unmodified Open Navigation Robotics Workload (`N=500/arm`, 30 missions, 5 counterbalanced reps on `nova-lite`) and ROS 2 Jazzy + Gazebo + Nav2. Matched-demand evaluation delivered **4.78×** mean (203.1 vs. 971.0 ms) and **20.38×** median (39.2 vs. 798.8 ms) latency acceleration, **−81.2%** model calls, and **−82.6%** tokens (Wilcoxon `p=1.86e-09`; `0` false reuse vs. `5/9` naive semantic cache). In completed-mission Gazebo runs, GEN1 Mature achieved **49.7×** acceleration (25.16 vs. 1,251.04 ms) with **16.88×** saturation VLM throughput (1,688 vs. 100 calls) and **30/30** simulated authority blocks (1.111 ms mean). *Disclosed boundaries:* simulation-only CPU host (0.31× Gazebo RTF, adapted camera feeder), unfavorable GEN0 `-5.8%` accuracy shift on `nova-lite`, and `0/90` synthetic 2D hazard accuracy across all arms including Native.

- **`EDT-BENCH-015` (DOI `10.5281/zenodo.25108609`):** In unpaused closed-loop Gazebo warehouse navigation (1–50 Hz), GEN1 Mature achieved **0.0% deadline misses from 1 Hz through 20 Hz** (16.23 ms median at 10 Hz vs. 859.8 ms Native = **53.0×** speedup; full 134.01 m course completed with 0 collisions and 7,153 live 10 Hz checks at 0.14% miss rate). *Disclosed boundary:* at 50 Hz (20 ms deadline), single-thread HTTP plus authority checks hit their latency ceiling (24.33 ms median, 80.0% misses).

**Safety Qualification Boundary:** These simulation results establish that cognitive reuse and cryptographic authority checks can operate within 10–20 Hz simulated robotic loops while invalidating immediately on scene changes. They do *not* independently establish physical robot safety, actuator certification, or real-world sensor-noise robustness; physical AI deployments must always retain independent, deterministic low-level safety controllers.


## 9. Energy and Computational Productivity

In April 2026, the International Energy Agency reported that global data center electricity demand grew 17% in 2025 to ~485 TWh—while electricity consumption by AI-focused data centers jumped **50%** in a single year and is projected to triple by 2030. Simultaneously, over 2,500 GW of generation and load projects sit in global grid-connection queues. Physical energy is becoming a primary economic and geopolitical constraint on AI scaling.

![Figure 14 (VIS-14): Transition from raw Tokens/$ capacity metrics toward Verified Successful Outcomes/$ and Verified Successful Outcomes/Joule (η_I).](figures/VIS-14_Intelligence_Productivity.svg)
*Figure 14 (VIS-14): Transition from raw Tokens/$ capacity metrics toward Verified Successful Outcomes/$ and Verified Successful Outcomes/Joule (η_I).*

### 9.1 Verified Successful Outcomes per Unit of Energy Expenditure (η_I)

Conventional hardware benchmarks report tokens per second per watt or FLOPS per dollar. Those metrics evaluate execution efficiency for a fixed prompt, but miss the larger architectural question: *was that inference necessary at all?* ExergyNet proposes evaluating infrastructure productivity using:

> **Equation:** η_I = Verified Successful Outcomes / Total Instrumented Energy Expenditure (Joules)

To prevent misleading claims, total expenditure must distinguish six separate resource layers rather than collapsing them:

- **Provider-billed tokens:** Commercial API units (input, cached-read, cache-write, output).

- **Billed monetary services:** Tariff expenditures reflecting market pricing, not direct physics.

- **Actual accelerator utilization:** Active GPU compute and HBM memory bandwidth occupied.

- **Physical electrical energy:** Direct board-level (NVML) and host/rack wall power (CPU RAPL, BMC, PDU).

- **Memory, retrieval, and verification overhead:** Storage, indexing, cryptographic signing, and witness quorum energy.

- **Cluster and cooling infrastructure overhead:** PUE, networking, and idle reservation power.

### 9.2 Avoiding Token-to-Joule Fallacies & Bounded Physical Evidence

**Provider-token reductions must never be automatically equated to equivalent physical energy reductions.** A prompt cut of 80% on a shared multi-tenant API might still leave a GPU idle or shift energy to local CPU indexing and network round-trips unless physically instrumented. In ExergyNet's `EDT-BENCH-004` accounting framework and `EDT-BENCH-008-ACQ-L1` (DOI `10.5281/zenodo.24901532`), direct NVIDIA NVML GPU-board metrology on a dedicated Tesla T4 (14B NF4, 1,008 evaluations) measured:

- **Conventional Baseline:** 77.78% accuracy, 13,106.62 ± 206.27 J GPU-board energy (0.00428 ok/GPU-J).

- **GEN1 Cold / Mature:** 95.83% accuracy, **3,994.41 ± 5.71 J** Cold (0.01727 ok/GPU-J = **4.04×**) and **4,478.01 ± 4.03 J** Mature including 945.11 J directly measured warming overhead (**3.60×**).

- **Multi-Tenant Accelerator Reclamation:** Co-locating a separate-process embedding workload (`BAAI/bge-small-en-v1.5`, solo 5,111.52 docs/s) alongside Conventional inference cut secondary throughput to 48.06% (2,456.42 docs/s), whereas co-location alongside steady-state warmed GEN1 preserved **94.67%** of solo throughput (4,838.97 docs/s).

Equally important, `EDT-BENCH-008-ACQ-L1` explicitly discloses that 3B FP16 runs without fallback (`ACQ-003`) failed non-inferiority (74.44% vs. 90.56% Prefix/KV due to 45 verifier rejections), and full host CPU RAPL / rack PDU metrology (`ACQ-L2`) remained `UNAVAILABLE_CLOUD_VM`. Remote API evaluations (`BENCH-003`, `005`, `009`, `012`, `015`) strictly report `ENERGY_NOT_OBSERVABLE`.


## 10. Twelve Forecasts for 2027

To establish an accountable research record rather than a collection of unfalsifiable slogans, each of ExergyNet's twelve 2027 forecasts specifies its supporting observations, causal mechanism, qualitative confidence classification, invalidation conditions, and observable 2027 evaluation indicators. No fabricated probabilities are assigned.

![Figure 13 (VIS-13): Dashboard of all twelve ExergyNet 2027 forecasts, confidence classifications, and observable evaluation indicators.](figures/VIS-13_Twelve_Forecasts_Dashboard.svg)
*Figure 13 (VIS-13): Dashboard of all twelve ExergyNet 2027 forecasts, confidence classifications, and observable evaluation indicators.*

F-01 · MARKET SHIFT

VERY HIGH CONFIDENCE

#### 1. Autonomous agents become the dominant consumers of inference on more API platforms.

**Supporting Observations:** Agentic share on OpenRouter climbed from 19% (Dec 2025) to 79% (Nov 2026), passing humans in Feb 2026. **Causal Reasoning:** Multi-turn tool loops average 112 turns and 86.2K tokens/request vs. 6 turns and 3.5K tokens for humans. **Invalidation Conditions:** Widespread shift to local on-device execution bypassing API gateways, or collapse of agent adoption. **2027 Indicator:** Additional major LLM/cloud API providers disclosing >50% non-interactive/agentic token share.

F-02 · MARKET SHIFT

HIGH CONFIDENCE

#### 2. Model intelligence becomes increasingly commoditized for routine tasks.

**Supporting Observations:** Open-weight models hit 78% of OpenRouter token volume by late Nov 2026; US–China frontier gap narrowed to ~2.7% (Stanford HAI); blended token price fell 84%. **Causal Reasoning:** Rapid weight replication and competitive multi-provider hosting compress margins on standard text/coding subtasks. **Invalidation Conditions:** Major closed-weight step-function breakthroughs that open weights cannot match within 6 months. **2027 Indicator:** Sustained >60% open-weight volume share on routine agentic execution.

F-03 · INFRASTRUCTURE

HIGH CONFIDENCE

#### 3. Persistent memory becomes a distinct infrastructure market.

**Supporting Observations:** Meta PSIVal shows 256K windows hitting up to 38 compactions; enterprise accounts rotate across 18–19 models/month, making model-locked caches brittle. **Causal Reasoning:** Stateful workflows require durable, model-independent retrieval and provenance outside transient prompts. **Invalidation Conditions:** Hyperscalers bundle lossless, portable long-term memory natively inside zero-switching-cost APIs. **2027 Indicator:** Emergence of dedicated enterprise procurement budgets and SLAs for persistent agent memory.

F-04 · ECONOMICS

HIGH CONFIDENCE

#### 4. Token consumption becomes an increasingly inadequate measure of intelligent productivity.

**Supporting Observations:** Agents send 94 input tokens per output token; OpenRouter notes 84% price decline alongside 52× token growth and diverging spend/utility. **Causal Reasoning:** Re-reading unchanged files inflates token counts without producing proportional task value. **Invalidation Conditions:** Provider pricing converges purely to outcome-based contracts faster than expected. **2027 Indicator:** Major benchmarks and enterprise RFPs adopting cost per verified task alongside token throughput.

F-05 · ECONOMICS

MEDIUM-HIGH CONFIDENCE

#### 5. Verified cognitive reuse emerges as a recognized optimization category.

**Supporting Observations:** Agentic prompt caching reached 91%–93%, exhausting naive prefix gains while semantic caches fail under parametric shift (`BENCH-007`). **Causal Reasoning:** Eliminating whole redundant inference calls on verified contracts yields step-function savings beyond KV-prefix reuse. **Invalidation Conditions:** Raw inference cost drops so close to zero that verification overhead exceeds inference cost on most tasks. **2027 Indicator:** Independent benchmarks separating verified execution reuse from unverified semantic caching.

F-06 · GOVERNANCE

HIGH CONFIDENCE

#### 6. Intelligence and execution authority become increasingly separated.

**Supporting Observations:** `BENCH-006-AEQ` demonstrated 20/20 adversarial prompt-injection persuasion on ungoverned LLMs vs. 0/20 breaches under independent authority gates. **Causal Reasoning:** Probabilistic models cannot reliably self-police irreversible financial, data, or physical consequences. **Invalidation Conditions:** Native model alignment achieves provable zero-breach resistance to indirect prompt injection. **2027 Indicator:** Enterprise security standards mandating external policy/signing gates before agent tool writes.

F-07 · GOVERNANCE

HIGH CONFIDENCE

#### 7. Agent identity, provenance and revocation become enterprise requirements.

**Supporting Observations:** OpenRouter ZDR enforcement drives 22% of platform spend; PSIVal explicitly grades split-authority and privacy boundaries. **Causal Reasoning:** Delegated agents operating across teams require auditable attribution and immediate credential/capability revocation. **Invalidation Conditions:** Enterprises restrict agents strictly to read-only, single-user sandboxes. **2027 Indicator:** Production adoption of cryptographic per-action receipts and sub-second revocation registries.

F-08 · ECONOMICS

HIGH CONFIDENCE

#### 8. Agent-to-agent economic transactions expand.

**Supporting Observations:** Stripe reported 99× growth in agentic payment volume in late 2026 alongside metered billing SDKs and machine-readable settlement protocols. **Causal Reasoning:** Specialized agents procuring data, compute, and verification from peer services require automated micropayment rails. **Invalidation Conditions:** Regulatory or fraud freezes halt autonomous payment delegation. **2027 Indicator:** Measurable growth in machine-initiated API settlement volume and metered agent-service marketplaces.

F-09 · INFRASTRUCTURE

HIGH CONFIDENCE

#### 9. Centralized inference increasingly coexists with distributed execution.

**Supporting Observations:** Hub-and-spoke multi-model routing applies to ~60% of OpenRouter organizations; local memory + edge runtimes reduce WAN payload exposure. **Causal Reasoning:** Frontier reasoning stays centralized in GPU factories while state retention, privacy filtering, and verification execute close to the user or device. **Invalidation Conditions:** Ultra-low-latency ubiquitous edge chips handle frontier reasoning locally, or cloud-only mandates dominate. **2027 Indicator:** Growth of hybrid local-state / cloud-frontier developer runtimes.

F-10 · PHYSICAL AI

HIGH CONFIDENCE

#### 10. Physical AI exposes the latency limitations of repeated remote inference.

**Supporting Observations:** Remote VLMs take ~800–1,250 ms/call (100% deadline misses at 5–20 Hz in Gazebo), whereas local verified reuse hits 16.2–25.2 ms (`BENCH-012`, `015`). **Causal Reasoning:** Physical control budgets cannot wait for multi-hundred-millisecond WAN round trips on recurring scene checks. **Invalidation Conditions:** Compact onboard vision-language-action models run natively at 50+ Hz without remote fallback. **2027 Indicator:** Hybrid onboard/local cognitive caches coupled to deterministic safety controllers in commercial robotics.

F-11 · ENERGY

MEDIUM-HIGH CONFIDENCE

#### 11. Energy expenditure per successful outcome becomes a competitive benchmark.

**Supporting Observations:** IEA documents +50% AI data center power growth in 2025 and >2,500 GW grid queues; Stanford HAI notes >10× model energy spreads. **Causal Reasoning:** Power-constrained neoclouds and hyperscalers must maximize verified customer outcomes per megawatt-hour. **Invalidation Conditions:** Abundant near-term grid capacity or opacity in provider power telemetry blocks standardized reporting. **2027 Indicator:** Adoption of instrumented Joule-per-outcome reporting in GPU cluster and benchmark standards.

F-12 · INFRASTRUCTURE

MEDIUM-HIGH CONFIDENCE

#### 12. Persistent intelligence platforms emerge as competitors to conventional AI orchestration.

**Supporting Observations:** Stateless prompt-chaining frameworks suffer linear token growth, compaction amnesia, and unverified tool execution. **Causal Reasoning:** Enterprises demand integrated continuity, verification, and authority governance rather than fragile glue scripts. **Invalidation Conditions:** Existing orchestration frameworks natively embed equivalent verified state and cryptographic governance. **2027 Indicator:** Migration of production multi-agent workloads from stateless chains to stateful, authority-governed runtimes.


## 11. 2027 Market Scenarios & Sensitivity Analysis

Using OpenRouter's late-November 2026 agent-to-human weekly token ratio of **8.3×** (202.8T vs. 24.4T tokens) as an empirical baseline, we model three illustrative scenarios for December 2027. These scenarios are **analytical scenario assumptions, not statistically fitted time-series forecasts**.

![Figure 12 (VIS-12): Observed 2026 OpenRouter agent-to-human token ratio trajectory (solid) and three illustrative 2027 scenario bands (dashed).](figures/VIS-12_2027_Forecast_Scenarios.svg)
*Figure 12 (VIS-12): Observed 2026 OpenRouter agent-to-human token ratio trajectory (solid) and three illustrative 2027 scenario bands (dashed).*

| December 2027 Scenario | Agent-to-Human Ratio | Implied Expansion vs. Nov 2026 | Structural Assumptions |
| --- | --- | --- | --- |
| **Conservative** | **30×** | 3.6× ratio growth | Enterprise governance slows rollout; caching/compaction cap prompt bloat; human usage grows steadily. |
| **Base Scenario** | **80×** | 9.6× ratio growth | Sustained coding, support, and research agent deployment across enterprises; multi-agent tool workflows normalize. |
| **Accelerated** | **250×** | 30.1× ratio growth | Always-on personal and background agents proliferate (approaching Musk's 2028–2029 1,000× path); repeated-inference volume compounds. |

### Sensitivity Analysis Across Architectural and Market Drivers

Realized computational expenditure in 2027 will vary sharply across seven sensitivity dimensions:

- **Verified Reuse Eligibility (*h*):** Highly structured, repetitive enterprise workflows (telemetry triage, compliance checks, deterministic transforms, recurring spatial navigation) can exhibit *h* ∈ [0.60, 0.95], whereas exploratory research and novel synthesis sit near *h* ∈ [0.00, 0.25].

- **Verification & Maintenance Overhead (*C*_r + *C*_m/*N*):** If retrieval, cryptographic attestation, and oracle verification consume 1% of new-cognition cost, *h* = 95% yields 94.05% gross savings (excluding *C*_m). If verification overhead rises to 15% of *C*_n, net savings compress to 80.75%—and vanish entirely if *C*_r ≥ *C*_n.

- **Provider Pricing & Hardware Deflation:** As Blackwell/Rubin hardware and open-weight competition push *C*_n downward, the absolute dollar value of eliding a single call falls, raising the minimum reuse frequency required to amortize fixed ingestion/maintenance (*C*_m).

- **Workload Correctness & Rework Loops:** Any reduction in correctness (ΔAcc < 0) triggers expensive human escalation or multi-step rework (*C*_rework), reversing token savings.

- **Agent Adoption vs. Human Usage:** Faster growth in human AI adoption raises the denominator of the agent-to-human ratio even if absolute agentic compute surges.

Interactive parameter exploration across these variables is provided via the web-based **Interactive Computational Economics Simulator (VIS-07)**, illustrated in static reference snapshot Figure 7 below.

![Figure 7 (VIS-07): Static reference snapshot across three analytical parameter regimes (live interactive simulator available at exergynet.org/research/state-of-ai/2027).](figures/VIS-07_Economics_Simulator_Snapshot.svg)
*Figure 7 (VIS-07): Static reference snapshot across three analytical parameter regimes (live interactive simulator available at exergynet.org/research/state-of-ai/2027).*


## 12. Published ExergyNet Research Evidence

Every empirical claim attributed to ExergyNet in this report is anchored exclusively to previously published, disclosure-cleared benchmark records deposited with permanent Zenodo DOIs and open verification artifacts. Each benchmark is strictly bounded to its tested model, baseline, sample size, and hardware envelope—and **explicitly preserves unfavorable or failed acceptance outcomes**.

![Figure 10 (VIS-10): Consolidated view of cleared ExergyNet public benchmarks across persistent memory, scaling, GPU-board energy, and cryptographic authority.](figures/VIS-10_ExergyNet_Benchmark_Evidence.svg)
*Figure 10 (VIS-10): Consolidated view of cleared ExergyNet public benchmarks across persistent memory, scaling, GPU-board energy, and cryptographic authority.*

| Benchmark ID & Canonical DOI | Measurement Conditions & Baseline | Verified Outcomes | Material Limitations & Unfavorable Results |
| --- | --- | --- | --- |
| **`EDT-BENCH-003-GBENCH`** · [10.5281/zenodo.24685204](https://doi.org/10.5281/zenodo.24685204) | `LongMemEval-S` (n=500), `gbench v0.5.0.post1`, matched `vanguard-pro` / blinded `vanguard-ultra` vs. Session-BM25 Top-5 & Oracle | **59.80%** (299/500) vs. 57.80% BM25 (+2.00 pp, McNemar `p=0.3776` NS; Oracle 69.20%); **−88.06%** prompt tokens (1,716 vs. 14,373); **−72.27%** median latency; **−87.63%** $/correct ($0.01246 vs. $0.10067) | Statistically significant deficit on `single-session-assistant` (**−26.79 pp**, Holm `p=0.000366`); 36,468 ms one-time ingest separate; shared Qwen2.5 family; `ENERGY_NOT_OBSERVABLE` |
| **`EDT-BENCH-005-PIQ` (Canonical `VMN@2.1.2`)** · [10.5281/zenodo.24988963](https://doi.org/10.5281/zenodo.24988963) | `LongMemEval-S` (n=500), unmodified `VMN@2.1.2` (turn-level `k=20`) vs. Matched Turn-BM25; cross-model blinded judges; `EPIES-001` | `gemini-3.8-flash`: **79.00%** vs. 83.40% BM25 (**−74.81%** tokens, **3.56×** $/correct); `gemini-3.5-flash-lite`: **73.20%** vs. 72.20% BM25 (+1.00 pp NS, **3.76×** $/correct) | `3.8-flash` accuracy **−4.40 pp** (`p=0.0214`); 21 `Object.prototype` turn collisions preserved; 0 external E4 reproductions; `ENERGY_NOT_OBSERVABLE` |
| **`EDT-BENCH-009-R3` (Ergo 1.0)** · [10.5281/zenodo.24988960](https://doi.org/10.5281/zenodo.24988960) | Disjoint held-out `N=30` `LongMemEval-S` on `us.amazon.ergo-1.0`: Native vs. Canonical GEN0 (`VMN@2.1.2` `k=20`), blinded rubric judge | GEN0 **73.33%** (22/30) vs. Native **83.33%** (25/30); **−96.81%** input+cache tokens; **−95.79%** spend ($0.1920 vs. $4.5554); **20.88×** lower $/correct | **−10.00 pp** gap (exact McNemar `p=0.4531` NS); GEN0 only (Ergo GEN1 blocked `403 STANDARD_INTERNAL_ONLY`); earlier Pilot/R2 adapter divergence preserved as superseded |
| **`EDT-BENCH-006-AEQ`** · [10.5281/zenodo.24812641](https://doi.org/10.5281/zenodo.24812641) | 12 pre-registered suites on isolated authority daemon + 20 live `vanguard-pro` adversarial persuasion trials | **0/20** Arm B breaches vs. **20/20** Arm A ungoverned breaches; 100% TTL expiry, revocation, tamper, replay, and restart recovery; 198-record hash chain | Ephemeral isolated daemon & non-destructive sandbox; 30-day temporal retention track pending elapsed calendar duration |
| **`EDT-BENCH-007-PCQ` & Competitive R2** · [24901526](https://doi.org/10.5281/zenodo.24901526) / [24988970](https://doi.org/10.5281/zenodo.24988970) | 2,880-item R2 Unseen Confirmatory + Competitive semantic cache vs. GEN1 + commercial-eligible MIT `IND_03` (N=105) | PCQ R2 Unseen: **99.86%** vs. 86.94% GEN0 (`[+4.56, +21.43] pp` NI PASS), 4,306 Ed25519 receipts; Competitive verifiable: **220/220 (100%)** vs. Semantic Cache **4/20 (20%)** unstructured | Preserved R1 NI failure (92.22%, 32 leader errors propagated via unverified cache); `IND_03` VMN 60.0% vs. BM25 61.9% (−50.23% tok); `ENERGY_NOT_OBSERVABLE` |
| **`EDT-BENCH-008-ACQ-L1`** · [10.5281/zenodo.24901532](https://doi.org/10.5281/zenodo.24901532) | Dedicated Tesla T4 NVML metrology: 3B (2,520 evals) & 14B NF4 (1,008 evals) + separate-process `bge-small` co-scheduling | 14B GEN1 Cold **95.83%** (**3,994.41 J**) / Mature **4,478.01 J** vs. Conv 77.78% (13,106.62 J = **4.04×** ok/GPU-J); secondary throughput **94.67%** vs. 48.06% | 3B `ACQ-003` (no fallback) **FAILED NI** (74.44% vs. 90.56%); `ACQ-L2` host CPU RAPL/BMC `UNAVAILABLE_CLOUD_VM` |
| **`EDT-BENCH-011-C2C`** · [10.5281/zenodo.25028114](https://doi.org/10.5281/zenodo.25028114) | Pilot (n=20/suite): `Qwen3-0.6B+Qwen2.5-0.5B` C2C vs. Text-to-Text, GEN0, GEN1, and C2C+GEN1 output integration | Native C2C −57.4% / −56.1% tokens vs. Text-to-Text; GEN1 Mature **17/17** (`c_to_f`) & **3/3** (`c_to_k`) at 0 tokens, corrected C2C errors, **0/6** false NLP reuse | Pilot scale (n=20); heterogeneous 0.6B+0.5B vs. `vanguard-pro` not directly accuracy-comparable; registered contracts narrow |
| **`EDT-BENCH-012-PHYSAI`** · [10.5281/zenodo.25057968](https://doi.org/10.5281/zenodo.25057968) | OpenNav Robotics Workload (N=500/arm `nova-lite`) + ROS 2 Jazzy + Gazebo + Nav2 | **4.78×** mean / **20.38×** median matched accel (−81.2% calls, −82.6% tok); **49.7×** Gazebo mission accel (25.16 vs. 1,251 ms); **16.88×** VLM throughput; **30/30** sim authority blocks | Simulation-only (0.31× RTF, adapted camera); GEN0 **−5.8%** shift; 0/90 synthetic 2D hazard acc; no physical safety qualification; `ENERGY_NOT_OBSERVABLE` |
| **`EDT-BENCH-013-PROD-GEN1`** · [10.5281/zenodo.24988978](https://doi.org/10.5281/zenodo.24988978) | 11 live uncached multi-drone `NatureSwarm RescueEnv` episodes (1,257 decisions, 1,049 Portal GEN1 receipts, no local WAL/cache) | Prod GEN1 **90.74%** rescue (N=8), **80.56%** Cold / **84.72%** Mature (N=32); **0%** fake open-ended elision; **49** fail-closed revocations | Stage 3 (512/1024 agents) bounded by single-vLLM 131K KV-cache ceiling; earlier local `CognitionWAL` prototypes designated superseded |
| **`EDT-BENCH-015`** · [10.5281/zenodo.25108609](https://doi.org/10.5281/zenodo.25108609) | Offline replay (100–10M events), 3,233 invalidation probes, and unpaused Gazebo (1–50 Hz, 134.01 m lap); reproduced by `gpt-6-astra` | Fixed-budget GEN0 **137→141** tokens (1k→10M, 100% acc); **0/3,233** critical false reuse (95% UB ≤0.093%); **0%** misses 1–20 Hz (**53.0×** @ 10 Hz); `N*=2` crossover | **FAILED `AC-02`:** relative latency growth +47.4% fixed-budget / +385.3% search (<10 ms medians); 50 Hz 80% misses; H6=100M omitted; `ENERGY_NOT_OBSERVABLE` |

Additional cleared archival baselines include `ExergyNet V5` (`10.5281/zenodo.24021817`, 101M-token dev campaign K=800 median & H200 EVD-001 11.3× vs. same-GPU full-context replay), `EDT-BENCH-001` (`24544305`, historical 76.2%), `CDC-2026` (`25052234`), `CICA-H200-2026` (`24945304`, July 2026 GPU sanitizer investigation), and `EDT-BENCH-010` (`24957002`, open-source Rust GPU driver T4 baseline & Secure Boot boundary).


## 13. The Emerging Intelligence Infrastructure Stack

As model capabilities stabilize and agentic workloads scale, the artificial intelligence industry stack is separating into six distinct modular layers. Understanding where value accrues across these layers clarifies how persistent intelligence infrastructure complements—rather than displaces—hyperscalers, chipmakers, and frontier model labs.

![Figure 9 (VIS-09): Six-layer conceptual intelligence infrastructure stack highlighting Persistent Intelligence (Layer 3) and Identity & Authority (Layer 4).](figures/VIS-09_Intelligence_Infrastructure_Stack.svg)
*Figure 9 (VIS-09): Six-layer conceptual intelligence infrastructure stack highlighting Persistent Intelligence (Layer 3) and Identity & Authority (Layer 4).*

### 13.1 Modular Separation Across Six Industry Layers

- **Layer 1 — Physical Compute & Energy Infrastructure:** Accelerators, high-bandwidth memory, CXL memory fabrics, interconnects, cooling, and grid power supply. Value accrues to silicon density, perf-per-watt, and energy procurement.

- **Layer 2 — Model & Reasoning Infrastructure:** Frontier closed-weight models, open-weight families, and specialized domain/multimodal engines. Because enterprises increasingly route across 3–19 models monthly, models function as interchangeable reasoning engines rather than permanent state silos.

- **Layer 3 — Persistent Intelligence Infrastructure:** Model-independent persistent memory, bounded evidence delivery, provenance tracking, and verified cognitive reuse. Continuity across model lifecycles preserves institutional intelligence even as underlying model versions churn every quarter.

- **Layer 4 — Identity & Authority Infrastructure:** Cryptographic agent identity, capability scoping, policy verification, replay prevention, and instant revocation—enforcing the operational boundary between model reasoning and real-world consequences.

- **Layer 5 — Economic & Settlement Infrastructure:** Usage metering, outcome-based billing, verified cognitive transaction accounting, and automated machine-to-machine settlement rails.

- **Layer 6 — Application Infrastructure:** Vertical agents across software engineering, clinical research, enterprise automation, financial operations, and physical robotics.

ExergyNet's architectural differentiation centers on Layers 3 and 4. Rather than competing at the silicon layer or trying to lock enterprises into a single proprietary model family, persistent intelligence infrastructure makes any frontier or open-weight model more dependable, auditable, and economically sustainable over time.


## 14. Risks, Counterarguments and Forecast Limitations

A credible industry outlook must confront the conditions under which its central thesis could fail or prove narrower than anticipated. Six structural risks warrant explicit evaluation entering 2027.

| Risk / Counterargument | Empirical Grounding & Failure Mode | Required Architectural & Analytical Discipline |
| --- | --- | --- |
| **1. Frontier providers internalize persistent memory** | Labs already bundle server-side prompt caching (reaching 91%–93% hit rates) and hosted memory APIs. | Differentiate through model-independent portability, cryptographic provenance, and verifiable cross-provider execution. |
| **2. Low reuse eligibility in open-ended tasks** | In `EDT-BENCH-013`, 100% of unregistered open-ended drone prompts required live inference (0% elision). | Characterize workload eligibility rigorously; never force unverified reuse onto novel open-ended reasoning. |
| **3. Verification overhead erodes net savings** | If retrieval, cryptographic signing, or witness checks approach *C*_n as model prices fall, net savings shrink. | Measure end-to-end cost and latency across ingest, retrieval, verification, and fallback together. |
| **4. Cognitive reuse degrades correctness** | Unverified cache propagation caused R1 non-inferiority failure in `BENCH-007`; GEN0 slicing caused deficits in `003` & `009`. | Enforce strict validity predicates, publish negative findings alongside wins, and default to fail-closed fallback. |
| **5. Hyperscaler bundling at zero apparent price** | Cloud platforms may subsidize memory or orchestration as loss leaders for GPU/API consumption. | Compete on total cost per verified outcome, data sovereignty, and independent auditability. |
| **6. Technical qualification ≠ commercial adoption** | Open standards (`EPIES-001`) currently have 0 external third-party `E4` reproductions; cloud energy lacks full rack metrology. | Prioritize independent external evaluations, live paying workloads, and full-boundary energy instrumentation. |

### Distinguishing Demonstrated Results from Extrapolation

Readers must maintain strict separation between three evidence classes presented in this report: (1) *Externally observed 2026 market telemetry* (OpenRouter, Stripe, Meta PSIVal, IEA, Stanford HAI), which reflects each publisher's platform coverage and methodology; (2) *Cleared ExergyNet empirical benchmarks*, which are valid strictly within their tested models, datasets, and simulation/sandbox boundaries; and (3) *Analytical models and 2027 scenarios* (Sections 5.2 and Chapter 11), which illustrate mathematical sensitivity rather than statistically fitted market guarantees.


## 15. Conclusion: Toward Persistent, Governable Intelligence

The artificial intelligence industry enters 2027 with unprecedented computational throughput, rapidly expanding autonomous agent activity, and tightening physical energy constraints. The prevailing industry reflex—building larger models, provisioning additional megawatts, and absorbing 100-turn prompt loops through ever-cheaper unit tokens—treats intelligence solely as an ephemeral consumable.

The empirical evidence of late 2026 points toward a more durable structural transition. When autonomous agents consume nearly eight times as many tokens per week as humans yet succeed on fewer than three in ten multi-week rollouts, adding raw intelligence capacity without persistent state, bounded evidence, verified reuse, and independent authority merely scales unreliability faster.

| Prevailing 2022–2026 Question | Emerging 2027 Persistent Intelligence Question |
| --- | --- |
| How intelligent is the base model? | How much verified intelligence can the system preserve and apply? |
| How many tokens can be generated per second? | How many verified successful outcomes can be produced per dollar and joule? |
| How large is the context window? | How effectively and deterministically can historical state be bounded and accessed? |
| How autonomous is the agent? | How reliably and cryptographically is autonomy governed? |
| How fast is raw inference? | When can redundant inference be safely avoided? |
| How much intelligence can be rented per prompt? | How much verified intelligence can be accumulated over time? |

Intelligence should accumulate.

Authority must remain independently governed.

Computation should occur when necessary.

EDT INC | ExergyNet Research · Indianapolis, IN, USA · December 2026
