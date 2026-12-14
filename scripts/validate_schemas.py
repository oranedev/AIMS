#!/usr/bin/env python3
"""Deterministic JSON Schema validator for KARC Pillar K & Pillar R examples.

Validates:
  - 01_know/truth_spec.example.json against 01_know/truth_spec.schema.json
  - 03_remember/state.example.json against 03_remember/state.schema.json

Uses the `jsonschema` library when installed (CI via requirements-dev.txt)
and includes a strict stdlib Draft 2020-12 subset validator fallback for
offline/local execution.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

try:
    import jsonschema  # type: ignore
    from jsonschema import Draft202012Validator, FormatChecker  # type: ignore
except ImportError:
    jsonschema = None
    Draft202012Validator = None
    FormatChecker = None

REPO_ROOT = Path(__file__).resolve().parent.parent

SCHEMA_PAIRS: list[tuple[Path, Path]] = [
    (
        REPO_ROOT / "01_know" / "truth_spec.schema.json",
        REPO_ROOT / "01_know" / "truth_spec.example.json",
    ),
    (
        REPO_ROOT / "03_remember" / "state.schema.json",
        REPO_ROOT / "03_remember" / "state.example.json",
    ),
]


def _check_type(instance: Any, expected: str | list[str]) -> bool:
    types = [expected] if isinstance(expected, str) else expected
    for t in types:
        if t == "object" and isinstance(instance, dict):
            return True
        if t == "array" and isinstance(instance, list):
            return True
        if t == "string" and isinstance(instance, str):
            return True
        if t == "boolean" and isinstance(instance, bool):
            return True
        if t == "integer" and isinstance(instance, int) and not isinstance(instance, bool):
            return True
        if t == "number" and isinstance(instance, (int, float)) and not isinstance(instance, bool):
            return True
        if t == "null" and instance is None:
            return True
    return False


def _is_valid_datetime(value: str) -> bool:
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return "T" in value
    except ValueError:
        return False


def _stdlib_validate(instance: Any, schema: dict[str, Any], path: str = "$") -> list[str]:
    """Strict pure-Python JSON Schema validator for offline local runs."""
    errors: list[str] = []

    if "type" in schema and not _check_type(instance, schema["type"]):
        errors.append(f"{path}: Expected type {schema['type']!r}, got {type(instance).__name__}.")
        return errors

    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: Value {instance!r} is not in enum {schema['enum']!r}.")

    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{path}: String length {len(instance)} < minLength {schema['minLength']}.")
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{path}: Value {instance!r} does not match pattern {schema['pattern']!r}.")
        if schema.get("format") == "date-time" and not _is_valid_datetime(instance):
            errors.append(f"{path}: Value {instance!r} is not a valid ISO-8601 date-time.")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: Value {instance} < minimum {schema['minimum']}.")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: Value {instance} > maximum {schema['maximum']}.")

    if isinstance(instance, dict):
        for req in schema.get("required", []):
            if req not in instance:
                errors.append(f"{path}: Missing required property '{req}'.")
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in instance:
                if key not in props:
                    errors.append(f"{path}: Additional property '{key}' is not allowed.")
        for key, subschema in props.items():
            if key in instance:
                errors.extend(_stdlib_validate(instance[key], subschema, f"{path}.{key}"))

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{path}: Array length {len(instance)} < minItems {schema['minItems']}.")
        if "items" in schema and isinstance(schema["items"], dict):
            for idx, item in enumerate(instance):
                errors.extend(_stdlib_validate(item, schema["items"], f"{path}[{idx}]"))

    return errors


def validate_pair(schema_path: Path, data_path: Path) -> list[str]:
    if not schema_path.is_file():
        return [f"Missing schema file: {schema_path}"]
    if not data_path.is_file():
        return [f"Missing data file: {data_path}"]

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        data = json.loads(data_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"JSON parse error ({data_path.name} / {schema_path.name}): {exc}"]

    if Draft202012Validator is not None:
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        errs = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
        return [f"{'/'.join(str(p) for p in e.path) or '$'}: {e.message}" for e in errs]

    return _stdlib_validate(data, schema)


def main() -> int:
    engine = "jsonschema" if Draft202012Validator is not None else "stdlib-fallback"
    all_failed = False

    for schema_path, data_path in SCHEMA_PAIRS:
        errors = validate_pair(schema_path, data_path)
        rel_data = data_path.relative_to(REPO_ROOT)
        rel_schema = schema_path.relative_to(REPO_ROOT)
        if errors:
            all_failed = True
            print(f"[FAIL] {rel_data} against {rel_schema} [{engine}]:")
            for err in errors:
                print(f"  - {err}")
        else:
            print(f"[PASS] {rel_data} validated against {rel_schema} [{engine}].")

    return 1 if all_failed else 0


if __name__ == "__main__":
    sys.exit(main())
