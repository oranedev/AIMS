# Data Classification & Ingestion Policy (Pillar K — Know)

**Control Reference:** `KARC-K-01`, `KARC-K-02`  
**Owner Role:** Chief Privacy Officer  
**Jurisdiction:** Ontario & Federal Canada (PIPEDA, ON PHIPA, ON MFIPPA/FIPPA, QC Law 25, ON Bill 194)

---

## 1. Purpose

This policy defines mandatory data sensitivity tiers, ingestion boundaries, and deterministic redaction rules for all knowledge bases, vector indices, and agent retrieval pipelines operated by KlarifiARC (Small Thangs Inc.).

---

## 2. Classification Tiers

| Tier | Label | Definition & Canadian Statutory Scope | AI Ingestion Rule |
| :--- | :--- | :--- | :--- |
| **Tier 0** | `PUBLIC` | Published documentation, open standards, public statutes. | Allowed; source URI and SHA-256 hash required. |
| **Tier 1** | `INTERNAL` | Non-sensitive operating models, architecture specs, anonymized telemetry. | Allowed in Canadian regions (`ca-central-1` / `ca-west-1`) with access controls. |
| **Tier 2** | `CONFIDENTIAL` | Commercial agreements, proprietary workflows, pre-release roadmaps. | Allowed only in tenant-isolated indices; PII scrubber mandatory prior to embedding. |
| **Tier 3A** | `RESTRICTED_PII` | Identifiable personal information under **PIPEDA** and **Quebec Law 25** (names, emails, SINs, financial identifiers, IP/device identifiers linked to individuals). | **PROHIBITED** in shared embeddings or model training. Ephemeral processing requires explicit consent, PIA, and deterministic masking. |
| **Tier 3B** | `RESTRICTED_PHI` | Personal Health Information under **Ontario PHIPA** (health card numbers, diagnoses, treatment plans, clinician notes, health information custodian records under s.12/s.17). | **STRICTLY PROHIBITED** from general-purpose agent RAG or external LLM endpoints without a dedicated PHIPA-compliant HINP/agent agreement, encryption, and written CPO authorization. |
| **Tier 3C** | `MUNICIPAL_PROTECTED` | Records governed by **Ontario MFIPPA / FIPPA** (municipal constituent correspondence, bylaw complaints, closed-session council records, personal information held by public institutions). | **STRICTLY PROHIBITED** from cross-tenant indexing, external model training, or non-Canadian storage. Requires institutional authorization and Bill 194 (EDSTA) AI transparency register entry. |

---

## 3. Prohibited Ingestion Rules (Hard Stops)

The following artifacts MUST be rejected deterministically at ingestion time (before chunking or embedding):

1. Unredacted **Ontario Health Card Numbers (OHIP)**, **Social Insurance Numbers (SIN)**, or payment card numbers (PAN/CVV).
2. Raw **PHIPA** clinical or patient-identifiable records without formal de-identification verified against IPC Ontario De-identification Guidelines.
3. Unredacted **MFIPPA/FIPPA** constituent personal records or solicitor-client privileged municipal documents.
4. Any credentials, API keys, OAuth tokens, `.env` files, or private cryptographic keys.
5. Files residing in `/_archive/` or sources lacking an active entry in `truth_spec.json`.

---

## 4. Incidental PII / PHI Drop Procedure

If the pre-ingestion DLP scanner or runtime egress guardrail detects incidental PII/PHI:
1. **Drop & Quarantine:** Immediately drop the chunk from the retrieval context (target: **100% Incidental PII Drop Rate**).
2. **Log Metadata Only:** Record timestamp, source ID, detector rule ID, and SHA-256 hash of the rejected payload in the immutable audit log—**never** log the raw PII/PHI value.
3. **Escalate:** Trigger `04_coordinate/templates/breach_rrosh_triage_template.md` if unauthorized disclosure occurred or may have occurred.
