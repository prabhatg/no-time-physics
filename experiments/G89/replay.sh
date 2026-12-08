#!/usr/bin/env bash
set -euo pipefail
ref="$(cd "$(dirname "$0")" && pwd)"
(cd "$ref" && sha256sum -c manifest.sha256 && sha256sum -c frozen.sha256)
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp "$ref"/*.py "$ref/G88_calibration.csv" "$work/"
cd "$work"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python run.py
python figure.py
python verify.py "$ref" "$work"
if [[ "${1:-}" == "--formal" ]]; then
  "${LEAN_BIN:-lean}" "$ref/formal/Route.lean"
  result="$("${Z3_BIN:-z3}" "$ref/formal/identifiability.smt2")"
  [[ "$result" == $'unsat\nsat' ]]
  echo 'Lean accepted the proof file. Z3 returned unsat for ordinary ambiguity and sat for the hidden-material witness.'
fi
