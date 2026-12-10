# EDT Permanent Publication Disclosure Governance Policy

**Policy ID:** `EDT-PUB-GOV-001`  
**Mandating Authority:** EDT Trustee (`Order M`)  
**Effective Date:** `2026-12-10`  

## Mandatory Prepublication Gate Sequence

Every public paper, repository update, dataset, benchmark report, website edit, social post, or generated documentation MUST pass:

1. **`DRAFT`** — Maintain public-approved claims and restricted internal knowledge in strictly separated artifact classes.
2. **`IP CLASSIFICATION`** — Apply `PUBLIC APPROVED` vs `EDT INTERNAL RESTRICTED` vs `EDT TRUSTEE ONLY` (`WHAT-not-HOW`; default to restricted when uncertain).
3. **`CUMULATIVE DISCLOSURE AUDIT`** — Verify that combining the proposed artifact with all other public EDT artifacts cannot materially accelerate reconstruction of protected technology.
4. **`INDEPENDENT SENTINEL`** — Fail-closed review by an independent Sentinel / auditing agent prior to release.
5. **`AUTHORIZED PUBLICATION`** — Trustee or explicit bounded authorization + automated CI disclosure gate verification (`scripts/disclosure_gate_check.py`).
