"""JSON Schema Draft 2020-12 Conformance Validator for EXDF-005."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import jsonschema

DEFAULT_SCHEMAS_DIR = Path(__file__).resolve().parent.parent.parent / "schemas"


def load_schema(schema_name: str, schemas_dir: Path | None = None) -> dict[str, Any]:
    sdir = schemas_dir or DEFAULT_SCHEMAS_DIR
    path = sdir / schema_name
    return json.loads(path.read_text(encoding="utf-8"))


def validate_against_schema(instance: dict[str, Any], schema_name: str, schemas_dir: Path | None = None) -> list[str]:
    schema = load_schema(schema_name, schemas_dir=schemas_dir)
    validator = jsonschema.Draft202012Validator(schema)
    return [f"{list(err.path)}: {err.message}" for err in sorted(validator.iter_errors(instance), key=lambda e: str(e.path))]
