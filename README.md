# AIMS
AI &amp; Privacy Governance Modeling
# AI & Privacy Governance Operating Model

Deterministic templates, control registers, and technical verification checks for operationalizing Canadian privacy law (PIPEDA, PHIPA, MFIPPA) and AI risk frameworks (NIST AI RMF, ISO/IEC 42001).

## Control-to-Artifact Mapping

| Governance Domain | Framework / Statute Alignment | Repository Artifact |
| :--- | :--- | :--- |
| AI System Inventory & Risk Tiering | NIST AI RMF (Map), ISO 42001 | `/inventory/` |
| Pre-Audit Persistence, TTL & DSAR Triage | PIPEDA, PHIPA, Law 25 | `/audits/five-question-seam-spec.md` |
| Human-in-the-Loop & Approval Gates | ISO 42001, Ontario IPC | `/controls/hitl-review-gates.md` |
| Data Discovery & Automated DSR | PIPEDA / PHIPA | `privacy-implementation-lab` (Ethyca Fides) |

## Verification Standard
Every control in this repository is paired with a concrete pass/fail check (automated regression test, schema guard, or written PIA evidence artifact)—not policy prose alone.
