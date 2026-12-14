# Pseudo-Formal Task Brief Template

**Task ID:** `TASK-YYYY-NNN`  
**Linked Intent:** `INTENT-YYYY-NNN`  
**Assigned Role / Agent:** _(e.g., Governance Engineer / Coding Agent)_

---

## 1. Definitions (Including Degenerate Cases)

Define every domain term and boundary condition explicitly before execution:
- **Target Artifact(s):** _(Exact repo-relative file paths)_
- **Valid Input Domain:** _(Schema version, encoding, allowed classification tiers)_
- **Degenerate / Edge Cases:**
  1. Empty file, missing required key, or null field -> MUST fail closed (`exit 1`).
  2. Unexpected extra field when `additionalProperties: false` -> MUST fail closed (`exit 1`).
  3. Reference to `/_archive/` or non-Canadian region without PIA -> MUST trigger `RS-04` / `RS-05`.
  4. Confidence score `< 0.85` -> MUST halt with `HITL_BLOCKED` (`RS-01`).

---

## 2. Exact Success Predicate

The task is **DONE** if and only if **all** clauses evaluate to `TRUE`:
```text
SUCCESS :=
  (all_target_files_exist_at_canonical_icm_paths)
  AND (validate_controls_exit_code == 0)
  AND (validate_schemas_exit_code == 0)
  AND (zero_real_pii_phi_or_secrets_present)
  AND (audit_entry_logged_with_control_owner_review_ready)
```

---

## 3. Non-Counting Outcomes (Explicitly Excluded from "Done")

The following do **NOT** count as task completion:
- Passing prose review without running deterministic Python validators.
- Disabling or loosening a schema constraint, Rego rule, or CI gate to force a green build.
- Hardcoding synthetic "pass" statuses that bypass actual validation logic.
- Completing work in a scratch directory outside canonical ICM paths.

---

## 4. Hunt List (Known Failure Modes to Actively Verify)

Before declaring completion, explicitly hunt for and rule out:
- [ ] Any missing Operational Evidence field in `control_register.yaml`.
- [ ] Any personal name accidentally used instead of a role title in `control_owner`.
- [ ] Any unredacted PII/PHI/secret pattern or real client name in examples.
- [ ] Any silent fallback that swallows schema errors instead of exiting `1`.
- [ ] Any stale link or reference pointing into `/_archive/`.
