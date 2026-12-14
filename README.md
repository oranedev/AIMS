# KARC AI Governance Operating Model (`karc-ai-governance`)

**KlarifiARC (Small Thangs Inc., Ontario, Canada)** — Production-ready, plain-text-first AI Governance Control Repository implementing the **KARC Framework (Know, Act, Remember, Coordinate)**.

> **Core Thesis:** Compliance is a continuous kinetic rate, not a static PDF. Every governance control in this repository is version-controlled, machine-validated in CI/CD, and bound to deterministic operational evidence.

---

## Architecture: The 60/30/10 Governance Harness

`karc-ai-governance` enforces a strict **60/30/10 Harness** to prevent governance drift, hallucinated policy compliance, and unverified autonomous actions:

| Layer | Share | Purpose | Primary Artifacts |
| :--- | :---: | :--- | :--- |
| **Ground-Truth Specs & Policies** | **60%** | Canonical machine-readable schemas, control registers, permission matrices, and regulatory crosswalks | `*.schema.json`, `*.yaml`, `*.md`, `*.rego` |
| **Deterministic Verification** | **30%** | Automated Python validators, schema checks, OPA policy gates, and CI/CD lint pipelines | `scripts/validate_*.py`, `.github/workflows/governance-lint.yml` |
| **Generative Synthesis** | **10%** | Bounded LLM reasoning, executive digest drafting, and template-guided risk reviews | `AGENTS.md`, `04_coordinate/templates/*` |

```mermaid
flowchart LR
    subgraph K["01_know (Know)"]
        K1["truth_spec.schema.json"]
        K2["Data Classification\n(PIPEDA / PHIPA / MFIPPA)"]
        K3["Hybrid Retrieval &\nContext Budget (<4k)"]
    end

    subgraph A["02_act (Act)"]
        A1["tool_permission_matrix.yaml"]
        A2["HITL Approval Gates\n(Red Stop <0.85)"]
        A3["OPA/Rego Egress Guardrail"]
    end

    subgraph R["03_remember (Remember)"]
        R1["4-Tier Memory Architecture"]
        R2["state.schema.json\n(Stateless Transitions)"]
        R3["Append-Only Audit Log"]
    end

    subgraph C["04_coordinate (Coordinate)"]
        C1["control_register.yaml\n(12 Starter Controls)"]
        C2["Canadian & Global\nCrosswalks"]
        C3["KPI/OKR Telemetry &\nCPO Digest"]
    end

    K --> A --> R --> C
    C -. "Continuous Feedback & CI/CD Gates" .-> K
```

---

## Repository Map (ICM Routing Conventions)

This repository uses **Interpretable Context Methodology (ICM)** numbered directories so both human auditors and autonomous agents can locate authoritative controls deterministically:

```text
karc-ai-governance/
├── README.md                          # Operating model overview & architecture
├── AGENTS.md                          # Master agent routing table, hard-stop rules, 60/30/10 constraints
├── LICENSE                            # Apache-2.0 for code/schemas (CC-BY-4.0 note for documentation)
├── .gitignore
├── requirements-dev.txt               # Python validation dependencies (PyYAML, jsonschema)
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md       # Governance PR checklist (evidence, owner sign-off, PII check)
│   └── workflows/
│       └── governance-lint.yml        # CI/CD gate validating control register & JSON schemas
├── 01_know/                           # Pillar K — Knowledge, Retrieval & Data Surface Discovery
├── 02_act/                            # Pillar A — Tools, Least Privilege & Blast-Radius Controls
├── 03_remember/                       # Pillar R — 4-Tier Memory, Retention & Immutable Audit Trails
├── 04_coordinate/                     # Pillar C — Orchestration, Control Register & Regulatory Crosswalks
├── scripts/                           # Deterministic Python validators (30% harness)
└── _archive/                          # Retired artifacts (strictly off-limits to agents)
```

---

## The 4 KARC Pillars & Regulatory Alignment

| Pillar | Governance Focus | Key Controls | Primary Canadian & Global Frameworks |
| :--- | :--- | :--- | :--- |
| **K — Know** | Canonical truth specs, PII/PHI/MFIPPA data classification, hybrid retrieval & context budgeting | `KARC-K-01` .. `KARC-K-03` | PIPEDA, ON PHIPA (s.12/17), ON MFIPPA/FIPPA, NIST AI RMF (MAP) |
| **A — Act** | Least-privilege tool scoping, MCP boundaries, HITL Red Stop gates, OPA egress guardrails | `KARC-A-01` .. `KARC-A-03` | OSFI E-23 / B-13, ON Bill 194 (EDSTA), ISO/IEC 42001, SOC 2 Type II |
| **R — Remember** | 4-tier memory boundaries, retention/purge enforcement, stateless `state.json`, immutable logs | `KARC-R-01` .. `KARC-R-03` | PIPEDA (RROSH), QC Law 25, ISO/IEC 27001 / 27701 |
| **C — Coordinate** | Control register, 5 Operational Evidence Questions, regulatory crosswalks, executive telemetry | `KARC-C-01` .. `KARC-C-03` | NIST AI RMF (GOVERN/MEASURE/MANAGE), ISO/IEC 42001, OSFI E-23 |

---

## The 5 Operational Evidence Questions

Every control in `04_coordinate/control_register.yaml` is rejected by CI unless it defines all five operational evidence fields:

1. **`design_artifact`** — What repository file, schema, or policy proves the control is designed?
2. **`operating_evidence`** — What runtime log, metric, or ticket proves the control actually operated?
3. **`control_owner`** — Which organizational role is accountable for maintaining the control?
4. **`verification_frequency`** — How often is effectiveness verified (e.g., per-PR, daily heartbeat, quarterly)?
5. **`failure_action`** — What deterministic halt, quarantine, alert, or HITL escalation triggers on failure?

---

## Quickstart: Local Validation

Run the deterministic validators locally before opening any pull request:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_controls.py
python3 scripts/validate_schemas.py
```

Both scripts must exit with status code `0`. Any missing operational evidence field, invalid KARC pillar/layer, or schema violation exits with status code `1` and blocks CI merge on `main`.

---

## Governance & Contribution Rules

- **Zero Secrets / Zero Real PII or PHI:** Never commit customer data, health records, municipal identifiers, or API keys. Use synthetic examples only.
- **No Unaudited Bypasses:** Changes to `02_act/policy_as_code/` or `04_coordinate/control_register.yaml` require completing `.github/PULL_REQUEST_TEMPLATE.md` and obtaining Control Owner sign-off.
- **Agents Must Read `AGENTS.md` First:** Coding and governance agents operating in this repository are bound by the routing table and hard-stop rules in `AGENTS.md`.
