#!/usr/bin/env bash
# Reproduction entry point for the CDI staging scaffold.
# Does NOT launch Halo training. Does NOT download or invent datasets.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

PYTHON_BIN="$(command -v python3 || command -v python)"
echo "[cdi] validating Python environment stubs ($PYTHON_BIN)"
"$PYTHON_BIN" - <<'PY'
import sys
assert sys.version_info >= (3, 12), f"Python >=3.12 required, got {sys.version}"
print("python_ok", sys.version.split()[0])
PY

if [[ -d .venv ]]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate
  PYTHON_BIN="$(command -v python3 || command -v python)"
fi

"$PYTHON_BIN" -c "import importlib.util; print('cdi_package', bool(importlib.util.find_spec('cdi')))" || true

echo "[cdi] schema smoke (no data files required)"
PYTHONPATH=src "$PYTHON_BIN" -c "from cdi.schema import DiagnosticReport; print(DiagnosticReport.model_json_schema()['title'])"

echo "[cdi] acceptance criteria file present"
test -f evals/acceptance_crashloop.yaml

echo "[cdi] reproduce.sh completed: environment stubs only — no training, no metrics invented"
