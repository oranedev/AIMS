# Privacy Incident vs. Breach of Security Safeguards — RROSH & PHIPA Triage Checklist

**Incident ID:** `INC-YYYY-NNN`  
**Detected Timestamp (UTC):** `YYYY-MM-DDTHH:MM:SSZ`  
**Triage Lead Role:** Chief Privacy Officer & Security Operations Lead  
**Control Reference:** `KARC-C-03`, `KARC-R-03`

---

## 1. Containment First (Immediate — `< 15 Minutes`)

- [ ] Quarantine affected agent session, MCP tool, or vector index partition.
- [ ] Preserve metadata-only audit logs (`memory_log.md`, OPA decision logs, `state.json`) — **do not copy raw PII/PHI into tickets**.
- [ ] Confirm whether unauthorized egress or external API transmission actually occurred.

---

## 2. Classification: Security Incident vs. Breach of Security Safeguards

- **General Privacy / Security Incident (No Unauthorized Access/Disclosure):** e.g., DLP scanner caught and dropped incidental PII before embedding (`100%` drop, zero external exposure). Log in internal register; complete root-cause fix.
- **Breach of Security Safeguards (PIPEDA s.10.1):** Loss of, unauthorized access to, or unauthorized disclosure of personal information resulting from a breach of safeguards or failure to establish safeguards. **Proceed to Section 3 immediately.**

---

## 3. PIPEDA RROSH Assessment (Real Risk of Significant Harm)

Evaluate both statutory factors under **PIPEDA s.10.1(8)**:

1. **Sensitivity of the Personal Information:**
   - [ ] Health / clinical data (PHIPA PHI), financial credentials, SIN, government IDs, or vulnerable-person records?
2. **Probability of Misuse:**
   - [ ] Was the data exposed to an unauthorized external party, malicious actor, or unencrypted third-party endpoint?
   - [ ] Was data encrypted with uncompromised keys or confirmed irreversibly purged before access?

**RROSH Determination:** `[ ] RROSH MET (Mandatory Reporting)  [ ] RROSH NOT MET (Internal Record Only)`

- **PIPEDA s.10.3 Mandatory Record-Keeping:** Regardless of RROSH outcome, retain the breach record for a **minimum of 24 months** from the date the breach was determined to have occurred.
- **If RROSH Met:** Notify the **Office of the Privacy Commissioner of Canada (OPC)** and affected individuals **as soon as feasible**, plus any third-party organizations able to mitigate harm.

---

## 4. Ontario PHIPA & Quebec Law 25 Notification Checks

### Ontario PHIPA (`s.12(2)` & `s.17`)
- [ ] Does the incident involve Personal Health Information (PHI) held on behalf of a Health Information Custodian (HIC)?
- [ ] **If YES:** Notify the **Health Information Custodian (HIC)** at the **first reasonable opportunity** (as an agent/HINP under s.17) and support mandatory **Information and Privacy Commissioner of Ontario (IPC)** and affected-individual notification under s.12(2).

### Quebec Law 25 (`s.3.5`)
- [ ] Are Quebec residents' personal information affected with a **risk of serious injury**?
- [ ] **If YES:** Notify the **Commission d'accès à l'information (CAI)** and affected individuals promptly, and record in the statutory Register of Confidentiality Incidents.

---

## 5. Sign-Off & Post-Incident Corrective Action

- **Chief Privacy Officer Sign-Off Date (UTC):** `________________`
- **Corrective Action Control / PR Reference:** `________________`
