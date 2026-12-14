# Global AI, Security & Privacy Standards Crosswalk

**Owner Role:** AI Governance Lead  
**Last Reviewed:** `2026-12-13`

This crosswalk aligns the KARC Framework (`04_coordinate/control_register.yaml`) with leading international AI management, information security, privacy, and assurance standards.

---

## 1. Framework Mapping Matrix

| Standard | Core Functions / Clauses | Mapped KARC Controls | Primary Repository Artifacts |
| :--- | :--- | :--- | :--- |
| **NIST AI RMF 1.0** | **GOVERN** (1.2, 1.5 — accountability, policies, telemetry)<br>**MAP** (2.3 — data lineage & context)<br>**MEASURE** (2.5, 2.7, 4.2 — evals, drift, auditability)<br>**MANAGE** (1.3, 2.2 — HITL, blast-radius controls) | `KARC-C-01`, `KARC-C-02`<br>`KARC-K-01`<br>`KARC-K-03`, `KARC-R-02`<br>`KARC-A-01`, `KARC-A-02` | `control_register.yaml`, `truth_spec.schema.json`, `retrieval_eval_harness.md`, `hitl_approval_gates.md`, `kpi_okr_definitions.yaml` |
| **ISO/IEC 42001:2023** (AIMS) | **Clause 6.1** (Risk actions), **Clause 9.1 / 9.3** (Monitoring & management review), **Annex A.6.2** (AI system lifecycle & logging), **A.7.2** (Data for AI), **A.9.3** (Human oversight) | `KARC-K-01`, `KARC-K-03`, `KARC-A-02`, `KARC-R-02`, `KARC-C-01`, `KARC-C-02` | `control_register.yaml`, `state.schema.json`, `model_behaviour_risk_review.md`, `sample_cpo_weekly_digest.md` |
| **ISO/IEC 27001:2022** (ISMS) | **A.5.15** (Access control), **A.8.2** (Privileged access), **A.8.15** (Logging), **A.8.24** (Cryptography & data protection) | `KARC-A-01`, `KARC-A-03`, `KARC-R-03` | `tool_permission_matrix.yaml`, `egress_guardrail.rego`, `memory_log.example.md` |
| **ISO/IEC 27701:2019** (PIMS) | **7.4** (Privacy by design & default), **7.4.7** (Retention & disposal), PII controller/processor safeguards | `KARC-K-02`, `KARC-R-01`, `KARC-C-03` | `data_classification_policy.md`, `memory_architecture.md`, `breach_rrosh_triage_template.md` |
| **SOC 2 Type II** (Trust Services Criteria) | **CC3.2** (Risk assessment), **CC6.1** (Logical access), **CC6.6** (Boundary protection), **CC7.2** (Anomaly & security monitoring) | `KARC-A-01`, `KARC-A-03`, `KARC-R-03`, `KARC-C-01` | `tool_permission_matrix.yaml`, `egress_guardrail.rego`, `governance-lint.yml`, `memory_log.example.md` |

---

## 2. Continuous Kinetic Assurance Principle

Unlike point-in-time audit spreadsheets, every mapping above is tied to automated CI checks (`scripts/validate_controls.py`, `scripts/validate_schemas.py`) and runtime telemetry (`04_coordinate/telemetry/kpi_okr_definitions.yaml`), producing continuous audit evidence for external assessors.
