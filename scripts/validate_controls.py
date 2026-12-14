#!/usr/bin/env python3
"""Deterministic validator for 04_coordinate/control_register.yaml.

Verifies that every control in the KARC Control Register defines valid
metadata (control_id, karc_pillar, layer, regulatory_mappings) and all
5 Operational Evidence fields:
  1. design_artifact (must also exist in the repository)
  2. operating_evidence
  3. control_owner
  4. verification_frequency
  5. failure_action

Uses PyYAML when installed (e.g., in CI via requirements-dev.txt) and
provides a strict stdlib fallback parser for offline/local execution.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None

REPO_ROOT = Path(__file__).resolve().parent.parent
CONTROL_REGISTER_PATH = REPO_ROOT / "04_coordinate" / "control_register.yaml"

VALID_PILLARS = {"Know", "Act", "Remember", "Coordinate"}
PILLAR_PREFIX = {
    "Know": "KARC-K-",
    "Act": "KARC-A-",
    "Remember": "KARC-R-",
    "Coordinate": "KARC-C-",
}
VALID_LAYERS = {"Preventive", "Detective", "Corrective"}
REQUIRED_EVIDENCE_FIELDS = (
    "design_artifact",
    "operating_evidence",
    "control_owner",
    "verification_frequency",
    "failure_action",
)
CONTROL_ID_RE = re.compile(r"^KARC-[KARC]-\d{2,}$")


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
        return value[1:-1]
    return value


def _fallback_parse_control_register(text: str) -> dict[str, Any]:
    """Minimal deterministic YAML parser for control_register.yaml when PyYAML is absent."""
    data: dict[str, Any] = {}
    controls: list[dict[str, Any]] = []
    in_controls = False
    current_control: dict[str, Any] | None = None
    current_list_key: str | None = None

    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))

        if indent == 0:
            current_list_key = None
            if stripped == "controls:":
                in_controls = True
                data["controls"] = controls
                continue
            in_controls = False
            if ":" not in stripped:
                raise ValueError(f"Line {line_no}: Expected key: value, got {stripped!r}")
            k, v = stripped.split(":", 1)
            data[k.strip()] = _unquote(v)
            continue

        if not in_controls:
            continue

        if indent == 2 and stripped.startswith("- "):
            current_control = {}
            controls.append(current_control)
            current_list_key = None
            rest = stripped[2:].strip()
            if rest:
                if ":" not in rest:
                    raise ValueError(f"Line {line_no}: Expected mapping in control item")
                k, v = rest.split(":", 1)
                current_control[k.strip()] = _unquote(v)
            continue

        if current_control is None:
            raise ValueError(f"Line {line_no}: Unexpected indented content before control item")

        if indent == 4:
            if ":" not in stripped:
                raise ValueError(f"Line {line_no}: Expected key: value inside control")
            k, v = stripped.split(":", 1)
            key = k.strip()
            val = v.strip()
            if val == "":
                current_control[key] = []
                current_list_key = key
            else:
                current_control[key] = _unquote(val)
                current_list_key = None
            continue

        if indent >= 6 and stripped.startswith("- "):
            if current_list_key is None or not isinstance(current_control.get(current_list_key), list):
                raise ValueError(f"Line {line_no}: List item without parent list key")
            current_control[current_list_key].append(_unquote(stripped[2:]))
            continue

        raise ValueError(f"Line {line_no}: Unsupported YAML structure: {raw_line!r}")

    return data


def load_yaml_file(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if yaml is not None:
        parsed = yaml.safe_load(text)
    else:
        parsed = _fallback_parse_control_register(text)
    if not isinstance(parsed, dict):
        raise ValueError(f"{path} must parse to a YAML mapping/object.")
    return parsed


def validate_control_register(path: Path = CONTROL_REGISTER_PATH) -> list[str]:
    errors: list[str] = []

    if not path.is_file():
        return [f"Missing control register file: {path}"]

    try:
        data = load_yaml_file(path)
    except Exception as exc:
        return [f"Failed to parse {path}: {exc}"]

    controls = data.get("controls")
    if not isinstance(controls, list) or len(controls) == 0:
        return ["'controls' must be a non-empty list in control_register.yaml."]

    if len(controls) < 12:
        errors.append(f"Expected at least 12 starter controls, found {len(controls)}.")

    seen_ids: set[str] = set()
    pillar_counts: dict[str, int] = {p: 0 for p in VALID_PILLARS}

    for idx, ctrl in enumerate(controls, start=1):
        label = f"control[{idx}]"
        if not isinstance(ctrl, dict):
            errors.append(f"{label}: Entry must be a YAML mapping.")
            continue

        control_id = ctrl.get("control_id")
        if not isinstance(control_id, str) or not CONTROL_ID_RE.match(control_id):
            errors.append(f"{label}: Invalid or missing 'control_id' ({control_id!r}).")
            cid_label = label
        else:
            cid_label = control_id
            if control_id in seen_ids:
                errors.append(f"{cid_label}: Duplicate control_id.")
            seen_ids.add(control_id)

        title = ctrl.get("title")
        if not isinstance(title, str) or len(title.strip()) < 3:
            errors.append(f"{cid_label}: Missing or too-short 'title'.")

        pillar = ctrl.get("karc_pillar")
        if pillar not in VALID_PILLARS:
            errors.append(
                f"{cid_label}: Invalid 'karc_pillar' ({pillar!r}). Must be one of {sorted(VALID_PILLARS)}."
            )
        else:
            pillar_counts[pillar] += 1
            if isinstance(control_id, str) and not control_id.startswith(PILLAR_PREFIX[pillar]):
                errors.append(
                    f"{cid_label}: control_id prefix does not match karc_pillar '{pillar}' "
                    f"(expected prefix '{PILLAR_PREFIX[pillar]}')."
                )

        layer = ctrl.get("layer")
        if layer not in VALID_LAYERS:
            errors.append(
                f"{cid_label}: Invalid 'layer' ({layer!r}). Must be one of {sorted(VALID_LAYERS)}."
            )

        mappings = ctrl.get("regulatory_mappings")
        if not isinstance(mappings, list) or len(mappings) == 0 or not all(
            isinstance(m, str) and m.strip() for m in mappings
        ):
            errors.append(f"{cid_label}: 'regulatory_mappings' must be a non-empty list of strings.")

        for field in REQUIRED_EVIDENCE_FIELDS:
            val = ctrl.get(field)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{cid_label}: Missing required Operational Evidence field '{field}'.")

        design_artifact = ctrl.get("design_artifact")
        if isinstance(design_artifact, str) and design_artifact.strip():
            artifact_path = REPO_ROOT / design_artifact.strip()
            if not artifact_path.exists():
                errors.append(
                    f"{cid_label}: Referenced design_artifact does not exist in repo: '{design_artifact}'."
                )

    for pillar, count in pillar_counts.items():
        if count < 3:
            errors.append(f"Pillar '{pillar}' has {count} controls; expected at least 3.")

    return errors


def main() -> int:
    parser_mode = "PyYAML" if yaml is not None else "stdlib-fallback"
    errors = validate_control_register()
    if errors:
        print(f"[FAIL] Control register validation failed ({len(errors)} error(s)) [{parser_mode}]:")
        for err in errors:
            print(f"  - {err}")
        return 1

    data = load_yaml_file(CONTROL_REGISTER_PATH)
    total = len(data["controls"])
    print(
        f"[PASS] {CONTROL_REGISTER_PATH.relative_to(REPO_ROOT)}: "
        f"{total} controls validated with all 5 Operational Evidence fields [{parser_mode}]."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
