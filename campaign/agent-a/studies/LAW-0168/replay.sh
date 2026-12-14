#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 projection.sha256 followup.sha256 wall.sha256
src=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r . "$work/study"
cd "$work/study"
export LAW_RAW="$work/raw"
lean Transfer.lean |diff -u Transfer.log -
test "$(wc -l <Transfer.log)" -eq 28
if grep -Eq 'sorryAx|ofReduceBool|native' Transfer.log; then exit 1; fi
echo 'VERIFIED 28 Lean identities'
for section in cmb jps order; do bash "$section/replay.sh"; done
for name in bounds wall transfer packets mean; do
 python "$name.py" |diff -u "$name.log" -
 echo "VERIFIED $name"
done
test "$(cat bounds.log cmb/test.log order/algebra.log jps/audit.log|grep -ic unsat)" -eq 50
bash -eo pipefail second.sh |diff -u validate.log -
echo 'VERIFIED 50 Z3 checks and 589824 path-grid rows with two score implementations. External review, transport and emergence open.'
