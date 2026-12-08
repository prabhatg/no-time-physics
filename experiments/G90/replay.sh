#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
sha256sum --check --quiet frozen.sha256
python run.py
python figure.py
if [ "${1:-}" != --numeric ]; then sha256sum --check --quiet manifest.sha256; fi
if [ "${1:-}" = --formal ]; then
    "${LEAN_BIN:-lean}" formal/Join.lean
    test "$("${Z3_BIN:-z3}" formal/dispersion.smt2)" = $'unsat\nunsat'
fi
