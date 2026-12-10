# EDT Permanent Publication Disclosure Governance Policy

**Policy ID:** `EDT-PUB-GOV-001`  
**Mandating Authority:** EDT Trustee (`EDT-CDCP-IP-CONTAINMENT-001`, Order M)  
**Effective Date:** `2026-12-10`  
**Scope:** All EDT INC and ExergyNet papers, technical reports, repositories, datasets, Hugging Face artifacts, Zenodo deposits, benchmark reports, social posts, website updates, AI-readable indexes (`llms.txt`), and agent-generated documentation across ExergyCode, Kilo, and CI/CD pipelines.

---

## 1. Governing Principle

> **Loud on WHAT has been demonstrated.**  
> **Precise about the envelope in which it was demonstrated.**  
> **Quiet on HOW.**

No agent, researcher, or automated workflow may publish restricted architecture, implementation-enabling derivations, or proprietary internals merely to strengthen a scientific argument or demonstrate technical sophistication.

---

## 2. Mandatory Prepublication Gate Sequence

Every public artifact **must** pass all five sequential stages before public release, commit to a public branch, Zenodo publication, Hugging Face upload, website deployment, or social dissemination:

```
1. DRAFT
   ↓
2. IP CLASSIFICATION (Order H)
   ↓
3. CUMULATIVE DISCLOSURE AUDIT
   ↓
4. INDEPENDENT SENTINEL REVIEW (Fail-Closed)
   ↓
5. AUTHORIZED PUBLICATION (Trustee / Explicit Bounded Authorization)
```

### Stage 1: `DRAFT`
- Maintain **public-approved claims** and **restricted/Trustee-only knowledge** in strictly separated artifact classes and storage directories.
- Never draft public papers inside repositories or branches containing unredacted internal specifications or patent drafts.

### Stage 2: `IP CLASSIFICATION`
Classify every technical statement, equation, figure, table, metadata field, and reference:
- **`PUBLIC APPROVED`**: Demonstrated capabilities, high-level problem statements, measured empirical outcomes, benchmark results with explicit experimental envelopes and negative/limiting findings, commercial value propositions, approved IP notices, high-level scientific contributions.
- **`EDT INTERNAL RESTRICTED`**: Internal architectural composition, implementation-enabling mathematical derivations, control-plane decision procedures, resource-allocation logic, cognitive execution pathways, internal data structures, memory selection mechanisms, compilation/reuse mechanisms, verification/enforcement internals, proprietary integration mechanisms, unpublished performance ceilings, exploitable implementation limitations.
- **`EDT TRUSTEE ONLY`**: Patent-sensitive implementation details, complete reproduction pathways, unfiled inventions, strategic convergence roadmaps, proprietary physical substrate relationships, internal engineering discoveries reducing competitive advantage.
- **Default Rule:** Whenever classification is uncertain, **default to restricted**.
- **Explicit Redaction Prohibitions:**
  - Zero references to withdrawn identifiers (`10.5281/zenodo.24728558`, `24728557`, `research-cdcp.html`, `CDCP_PUBLIC_PAPER_FINAL`).
  - Zero references to prohibited terminology (`Landauer`, `Charles Bennett`, and related bit-erasure framing).

### Stage 3: `CUMULATIVE DISCLOSURE AUDIT`
Evaluate whether the proposed artifact—when combined with *all already-published EDT papers, repositories, patent titles, Hugging Face datasets, website pages, and open-source packages*—allows a competent external engineering organization to materially accelerate reconstruction of EDT's protected technology. Check:
- Direct disclosure
- Indirect disclosure (parameter values, structural hints, figure labels)
- Cumulative disclosure across multiple public artifacts
- Patent-bar exposure (35 U.S.C. § 102 and foreign absolute novelty)

### Stage 4: `INDEPENDENT SENTINEL REVIEW` (Fail-Closed)
- Assign an independent Sentinel or fresh-context auditing agent (separate from the drafting agent) to inspect the exact candidate bytes (Markdown, HTML, PDF via `pdftotext`, JSON, SVG, Zenodo/HF metadata).
- Require an explicit `VERDICT: PASS` with zero direct, indirect, or cumulative leaks and 100% empirical/limitation honesty.
- **Fail Closed:** Any ambiguity, missing limitation, or unverified claim blocks publication and forces revision.

### Stage 5: `AUTHORIZED PUBLICATION`
- Confirm Trustee authorization or active bounded Fire Order authority.
- Run automated CI/pre-commit disclosure gate checks (`scripts/disclosure_gate_check.py` and `.github/workflows/disclosure-gate.yml`).
- Select licensing consistent with EDT IP policy (do not default blindly to `CC BY 4.0` for prose/reports; preserve third-party dataset/harness licenses and non-retroactivity).
- Verify live unauthenticated URLs post-publication.

---

## 3. Enforcement Mechanisms Implemented

1. **Kilo / ExergyCode Global Instruction Gate:** `/home/edt/.config/kilo/instructions/prepublication-disclosure-gate.md` loaded via `/home/edt/.config/kilo/kilo.json`.
2. **Repository Automated CI Gates:**
   - `ezumba/exergynet-research`: `scripts/disclosure_gate_check.py` + `.github/workflows/disclosure-gate.yml`
   - `ezumba/exergynet-site-public`: `scripts/disclosure_gate_check.py` + `.github/workflows/disclosure-gate.yml`
3. **Prohibited-Pattern Fail-Closed Rules:** Automated scans block pushes/PRs containing withdrawn DOIs/URLs (`24728558`, `24728557`, `research-cdcp`), prohibited terminology (`Landauer`, `Charles Bennett`), or restricted control-plane formalism symbols (`N_q =`, `Sigma_J`, `J_select`, `K_q`, `U_net`).
