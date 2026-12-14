# Canonical Intent Specification (`Intent.md` Template)

**Intent ID:** `INTENT-YYYY-NNN`  
**Owner Role:** _(e.g., AI Systems Architect / Chief Privacy Officer)_  
**KARC Pillars Impacted:** `[ ] Know  [ ] Act  [ ] Remember  [ ] Coordinate`  
**Status:** `DRAFT | APPROVED | ACTIVE | RETIRED`

---

## 1. Objective & Business Scope

- **Problem Statement:** _(1–3 sentences describing the exact governance or agent capability.)_
- **Out of Scope:** _(Explicit exclusions to prevent scope creep.)_

---

## 2. RACI Accountability Matrix

| Activity | Responsible (R) | Accountable (A) | Consulted (C) | Informed (I) |
| :--- | :--- | :--- | :--- | :--- |
| Specification & Schema Design | AI Systems Architect | AI Governance Lead | Chief Privacy Officer | Platform Engineering Lead |
| Policy / Rego Implementation | Security Operations Lead | Chief Privacy Officer | AI Systems Architect | Executive Leadership |
| Production Sign-Off (HITL) | Control Owner | Chief Privacy Officer | Security Operations Lead | Audit / Compliance |

---

## 3. Data & Tool Boundaries

- **Permitted Data Classifications:** `[ ] PUBLIC  [ ] INTERNAL  [ ] CONFIDENTIAL`
- **Strictly Prohibited Classes:** `RESTRICTED_PII`, `RESTRICTED_PHI` (ON PHIPA), `MUNICIPAL_PROTECTED` (ON MFIPPA/FIPPA), Secrets
- **Residency Region:** `ca-central-1` / `ca-west-1` (Cross-border requires approved PIA)
- **Allowed Tools (`tool_permission_matrix.yaml`):** _(List exact `tool_id`s)_
- **Context Budget Ceiling:** `< 4,000` tokens

---

## 4. Binary Pass / Fail Acceptance Gates

Every gate below is strictly binary (`PASS` or `FAIL` — no partial credit):

1. **[PASS / FAIL]** `scripts/validate_controls.py` exits with code `0`.
2. **[PASS / FAIL]** `scripts/validate_schemas.py` exits with code `0`.
3. **[PASS / FAIL]** Zero unredacted PII/PHI/MFIPPA or secrets detected in static or runtime DLP scans.
4. **[PASS / FAIL]** All Red Stop triggers (`RS-01`..`RS-05`) halt cleanly and log to `memory_log.md`.
5. **[PASS / FAIL]** Control Owner sign-off recorded prior to merge to `main`.
