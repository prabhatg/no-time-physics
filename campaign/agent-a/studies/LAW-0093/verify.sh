#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.md *.lean *.txt *.smt2 *.sha256 verify.sh "$d/"
cd "$d"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python predict.py >locked.json
sha256sum -c frozen.sha256
python evaluate.py >checks.log
python score.py >>checks.log
python extra_predict.py >extra.json
sha256sum -c second.sha256
python extra_score.py >extra.log
python wave.py >wave.log
python transfer.py >transfer.log
python audit.py >audit.log
python figure.py >comparison.svg
lean Guide.lean
z3 guide.smt2 >solver.log
test "$(grep -cx sat solver.log)" = 2
test "$(grep -cx unsat solver.log)" = 8
sha256sum -c MANIFEST.sha256
