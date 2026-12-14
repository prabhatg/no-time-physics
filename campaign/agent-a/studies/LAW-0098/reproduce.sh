#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
python search.py > search.log
sha256sum -c locked.sha256
python proper.py > proper.log
python optimize.py > optimize.log
sha256sum -c transfer.sha256
python stress.py > stress.log
python cosmos.py > cosmos.log
sha256sum -c raw.sha256
python charges.py > charges.log
python plasma.py > gas.log
python matter.py > matter.log
python bifurcation.py > bifurcation.log
python audit.py > audit.log
lean Balance.lean > lean.log
if grep -q sorryAx lean.log; then exit 1;fi
z3 checks.smt2 > solver.log
test "$(grep -cx sat solver.log)" = 3
test "$(grep -cx unsat solver.log)" = 7
