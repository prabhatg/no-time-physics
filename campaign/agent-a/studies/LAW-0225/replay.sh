#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
: "${MATHLIB_ROOT:?set to initialized Mathlib v4.19.0 directory}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
sha256sum --quiet -c MANIFEST.sha256 freeze.sha256 followup.sha256 statistical.sha256 asymmetric.sha256 ray.sha256
lean --version
for f in Pulse Instrument;do
  lean "$f.lean" | diff -u "$f.log" -
  if grep -E 'sorryAx|error:' "$f.log"; then exit 1; fi
done
test "$(grep -h -c '^.\(Pulse\|Instrument\)\.' Pulse.log Instrument.log | awk '{n+=$1}END{print n}')" -eq 24
echo '24 Lean statements verified'
for p in geometry quantum certify records ray; do python "$p.py" | diff -u "$p.log" -; done
python figure.py |diff -u figure.svg -
echo 'Verified geometry, quantum instruments, energy, single rays, clocks, distance, Hasse squares'
for d in pairs shear vacuum wave;do bash "$d/replay.sh";done
sha256sum --quiet -c MANIFEST.sha256
echo 'LAW-0225 replay passed'
