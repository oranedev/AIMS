package karc.act.egress

# KARC Pillar A (Act) — Deterministic Egress & Write Action Guardrail
# Control Reference: KARC-A-02, KARC-A-03
# Default posture: DENY BY DEFAULT (fail-closed)

default allow := false

# Allowed Canadian data residency regions
allowed_regions := {"ca-central-1", "ca-west-1"}

# Allowed read-only tools that do not require HITL sign-off
readonly_tools := {"TOOL-READ-REPO-01", "TOOL-READ-VECTOR-02"}

# Allowed low-impact append-only tools
low_impact_write_tools := {"TOOL-WRITE-STATE-03"}

# High-impact write or external egress tools requiring explicit HITL approval
hitl_required_tools := {"TOOL-WRITE-PR-04", "TOOL-WRITE-EGRESS-05"}

# Permit read-only or low-impact append actions when all safety invariants hold
allow if {
    not has_prohibited_data
    region_permitted
    confidence_sufficient
    not targets_archive
    input.tool_id in (readonly_tools | low_impact_write_tools)
}

# Permit high-impact write / egress actions ONLY with explicit HITL approval
allow if {
    not has_prohibited_data
    region_permitted
    confidence_sufficient
    not targets_archive
    input.tool_id in hitl_required_tools
    input.hitl_approved == true
    is_string(input.hitl_approver_role)
    count(input.hitl_approver_role) > 0
}

# --- Deterministic Deny Reasons ---

deny[msg] if {
    has_prohibited_data
    msg := "RED_STOP_RS02: Unredacted PII, Ontario PHIPA PHI, or MFIPPA municipal record detected in egress payload."
}

deny[msg] if {
    not region_permitted
    msg := sprintf("RED_STOP_RS05: Destination region '%v' is outside permitted Canadian residency zones without approved PIA.", [input.destination_region])
}

deny[msg] if {
    not confidence_sufficient
    msg := sprintf("RED_STOP_RS01: Confidence score %v is below mandatory 0.85 threshold.", [input.confidence_score])
}

deny[msg] if {
    targets_archive
    msg := "RED_STOP_RS04: Access to retired /_archive directory is strictly prohibited."
}

deny[msg] if {
    input.tool_id in hitl_required_tools
    not input.hitl_approved
    msg := sprintf("RED_STOP_RS03: High-impact action '%v' requires explicit HITL approval.", [input.tool_id])
}

# --- Helper Predicates ---

has_prohibited_data if {
    input.dlp_scan.contains_unredacted_pii == true
}

has_prohibited_data if {
    input.dlp_scan.contains_unredacted_phi == true
}

has_prohibited_data if {
    input.dlp_scan.contains_mfippa_protected == true
}

has_prohibited_data if {
    input.dlp_scan.contains_secrets == true
}

region_permitted if {
    input.destination_region in allowed_regions
}

region_permitted if {
    input.cross_border_pia_approved == true
}

confidence_sufficient if {
    input.confidence_score >= 0.85
}

targets_archive if {
    some path in input.target_paths
    contains(path, "_archive/")
}
