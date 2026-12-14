# Canadian Privacy, Public-Sector & AI Regulatory Crosswalk

**Owner Role:** Chief Privacy Officer  
**Jurisdiction:** Federal Canada, Ontario, and Quebec  
**Last Reviewed:** `2026-12-13`

This crosswalk maps KlarifiARC's executable KARC controls (`04_coordinate/control_register.yaml`) to applicable Canadian statutory and regulatory obligations.

---

## 1. Master Statutory Crosswalk

| Statute / Guideline | Key Statutory Requirement | Mapped KARC Controls | Operational Evidence Artifact |
| :--- | :--- | :--- | :--- |
| **PIPEDA** (Federal Private Sector) | Principles 4.5 (Limiting Retention), 4.6 (Accuracy), 4.7 (Safeguards); **s.10.1** (RROSH Breach Reporting to OPC & individuals); **s.10.3** (24-month breach record-keeping) | `KARC-K-01`, `KARC-K-02`, `KARC-A-03`, `KARC-R-01`, `KARC-R-03`, `KARC-C-03` | `01_know/data_classification_policy.md`, `03_remember/memory_log.example.md`, `04_coordinate/templates/breach_rrosh_triage_template.md` |
| **Ontario PHIPA** (Health Sector) | **s.12** (Reasonable steps to protect PHI; notification of theft/loss/unauthorized use); **s.13** (Retention & secure disposal); **s.17** (Agents & Health Information Network Providers acting for HICs) | `KARC-K-01`, `KARC-K-02`, `KARC-A-03`, `KARC-R-01`, `KARC-R-03`, `KARC-C-03` | `01_know/data_classification_policy.md` (Tier 3B `RESTRICTED_PHI`), `02_act/policy_as_code/egress_guardrail.rego`, `breach_rrosh_triage_template.md` |
| **Ontario MFIPPA / FIPPA** (Municipal & Provincial Public Sector) | Collection limitation, use/disclosure restrictions (**MFIPPA s.32 / FIPPA s.42**), custody & control of municipal/public records, protection against unauthorized access | `KARC-K-02`, `KARC-A-03`, `KARC-R-01` | `01_know/truth_spec.schema.json` (Canadian residency `ca-central-1`), `01_know/data_classification_policy.md` (Tier 3C `MUNICIPAL_PROTECTED`) |
| **Ontario Bill 194 (EDSTA)** (Enhancing Digital Security and Trust Act) | Public-sector AI transparency, risk management, accountability, human oversight, and cybersecurity safeguards for Ontario institutions | `KARC-K-01`, `KARC-A-02`, `KARC-C-01`, `KARC-C-02` | `02_act/hitl_approval_gates.md`, `04_coordinate/control_register.yaml`, `04_coordinate/templates/model_behaviour_risk_review.md` |
| **Quebec Law 25** (Act to modernize legislative provisions respecting personal information) | Mandatory Privacy Impact Assessments (PIAs) for cross-border transfers & new systems; **s.12.1** automated decision-making transparency & right to human review; **s.3.5** confidentiality incident reporting to CAI | `KARC-K-02`, `KARC-A-02`, `KARC-R-01`, `KARC-C-03` | `01_know/truth_spec.schema.json` (`cross_border_transfer_requires_pia: true`), `02_act/policy_as_code/egress_guardrail.rego` (`RS-05`), `breach_rrosh_triage_template.md` |
| **OSFI Guideline E-23** (Model Risk Management) | Enterprise model inventory, independent validation, ongoing performance/drift monitoring, human override governance, and senior management reporting | `KARC-K-03`, `KARC-A-02`, `KARC-R-02`, `KARC-C-01`, `KARC-C-02` | `01_know/retrieval_eval_harness.md`, `04_coordinate/templates/model_behaviour_risk_review.md`, `04_coordinate/telemetry/kpi_okr_definitions.yaml` |
| **OSFI Guideline B-13** (Technology and Cyber Risk Management) | Least-privilege access control, data loss prevention, third-party/API boundary security, and rapid cyber incident detection/response | `KARC-A-01`, `KARC-A-03`, `KARC-R-03`, `KARC-C-03` | `02_act/tool_permission_matrix.yaml`, `02_act/policy_as_code/egress_guardrail.rego`, `MTTD < 1m` KPI |

---

## 2. Canadian Data Residency Invariant

By default, all KlarifiARC production retrieval indices, semantic stores, and audit logs reside strictly within Canadian cloud regions (`ca-central-1`, `ca-west-1`). Any cross-border processing triggers `RED_STOP_RS05` unless a documented Privacy Impact Assessment (PIA) and transfer impact assessment are approved by the Chief Privacy Officer.
