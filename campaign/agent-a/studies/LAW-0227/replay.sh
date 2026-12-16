#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 dynamics.sha256 long.sha256 response.sha256
lean --version
lean Support.lean |diff -u Support.log -
test "$(grep -c 'depends on axioms' Support.log)" -eq 16
if grep -E 'sorryAx|error:' Support.log; then exit 1; fi
for p in copy outer; do python scans.py "$p" |diff -u "$p.csv" -; done
python scans.py cut |diff -u cut.log -
for p in solve tests; do python "$p.py" |diff -u "$p.log" -; done
python figure.py |diff -u figure.svg -
echo 'Support channel, exterior witness, shared pad and timing controls passed'
lean Dispersion.lean |diff -u Dispersion.log -
if grep -E "sorryAx|error:" Dispersion.log; then exit 1; fi
python response.py |diff -u response.log -
echo "Verified dispersion proof, retarded pulses and anomaly controls"
for d in markers offset vacuum vertex extreme fisher odds acoustic; do bash "$d/replay.sh"; done
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0227 replay passed'
