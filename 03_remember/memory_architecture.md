# 4-Tier Memory Architecture, Retention & Purge Policy (Pillar R — Remember)

**Control Reference:** `KARC-R-01`, `KARC-R-02`, `KARC-R-03`  
**Owner Role:** Chief Privacy Officer & Platform Engineering Lead  
**Core Axiom:** *"If it wasn't logged, it didn't happen."*

---

## 1. The 4-Tier Memory Model

KlarifiARC strictly separates agent memory into four bounded tiers to prevent cross-session data leakage, silent context drift, and statutory retention violations (PIPEDA Principle 4.5, Ontario PHIPA s.12/13, Quebec Law 25):

| Tier | Memory Type | Storage Medium | Allowed Data Classes | Retention / TTL | Purge Rule |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | **Working Memory** | Ephemeral RAM / single-turn context (`<4,000` tokens) | `PUBLIC`, `INTERNAL`, `CONFIDENTIAL` (redacted) | Duration of single turn (`<= 5 min`) | Zeroed immediately upon turn completion; never persisted raw. |
| **Tier 2** | **Semantic Memory** | Versioned canonical specs (`01_know/`) & ca-central-1 vector index | `PUBLIC`, `INTERNAL`, approved `CONFIDENTIAL` | Governed by `freshness_sla_hours` in `truth_spec.json` | Hard-reindexed on git commit; retired files moved to `/_archive` and purged from index. |
| **Tier 3** | **Episodic Memory** | Append-only audit trail (`memory_log.md`) & stateless `state.json` | Metadata, decision hashes, control IDs, approval roles (**ZERO PII/PHI**) | **24 months** minimum (aligned to SOC 2 / PIPEDA RROSH 24-month breach record retention) | Immutable WORM/append-only during retention window; cryptographic purge upon expiry unless legal hold applies. |
| **Tier 4** | **Procedural Memory** | Deterministic policies, Rego rules, tool matrices, and CI scripts (`02_act/`, `scripts/`) | Code, schemas, control definitions | Indefinite (Git commit history) | Modified exclusively via Pull Request with Control Owner sign-off and passing CI gates. |

---

## 2. Stateless Turn-Based State Transitions (`state.json`)

Agents MUST NOT rely on opaque conversational history for governance state. Every turn loads a validated `state.json` (conforming to `03_remember/state.schema.json`), executes within its scoped permission matrix, and emits an updated `state.json` plus an append-only audit entry.

- Allowed statuses: `INITIALIZED`, `IN_PROGRESS`, `HITL_BLOCKED`, `APPROVED_TO_RESUME`, `COMPLETED`, `HALTED_RED_STOP`.
- Any transition out of `HITL_BLOCKED` requires a non-empty `hitl_approver_role` and `approval_reference` (e.g., PR URL or signed ticket ID).

---

## 3. Data Subject Rights & Purge Verification

- Because **zero** unredacted PII/PHI is permitted in Tiers 2, 3, or 4, individual access/deletion requests under PIPEDA / Quebec Law 25 cannot be obstructed by buried model memory.
- If an incidental PII leak is discovered in any memory tier, Security Operations executes immediate quarantine + index purge within **4 hours**, records the incident in `breach_rrosh_triage_template.md`, and preserves metadata-only forensic logs for 24 months.
