# Human-in-the-Loop (HITL) Approval Gates & Red Stop Triggers (Pillar A — Act)

**Control Reference:** `KARC-A-01`, `KARC-A-02`  
**Owner Role:** AI Systems Architect & Chief Privacy Officer

---

## 1. Deterministic Gate Philosophy

Autonomous agents operate inside explicit blast-radius boundaries. Whenever a deterministic policy gate fires, execution **halts immediately** (fail-closed) and transitions `state.json` to `status: "HITL_BLOCKED"` until an authorized human role records cryptographic/PR sign-off.

---

## 2. "Red Stop" Triggers (Immediate Execution Halt)

Any single trigger below forces an immediate **Red Stop**:

| Trigger ID | Condition | Deterministic Threshold | Mandatory Action | Approver Role |
| :--- | :--- | :--- | :--- | :--- |
| `RS-01` | **Low Model Confidence / Grounding** | `confidence_score < 0.85` OR `citation_grounding < 0.90` | Halt output generation; surface uncertainty and source gaps to human reviewer. | Domain Control Owner |
| `RS-02` | **Unredacted PII / PHI / MFIPPA Egress** | Any DLP or OPA match (`egress_guardrail.rego` denies) | Drop payload immediately; log metadata hash; open incident triage if external call attempted. | Chief Privacy Officer |
| `RS-03` | **High-Impact Write or Policy Mutation** | Any write to `main`, `02_act/policy_as_code/`, `control_register.yaml`, or external system state | Block direct execution; require PR + documented Control Owner sign-off. | Control Owner + Security Ops Lead |
| `RS-04` | **Tool / MCP Scope Escalation** | Agent requests unlisted tool, denied path (`/_archive`), or exceeds retry budget (`>2`) | Terminate turn; quarantine session; alert Security Operations. | Security Operations Lead |
| `RS-05` | **Cross-Border Data Transfer** | Destination region not in `ca-central-1` / `ca-west-1` without approved PIA | Block egress; escalate for Privacy Impact Assessment. | Chief Privacy Officer |

---

## 3. Approval Workflow & State Transition

1. Agent detects gate condition and writes `status: "HITL_BLOCKED"` with `block_reason_code` (e.g., `RS-01`) into `state.json`.
2. Agent appends a structured entry to `memory_log.md` referencing the blocked action hash (no raw PII/PHI).
3. Human approver reviews the proposed action via Pull Request or `1-3-1 Executive Decision Memo` (`04_coordinate/templates/decision_memo_131_template.md`).
4. Only after explicit approval is logged may the orchestrator transition state to `APPROVED_TO_RESUME` and execute the scoped action.
