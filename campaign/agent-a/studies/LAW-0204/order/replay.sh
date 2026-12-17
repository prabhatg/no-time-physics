#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c --quiet freeze.sha256 extension.sha256
lean Gauge.lean | diff -u lean.log -
lean Sparse.lean | diff -u sparse.log -
python checks.py | diff -u checks.log -
python rival.py | diff -u rival.log -
python ceiling.py | diff -u ceiling.log -
python masks.py | diff -u masks.log -
python panel.py | diff -u data.log -
python instrument.py | diff -u panel.csv -
python summarize.py | diff -u summary.log -
python minimum.py | diff -u minimum.log -
python grid.py | diff -u grid.log -
echo "Verified paired fixed and Poisson panels, chains, causal spatial arms, lattice, thermal and rival controls"
