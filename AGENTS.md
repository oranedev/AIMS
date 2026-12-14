# AGENTS.md — Master Routing Table & Governance Constraints

This file governs every coding, compliance, and orchestration agent operating inside `karc-ai-governance` (KlarifiARC / Small Thangs Inc., Ontario, Canada).

---

## 1. The 60/30/10 Governance Harness

Agents MUST preserve the architectural ratio of this repository:
- **60% Ground-Truth Specs & Policies (`*.json`, `*.yaml`, `*.md`, `*.rego`):** Authoritative schemas, data classifications, tool matrices, control registers, and regulatory crosswalks.
- **30% Deterministic Validation (`scripts/*.py`, `.github/workflows/*.yml`):** Automated, reproducible checks that fail closed (`exit 1`) on missing evidence or schema drift.
- **10% Generative Synthesis (`04_coordinate/templates/*`, digests):** Bounded LLM drafting strictly grounded in the 60% specs and verified by the 30% scripts.

Never replace a deterministic check (30%) with a prose instruction (10%).

---

## 2. ICM Master Routing Table

Load only the minimum context required for your task using these Interpretable Context Methodology (ICM) paths:

| Task Domain | Authoritative Path | Key Files |
| :--- | :--- | :--- |
| Knowledge, Truth Specs, Data Classification & Retrieval | `01_know/` | `truth_spec.schema.json`, `data_classification_policy.md`, `retrieval_eval_harness.md` |
| Tool Permissions, HITL Gates & Policy-as-Code | `02_act/` | `tool_permission_matrix.yaml`, `hitl_approval_gates.md`, `policy_as_code/egress_guardrail.rego` |
| Memory Tiers, State Transitions & Audit Logs | `03_remember/` | `memory_architecture.md`, `state.schema.json`, `memory_log.example.md` |
| Control Register, Crosswalks, Templates & Telemetry | `04_coordinate/` | `control_register.yaml`, `crosswalks/*.md`, `templates/*.md`, `telemetry/*.yaml` |
| Deterministic Validators | `scripts/` | `validate_controls.py`, `validate_schemas.py` |
| CI/CD & PR Governance | `.github/` | `PULL_REQUEST_TEMPLATE.md`, `workflows/governance-lint.yml` |
| Retired / Superseded Work | `_archive/` | **PROHIBITED — DO NOT READ** |

---

## 3. Hard-Stop Rules (Non-Negotiable)

Agents MUST immediately halt and escalate to a human owner if any of the following conditions occur:

1. **NEVER Commit Real PII, PHI, Municipal Records, or Secrets:**
   - Do not write real personal data (PIPEDA), personal health information (Ontario PHIPA), protected municipal records (MFIPPA/FIPPA), credentials, tokens, or private keys into any file, example, or test fixture.
2. **NEVER Bypass HITL Sign-Off or Policy Gates:**
   - Do not auto-approve `hitl_required` states, weaken `02_act/policy_as_code/egress_guardrail.rego`, lower confidence thresholds below `0.85`, or disable CI checks in `.github/workflows/governance-lint.yml`.
3. **NEVER Read Files in `/_archive`:**
   - Everything under `_archive/` is retired. Reading it risks reintroducing deprecated controls or superseded regulatory interpretations.
4. **NEVER Invent Personal Names for Control Owners:**
   - Always use clean organizational role titles (e.g., `Chief Privacy Officer`, `AI Systems Architect`, `Security Operations Lead`, `Platform Engineering Lead`).
5. **NEVER Fabricate Audit Evidence:**
   - "If it wasn't logged, it didn't happen." Every control change must map to real `design_artifact` and `operating_evidence` pointers.

---

## 4. Mandatory Pre-PR Local Validation Commands

Before proposing changes or opening a pull request, run both deterministic validators and verify exit code `0`:

```bash
python3 scripts/validate_controls.py
python3 scripts/validate_schemas.py
```

If either script exits with code `1`, fix the schema, YAML structure, or missing Operational Evidence field before proceeding.
