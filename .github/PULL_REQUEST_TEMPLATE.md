## Governance Change Summary

- **KARC Pillar(s) Impacted:** [ ] `01_know`  [ ] `02_act`  [ ] `03_remember`  [ ] `04_coordinate`  [ ] `scripts/`
- **Control ID(s) Affected:** _(e.g., `KARC-A-02`, or `N/A` for documentation-only changes)_
- **Change Type:** [ ] New Control  [ ] Policy/Schema Update  [ ] Validator/CI Update  [ ] Crosswalk/Template Update

---

## Mandatory Governance Checklist

### 1. Operational Evidence Pointer
- [ ] Every added or modified control in `04_coordinate/control_register.yaml` populates all 5 Operational Evidence fields (`design_artifact`, `operating_evidence`, `control_owner`, `verification_frequency`, `failure_action`).
- [ ] Referenced `design_artifact` paths exist in this repository.

### 2. PII / PHI / Secrets Verification
- [ ] Confirmed **zero** real PII (PIPEDA), PHI (ON PHIPA), municipal records (MFIPPA/FIPPA), or secrets/tokens are present in code, examples, or commit history.
- [ ] All sample payloads use synthetic, clearly labeled placeholder data.

### 3. Deterministic Validation
- [ ] Ran `python3 scripts/validate_controls.py` locally (exit code `0`).
- [ ] Ran `python3 scripts/validate_schemas.py` locally (exit code `0`).

### 4. Control Owner Sign-Off
- [ ] Control Owner role identified: _(e.g., Chief Privacy Officer / AI Systems Architect / Security Operations Lead)_
- [ ] Required HITL / Control Owner approval obtained before merge (mandatory for changes to `02_act/policy_as_code/`, `02_act/tool_permission_matrix.yaml`, or `04_coordinate/control_register.yaml`).
