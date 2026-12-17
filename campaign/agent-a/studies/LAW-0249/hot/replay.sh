#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 refinement.sha256 witness.sha256
python readout.py | diff -u readout.log -
python certify.py sub0 subw sub2 free0 freew free2 free3 lock80 lock90 lock100 lock110 annulus100 annulus110 | diff -u certify.log -
python bridge.py | diff -u bridge.log -
echo "Verified 13 fitted pressure rivals, 779 rows each, common cold projection, 4 UNSAT and 1 SAT"
