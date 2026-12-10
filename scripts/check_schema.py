#!/usr/bin/env python3
"""Validate that the DiagnosticReport schema imports and exports JSON Schema."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from cdi.schema import DiagnosticReport  # noqa: E402


def main() -> int:
    schema = DiagnosticReport.model_json_schema()
    print(json.dumps({"title": schema.get("title"), "required": schema.get("required")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
